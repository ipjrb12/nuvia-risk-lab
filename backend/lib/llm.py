"""Server-side LLM helpers. Keys stay in backend/.env; never sent to the frontend."""
import json
import os
import re
import uuid
from typing import AsyncIterator

from emergentintegrations.llm.chat import LlmChat, StreamDone, TextDelta, UserMessage

MODEL = ("openai", "gpt-5.4")


def _key() -> str | None:
    return os.environ.get("EMERGENT_LLM_KEY") or os.environ.get("OPENAI_API_KEY")


def friendly_error(exc: Exception) -> str:
    text = str(exc).lower()
    if "credit" in text or "quota" in text or "budget" in text:
        return "The AI service has no credits remaining. Please top up the AI balance, then try again — your investigation is saved."
    return "The conversation service is unavailable. Your investigation is still saved; please try again."


async def stream_reply(session_key: str, system: str, prompt: str) -> AsyncIterator[str]:
    key = _key()
    if not key:
        raise RuntimeError("AI key is not configured")
    chat = LlmChat(api_key=key, session_id=session_key, system_message=system).with_model(*MODEL)
    async for item in chat.stream_message(UserMessage(text=prompt)):
        if isinstance(item, TextDelta):
            yield item.content
        elif isinstance(item, StreamDone):
            break


async def assess(rubric: list[str], context: str, transcript: str, recommendation: str) -> dict | None:
    """Return {"dimensions":[{name,score,rationale}], strengths[3], opportunities[2], learning_points[]} or None on failure."""
    key = _key()
    if not key:
        return None
    dims = "\n".join(f"- {d}" for d in rubric)
    prompt = f"""You are assessing a student's performance in a NUVIA Decision Lab insurance learning simulation.
Score each dimension 0–4 (integers) using only observed evidence from the transcript and final recommendation. Maximum total 20.
Accept different defensible recommendations — evaluate reasoning, not whether it matches a reference answer or whether the outcome was favourable.
If a skill was not tested, say so in the rationale rather than inventing evidence.

DIMENSIONS (use these exact names, in this order):
{dims}

CASE CONTEXT (authoritative facts and Game Master guidance):
{context[:9000]}

TRANSCRIPT:
{transcript[-9000:]}

STUDENT'S FINAL RECOMMENDATION:
{recommendation}

Respond with ONLY a JSON object, no markdown:
{{"dimensions":[{{"name":"...","score":0,"rationale":"one sentence citing evidence"}}],"strengths":["three items"],"opportunities":["two items"],"learning_points":["three concise items"]}}"""
    try:
        chat = LlmChat(api_key=key, session_id=f"assess-{uuid.uuid4()}", system_message="You are a fair, rigorous insurance educator. Output strict JSON only.").with_model(*MODEL)
        raw = await chat.send_message(UserMessage(text=prompt))
        match = re.search(r"\{.*\}", raw if isinstance(raw, str) else str(raw), re.S)
        data = json.loads(match.group(0)) if match else None
        if not data or len(data.get("dimensions", [])) != len(rubric):
            return None
        for d, name in zip(data["dimensions"], rubric):
            d["name"] = name
            d["score"] = max(0, min(4, int(d.get("score", 0))))
        data["strengths"] = list(data.get("strengths", []))[:3]
        data["opportunities"] = list(data.get("opportunities", []))[:2]
        data["learning_points"] = list(data.get("learning_points", []))[:4]
        return data
    except Exception:
        return None
