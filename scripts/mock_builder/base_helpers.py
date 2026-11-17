# scripts/mock_builder/base_helpers.py
import json

def format_question(
    q_id: str,
    session: int,
    topic: str,
    subtopic: str,
    difficulty: str,
    question_text: str,
    choices: dict,
    correct_answer: str,
    explanation: str,
    tags: list,
    table_data: dict = None,
    formula: str = None,
    question_type: str = "standard"
):
    q = {
        "id": q_id,
        "session": session,
        "topic": topic,
        "subtopic": subtopic,
        "difficulty": difficulty,
        "questionText": question_text,
        "questionType": question_type if table_data is None else "table",
        "choices": choices,
        "correctAnswer": correct_answer,
        "explanation": explanation,
        "tags": tags
    }
    if table_data:
        q["tableData"] = table_data
    if formula:
        q["formula"] = formula
    return q
