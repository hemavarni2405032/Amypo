from ps8.validater import validate_question
from fastapi import FastAPI
from pydantic import BaseModel, Field

from ps8.generator import generate_questions
from ps8.duplicate_detector import detect_duplicates


app = FastAPI(
    title="AI Assessment Reliability System",
    version="1.0.0"
)


class GenerateRequest(BaseModel):
    seed_question: str = Field(..., min_length=5)
    domain: str
    count: int = Field(default=5, ge=1, le=60)


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AI Assessment Reliability System"
    }


@app.get("/api/v1/domains")
def get_domains():
    return {
        "domains": [
            "Mathematics",
            "Programming",
            "Computer Science",
            "Science",
            "Business",
            "DBMS"
        ]
    }

@app.post("/api/v1/generate")
def generate(request: GenerateRequest):
    candidate_count = min(request.count * 2, 60)
    questions = generate_questions(
        seed_question=request.seed_question,
        domain=request.domain,
        count=request.count
    )

    duplicate_result = detect_duplicates(questions)

    validated_questions = []
    rejected_questions = []

    seed_difficulty = "Medium"

    seed_objective = (
        "Understand the purpose and use of a primary key"
    )

    for question in duplicate_result["accepted"]:

        validation = validate_question(
            seed_difficulty,
            seed_objective,
            question
        )

        question["validation"] = validation

        if validation["valid"]:
            validated_questions.append(question)
        else:
            rejected_questions.append(question)
    final_questions = validated_questions[:request.count]
    return {
        "seed_question": request.seed_question,
        "domain": request.domain,
        "requested_count": request.count,

        "generated_count": len(questions),

        "valid_count": len(validated_questions),

        "duplicate_count": duplicate_result["duplicate_count"],

        "duplicate_rate": duplicate_result["duplicate_rate"],

        "validated_questions": validated_questions,

        "rejected_questions": rejected_questions,

        "duplicates": duplicate_result["duplicates"]
    }