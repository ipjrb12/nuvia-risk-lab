from typing import Literal
import uuid

from pydantic import BaseModel, Field

from models.decision_lab import MillerMessage, now_iso


class CaseCharacter(BaseModel):
    id: str
    name: str
    role: str
    image_url: str = ""


class CaseMission(BaseModel):
    key: str
    label: str


class CaseSummary(BaseModel):
    id: str
    section: str
    level: int
    level_name: str
    title: str


class CaseInfo(CaseSummary):
    student_role: str
    intro: str
    characters: list[CaseCharacter]
    opening_facts: list[str]
    profile: list[list[str]]
    missions: list[CaseMission]
    rubric: list[str]
    assessment_mode: str = "score"


class RevealedNote(BaseModel):
    key: str
    label: str
    facts: list[str]


class CaseSession(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    case_id: str
    user_id: str | None = None
    status: Literal["active", "complete"] = "active"
    messages: list[MillerMessage] = Field(default_factory=list)
    discovered: list[str] = Field(default_factory=list)
    notes: list[RevealedNote] = Field(default_factory=list)
    created_at: str = Field(default_factory=now_iso)
    updated_at: str = Field(default_factory=now_iso)
    recommendation_submitted: bool = False


class CaseMessageCreate(BaseModel):
    content: str = Field(min_length=1, max_length=4000)
    character: str = ""


class CaseStreamEvent(BaseModel):
    type: Literal["delta", "complete", "error"]
    content: str = ""
    message: MillerMessage | None = None
    session: CaseSession | None = None
