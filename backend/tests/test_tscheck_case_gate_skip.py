"""Criterion: Story-ordered gates cannot be skipped (deterministic backend behaviour).

For each case, start a session and send a message that ONLY hits a later
gate's keywords. The later gate must NOT appear in session.discovered,
because its prerequisite gate(s) have not been unlocked yet.
"""

import json

import httpx
import pytest

BACKEND_URL = "http://localhost:8001"
API_URL = f"{BACKEND_URL}/api"

CASES = [
    ("claims-l1", "What is the final settlement balance?", "settlement"),
    ("claims-l2", "Should we pay the final balance now?", "settlement"),
    ("corporate-l2", "What was the result, did we win?", "result"),
    ("captive-l1", "Board, please approve.", "board"),
    ("captive-l3", "Tell me about SolarRoof.", "solarroof"),
    ("broking-l1", "Tell me about Hans.", "hans"),
]


def _send_message(session_id: str, content: str) -> dict:
    """POST a chat message (SSE) and return the final session snapshot."""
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
                if payload.get("type") == "error":
                    pytest.fail(f"SSE error event: {payload}")
            assert final_session is not None, "no 'complete' SSE event received"
            return final_session


@pytest.mark.parametrize("case_id,message,later_gate", CASES)
def test_later_gate_not_unlocked_by_premature_message(client, case_id, message, later_gate):
    resp = client.post(f"/cases/{case_id}/sessions")
    assert resp.status_code == 200, f"create session -> {resp.status_code}: {resp.text[:200]}"
    session_id = resp.json()["id"]

    final_session = _send_message(session_id, message)

    discovered = final_session.get("discovered", [])
    assert later_gate not in discovered, (
        f"{case_id}: gate '{later_gate}' unlocked prematurely by message "
        f"'{message}' -> discovered={discovered}"
    )
