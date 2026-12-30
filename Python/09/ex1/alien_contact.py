from pydantic import BaseModel, Field, ValidationError, model_validator

from datetime import datetime
from typing import Any
from enum import Enum


class ContactType(Enum):
    """Docstring for ContactType."""

    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    """docstring for AlienContact."""

    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def check_business_rules(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC"')
        if (
            self.contact_type == ContactType.PHYSICAL
            and not self.is_verified
        ):
            raise ValueError("Physical contact reports must be verified")
        if (
            self.contact_type == ContactType.TELEPATHIC
            and self.witness_count < 3
        ):
            raise ValueError("Telepathic contact requires "
                             "at least 3 witnesses")
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) "
                             "should include received messages")
        return self


def show_contact(contact: AlienContact) -> None:
    print(
        f"ID: {contact.contact_id}\n"
        f"Type: {contact.contact_type.value}\n"
        f"Location: {contact.location}\n"
        f"Signal: {contact.signal_strength}/10\n"
        f"Duration: {contact.duration_minutes} minutes\n"
        f"Witnesses: {contact.witness_count}"
    )
    if contact.message_received:
        print(f"Message: '{contact.message_received}'")


def try_contact(data: dict[str, Any]) -> None:
    try:
        contact = AlienContact(**data)
    except ValidationError as error:
        print("Expected validation error: ")
        for problem in error.errors():
            print(problem["msg"].removeprefix("Value error, "))
        return
    print("Valid contact report:")
    show_contact(contact)


def main() -> None:
    valid_data: dict[str, Any] = {
        "contact_id": "AC_2267_001",
        "timestamp": "2267-03-26T14:20:00",
        "location": "Janus VI",
        "contact_type": "telepathic",
        "signal_strength": 8.4,
        "duration_minutes": 35,
        "witness_count": 3,
        "message_received": "NO KILL I",
    }
    invalid_data: dict[str, Any] = {
        **valid_data,
        "contact_id": "AC_2267_003",
        "contact_type": "telepathic",
        "witness_count": 2,
    }
    print("Alien Contact Data Validation")
    print("=" * 38)
    try_contact(valid_data)
    print()
    print("=" * 38)
    try_contact(invalid_data)


if __name__ == "__main__":
    main()
