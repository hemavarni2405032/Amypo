from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load the embedding model once when the backend starts
model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_similarity(question1: str, question2: str) -> float:
    """
    Calculate semantic similarity between two questions.
    Returns a value between 0 and 1.
    """

    embeddings = model.encode(
        [question1, question2],
        normalize_embeddings=True
    )

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return float(similarity)


def detect_duplicates(
    questions: list,
    threshold: float = 0.85
):
    """
    Detect near-duplicate questions using semantic similarity.
    """

    accepted = []
    duplicates = []

    for question in questions:

        is_duplicate = False
        duplicate_of = None
        similarity_score = 0.0

        for existing in accepted:

            similarity = calculate_similarity(
                question["question"],
                existing["question"]
            )

            if similarity > similarity_score:
                similarity_score = similarity

            if similarity >= threshold:
                is_duplicate = True
                duplicate_of = existing["question"]
                break

        if is_duplicate:

            duplicates.append({
                "question": question["question"],
                "similarity": round(similarity_score, 3),
                "duplicate_of": duplicate_of
            })

        else:

            accepted.append(question)

    total = len(questions)

    if total == 0:
        duplicate_rate = 0.0
    else:
        duplicate_rate = len(duplicates) / total

    return {
        "accepted": accepted,
        "duplicates": duplicates,
        "duplicate_count": len(duplicates),
        "duplicate_rate": round(duplicate_rate, 3)
    }