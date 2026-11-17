import json
import os

with open('extracted_data/all_official_mocks_cleaned.json') as f:
    all_questions = json.load(f)

# Tag as isSeed: true
for q in all_questions:
    q['isSeed'] = True

# Separate by mock
mocks = {1: [], 2: [], 3: [], 4: [], 5: []}
for q in all_questions:
    mock_id = int(q['id'].split('-')[0].replace('MOCK', ''))
    mocks[mock_id].append(q)

for mock_num in range(1, 6):
    qs = mocks[mock_num]
    ts_code = f"""import {{ Question }} from '../types';

export const MOCK_{mock_num}_QUESTIONS: Question[] = {json.dumps(qs, indent=2)};
"""
    with open(f'src/data/mock{mock_num}Questions.ts', 'w') as f:
        f.write(ts_code)
    print(f"Written src/data/mock{mock_num}Questions.ts ({len(qs)} questions)")

# Write session 1 and session 2 questions
s1_questions = [q for q in all_questions if q['session'] == 1]
s2_questions = [q for q in all_questions if q['session'] == 2]

with open('src/data/session1Questions.ts', 'w') as f:
    f.write(f"""import {{ Question }} from '../types';

export const SESSION_1_QUESTIONS: Question[] = {json.dumps(s1_questions, indent=2)};
""")
print(f"Written src/data/session1Questions.ts ({len(s1_questions)} questions)")

with open('src/data/session2Questions.ts', 'w') as f:
    f.write(f"""import {{ Question }} from '../types';

export const SESSION_2_QUESTIONS: Question[] = {json.dumps(s2_questions, indent=2)};
""")
print(f"Written src/data/session2Questions.ts ({len(s2_questions)} questions)")

# Update seedQuestions.ts
seed_ts = """import { Question } from '../types';
import { MOCK_1_QUESTIONS } from './mock1Questions';
import { MOCK_2_QUESTIONS } from './mock2Questions';
import { MOCK_3_QUESTIONS } from './mock3Questions';
import { MOCK_4_QUESTIONS } from './mock4Questions';
import { MOCK_5_QUESTIONS } from './mock5Questions';

export {
  MOCK_1_QUESTIONS,
  MOCK_2_QUESTIONS,
  MOCK_3_QUESTIONS,
  MOCK_4_QUESTIONS,
  MOCK_5_QUESTIONS
};

export const SEED_QUESTIONS: Question[] = [
  ...MOCK_1_QUESTIONS,
  ...MOCK_2_QUESTIONS,
  ...MOCK_3_QUESTIONS,
  ...MOCK_4_QUESTIONS,
  ...MOCK_5_QUESTIONS
];
"""
with open('src/data/seedQuestions.ts', 'w') as f:
    f.write(seed_ts)
print(f"Written src/data/seedQuestions.ts (Total {len(all_questions)} questions)")

