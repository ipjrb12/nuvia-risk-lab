"""API coverage for the criterion: 'Every visible button/link in header and home works'
(sections powering home navigation are served by GET /api/sections)."""

EXPECTED_SLUGS = {
    "family-underwriting",
    "family-claims",
    "corporate-underwriting",
    "captive-management",
    "broking",
}


def test_get_sections_returns_all_five_sections(client):
    resp = client.get("/sections")
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert isinstance(data, list)
    slugs = {item["slug"] for item in data}
    assert EXPECTED_SLUGS.issubset(slugs), f"missing slugs: {EXPECTED_SLUGS - slugs}"
    for item in data:
        assert item["title"]
        assert item["image_url"].startswith("http")


def test_get_sections_invalid_path_404(client):
    resp = client.get("/sections/does-not-exist-tscheck")
    assert resp.status_code == 404
