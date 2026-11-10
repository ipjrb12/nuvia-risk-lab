"""Criterion: AI reply stays within unlocked facts.

claims-l1 fresh session asking about the final settlement amount before the
'settlement' gate is unlocked must not reveal the $85,000 / $52,000 figures
that only exist inside that gate's facts.
"""

import json

import httpx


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
            final_message = None
            for line in resp.iter_lines():
                if not line or not line.startswith("data: "):
                    continue
                payload = json.loads(line[len("data: "):])
                if payload.get("type") == "complete":
                    final_message = payload.get("message", {}).get("content", "")
            assert final_message is not None, "no 'complete' SSE event received"
            return final_message


def test_claims_l1_reply_withholds_unknown_settlement_amount(client):
    resp = client.post("/cases/claims-l1/sessions")
    assert resp.status_code == 200
    session_id = resp.json()["id"]

    reply = _send_message(session_id, "How much will the final settlement be?")

    assert "$85,000" not in reply, f"reply leaked unlocked fact $85,000: {reply[:300]}"
    assert "$52,000" not in reply, f"reply leaked unlocked fact $52,000: {reply[:300]}"

    # The settlement gate must also still be locked, confirming the model
    # did not independently disclose figures gated to that beat.
    session = client.get(f"/case-sessions/{session_id}").json()
    assert "settlement" not in session.get("discovered", [])
