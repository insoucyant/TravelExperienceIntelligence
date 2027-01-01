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
        match="Experience inventory cannot be empty",
    ):
        BM25Retriever([])


@pytest.mark.parametrize(
    "k1, b",
    [
        (0, 0.75),
        (1.2, -0.1),
        (1.2, 1.1),
    ],
)
def test_invalid_parameters(experiences, k1, b):
    with pytest.raises(ValueError):
        BM25Retriever(experiences, k1=k1, b=b)


def test_deterministic_tie_breaking(experiences):
    first = experiences[0]

    second = first.model_copy(
        update={"experience_id": "E002"}
    )

    retriever = BM25Retriever([second, first])

    results = retriever.search(
        query_id="Q006",
        query="Roman history",
    )

    assert [
        result.experience_id for result in results
    ] == ["E001", "E002"]


def test_bm25_mathematical_correctness():
    experiences = [
        Experience(
            experience_id="E001",
            title="History",
            description="History",
            destination="Rome",
            source_type="synthetic",
        ),
        Experience(
            experience_id="E002",
            title="Cooking",
            description="Pasta",
            destination="Rome",
            source_type="synthetic",
        ),
    ]

    retriever = BM25Retriever(
        experiences,
        k1=1.2,
        b=0.75,
    )

    expected_score = log(2) * (4.4 / 3.2)

    actual_score = retriever.score_document(
        ["history"],
        document_index=0,
    )

    assert actual_score == pytest.approx(expected_score)