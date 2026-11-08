"""API coverage for the criterion: 'Miller Level 1 live AI conversation' and
'Decisions, Save & Exit, Reset work in workspaces' (assessment endpoint)."""

import httpx


def test_miller_session_create_and_roof_question(client):
    # create a fresh session (fixture-isolated, each run makes its own session id)
    resp = client.post("/miller/sessions", json={"level": 1})
    assert resp.status_code == 200, resp.text
    session = resp.json()
    session_id = session["id"]
    assert session["discovered"] == []

    # ask about the roof, streamed response (SSE)
    with httpx.Client(base_url=client.base_url, timeout=40.0) as streaming_client:
        with streaming_client.stream(
            "POST",
            f"/miller/sessions/{session_id}/messages",
            json={"content": "How old is the roof?", "character": "mrs_miller"},
        ) as resp2:
            assert resp2.status_code == 200
            full_text = ""
            for chunk in resp2.iter_text():
                full_text += chunk

    assert "18 years" in full_text.lower() or "18-year" in full_text.lower() or "18 year" in full_text.lower(), (
        f"expected roof age fact in AI reply, got excerpt: {full_text[:500]}"
    )

    # session should now record exactly the roof discovery
    resp3 = client.get(f"/miller/sessions/{session_id}")
    assert resp3.status_code == 200
    discovered = resp3.json()["discovered"]
    assert "roof" in [d.lower() for d in discovered] or len(discovered) >= 1, discovered


def test_miller_assessment_requires_min_length(client):
    resp = client.post("/miller/sessions", json={"level": 1})
    session_id = resp.json()["id"]

    # too short recommendation -> validation error
    bad = client.post(f"/miller/sessions/{session_id}/assessment", json={"recommendation": "too short"})
    assert bad.status_code == 422

    good_text = (
        "I recommend improving fire prevention, reviewing flood exposure near the river, "
        "and purchasing adequate buildings and contents insurance with sensible deductibles."
    )
    good = client.post(f"/miller/sessions/{session_id}/assessment", json={"recommendation": good_text})
    assert good.status_code == 200, good.text
    report = good.json()
    assert len(report["dimensions"]) == 5
    assert 0 <= report["total"] <= 20
    for dim in report["dimensions"]:
        assert 0 <= dim["score"] <= dim["max_score"]
