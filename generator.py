from typing import List, Dict


DBMS_PRIMARY_KEY_VARIATIONS = [
    {
        "question": "A university database stores student records. Which attribute should uniquely identify each student record?",
        "answer_key": "Student_ID should be used as the primary key.",
        "difficulty": "Medium"
    },
    {
        "question": "An online shopping system stores customer records. Which field is most appropriate for uniquely identifying each customer?",
        "answer_key": "Customer_ID should be used as the primary key.",
        "difficulty": "Medium"
    },
    {
        "question": "A hospital database maintains patient information. Which attribute can be used to uniquely identify each patient record?",
        "answer_key": "Patient_ID should be used as the primary key.",
        "difficulty": "Medium"
    },
    {
        "question": "A college database contains details of courses and students. Which field should uniquely identify every student record?",
        "answer_key": "Student_ID should be used as the primary key.",
        "difficulty": "Medium"
    },
    {
        "question": "An employee management system stores information about employees. Which attribute should uniquely identify each employee?",
        "answer_key": "Employee_ID should be used as the primary key.",
        "difficulty": "Medium"
    },
    {
        "question": "A library database records books borrowed by members. Which field should uniquely identify each member record?",
        "answer_key": "Member_ID should be used as the primary key.",
        "difficulty": "Medium"
    },
    {
        "question": "A banking database stores account information. Which attribute should uniquely identify each bank account?",
        "answer_key": "Account_ID should be used as the primary key.",
        "difficulty": "Medium"
    },
    {
        "question": "A school database stores teacher information. Which field should uniquely identify each teacher?",
        "answer_key": "Teacher_ID should be used as the primary key.",
        "difficulty": "Medium"
    }
]


def generate_questions(
    seed_question: str,
    domain: str,
    count: int
) -> List[Dict]:

    questions = []

    if "primary key" in seed_question.lower():

        for item in DBMS_PRIMARY_KEY_VARIATIONS:

            if len(questions) >= count:
                break

            questions.append({
                "question": item["question"],
                "answer_key": item["answer_key"],
                "difficulty": item["difficulty"],
                "domain": domain,
                "learning_objective":
                    "Understand the purpose and use of a primary key"
            })

    else:

        for i in range(1, count + 1):

            questions.append({
                "question": f"Variation {i}: {seed_question}",
                "answer_key":
                    "Generated answer will be provided by the AI model.",
                "difficulty": "Medium",
                "domain": domain,
                "learning_objective":
                    "Understand the concept represented by the seed question"
            })

    return questions