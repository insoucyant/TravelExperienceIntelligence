import json
from decimal import Decimal

import pytest
from pydantic import ValidationError

from travel_experience_intelligence.schemas import (
    Experience,
    PriceBasis,
    SourceType,
    WalkingIntensity,
)


@pytest.fixture
def valid_experience_data() -> dict:
    """Return a valid synthetic travel experience"""

    return {
        "experience_id": "E002",
        "title": "Ancient Rome Electric Golf Cart Tour",
        "description": "Discover Roman history with minimal walking.",
        "destination": "Rome",
        "duration_minutes": 150,
        "price_amount": "90.00",
        "currency": "EUR",
        "price_basis": "per_person",
        "walking_intensity": "low",
        "languages": ["en"],
        "source_type": "synthetic",
    }


def test_create_valid_experience(valid_experience_data):
    experience = Experience(**valid_experience_data)

    assert experience.experience_id == "E002"
    assert experience.destination == "Rome"
    assert experience.duration_minutes == 150
    assert experience.price_amount == Decimal("90.00")
    assert experience.currency == "EUR"
    assert experience.price_basis == PriceBasis.PER_PERSON
    assert experience.walking_intensity == WalkingIntensity.LOW
    assert experience.source_type == SourceType.SYNTHETIC


@pytest.mark.parametrize(
    "field_name",
    [
        "experience_id",
        "title",
        "description",
        "destination",
        "source_type",
    ],
)
def test_missing_required_field(valid_experience_data, field_name):
    valid_experience_data.pop(field_name)

    with pytest.raises(ValidationError) as exc_info:
        Experience(**valid_experience_data)

    errors = exc_info.value.errors()
    assert any(error["loc"] == (field_name,) and error["type"] == "missing" for error in errors)


def test_missing_optional_fields(valid_experience_data):
    experience = Experience(**valid_experience_data)

    assert experience.rating is None
    assert experience.review_count is None
    assert experience.wheelchair_accessible is None
    assert experience.max_group_size is None
    assert experience.themes is None


@pytest.mark.parametrize(
    "field_name, invalid_value",
    [
        ("experience_id", ""),
        ("title", ""),
        ("description", "  "),
        ("duration_minutes", -30),
        ("duration_minutes", 0),
        ("duration_minutes", 2.5),
        ("price_amount", -10),
        ("rating", -1),
        ("rating", 6),
        ("review_count", -1),
        ("max_group_size", 0),
        ("walking_intensity", "extreme"),
        ("source_type", "unknown"),
        ("price_basis", "per_hour"),
        ("group_type", "invalid"),
        ("country_code", "ITALY"),
        ("currency", "EURO"),
    ],
)
def test_invalid_field_value(
    valid_experience_data,
    field_name,
    invalid_value,
):
    valid_experience_data[field_name] = invalid_value

    with pytest.raises(ValidationError) as exc_info:
        Experience(**valid_experience_data)

    errors = exc_info.value.errors()

    assert any(error["loc"] == (field_name,) for error in errors)


def test_price_without_currency(valid_experience_data):
    valid_experience_data.pop("currency")

    with pytest.raises(
        ValidationError,
        match="Currency is required",
    ):
        Experience(**valid_experience_data)


def test_price_without_price_basis(valid_experience_data):
    valid_experience_data.pop("price_basis")

    with pytest.raises(
        ValidationError,
        match="Price basis is required",
    ):
        Experience(**valid_experience_data)


def test_missing_price_is_allowed(valid_experience_data):
    valid_experience_data.pop("price_amount")
    valid_experience_data.pop("currency")
    valid_experience_data.pop("price_basis")

    experience = Experience(**valid_experience_data)

    assert experience.price_amount is None
    assert experience.currency is None
    assert experience.price_basis is None


def test_zero_price_is_allowed(valid_experience_data):
    valid_experience_data["price_amount"] = 0

    experience = Experience(**valid_experience_data)

    assert experience.price_amount == Decimal(0)


def test_unknown_and_empty_collections_are_distinct(
    valid_experience_data,
):
    valid_experience_data["themes"] = None
    valid_experience_data["attractions"] = []

    experience = Experience(**valid_experience_data)

    assert experience.themes is None
    assert experience.attractions == []


def test_unexpected_attribute(
    valid_experience_data,
):
    valid_experience_data["unexpected_field"] = "invalid"

    with pytest.raises(ValidationError) as exc_info:
        Experience(**valid_experience_data)

    errors = exc_info.value.errors()

    assert any(
        error["loc"] == ("unexpected_field",) and error["type"] == "extra_forbidden"
        for error in errors
    )


def test_experience_serialization(valid_experience_data):
    experience = Experience(**valid_experience_data)

    serialized = json.loads(experience.model_dump_json())

    assert serialized["experience_id"] == "E002"
    assert serialized["walking_intensity"] == "low"
    assert serialized["price_basis"] == "per_person"
    assert serialized["source_type"] == "synthetic"
    assert serialized["rating"] is None


def test_experience_json_round_trip(valid_experience_data):
    original = Experience(**valid_experience_data)

    serialized = original.model_dump_json()

    reconstructed = Experience.model_validate_json(serialized)

    assert reconstructed == original
