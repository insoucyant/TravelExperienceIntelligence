from pathlib import Path 

from pydantic import ValidationError

from travel_experience_intelligence.schemas import Experience

def load_experiences(file_path: Path) -> list[Experience]:
    """Load and validate travel experiences from a JSONL file."""

    experiences: list[Experience] = []
    seen_ids: set[str] = set()

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try: 
                experience = Experience.model_validate_json(line)

            except ValidationError as exc:
                raise ValueError(
                    f"Invalid experience at line {line_number}: {exc}"
                ) from exc 

            if experience.experience_id in seen_ids:
                raise ValueError(
                    f"Duplicate experience ID: {experience.experience_id}"
                )

            seen_ids.add(experience.experience_id)
            experiences.append(experience)

    return experiences 