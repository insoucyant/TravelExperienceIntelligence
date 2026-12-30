import pytest

from travel_experience_intelligence.retrieval import TfidfRetriever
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

@pytest.fixture
def retriever(experiences):
    return TfidfRetriever(experiences)


def test_retrieve_relevant_experience(retriever):
    results = retriever.search(
        query_id="Q001",
        query="Italian cooking",
    )

    assert len(results) == 1
    assert results[0].experience_id == "E003"
    assert results[0].query_id == "Q001"

    signal = results[0].retrieval_signals[0]

    assert signal.method == RetrievalMethod.TFIDF
    assert signal.rank == 1
    assert 0 < signal.score <= 1.0 