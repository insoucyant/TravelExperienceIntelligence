from enum import StrEnum


class WalkingIntensity(StrEnum):
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"


class GroupType(StrEnum):
    PRIVATE = "private"
    SMALL_GROUP = "small_group"
    SHARED_GROUP = "shared_group"


class PriceBasis(StrEnum):
    PER_PERSON = "per_person"
    PER_GROUP = "per_group"


class SourceType(StrEnum):
    SYNTHETIC = "synthetic"
    PUBLIC = "public"


class RetrievalMethod(StrEnum):
    TFIDF = "tfidf"
    BM25 = "bm25"
    SEMANTIC = "semantic"
    GRAPH = "graph"
