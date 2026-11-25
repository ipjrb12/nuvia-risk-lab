import os
from typing import AsyncIterator

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from emergentintegrations.llm.chat import LlmChat, StreamDone, TextDelta, UserMessage

from lib.db import db
from lib.llm import assess as llm_assess
from models.decision_lab import (
    AssessmentDimension,
    AssessmentReport,
    AssessmentRequest,
    CharacterInfo,
    HealthResponse,
    MillerMessage,
    MillerMessageCreate,
    MillerProgress,
    MillerSession,
    MillerSessionCreate,
    MillerStreamEvent,
    PublicCase,
    SectionInfo,
    now_iso,
)

router = APIRouter()

SECTION_IMAGES = {
    "family-underwriting": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/850196a3233cbaca80773d2d1e6d79c227a37f34b4c2c16894c94ebb9c577bdf.jpeg",
    "family-claims": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/535d2c6d33618a32ae8ee2e6a2f9e7d2a9806e91a10d30b117767ce374fee03a.jpeg",
    "corporate-underwriting": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/b163697779342731e96cece330eb97a36d6a87e74f985d0badaeb18e94b0f377.jpeg",
    "captive-management": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/8a0c2b6f1a58e99460fa47c5dad6878d19dcbbd66b0db79e40779a703c54f101.jpeg",
    "broking": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/fda341286711a9ec3079c50a6c0859e93de94c98c9e5ea2cac1d13f9b6375a40.jpeg",
}

SECTIONS = [
    SectionInfo(slug="family-underwriting", title="Underwriting for a Family", eyebrow="CONVERSATION LAB", description="Investigate a family’s risks, separate prevention from protection, and defend a thoughtful recommendation.", pattern="conversation", group="A", image_url=SECTION_IMAGES["family-underwriting"]),
    SectionInfo(slug="family-claims", title="Claims Management for a Family", eyebrow="INVESTIGATION LAB", description="Trace the evidence, examine coverage, and practise a fair claims decision without a pre-filled case file.", pattern="investigation", group="A", image_url=SECTION_IMAGES["family-claims"]),
    SectionInfo(slug="corporate-underwriting", title="Underwriting for Corporate Business", eyebrow="ANALYTICS LAB", description="Explore a structured corporate underwriting workflow with room for operations, exposures, and terms.", pattern="analytical", group="A", image_url=SECTION_IMAGES["corporate-underwriting"]),
    SectionInfo(slug="captive-management", title="Captive Management", eyebrow="STRATEGY LAB", description="Map the decisions behind risk retention, transfer, structure, capital, and governance.", pattern="strategy", group="A", image_url=SECTION_IMAGES["captive-management"]),
    SectionInfo(slug="broking", title="Broking", eyebrow="MARKET LAB", description="Shape a client brief, compare the market, negotiate trade-offs, and record a placement recommendation.", pattern="comparison", group="A", image_url=SECTION_IMAGES["broking"]),
    SectionInfo(slug="ined", title="INED Decision Lab", eyebrow="BOARDROOM LAB", description="Learn to think and act like an Independent Director of an insurance captive — a practical, AI-powered experience for present and future captive board members.", pattern="board", group="B", image_url="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/d28b46a23b541a1b7a12a68c63ed171c57b510e034311240468d81b2d72b4cbe.jpeg"),
    SectionInfo(slug="insurer-appetite", title="Appetite of Insurer", eyebrow="NEGOTIATION LAB", description="How much risk should an insurer accept? A broker presses for broad cover and competitive pricing — winning the business is tempting, but at what price?", pattern="negotiation", group="B", image_url="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/bca4945f2d7180eda1feca7c4af2d2f9e443b5b789f68042e3195b550318da39.jpeg"),
    SectionInfo(slug="ic-market-fall", title="Investment Committee A", eyebrow="THE MARKET FALLS", description="Technology shares fall sharply and committee members disagree. Resist the pressure to react: should the insurer sell, buy or hold?", pattern="committee", group="B", image_url="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/0f4bc3ecae1be21254d94db555e258abce5fd8ea49bd22afb97463e9a47f17ad.jpeg"),
    SectionInfo(slug="ic-catastrophe", title="Investment Committee B", eyebrow="AFTER THE CATASTROPHE", description="A major catastrophe produces heavy property, motor and business interruption claims. Turn assets into cash and keep the insurer able to pay when it matters most.", pattern="committee", group="B", image_url="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/840b34806977f6ed114d4b79376d2c6983653ad7f4a4dadc6e36e0ae1eb8f429.jpeg"),
    SectionInfo(slug="ic-interest-rates", title="Investment Committee C", eyebrow="INTEREST RATES JUMP", description="Rates rise 1.5 percentage points. Bond prices fall, reinvestment yields improve — rethink without panicking.", pattern="committee", group="B", image_url="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/9b40fe3f053479915b1b3c206b8270093cb06afc33b3031dafba76e4c43547b7.jpeg"),
    SectionInfo(slug="career-decision", title="Career Decision", eyebrow="SECURITY OR OPPORTUNITY", description="A promising job offer looks irresistible. Investigate what is really behind the title, strategy and promise of growth — and make the choice your own.", pattern="career", group="C", image_url="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/ae342c77cce6e54f2b225d83fdca03a38263a90f62a6c81632807b3191766833.jpeg"),
    SectionInfo(slug="restaurant-owner", title="Restaurant Owner", eyebrow="PROTECT YOUR BUSINESS", description="A fire, injury, equipment breakdown or unexpected absence can threaten everything you have built. Combine prevention, insurance and continuity into realistic decisions.", pattern="business", group="D", image_url="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/650558dc40c76fd72278d23f88effb58b5e81b930cb5b35bffe59622f419238b.jpeg"),
    SectionInfo(slug="restaurant-cyber", title="Restaurant Owner Cyber", eyebrow="WHAT DO YOU DO FIRST?", description="The reservation system stops working and customer information may be at risk. Prioritise the first critical steps and keep essential services running.", pattern="cyber", group="D", image_url="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/aac1ab51a9c2b1c2d99d6148d19a376b4f289b8b9529da734033f8cac665b764.jpeg"),
]

