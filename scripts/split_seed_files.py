import json

with open('extracted_data/master_question_bank.json') as f:
    all_qs = json.load(f)

# The curriculum questions are those whose id starts with CURR-
curr_qs = [q for q in all_qs if q['id'].startswith('CURR-')]
for q in curr_qs:
    q['isSeed'] = True

with open('src/data/curriculumQuestions.ts', 'w') as f:
    f.write(f"import {{ Question }} from '../types';\n\nexport const CURRICULUM_QUESTIONS: Question[] = {json.dumps(curr_qs, indent=2)};\n")

print(f"Generated src/data/curriculumQuestions.ts with {len(curr_qs)} questions.")

seed_ts = """import { Question } from '../types';
import { MOCK_1_QUESTIONS } from './mock1Questions';
import { MOCK_2_QUESTIONS } from './mock2Questions';
import { MOCK_3_QUESTIONS } from './mock3Questions';
import { MOCK_4_QUESTIONS } from './mock4Questions';
import { MOCK_5_QUESTIONS } from './mock5Questions';
import { CURRICULUM_QUESTIONS } from './curriculumQuestions';

export {
  MOCK_1_QUESTIONS,
  MOCK_2_QUESTIONS,
  MOCK_3_QUESTIONS,
  MOCK_4_QUESTIONS,
  MOCK_5_QUESTIONS,
  CURRICULUM_QUESTIONS
};

export const SEED_QUESTIONS: Question[] = [
  ...MOCK_1_QUESTIONS,
  ...MOCK_2_QUESTIONS,
  ...MOCK_3_QUESTIONS,
  ...MOCK_4_QUESTIONS,
  ...MOCK_5_QUESTIONS,
  ...CURRICULUM_QUESTIONS
];
"""

with open('src/data/seedQuestions.ts', 'w') as f:
    f.write(seed_ts)

print("Updated src/data/seedQuestions.ts cleanly.")
