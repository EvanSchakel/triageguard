from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, Field


class TicketEvent(BaseModel):
    ticket_id: str = Field(..., min_length=1)
    user_id: str = Field(..., min_length=1)
    subject: str = Field(..., min_length=1)
    body: str = Field(..., min_length=1)
    channel: str = Field(default="email")
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class ContextBundle(BaseModel):
    user_id: str
    ad_entra: dict[str, Any] = Field(default_factory=dict)
    mfa: dict[str, Any] = Field(default_factory=dict)
    erp: dict[str, Any] = Field(default_factory=dict)
    lms: dict[str, Any] = Field(default_factory=dict)
    mdm: dict[str, Any] = Field(default_factory=dict)


class Citation(BaseModel):
    chunk_id: str = Field(..., pattern=r"^RB-[A-Z]+-[0-9]{2}$")
    title: str
    score: float = Field(..., ge=0.0)
    excerpt: str


class CitedBrief(BaseModel):
    ticket_id: str
    user_id: str
    category: str
    severity: str = Field(..., pattern=r"^(LOW|MEDIUM|HIGH)$")
    summary: str
    recommended_steps: list[str] = Field(default_factory=list)
    citations: list[Citation] = Field(default_factory=list)
    pii_redacted_count: int = Field(default=0, ge=0)
    generated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