PUBLIC_CASE = PublicCase(
    title="The Miller Family",
    subtitle="Level 1 · Discover",
    intro="The Millers live in a mainly wooden home near the River Alba. They are concerned about fire, theft, flooding, hurricanes, and their cars. You decide what to investigate and how to balance protection, prevention, savings, and premiums.",
    characters=[
        CharacterInfo(id="mrs_miller", name="Mrs. Miller", role="Family host", detail="Wants a clear, practical protection strategy."),
        CharacterInfo(id="mr_miller", name="Mr. Miller", role="Family host", detail="Ready to discuss the household’s choices."),
        CharacterInfo(id="emma", name="Emma", role="Daughter · 18", detail="A member of the Miller household."),
        CharacterInfo(id="daniel", name="Daniel", role="Son · 16", detail="A member of the Miller household."),
        CharacterInfo(id="sophie", name="Sophie", role="Daughter · 13", detail="A member of the Miller household."),
        CharacterInfo(id="specialists", name="Specialists", role="Consultations", detail="Request an electrician, surveyor, or broker when useful."),
    ],
    opening_facts=[
        "The family owns a mainly wooden home near the River Alba.",
        "The family is concerned about fire, theft, flooding, hurricanes, and their cars.",
        "You may ask questions in any order and request specialist consultations.",
    ],
)

