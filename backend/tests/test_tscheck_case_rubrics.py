"""Criterion: Rubrics match source documents.

Pure data check against GET /api/cases/{id} - no AI call needed.
"""

import pytest

EXPECTED_RUBRICS = {
    "claims-l1": [
        "Timeliness and safety",
        "Evidence and coverage",
        "Financial and technical judgement",
        "Communication and fairness",
        "Recovery and resilience",
    ],
    "claims-l2": [
        "Timeliness and safety",
        "Evidence and coverage",
        "Financial and technical judgement",
        "Communication and fairness",
        "Recovery and resilience",
    ],
    "corporate-l2": [
        "Investigation",
        "Coordination of expertise",
        "Technical risk reasoning",
        "Client communication and commercial creativity",
        "Documented professional judgement",
    ],
    "captive-l1": [
        "Quality of investigation",
        "Understanding of relevant risks",
        "Analysis of alternatives",
        "Professional reasoning",
        "Quality of final decision",
    ],
    "captive-l2": [
        "Quality of investigation",
        "Understanding of relevant risks",
        "Analysis of alternatives",
        "Professional reasoning",
        "Quality of final decision",
    ],
    "captive-l3": [
        "Quality of investigation",
        "Understanding of relevant risks",
        "Analysis of alternatives",
        "Professional reasoning",
        "Quality of final decision",
    ],
    "broking-l1": [
        "Quality of investigation",
        "Understanding of relevant risks",
        "Analysis of alternatives",
        "Professional reasoning",
        "Quality of final decision",
    ],
}


@pytest.mark.parametrize("case_id,expected", EXPECTED_RUBRICS.items())
def test_case_rubric_matches_source(client, case_id, expected):
    resp = client.get(f"/cases/{case_id}")
    assert resp.status_code == 200, f"GET /cases/{case_id} -> {resp.status_code}"
    rubric = resp.json().get("rubric")
    assert rubric == expected, f"{case_id} rubric={rubric} expected={expected}"
