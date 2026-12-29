import json

import pytest

from travel_experience_intelligence.ingestion import load_experiences
from travel_experience_intelligence.schemas import Experience


@pytest.fixture
def valid_experience_data() -> dict:
    return {
        "experience_id": "E001",
        "title": "Colosseum Guided Walking Tour",
        "description": "Explore ancient Roman history.",
        "destination": "Rome",
        "duration_minutes": 180,
        "source_type": "synthetic",
    }


def test_load_valid_experiences(tmp_path, valid_experience_data):
    file_path = tmp_path / "experiences.jsonl"

    second_experience = {
        **valid_experience_data,
        "experience_id": "E002",
    }

    file_path.write_text(
        json.dumps(valid_experience_data) + "\n" + json.dumps(second_experience),
        encoding="utf-8",
    )

    experiences = load_experiences(file_path)

    assert len(experiences) == 2
    assert isinstance(experiences[0], Experience)
    assert experiences[0].experience_id == "E001"
    assert experiences[1].experience_id == "E002"


def test_duplicate_experience_ids(tmp_path, valid_experience_data):
    file_path = tmp_path / "experiences.jsonl"

    record = json.dumps(valid_experience_data)

    file_path.write_text(
        record + "\n" + record,
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Duplicate experience ID"):
        load_experiences(file_path)


def test_invalid_json(tmp_path):
    file_path = tmp_path / "experiences.jsonl"

    file_path.write_text(
        "invalid json",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Invalid experience at line 1"):
        load_experiences(file_path)


def test_invalid_experience_attributes(tmp_path, valid_experience_data):
    file_path = tmp_path / "experiences.jsonl"

    valid_experience_data["duration_minutes"] = -30

    file_path.write_text(
        json.dumps(valid_experience_data),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Invalid experience at line 1"):
        load_experiences(file_path)


def test_blank_lines_are_skipped(tmp_path, valid_experience_data):
    file_path = tmp_path / "experiences.jsonl"

    file_path.write_text(
        "\n" + json.dumps(valid_experience_data) + "\n\n",
        encoding="utf-8",
    )

    experiences = load_experiences(file_path)

    assert len(experiences) == 1


def test_empty_file(tmp_path):
    file_path = tmp_path / "experiences.jsonl"

    file_path.write_text("", encoding="utf-8")

    assert load_experiences(file_path) == []


def test_file_not_found(tmp_path):
    file_path = tmp_path / "nonexistent.jsonl"

    with pytest.raises(FileNotFoundError):
        load_experiences(file_path)
