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


def test_results_are_ranked_by_similarity(retriever):
    results = retriever.search(
        query_id="Q002",
        query="Roman history",
    )

    assert len(results) == 2

    scores = [result.retrieval_signals[0].score for result in results]

    ranks = [result.retrieval_signals[0].rank for result in results]

    assert scores == sorted(scores, reverse=True)
    assert ranks == [1, 2]
    assert results[0].experience_id == "E001"


def test_top_k_limits_results(retriever):
    results = retriever.search(
        query_id="Q003",
        query="history",
        top_k=1,
    )

    assert len(results) == 1


@pytest.mark.parametrize(
    "query",
    ["", "astronomy telescope"],
)
def test_no_matching_experiences(retriever, query):
    results = retriever.search(
        query_id="Q004",
        query=query,
    )

    assert results == []


@pytest.mark.parametrize("top_k", [0, -1])
def test_invalid_top_k(retriever, top_k):
    with pytest.raises(ValueError, match="top_k must be positive"):
        retriever.search(
            query_id="Q005",
            query="history",
            top_k=top_k,
        )


def test_empty_inventory():
    with pytest.raises(
        ValueError,
        match="Experiences inventory cannot be empty",
    ):
        TfidfRetriever([])


def test_deterministic_tie_breaking(experiences):
    first = experiences[0]

    second = first.model_copy(update={"experience_id": "E002"})

    retriever = TfidfRetriever([second, first])

    results = retriever.search(
        query_id="Q006",
        query="Roman history",
    )

    assert [result.experience_id for result in results] == ["E001", "E002"]
