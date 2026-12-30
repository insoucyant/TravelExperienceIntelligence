from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity 

from travel_experience_intelligence.schemas import (
    Experience,
    RetrievalCandidate,
    RetrievalMethod,
    RetrievalSignal,
)

class TfidfRetriever:
    """Retreive travel experiences using TF-IDF and cosine similarity."""

    def __init__(self, experiences: list[Experience]) -> None:

        if not experiences:
            raise ValueError("Experiences inventory cannot be empty.")

        self.experiences = list(experiences)

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
        )

        documents = [
            f"{experience.title} {experience.description}"
            for experience in self.experiences
        ]

        self.document_vectors = self.vectorizer.fit_transform(documents)

    def search(
            self,
            query_id: str,
            query: str,
            top_k: int = 5,
    ) -> list[RetrievalCandidate]:
        """Retrieve the top-k experiences mathcing the traveler query."""

        if top_k <= 0 :
            raise ValueError("top_k must be positive.")

        query_vector = self.vectorizer.transform([query])

        similarity_scores = cosine_similarity(
            query_vector,
            self.document_vectors,
            ).flatten()

        ranked_indices = sorted(
            range(len(self.experiences)),
            key=lambda i: (
                -similarity_scores[i],
                self.experiences[i].experience_id,
            ),
        ) 

        candidates: list[RetrievalCandidate] = []

        for index in ranked_indices:

            score = float(similarity_scores[index])

            if score <= 0:
                continue

            experience = self.experiences[index]

            candidate = RetrievalCandidate(
                query_id=query_id,
                experience_id=experience.experience_id,
                retrieval_signals=[
                    RetrievalSignal(
                        method=RetrievalMethod.TFIDF,
                        score=score,
                        rank=len(candidates) + 1,
                    )
                ],
            )

            candidates.append(candidate)

            if len(candidates) == top_k:
                break 

            return candidates