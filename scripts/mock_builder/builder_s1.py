# scripts/mock_builder/builder_s1.py
import json, math

def get_s1_questions_for_mock(mock_num: int):
    # Returns 90 questions for mock_num in [6, 7, 8, 9, 10]
    questions = []
    
    # 1. Ethics: 22 questions (Q001 to Q022)
    # 2. Quant: 22 questions (Q023 to Q044)
    # 3. Economics: 14 questions (Q045 to Q058)
    # 4. FSA: 22 questions (Q059 to Q080)
    # 5. Corporate Finance: 10 questions (Q081 to Q090)
    return questions
