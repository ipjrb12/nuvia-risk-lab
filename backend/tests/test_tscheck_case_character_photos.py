"""Criterion: Every new-case character has a real portrait photo.

GET /api/cases/{id} for all 7 case levels; every character must have a
non-empty image_url that actually loads (HTTP 200, content-type image/*).
"""

import httpx
import pytest

CASE_IDS = [
    "claims-l1",
    "claims-l2",
    "corporate-l2",
    "captive-l1",
    "captive-l2",
    "captive-l3",
    "broking-l1",
]


@pytest.mark.parametrize("case_id", CASE_IDS)
def test_case_characters_have_loading_photo(client, case_id):
    resp = client.get(f"/cases/{case_id}")
    assert resp.status_code == 200, f"GET /cases/{case_id} -> {resp.status_code}: {resp.text[:200]}"
    data = resp.json()
    characters = data.get("characters", [])
    assert characters, f"{case_id} has no characters"

    checked_urls = set()
    for char in characters:
        url = char.get("image_url", "")
        assert url, f"{case_id} character {char.get('id')} has empty image_url"
        checked_urls.add(url)

    # Verify each unique image actually loads (avoid re-fetching duplicates).
    with httpx.Client(timeout=20.0, follow_redirects=True) as img_client:
        for url in checked_urls:
            r = img_client.get(url)
            assert r.status_code == 200, f"{case_id} image {url} -> {r.status_code}"
            ctype = r.headers.get("content-type", "")
            assert ctype.startswith("image/"), f"{case_id} image {url} content-type={ctype}"
