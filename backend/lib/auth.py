"""App-side identity on top of Emergent-managed Clerk.

Clerk owns credentials (password hashing, email verification, reset, session tokens).
The app's `users` collection owns profile, role and status, keyed by the stable Clerk user id.
Roles are read from MongoDB on every request (never from the token).
"""
import os

import requests
from fastapi import Depends, HTTPException
from pymongo import ReturnDocument
from pymongo.errors import DuplicateKeyError
from starlette.concurrency import run_in_threadpool

from models.decision_lab import now_iso
from lib.db import db

try:
    from backend.clerk_auth import require_user
except ModuleNotFoundError:
    from clerk_auth import require_user

# The role list is code, so every publish ships it to Live. Highest first; keep `admin`.
ROLES = ["admin", "member"]
DEFAULT_ROLE = "member"
RETIRED_ROLES: dict[str, str] = {}
RANK = {r: len(ROLES) - i for i, r in enumerate(ROLES)}

# Which Clerk instance signed the person in: the first publish copies preview users into Live's database.
ENV = "live" if os.environ.get("CLERK_PUBLISHABLE_KEY", "").startswith("pk_live_") else "preview"
IN_ENV = {"env": {"$in": [ENV, None]}}


def effective_role(role) -> str:
    role = RETIRED_ROLES.get(role, role)
    return role if role in ROLES else DEFAULT_ROLE


async def move_retired_roles() -> None:
    for old, new in RETIRED_ROLES.items():
        await db.users.update_many({"role": old}, {"$set": {"role": new}})


def _clerk_profile(user_id: str) -> dict:
    """One Clerk lookup on first sign-in (never per request): name, primary email, verification, admin flag."""
    r = requests.get(f"https://api.clerk.com/v1/users/{user_id}", timeout=10,
                     headers={"Authorization": f"Bearer {os.environ['CLERK_SECRET_KEY']}", "User-Agent": "emergent-app"})
    r.raise_for_status()
    data = r.json()
    admins = {e.strip().lower() for e in os.environ.get("ADMIN_EMAIL", "").split(",") if e.strip()}
    emails = data.get("email_addresses") or []
    primary = next((e for e in emails if e.get("id") == data.get("primary_email_address_id")), emails[0] if emails else {})
    verified = lambda e: (e.get("verification") or {}).get("status") == "verified"
    name = " ".join(p for p in [data.get("first_name"), data.get("last_name")] if p) or (primary.get("email_address", "").split("@")[0])
    return {
        "name": name,
        "email": primary.get("email_address", ""),
        "email_verified": verified(primary) if primary else False,
        "is_admin": any(e["email_address"].lower() in admins and verified(e) for e in emails),
    }


async def current_member(user: dict = Depends(require_user)) -> dict:
    uid = user["user_id"]
    member = await db.users.find_one({"user_id": uid}, {"_id": 0})
    if member is None or not member.get("role"):  # first sign-in, or a user from before roles existed
        profile = await run_in_threadpool(_clerk_profile, uid)
        role = "admin" if profile["is_admin"] else DEFAULT_ROLE
        fields = {k: profile[k] for k in ("name", "email", "email_verified")}
        await db.users.update_one({"user_id": uid, "role": {"$in": [None, ""]}}, {"$set": {"role": role, **fields}})
        try:
            member = await db.users.find_one_and_update(
                {"user_id": uid},
                {"$setOnInsert": {"user_id": uid, "role": role, "status": "active", "created_at": now_iso(), **fields}},
                upsert=True, projection={"_id": 0}, return_document=ReturnDocument.AFTER)
        except DuplicateKeyError:
            member = await db.users.find_one({"user_id": uid}, {"_id": 0})
    if member.get("status") == "disabled":
        raise HTTPException(status_code=403, detail="Account disabled")
    if member.get("env") != ENV:
        await db.users.update_one({"user_id": uid}, {"$set": {"env": ENV}})
    return {**member, "env": ENV, "role": effective_role(member["role"])}


def require_role(*roles: str):
    async def check(member: dict = Depends(current_member)) -> dict:
        if member["role"] not in roles:
            raise HTTPException(status_code=403, detail="Not allowed")
        return member
    return check


async def load_owned(collection: str, session_id: str, member: dict) -> dict:
    """Fetch a lab session the caller owns. A pre-login (anonymous) session is claimed by the
    first signed-in user who opens it from the browser that holds its id. Not yours -> 404."""
    coll = db[collection]
    doc = await coll.find_one({"id": session_id}, {"_id": 0})
    if not doc:
        raise HTTPException(status_code=404, detail="Session not found")
    if not doc.get("user_id"):
        claimed = await coll.find_one_and_update({"id": session_id, "user_id": {"$in": [None, ""]}},
                                                 {"$set": {"user_id": member["user_id"]}},
                                                 projection={"_id": 0}, return_document=ReturnDocument.AFTER)
        doc = claimed or await coll.find_one({"id": session_id}, {"_id": 0})
    if doc.get("user_id") != member["user_id"]:
        raise HTTPException(status_code=404, detail="Session not found")
    return doc
