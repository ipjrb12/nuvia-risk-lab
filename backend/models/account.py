from typing import Literal

from pydantic import BaseModel


class Me(BaseModel):
    user_id: str
    name: str
    email: str
    role: str
    status: str
    email_verified: bool
    created_at: str


class HistoryItem(BaseModel):
    id: str
    kind: Literal["case", "miller"]
    case_id: str
    section: str
    title: str
    status: str
    discovered: int
    messages: int
    updated_at: str


class UserRow(BaseModel):
    user_id: str
    name: str
    email: str
    role: str
    status: str
    email_verified: bool
    created_at: str


class UsersPage(BaseModel):
    roles: list[str]
    users: list[UserRow]


class RoleIn(BaseModel):
    role: str
