import pytest
from pydantic import ValidationError

from triageguard.schemas import Citation, CitedBrief, ContextBundle, TicketEvent


def test_ticket_event_defaults():
    ev = TicketEvent(
        ticket_id="INC-1001",
        user_id="jdoe01",
        subject="Cannot sign into LMS",
        body="Getting locked out after password change.",
    )
    assert ev.channel == "email"
    assert ev.created_at.tzinfo is not None


def test_citation_id_validation():
    c = Citation(chunk_id="RB-AD-02", title="Account Lockout", score=1.5, excerpt="Check lockout")
    assert c.chunk_id == "RB-AD-02"

    with pytest.raises(ValidationError):
        Citation(chunk_id="BAD-ID", title="Invalid", score=1.0, excerpt="nope")


def test_context_bundle_and_brief():
    bundle = ContextBundle(user_id="jdoe01", ad_entra={"locked": True})
    assert bundle.ad_entra["locked"] is True

    brief = CitedBrief(
        ticket_id="INC-1001",
        user_id="jdoe01",
        category="identity",
        severity="HIGH",
        summary="Account locked in directory.",
        recommended_steps=["Verify identity before unlock."],
        citations=[
            Citation(chunk_id="RB-AD-02", title="Account Lockout", score=2.1, excerpt="Unlock flow")
        ],
        pii_redacted_count=1,
    )
    assert brief.severity == "HIGH"