DISCLOSURES = {
    "assets": {"keywords": ["rebuilding", "contents", "asset", "value", "worth", "property value"], "facts": ["The rebuilding cost is $2,000,000 and contents are $300,000.", "The SUV is $45,000 and the second car is $8,000."]},
    "electrical": {"keywords": ["electric", "cooker", "wiring", "connection", "inspection"], "facts": ["An electrician previously recommended replacing a defective cooker connection.", "The electrical system has not had a comprehensive inspection for ten years."]},
    "roof": {"keywords": ["roof", "hurricane", "storm", "wind"], "facts": ["The roof is 18 years old and needs assessment."]},
    "flood": {"keywords": ["flood", "river", "water", "garden", "elevation", "basement"], "facts": ["Floodwater reached the garden eight years ago.", "Official flood elevation is initially unknown."]},
    "vehicle": {"keywords": ["emma", "suv", "vehicle", "car", "drive", "driver"], "facts": ["The SUV is $45,000 and the second car is $8,000.", "Emma regularly drives the SUV."]},
    "security": {"keywords": ["garage", "unlocked", "theft", "security"], "facts": ["The garage is sometimes left unlocked."]},
    "benefits": {"keywords": ["employer", "benefit", "work", "employment"], "facts": ["Employer-provided benefits exist, but exact amounts require verification."]},
    "finance": {"keywords": ["income", "savings", "expense", "mortgage", "budget", "deductible", "afford", "premium"], "facts": ["Emergency savings are $60,000.", "Net household income is $150,000 annually.", "Living expenses including the mortgage are $115,000 annually.", "The outstanding mortgage is $900,000.", "The initial preferred insurance budget is $12,000 annually."]},
    "insurance": {"keywords": ["insurance", "policy", "cover", "coverage", "quote", "quotation", "insurer", "premium", "deductible", "broker", "clara"], "facts": ["Existing homeowners cover costs $4,600 annually and has a $1.5m building limit, $200k contents, and $500k personal liability; river flood is excluded.", "The SUV policy costs $1,400 annually, the second-car policy costs $500 annually, and total existing family expenditure is $6,500 annually.", "Bellora Mutual quotes $5,800 home, $4,000 flood, and $3,800 SUV including Emma, for a $13,600 three-cover package.", "Riverside quotes $5,300 home, $4,500 flood, and $3,400 SUV, for a $13,200 three-cover package.", "Horizon quotes $6,200 home, $3,700 flood, and $4,100 SUV, for a $14,000 three-cover package.", "The separate $500 second-car policy is additional to each three-cover package.", "Bellora Mutual has a $40,000 hurricane-wind deductible and a $25,000 flood deductible.", "Riverside has a $60,000 hurricane-wind deductible.", "Horizon has a $10,000 flood deductible and basement contents are limited to $15,000.", "Bellora special catastrophe options are: standard coverage $13,600; $40,000 deductible per qualifying named event $14,500; $40,000 aggregate deductible across qualifying events in the policy year $15,400.", "The aggregate-deductible offer was preferred during the original experiment but is not the sole correct recommendation. Check package wording and event definition rather than inventing additional concessions."]},
    "prevention": {"keywords": ["prevent", "repair", "barrier", "pump", "reinforce", "elevate", "survey", "surveyor", "electrician"], "facts": ["Illustrative prevention costs are: urgent electrical repair $1,200; roof reinforcement $8,000; elevate basement equipment $4,000; flood barriers $6,000; sump pump and backup $2,500.", "Certified roof improvements may produce a $600 homeowners discount; approved flood improvements may produce a $400 flood discount."]},
}

LOCKED_RULES = [
    "Material underwriting questions must be answered truthfully.",
    "Insurer acceptance determines whether a proposal is accepted.",
    "Inception requires insurer acceptance and compliance with agreed premium and inception conditions.",
    "Written limits, terms, deductibles, and exclusions govern coverage.",
    "River flooding is excluded from ordinary homeowners insurance unless separately insured.",
    "Whether hurricane wind and flood share a deductible depends on policy wording.",
    "Risk improvements can affect acceptance and premium; insurers can differ materially.",
    "These are fictional educational rules, not actual legislation.",
]


def _clean_doc(doc: dict) -> dict:
    doc.pop("_id", None)
    return doc


