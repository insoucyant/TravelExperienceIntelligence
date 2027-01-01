from collections import Counter
from math import log1p

from sklearn.feature_extraction.text import CountVectorizer 

from travel_experience_intelligence.schemas import (
    Experience, 
    RetrievalCandidate,
    RetrievalMethod,
    RetrievalSignal,
)

class BM25Retriever:
    """Retrieve travel experiences using BM25 relevance scoring."""

    def __init__(
            self,
            experiences: list[Experience],
            k1: float = 1.2,
            b: float = 0.75,
    ) -> None:

        if not experiences:
            raise ValueError("Experience inventory cannot be empty.")

        if k1 <= 0:
            raise ValueError("k1 must be positive.")

        if not 0 <= b <= 1:
            raise ValueError("b must be between 0 and 1.")

        self.experiences = list(experiences)
        self.k1 = k1
        self.b = b

        # Use the same text processing as TF-IDF.
        self.analyzer = CountVectorizer(
            lowercase=True,
            stop_words="english",
        ).build_analyzer()

        documents = [
            f"{experience.title} {experience.description}"
            for experience in self.experiences
        ]

        self.tokenized_documents = [
            self.analyzer(document)
            for document in documents
        ]

        self.term_frequencies = [
            Counter(document)
            for document in self.tokenized_documents
        ]

        self.document_lengths = [
            len(document)
            for document in self.tokenized_documents
        ]

        self.corpus_size = len(self.experiences)

        self.average_document_length = (
            sum(self.document_lengths) / self.corpus_size
        )

        self.document_frequencies: Counter[str] = Counter()

        for document in self.tokenized_documents:
            self.document_frequencies.update(set(document))

        self.idf = {
            term: log1p(
                (self.corpus_size - frequency + 0.5)
                / (frequency + 0.5)
            )
            for term, frequency in self.document_frequencies.items()
        }

    def score_document(
            self,
            query_items: list[str],
            document_index: int, 
    ) -> float:
        """Calculate the Best Matching 25 score for a single document."""

        score = 0.0 
        document_length = self.document_lengths[document_index]
        term_frequencies = self.term_frequencies[document_index]

        for term in dict.fromkeys(query_items):

            frequency = term_frequencies.get(term, 0)

            if frequency == 0:
                continue 

            numerator = frequency * (self.k1 + 1)

            denominator = frequency + self.k1 * (
                1
                - self.b
                + self.b
                * document_length
                / self.average_document_length
            )

            score += self.idf[term] * numerator / denominator

        return score

    def search(
            self, 
            query_id: str,
            query: str,
            top_k: int = 5,
    ) -> list[RetrievalCandidate]:
        """Retrieve the top-k experiences using BestMatching25."""

        if top_k <= 0 :
            raise ValueError("top_k must be positive.")

        query_terms = self.analyzer(query)

        scores = [
            self.score_document(query_terms, index)
            for index in range(self.corpus_size)
        ]

        ranked_indices = sorted(
            range(self.corpus_size),
            key=lambda i: (
                -scores[i],
                self.experiences[i].experience_id,
            ),
        )

        candidates: list[RetrievalCandidate] = []

        for index in ranked_indices:

            score = scores[index]

            if score <= 0:
                continue

            candidate = RetrievalCandidate(
                query_id=query_id,
                experience_id=self.experiences[index].experience_id,
                retrieval_signals=[
                    RetrievalSignal(
                        method=RetrievalMethod.BM25,
                        score=score,
                        rank=len(candidates)+1
                    )
                ],
            )

            candidates.append(candidate)

            if len(candidates) == top_k:
                break

        return candidates
        


