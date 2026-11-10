"""Criterion: Gates unlock in the documented order when investigated.

Send a sequence of messages per case and assert that `discovered` grows to
include each new gate once its prerequisite story beat has been reached.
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
                if payload.get("type") == "error":
                    pytest.fail(f"SSE error event: {payload}")
            assert final_session is not None, "no 'complete' SSE event received"
            return final_session


def _run_sequence(client, case_id, steps):
    """steps: list of (message, expected_new_gate)."""
    resp = client.post(f"/cases/{case_id}/sessions")
    assert resp.status_code == 200
    session_id = resp.json()["id"]

    discovered = []
    for message, expected_gate in steps:
        session = _send_message(session_id, message)
        discovered = session.get("discovered", [])
        assert expected_gate in discovered, (
            f"{case_id}: after message '{message}' expected gate "
            f"'{expected_gate}' in discovered={discovered}"
        )
    return discovered


def test_claims_l1_gate_order(client):
    steps = [
        ("Please call assistance to make the scene safe.", "assistance"),
        ("What caused the pipe failure, is it covered?", "cause"),
        ("Can we repair the floor and get an advance?", "negotiation"),
        ("What is the final settlement?", "settlement"),
    ]
    _run_sequence(client, "claims-l1", steps)


def test_claims_l2_gate_order(client):
    steps = [
        ("What does the policy say about coverage?", "policy"),
        ("What reserve should we set?", "reserve"),
        ("Can we pay an advance now?", "advance"),
        ("Emma's camera shows the scene, can you monitor the repairs?", "monitor"),
        ("What is the final settlement?", "settlement"),
    ]
    _run_sequence(client, "claims-l2", steps)


def test_corporate_l2_gate_order(client):
    steps = [
        ("Let's bring in the specialists for the team.", "team"),
        ("What does the report findings say?", "findings"),
        ("Send our questions to Sophie.", "questions"),
        ("What is the competitor's price offer?", "offer"),
        ("What was the result, did we win?", "result"),
    ]
    _run_sequence(client, "corporate-l2", steps)


def test_broking_l1_gate_order(client):
    steps = [
        ("Let's start our research on the account.", "research"),
        ("Let's meet Markus to discuss the programme.", "markus"),
        ("Let's talk to Claudia about this.", "claudia"),
        ("What fees does Horizon charge?", "fees"),
        ("Let's speak with the CFO about this.", "cfo"),
    ]
    _run_sequence(client, "broking-l1", steps)
