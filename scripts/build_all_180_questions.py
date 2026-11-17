import json

questions = []

def add_q(id, session, topic, subtopic, diff, qtype, text, choices, ans, exp, tags, formula=None, table_data=None, chart_data=None):
    q = {
        "id": id,
        "session": session,
        "topic": topic,
        "subtopic": subtopic,
        "difficulty": diff,
        "questionType": qtype,
        "questionText": text,
        "choices": choices,
        "correctAnswer": ans,
        "explanation": exp,
        "tags": tags,
        "isSeed": True
    }
    if formula:
        q["formula"] = formula
    if table_data:
        q["tableData"] = table_data
    if chart_data:
        q["chartData"] = chart_data
    questions.append(q)

# 1. ETHICS (22)
for i in range(1, 23):
    qid = f"ETH-{i:03d}"
    # Defined ethics questions
    # We will map diverse standard topics
    pass