async def _load_session(session_id: str) -> MillerSession:
    doc = await db.miller_sessions.find_one({"id": session_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Miller session not found")
    return MillerSession(**_clean_doc(doc))


def _progress(session: MillerSession) -> MillerProgress:
    found = set(session.discovered)
    return MillerProgress(discover=bool(found & {"electrical", "roof", "flood", "vehicle", "security"}), prevent=bool(found & {"prevention", "electrical", "roof", "flood"}), finance="finance" in found, compare="insurance" in found, recommend=session.recommendation_submitted)


def _discoveries(text: str, character: str) -> list[str]:
    lowered = text.lower()
    discovered = [key for key, item in DISCLOSURES.items() if any(keyword in lowered for keyword in item["keywords"])]
    if character == "specialists" and not discovered:
        discovered.append("prevention")
    return discovered


def _visible_case_context(session: MillerSession) -> str:
    visible = ["PUBLIC OPENING FACTS:", *[f"- {fact}" for fact in PUBLIC_CASE.opening_facts]]
    if session.discovered:
        visible.append("DISCLOSED FACTS — these may be used exactly as written:")
        for key in session.discovered:
            visible.extend(f"- {fact}" for fact in DISCLOSURES[key]["facts"])
    visible.append("FIXED EDUCATIONAL RULES:")
    visible.extend(f"- {rule}" for rule in LOCKED_RULES)
    return "\n".join(visible)


def _prompt(session: MillerSession, question: str, character: str) -> str:
    transcript = "\n".join(f"{message.author}: {message.content}" for message in session.messages[-12:])
    character_name = next((c.name for c in PUBLIC_CASE.characters if c.id == character), "the Miller family")
    if character == "specialists":
        persona = "the specialist the student is consulting: Clara Rossi (the family's insurance broker) for insurance, quotations, policies and deductibles; the electrician for electrical matters; the surveyor for roof, flood and property condition. If unclear, ask which specialist they want. Begin your reply with that specialist's name"
    else:
        persona = f"{character_name}, speaking in the first person as that family member. Begin your reply with '{character_name}:'. If a question is outside what {character_name} would know, say so and suggest who to ask"
    return f"""You are the NUVIA Decision Lab Game Master for Level 1 — Discover.
The student is the Miller family's risk adviser. Respond naturally and Socratically as {persona}.

{_visible_case_context(session)}

NON-NEGOTIABLE SOURCE CONTROL:
- Use only the case facts and numbers in the visible context above. Do not reveal any other confidential fact until the student's current question makes that fact relevant; the backend has already selected any newly disclosed fact.
- Never invent survey results, insurer acceptance, quotations, policy wording, financial figures, or legal rules. If information is not available, say it requires investigation or verification.
- Keep every monetary value exactly as written and distinguish prevention from insurance, retention, deductibles, limits, exclusions, and premiums.
- Do not force a sequence, mark a different defensible recommendation wrong, or automatically advance to another level.
- Do not introduce a claim or insurer capital position in Level 1.
- Explain concepts briefly when useful, then invite the next investigation. Do not answer the student's final recommendation for them.

RECENT TRANSCRIPT:
{transcript or "No prior conversation."}

STUDENT QUESTION TO ANSWER:
{question}"""


def _event(event: MillerStreamEvent) -> str:
    return f"data: {event.model_dump_json()}\n\n"


@router.get("/", response_model=HealthResponse)
async def root() -> HealthResponse:
    return HealthResponse(message="NUVIA Decision Lab API ready")


@router.get("/sections", response_model=list[SectionInfo])
async def get_sections() -> list[SectionInfo]:
    return SECTIONS


@router.get("/miller/case", response_model=PublicCase)
async def get_public_case() -> PublicCase:
    return PUBLIC_CASE


@router.post("/miller/sessions", response_model=MillerSession)
async def create_miller_session(input: MillerSessionCreate) -> MillerSession:
    opening = MillerMessage(role="assistant", author="Game Master", content="You are the Miller family’s risk adviser. Mrs. Miller has welcomed you to their mainly wooden home near the River Alba. The family is concerned about fire, theft, flooding, hurricanes, and their cars. You may investigate in any order — who would you like to speak with first, or what would you like to ask?")
    session = MillerSession(level=input.level, messages=[opening])
    await db.miller_sessions.insert_one(session.model_dump())
    return session


@router.get("/miller/sessions/{session_id}", response_model=MillerSession)
async def get_miller_session(session_id: str) -> MillerSession:
    return await _load_session(session_id)


@router.post("/miller/sessions/{session_id}/messages")
async def stream_miller_message(session_id: str, input: MillerMessageCreate) -> StreamingResponse:
    session = await _load_session(session_id)
    newly_discovered = _discoveries(input.content, input.character)
    for key in newly_discovered:
        if key not in session.discovered:
            session.discovered.append(key)
    session.progress = _progress(session)
    session.messages.append(MillerMessage(role="user", author="You", content=input.content))
    await db.miller_sessions.update_one({"id": session.id}, {"$set": {"messages": [message.model_dump() for message in session.messages], "discovered": session.discovered, "progress": session.progress.model_dump(), "updated_at": now_iso()}})

    async def generate() -> AsyncIterator[str]:
        key = os.environ.get("EMERGENT_LLM_KEY") or os.environ.get("OPENAI_API_KEY")
        if not key:
            yield _event(MillerStreamEvent(type="error", content="The AI key is not configured yet."))
            return
        assistant_text = ""
        try:
            chat = LlmChat(api_key=key, session_id=f"nuvia-{session.id}", system_message="You are a careful educational insurance conversation partner. Follow the supplied NUVIA case context exactly.").with_model("openai", "gpt-5.4")
            async for item in chat.stream_message(UserMessage(text=_prompt(session, input.content, input.character))):
                if isinstance(item, TextDelta):
                    assistant_text += item.content
                    yield _event(MillerStreamEvent(type="delta", content=item.content))
                elif isinstance(item, StreamDone):
                    break
        except Exception as exc:
            reason = "The AI service has no credits remaining. Please top up the AI balance, then try again — your investigation is saved." if "credits" in str(exc).lower() or "quota" in str(exc).lower() else "The conversation service is unavailable. Your investigation is still saved; please try again."
            yield _event(MillerStreamEvent(type="error", content=reason))
            return
        if not assistant_text:
            assistant_text = "That point needs a little more investigation. What specific risk, document, or decision would you like to examine?"
            yield _event(MillerStreamEvent(type="delta", content=assistant_text))
        assistant = MillerMessage(role="assistant", author="Game Master", content=assistant_text)
        session.messages.append(assistant)
        session.updated_at = now_iso()
        session.progress = _progress(session)
        await db.miller_sessions.update_one({"id": session.id}, {"$set": {"messages": [message.model_dump() for message in session.messages], "discovered": session.discovered, "progress": session.progress.model_dump(), "updated_at": session.updated_at}})
        yield _event(MillerStreamEvent(type="complete", message=assistant, session=session))

    return StreamingResponse(generate(), media_type="text/event-stream", headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


def _score(name: str, score: int, rationale: str) -> AssessmentDimension:
    return AssessmentDimension(name=name, score=max(0, min(4, score)), rationale=rationale)


@router.post("/miller/sessions/{session_id}/assessment", response_model=AssessmentReport)
async def assess_miller_session(session_id: str, input: AssessmentRequest) -> AssessmentReport:
    session = await _load_session(session_id)
    rubric = ["Quality of investigation", "Understanding of relevant risks", "Analysis of alternatives", "Professional reasoning", "Quality of final decision"]
    all_facts = "\n".join(f"- {f}" for item in DISCLOSURES.values() for f in item["facts"]) + "\n" + "\n".join(f"- {r}" for r in LOCKED_RULES)
    transcript = "\n".join(f"{m.author}: {m.content}" for m in session.messages)
    ai = await llm_assess(rubric, all_facts, transcript, input.recommendation)
    if ai:
        session.recommendation_submitted = True
        session.status = "complete"
        session.progress = _progress(session)
        await db.miller_sessions.update_one({"id": session.id}, {"$set": {"recommendation_submitted": True, "status": "complete", "progress": session.progress.model_dump(), "updated_at": now_iso()}})
        dims = [AssessmentDimension(name=d["name"], score=d["score"], rationale=d.get("rationale", "")) for d in ai["dimensions"]]
        return AssessmentReport(dimensions=dims, total=sum(d.score for d in dims), strengths=ai["strengths"], opportunities=ai["opportunities"], learning_points=ai["learning_points"], recommendation=input.recommendation)
    # Fallback heuristic if the AI assessor is unavailable.
    session = await _load_session(session_id)
    corpus = " ".join(message.content for message in session.messages) + " " + input.recommendation
    lowered = corpus.lower()
    facts = len(session.discovered)
    risk_terms = sum(term in lowered for term in ["fire", "flood", "storm", "theft", "electrical", "roof", "car", "vehicle"])
    alternatives = sum(term in lowered for term in ["bellora", "riverside", "horizon", "deductible", "prevention", "retention", "exclude", "budget"])
    reasoning = sum(term in lowered for term in ["because", "trade-off", "tradeoff", "why", "recommend", "consider", "balance", "reason"])
    decision = sum(term in input.recommendation.lower() for term in ["recommend", "because", "priority", "first", "risk", "cost", "coverage", "prevention"])
    dimensions = [
        _score("Quality of investigation", min(4, 1 + facts // 2 + (1 if len(session.messages) >= 6 else 0)), "Your score reflects the breadth of questions and the case facts you chose to investigate."),
        _score("Understanding of relevant risks", min(4, 1 + risk_terms // 3), "Your score reflects how clearly the recommendation connects household risks to decisions."),
        _score("Analysis of alternatives", min(4, 1 + alternatives // 3), "Your score reflects comparison of protection, prevention, retention, and available alternatives."),
        _score("Professional reasoning", min(4, 1 + reasoning // 3), "Your score reflects whether the advice explains trade-offs and distinguishes facts from assumptions."),
        _score("Quality of final decision", min(4, 1 + decision // 3), "Your score reflects the clarity, defensibility, and prioritisation of the final recommendation."),
    ]
    total = sum(d.score for d in dimensions)
    session.recommendation_submitted = True
    session.status = "complete"
    session.progress = _progress(session)
    session.updated_at = now_iso()
    await db.miller_sessions.update_one({"id": session.id}, {"$set": {"recommendation_submitted": True, "status": session.status, "progress": session.progress.model_dump(), "updated_at": session.updated_at}})
    return AssessmentReport(dimensions=dimensions, total=total, strengths=["You took ownership of the investigation rather than waiting for a fixed sequence.", "You connected the family’s risks with practical protection or prevention choices.", "You made a recommendation that can be discussed and defended, rather than simply naming a product."], opportunities=["Make the trade-offs between affordability, deductibles, prevention, and coverage even more explicit.", "Identify which facts still require verification before any final insurance decision is made."], learning_points=["Risk investigation comes before choosing insurance.", "Prevention, retention, and transfer solve different parts of a risk problem.", "A defensible recommendation explains uncertainty and the consequences of its trade-offs."], recommendation=input.recommendation)