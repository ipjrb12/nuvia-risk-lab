"""Create/reuse Clerk dev test users and mint short-lived session tokens (never prints secrets)."""
import json, os, urllib.request, urllib.parse
from dotenv import load_dotenv
load_dotenv("/app/backend/.env")
SK = os.environ["CLERK_SECRET_KEY"]

def bapi(path, body=None, method=None):
    req = urllib.request.Request("https://api.clerk.com/v1" + path, data=json.dumps(body).encode() if body is not None else None,
        method=method or ("POST" if body is not None else "GET"),
        headers={"Authorization": "Bearer " + SK, "Content-Type": "application/json", "User-Agent": "emergent-test"})
    return json.load(urllib.request.urlopen(req))

def user(email, first="Test", last="User"):
    found = bapi("/users?" + urllib.parse.urlencode({"email_address": email}))
    if found: return found[0]
    return bapi("/users", {"email_address": [email], "password": "Nuvia-test-12345!", "skip_password_checks": True, "first_name": first, "last_name": last})

def token(uid):
    s = bapi("/sessions", {"user_id": uid})
    return bapi(f"/sessions/{s['id']}/tokens", {"expires_in_seconds": 600})["jwt"]

def ticket(uid):
    return bapi("/sign_in_tokens", {"user_id": uid, "expires_in_seconds": 600})["token"]
