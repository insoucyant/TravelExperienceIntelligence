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

@pytest.fixture
def retriever(experiences: list[Experience]) -> BM25Retriever:
    return BM25Retriever(experiences=experiences)

def test_retrieve_relevant_experiences(retriever):
    results = retriever.search(
        query_id="Q001",
        query="Italian cooking",
    )

    assert len(results) == 1
    assert results[0].experience_id == "E003"
    assert results[0].query_id == "Q001"

    signal = results[0].retrieval_signals[0]

    assert signal.method == RetrievalMethod.BM25 
    assert signal.rank == 1
    assert signal.score > 0


def test_results_are_ranked_by_score(retriever):
    results = retriever.search(
        query_id="Q002",
        query="Roman history",
    )

    assert len(results) == 2

    scores = [
        result.retrieval_signals[0].score
        for result in results
    ]

    ranks = [
        result.retrieval_signals[0].rank
        for result in results
    ]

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
    ["", "astronomy telescope"]
)
def test_no_matching_experiences(retriever, query):
    results = retriever.search(
        query_id="Q004",
        query=query,
    )

    assert results == []
    