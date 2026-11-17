import json
import re
import os

with open('extracted_data/master_question_bank.json') as f:
    questions = json.load(f)

print(f"Loaded {len(questions)} master questions.")

# Group questions by topic
by_topic = {}
for q in questions:
    t = q['topic']
    if t not in by_topic:
        by_topic[t] = []
    by_topic[t].append(q)

sanitized_questions = []

for topic, qlist in by_topic.items():
    print(f"Processing topic: {topic} ({len(qlist)} questions)")
    for idx, q in enumerate(qlist):
        # 1. Clean question stem: remove any accidental formula giveaways
        stem = q['questionText']
        
        # Remove any patterns like '(Formula: ...)', 'Formula: ...'
        stem = re.sub(r'\(Formula:[^)]*\)', '', stem, flags=re.IGNORECASE)
        stem = re.sub(r'\[Formula:[^\]]*\]', '', stem, flags=re.IGNORECASE)
        stem = re.sub(r'Formula\s*:\s*[A-Za-z0-9\+\-\*/=\s\(\)\^]+(?=\.|\n|$)', '', stem, flags=re.IGNORECASE)
        
        # Ensure no formula property on question object
        if 'formula' in q:
            del q['formula']
            
        q['questionText'] = stem.strip()
        
        # 2. Tag partition: Topic Mock 1 (first 25), Topic Mock 2 (25 to 50), Practice Session (50+)
        if idx < 25:
            partition = "Topic Mock 1"
        elif idx < 50:
            partition = "Topic Mock 2"
        else:
            partition = "Topic Practice Session"
            
        q['topicPartition'] = partition
        
        # Ensure tags are clean
        base_tags = [q['topic'], q['subtopic'], partition, "2025/2026 CFA Level I", "Official CFA Bank"]
        q['tags'] = base_tags
        q['isSeed'] = True
        
        sanitized_questions.append(q)

# Separate by mock (Mocks 1-5 have their 180 questions)
mock_1 = [q for q in sanitized_questions if q['id'].startswith('MOCK1-')]
mock_2 = [q for q in sanitized_questions if q['id'].startswith('MOCK2-')]
mock_3 = [q for q in sanitized_questions if q['id'].startswith('MOCK3-')]
mock_4 = [q for q in sanitized_questions if q['id'].startswith('MOCK4-')]
mock_5 = [q for q in sanitized_questions if q['id'].startswith('MOCK5-')]

print(f"Mock 1: {len(mock_1)} Qs")
print(f"Mock 2: {len(mock_2)} Qs")
print(f"Mock 3: {len(mock_3)} Qs")
print(f"Mock 4: {len(mock_4)} Qs")
print(f"Mock 5: {len(mock_5)} Qs")

# Write individual mock files
for m_num, m_qs in [(1, mock_1), (2, mock_2), (3, mock_3), (4, mock_4), (5, mock_5)]:
    with open(f'src/data/mock{m_num}Questions.ts', 'w') as f:
        f.write(f"import {{ Question }} from '../types';\n\nexport const MOCK_{m_num}_QUESTIONS: Question[] = {json.dumps(m_qs, indent=2)};\n")

# Write session 1 and session 2 questions
s1 = [q for q in sanitized_questions if q['session'] == 1]
s2 = [q for q in sanitized_questions if q['session'] == 2]

with open('src/data/session1Questions.ts', 'w') as f:
    f.write(f"import {{ Question }} from '../types';\n\nexport const SESSION_1_QUESTIONS: Question[] = {json.dumps(s1, indent=2)};\n")

with open('src/data/session2Questions.ts', 'w') as f:
    f.write(f"import {{ Question }} from '../types';\n\nexport const SESSION_2_QUESTIONS: Question[] = {json.dumps(s2, indent=2)};\n")

# Write seedQuestions.ts
seed_content = f"""import {{ Question }} from '../types';
import {{ MOCK_1_QUESTIONS }} from './mock1Questions';
import {{ MOCK_2_QUESTIONS }} from './mock2Questions';
import {{ MOCK_3_QUESTIONS }} from './mock3Questions';
import {{ MOCK_4_QUESTIONS }} from './mock4Questions';
import {{ MOCK_5_QUESTIONS }} from './mock5Questions';

export {{
  MOCK_1_QUESTIONS,
  MOCK_2_QUESTIONS,
  MOCK_3_QUESTIONS,
  MOCK_4_QUESTIONS,
  MOCK_5_QUESTIONS
}};

export const SEED_QUESTIONS: Question[] = {json.dumps(sanitized_questions, indent=2)};
"""

with open('src/data/seedQuestions.ts', 'w') as f:
    f.write(seed_content)

print(f"\nSuccessfully generated all question files! Total SEED_QUESTIONS: {len(sanitized_questions)}")

