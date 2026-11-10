"""Criterion: Students never see GM-only guidance.

session.notes[].facts must never contain a string beginning with 'GM:' for
any case, even after multiple gates have been unlocked via chat.
"""

import json

import httpx
import pytest

BACKEND_URL = "http://localhost:8001"
API_URL = f"{BACKEND_URL}/api"


def _send_message(session_id: str, content: str) -> dict:
    with httpx.Client(timeout=60.0) as c:
        with c.stream(
            "POST",
            f"{API_URL}/case-sessions/{session_id}/messages",
            json={"content": content},
        ) as resp:
            assert resp.status_code == 200, f"POST message -> {resp.status_code}"
            final_session = None
            for line in resp.iter_lines():
                if not line or not line.startswith("data: "):
                    continue
                payload = json.loads(line[len("data: "):])
                if payload.get("type") == "complete" and payload.get("session"):
                    final_session = payload["session"]
            assert final_session is not None, "no 'complete' SSE event received"
            return final_session


def _assert_no_gm_leak(session: dict, case_id: str):
    for note in session.get("notes", []):
        for fact in note.get("facts", []):
            assert not fact.strip().startswith("GM:"), (
                f"{case_id}: GM-only guidance leaked into student notes: {fact!r}"
            )


@pytest.mark.parametrize(
    "case_id,messages",
    [
        (
            "claims-l1",
            [
                "Please call assistance to make the scene safe.",
                "What caused the pipe failure, is it covered?",
                "Can we repair the floor and get an advance?",
                "What is the final settlement?",
            ],
        ),
        (
            "corporate-l2",
            [
                "Let's bring in the specialists for the team.",
                "What does the report findings say?",
                "Send our questions to Sophie.",
                "What is the competitor's price offer?",
                "What was the result, did we win?",
            ],
        ),
    ],
)
def test_no_gm_guidance_in_student_notes(client, case_id, messages):
    resp = client.post(f"/cases/{case_id}/sessions")
    assert resp.status_code == 200
    session_id = resp.json()["id"]

    session = None
    for message in messages:
        session = _send_message(session_id, message)
        _assert_no_gm_leak(session, case_id)

    # Final sanity: fetch session fresh from the API and re-check.
    final = client.get(f"/case-sessions/{session_id}")
    assert final.status_code == 200
    _assert_no_gm_leak(final.json(), case_id)
