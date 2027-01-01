from math import log 

import pytest

from travel_experience_intelligence.retrieval import BM25Retriever

from travel_experience_intelligence.schemas import (
    Experience,
    RetrievalMethod,
)

@pytest.fixture
def experiences() -> list[Experience]:
    return [
        Experience(
            experience_id="E001",
            title="Ancient Roman History Tour",
            description="Explore Roman history and architecture.",
            destination="Rome",
            source_type="synthetic",
        ),
        Experience(
            experience_id="E002",
            title="Rome Sightseeing Tour",
            description="Discover history and monuments.",
            destination="Rome",
            source_type="synthetic",
        ),
        Experience(
            experience_id="E003",
            title="Italian Cooking Class",
            description="Learn to prepare pasta and tiramisu.",
            destination="Rome",
            source_type="synthetic",
        ),
    ]