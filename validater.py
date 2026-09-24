from typing import Dict


DIFFICULTY_LEVELS = {
    "Easy": 1,
    "Medium": 2,
    "Hard": 3
}


def validate_difficulty(
    seed_difficulty: str,
    generated_difficulty: str
) -> Dict:

    seed_level = DIFFICULTY_LEVELS.get(seed_difficulty, 2)
    generated_level = DIFFICULTY_LEVELS.get(generated_difficulty, 2)

    difference = abs(seed_level - generated_level)

    return {
        "seed_difficulty": seed_difficulty,
        "generated_difficulty": generated_difficulty,
        "difference": difference,
        "valid": difference <= 1
    }


def validate_learning_objective(
    seed_objective: str,
    generated_objective: str
) -> Dict:

    seed_words = set(seed_objective.lower().split())
    generated_words = set(generated_objective.lower().split())

    if not seed_words or not generated_words:
        return {
            "similarity": 0.0,
            "valid": False
        }

    common_words = seed_words.intersection(generated_words)

    similarity = len(common_words) / len(seed_words)

    return {
        "similarity": round(similarity, 3),
        "valid": similarity >= 0.5
    }


def validate_question(
    seed_difficulty: str,
    seed_objective: str,
    question: Dict
) -> Dict:

    difficulty_result = validate_difficulty(
        seed_difficulty,
        question["difficulty"]
    )

    objective_result = validate_learning_objective(
        seed_objective,
        question["learning_objective"]
    )

    valid = (
        difficulty_result["valid"]
        and objective_result["valid"]
    )

    return {
        "valid": valid,
        "difficulty": difficulty_result,
        "learning_objective": objective_result
    }