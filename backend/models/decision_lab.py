from datetime import datetime, timezone
from typing import Literal
import uuid

from pydantic import BaseModel, Field


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class HealthResponse(BaseModel):
    message: str


class SectionInfo(BaseModel):
    slug: str
    title: str
    eyebrow: str
    description: str
    pattern: str
    group: str = "A"
    image_url: str


class CharacterInfo(BaseModel):
    id: str
    name: str
    role: str
    detail: str


class PublicCase(BaseModel):
    title: str
    subtitle: str
    intro: str
    characters: list[CharacterInfo]
    opening_facts: list[str]


class MillerMessage(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    role: Literal["user", "assistant"]
    author: str
    content: str
    created_at: str = Field(default_factory=now_iso)


class MillerProgress(BaseModel):
    discover: bool = False
    prevent: bool = False
    finance: bool = False
    compare: bool = False
    recommend: bool = False


class MillerSession(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    level: Literal[1] = 1
    user_id: str | None = None
    status: Literal["active", "complete"] = "active"
    messages: list[MillerMessage] = Field(default_factory=list)
    discovered: list[str] = Field(default_factory=list)
    progress: MillerProgress = Field(default_factory=MillerProgress)
    created_at: str = Field(default_factory=now_iso)
    updated_at: str = Field(default_factory=now_iso)
    recommendation_submitted: bool = False


class MillerSessionCreate(BaseModel):
    level: Literal[1] = 1


class MillerMessageCreate(BaseModel):
    content: str = Field(min_length=1, max_length=4000)
    character: str = "mrs_miller"


class MillerStreamEvent(BaseModel):
    type: Literal["delta", "complete", "progress", "error"]
    content: str = ""
    message: MillerMessage | None = None
    session: MillerSession | None = None


class AssessmentRequest(BaseModel):
    recommendation: str = Field(min_length=30, max_length=6000)


class AssessmentDimension(BaseModel):
    name: str
    score: int
    max_score: int = 4
    rationale: str


class AssessmentReport(BaseModel):
    dimensions: list[AssessmentDimension]
    total: int
    strengths: list[str]
    opportunities: list[str]
    learning_points: list[str]
    recommendation: str