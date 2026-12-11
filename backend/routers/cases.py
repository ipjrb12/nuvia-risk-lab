from typing import AsyncIterator

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse

from cases_data import CASES, PHOTOS
from cases_data2 import CASES2, PHOTOS2
from cases_data3 import CASES3, PHOTOS3
from cases_data4 import CASES4, PHOTOS4

CASES.update(CASES2)
CASES.update(CASES3)
CASES.update(CASES4)
PHOTOS.update(PHOTOS2)
PHOTOS.update(PHOTOS3)
PHOTOS.update(PHOTOS4)
from lib.auth import current_member, load_owned
from lib.db import db
from lib.llm import assess, friendly_error, stream_reply
from models.cases import CaseCharacter, CaseInfo, CaseMessageCreate, CaseMission, CaseSession, CaseStreamEvent, CaseSummary, RevealedNote
from models.decision_lab import AssessmentDimension, AssessmentReport, AssessmentRequest, MillerMessage, now_iso

router = APIRouter()


def _case(case_id: str) -> dict:
    case = CASES.get(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    return case


def _summary(case_id: str, c: dict) -> CaseSummary:
    return CaseSummary(id=case_id, section=c["section"], level=c["level"], level_name=c["level_name"], title=c["title"])


def _info(case_id: str, c: dict) -> CaseInfo:
    return CaseInfo(
        **_summary(case_id, c).model_dump(), student_role=c["student_role"], intro=c["intro"],
        characters=[CaseCharacter(**x, image_url=PHOTOS.get(x["id"], "")) for x in c["characters"]], opening_facts=c["opening_facts"], profile=c["profile"],
        missions=[CaseMission(key=g["key"], label=g["label"]) for g in c["gates"]], rubric=c["rubric"], assessment_mode=c.get("assessment_mode", "score"),
    )


def _unlock(case: dict, discovered: list[str], text: str) -> list[str]:
    """Keyword gates. A gate opens only if its prerequisites were open BEFORE this message (no chaining in one message)."""
    lowered = text.lower()
    before = set(discovered)
    found = list(discovered)
    for g in case["gates"]:
        if g["key"] in before or not all(r in before for r in g["requires"]):
            continue
        if any(k in lowered for k in g["keywords"]):
            found.append(g["key"])
    return found


def _notes(case: dict, discovered: list[str]) -> list[RevealedNote]:
    by_key = {g["key"]: g for g in case["gates"]}
    return [RevealedNote(key=k, label=by_key[k]["label"], facts=[f for f in by_key[k]["facts"] if not f.startswith("GM")]) for k in discovered if k in by_key]


def _context(case: dict, discovered: list[str]) -> str:
    lines = ["OPENING FACTS (visible to the student):", *[f"- {f}" for f in case["opening_facts"]], "CASE PROFILE:", *[f"- {a}: {b}" for a, b in case["profile"]]]
    by_key = {g["key"]: g for g in case["gates"]}
    if discovered:
        lines.append("UNLOCKED CASE MATERIAL — may be used exactly as written (lines starting 'GM' — e.g. 'GM:' or 'GM reference' — are private guidance for you; never read them out or show reference answers before the student has answered):")
        for k in discovered:
            lines.append(f"[{by_key[k]['label']}]")
            lines.extend(f"- {f}" for f in by_key[k]["facts"])
    locked = [by_key[g["key"]]["label"] for g in case["gates"] if g["key"] not in discovered]
    if locked:
        lines.append("STILL LOCKED (you do NOT know these details yet; if asked, say it needs further investigation or will come later): " + "; ".join(locked))
    lines.append("FIXED RULES:")
    lines.extend(f"- {r}" for r in case["rules"])
    return "\n".join(lines)


def _prompt(case: dict, session: CaseSession, question: str, character: str) -> str:
    who = next((c for c in case["characters"] if c["id"] == character), None)
    persona = f"{who['name']} ({who['role']}), speaking in the first person. Begin your reply with '{who['name']}:'. If the question is outside what {who['name']} would know, say so and suggest who to ask" if who else "the Game Master, voicing whichever character is most relevant and naming them. Only these characters exist: " + "; ".join(f"{c['name']} ({c['role']})" for c in case["characters"]) + ". Other people may appear only if they are named in the case material; never invent any other person, name or title"
    transcript = "\n".join(f"{m.author}: {m.content}" for m in session.messages[-12:])
    return f"""You are the NUVIA Decision Lab Game Master for "{case['title']}" — Level {case['level']}: {case['level_name']}.
The student plays: {case['student_role']}. Respond naturally as {persona}.

{_context(case, session.discovered)}

NON-NEGOTIABLE SOURCE CONTROL:
- Use only facts and numbers in the material above, exactly as written. Never invent reports, quotations, figures, policy wording, laws or outcomes.
- Never reveal STILL LOCKED material or GM reference decisions before the student has made their own proposal.
- Ask one meaningful question at a time; let the student choose the order. Do not make decisions that belong to the student, the Board or other characters.
- Allow the student to challenge information; correct false claims politely using the case facts.
- Keep replies concise (under 180 words), then invite the student's next step. Do not advance to another level.

RECENT TRANSCRIPT:
{transcript or 'No prior conversation.'}

STUDENT MESSAGE:
{question}"""


async def _load(session_id: str, member: dict) -> tuple[CaseSession, dict]:
    doc = await load_owned("case_sessions", session_id, member)
    session = CaseSession(**doc)
    case = _case(session.case_id)
    session.notes = _notes(case, session.discovered)  # always rebuilt, so private GM lines never reach the student
    return session, case


async def _save(session: CaseSession) -> None:
    session.updated_at = now_iso()
    await db.case_sessions.update_one({"id": session.id}, {"$set": session.model_dump()})


@router.get("/cases", response_model=list[CaseSummary])
async def list_cases(section: str | None = None) -> list[CaseSummary]:
    return [_summary(k, c) for k, c in CASES.items() if not section or c["section"] == section]


@router.get("/cases/{case_id}", response_model=CaseInfo)
async def get_case(case_id: str) -> CaseInfo:
    return _info(case_id, _case(case_id))


@router.post("/cases/{case_id}/sessions", response_model=CaseSession)
async def create_session(case_id: str, member: dict = Depends(current_member)) -> CaseSession:
    case = _case(case_id)
    session = CaseSession(case_id=case_id, user_id=member["user_id"], messages=[MillerMessage(role="assistant", author="Game Master", content=case["opening_message"])])
    await db.case_sessions.insert_one(session.model_dump())
    return session


@router.get("/case-sessions/{session_id}", response_model=CaseSession)
async def get_session(session_id: str, member: dict = Depends(current_member)) -> CaseSession:
    return (await _load(session_id, member))[0]


@router.post("/case-sessions/{session_id}/messages")
async def send_message(session_id: str, input: CaseMessageCreate, member: dict = Depends(current_member)) -> StreamingResponse:
    session, case = await _load(session_id, member)
    session.discovered = _unlock(case, session.discovered, input.content)
    session.notes = _notes(case, session.discovered)
    session.messages.append(MillerMessage(role="user", author="You", content=input.content))
    await _save(session)

    async def generate() -> AsyncIterator[str]:
        text = ""
        try:
            async for delta in stream_reply(f"case-{session.id}", "You are a careful educational insurance Game Master. Follow the supplied NUVIA case material exactly.", _prompt(case, session, input.content, input.character)):
                text += delta
                yield f"data: {CaseStreamEvent(type='delta', content=delta).model_dump_json()}\n\n"
        except Exception as exc:
            yield f"data: {CaseStreamEvent(type='error', content=friendly_error(exc)).model_dump_json()}\n\n"
            return
        reply = MillerMessage(role="assistant", author="Game Master", content=text or "That needs a little more investigation. What would you like to examine?")
        session.messages.append(reply)
        await _save(session)
        yield f"data: {CaseStreamEvent(type='complete', message=reply, session=session).model_dump_json()}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream", headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


@router.post("/case-sessions/{session_id}/assessment", response_model=AssessmentReport)
async def assess_session(session_id: str, input: AssessmentRequest, member: dict = Depends(current_member)) -> AssessmentReport:
    session, case = await _load(session_id, member)
    if case.get("assessment_mode") == "certificate":
        visited = [g["label"] for g in case["gates"] if g["key"] in session.discovered]
        session.recommendation_submitted = True
        session.status = "complete"
        await _save(session)
        return AssessmentReport(dimensions=[], total=0, recommendation=input.recommendation,
            strengths=visited or ["Orientation conversation with the board"],
            opportunities=["Prepare independently, focus on strategy and capital, and distinguish Corporate Risk Management, Corporate Insurance and Corporate Captive Management.", "Use committees and experts, ask precise questions, document concerns, safeguard independence and apply management by exception."],
            learning_points=["Research the shareholder and its business.", "Read the latest annual report, ORSA and business plan.", "Learn the past pivotal board decisions.", "Meet the Captive Manager, Corporate Insurance and the Risk Manager.", "Review the committee structure and key outstanding exceptions."])
    all_keys = [g["key"] for g in case["gates"]]
    transcript = "\n".join(f"{m.author}: {m.content}" for m in session.messages)
    result = await assess(case["rubric"], _context(case, all_keys), transcript, input.recommendation)
    if not result:
        raise HTTPException(status_code=503, detail="Assessment service unavailable — please try again")
    dims = [AssessmentDimension(name=d["name"], score=d["score"], rationale=d.get("rationale", "")) for d in result["dimensions"]]
    session.recommendation_submitted = True
    session.status = "complete"
    await _save(session)
    ns, no = case.get("debrief_counts", [3, 2])
    learning = case.get("fixed_learning_points") or result["learning_points"]
    return AssessmentReport(dimensions=dims, total=sum(d.score for d in dims), strengths=result["strengths"][:ns], opportunities=result["opportunities"][:no], learning_points=learning, recommendation=input.recommendation)
