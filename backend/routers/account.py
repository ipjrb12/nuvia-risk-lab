"""Signed-in account: profile, learning history across all labs, and the admin Users page."""
from fastapi import APIRouter, Depends, HTTPException

from cases_data import CASES  # merged registry of every generic case
from lib.auth import IN_ENV, RANK, ROLES, current_member, effective_role, require_role
from lib.db import db
from models.account import HistoryItem, Me, RoleIn, UserRow, UsersPage

router = APIRouter()

MILLER_TITLE = "The Miller Family — Level 1 · Discover"


def _me(m: dict) -> Me:
    return Me(user_id=m["user_id"], name=m.get("name", ""), email=m.get("email", ""), role=m["role"],
              status=m.get("status", "active"), email_verified=bool(m.get("email_verified")), created_at=m.get("created_at", ""))


@router.get("/me", response_model=Me)
async def me(member: dict = Depends(current_member)) -> Me:
    return _me(member)


@router.get("/me/sessions", response_model=list[HistoryItem])
async def my_sessions(case_id: str | None = None, member: dict = Depends(current_member)) -> list[HistoryItem]:
    """Every lab session the caller owns, newest first (optionally for one case)."""
    proj = {"_id": 0, "id": 1, "case_id": 1, "status": 1, "discovered": 1, "messages": 1, "updated_at": 1, "created_at": 1}
    items: list[HistoryItem] = []
    q = {"user_id": member["user_id"], **({"case_id": case_id} if case_id else {})}
    if case_id != "miller":
        async for d in db.case_sessions.find(q, proj).sort("updated_at", -1).limit(200):
            case = CASES.get(d["case_id"], {})
            items.append(HistoryItem(id=d["id"], kind="case", case_id=d["case_id"], section=case.get("section", ""), title=case.get("title", d["case_id"]),
                                     status=d.get("status", "active"), discovered=len(d.get("discovered", [])), messages=len(d.get("messages", [])), updated_at=d.get("updated_at", "")))
    if not case_id or case_id == "miller":
        async for d in db.miller_sessions.find({"user_id": member["user_id"]}, proj).sort("updated_at", -1).limit(50):
            items.append(HistoryItem(id=d["id"], kind="miller", case_id="miller", section="family-underwriting", title=MILLER_TITLE,
                                     status=d.get("status", "active"), discovered=len(d.get("discovered", [])), messages=len(d.get("messages", [])), updated_at=d.get("updated_at", "")))
    items.sort(key=lambda i: i.updated_at, reverse=True)
    return items


@router.get("/users", response_model=UsersPage)
async def list_users(admin: dict = Depends(require_role("admin"))) -> UsersPage:
    people = await db.users.find(IN_ENV, {"_id": 0}).sort("created_at", -1).to_list(2000)
    return UsersPage(roles=[r for r in ROLES if RANK[r] <= RANK[admin["role"]]],
                     users=[UserRow(user_id=p["user_id"], name=p.get("name", ""), email=p.get("email", ""), role=effective_role(p.get("role")),
                                    status=p.get("status", "active"), email_verified=bool(p.get("email_verified")), created_at=p.get("created_at", "")) for p in people])


@router.patch("/users/{user_id}/role")
async def set_role(user_id: str, body: RoleIn, admin: dict = Depends(require_role("admin"))) -> dict:
    if body.role not in ROLES or RANK[body.role] > RANK[admin["role"]]:
        raise HTTPException(status_code=403, detail="Not allowed")
    target = await db.users.find_one({"user_id": user_id, **IN_ENV}, {"_id": 0})
    if target is None:
        raise HTTPException(status_code=404, detail="Not found")
    if (effective_role(target.get("role")) == "admin" and body.role != "admin"
            and await db.users.count_documents({"role": "admin", **IN_ENV}) <= 1):
        raise HTTPException(status_code=409, detail="Keep at least one admin")
    await db.users.update_one({"user_id": user_id}, {"$set": {"role": body.role}})
    return {"user_id": user_id, "role": body.role}
