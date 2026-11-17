import json
import re
import os
import pypdf

def extract_pdf_direct_text(pdf_path):
    if not os.path.exists(pdf_path):
        return {}
    reader = pypdf.PdfReader(pdf_path)
    full_text = '\n'.join([p.extract_text() or '' for p in reader.pages])
    parts = re.split(r'(?:\n|^)Q(\d+)\.\s*', full_text)
    q_dict = {}
    for i in range(1, len(parts), 2):
        q_num = int(parts[i])
        raw = parts[i+1].strip()
        q_dict[q_num] = raw
    return q_dict

with open('extracted_data/complete/all_official_mocks_complete.json') as f:
    mock_qs = json.load(f)

print(f"Loaded {len(mock_qs)} complete mock questions.")

# Direct choices map for clean choices
direct_choices_cache = {}
for m in range(1, 6):
    for s in (1, 2):
        q_fn = f"Resources/Mocks and their solutions/MOCK {m} SS{s}.pdf"
        if m == 5 and s == 2 and os.path.exists("Resources/Mocks and their solutions/Mock 5 SS2.pdf"):
            q_fn = "Resources/Mocks and their solutions/Mock 5 SS2.pdf"
        direct_choices_cache[(m, s)] = extract_pdf_direct_text(q_fn)

# Process and sanitize each mock question
cleaned_mock_qs = []
for q in mock_qs:
    # Get mock and session num
    # id format: MOCK{m}-S{s}-Q{num}
    m_match = re.match(r'MOCK(\d+)-S(\d+)-Q(\d+)', q['id'])
    if not m_match:
        cleaned_mock_qs.append(q)
        continue
    m_num, s_num, q_num = int(m_match.group(1)), int(m_match.group(2)), int(m_match.group(3))
    
    # Clean choices if direct text is available and cleaner
    direct_raw = direct_choices_cache.get((m_num, s_num), {}).get(q_num, "")
    if direct_raw:
        opt_m = re.search(r'(?:\n|^)\s*(?:A\.|●)\s*(.*?)(?:\n\s*(?:B\.|●)\s*)(.*?)(?:\n\s*(?:C\.|●)\s*)(.*)', direct_raw, re.DOTALL)
        if opt_m:
            clean_a = opt_m.group(1).strip()
            clean_b = opt_m.group(2).strip()
            clean_c = opt_m.group(3).strip()
            # Direct choices are clean if they are reasonable length
            if 0 < len(clean_a) < 300 and 0 < len(clean_b) < 300 and 0 < len(clean_c) < 300:
                q['choices']['A'] = clean_a
                q['choices']['B'] = clean_b
                q['choices']['C'] = clean_c

    # Also clean choices if spilled into solution
    for opt_k in ['A', 'B', 'C']:
        val = q['choices'][opt_k]
        if 'Solution' in val:
            val = val.split('Solution')[0].strip()
        if 'Correct because' in val:
            val = val.split('Correct because')[0].strip()
        if 'Incorrect because' in val:
            val = val.split('Incorrect because')[0].strip()
        q['choices'][opt_k] = val.strip()

    # Clean stem
    stem = q['questionText'].strip()
    # Remove any formula giveaways if any
    stem = re.sub(r'\(Formula:[^)]*\)', '', stem, flags=re.IGNORECASE)
    stem = re.sub(r'\[Formula:[^\]]*\]', '', stem, flags=re.IGNORECASE)
    if 'formula' in q:
        del q['formula']
    q['questionText'] = stem

    cleaned_mock_qs.append(q)

# Load curriculum questions and filter out any with missing external exhibits
with open('extracted_data/master_question_bank.json') as f:
    master = json.load(f)

curr_qs = [q for q in master if q['id'].startswith('CURR-')]

valid_curr_qs = []
for q in curr_qs:
    # Filter out questions that refer to a missing external diagram or missing exhibit
    text = q['questionText'] + ' ' + q['explanation']
    if q['id'] in ['CURR-V03-Q015', 'CURR-V07-Q003']:
        continue
    if 'following diagram' in q['questionText'].lower() and len(q['questionText']) < 150:
        continue
    if 'formula' in q:
        del q['formula']
    q['questionText'] = re.sub(r'\(Formula:[^)]*\)', '', q['questionText'], flags=re.IGNORECASE).strip()
    valid_curr_qs.append(q)

print(f"Kept {len(valid_curr_qs)} pristine curriculum practice questions.")

# Recombine full dataset
all_final = cleaned_mock_qs + valid_curr_qs

# Group by topic and assign partitions (Topic Mock 1: 0..25, Topic Mock 2: 25..50, Practice: 50+)
by_topic = {}
for q in all_final:
    t = q['topic']
    if t not in by_topic:
        by_topic[t] = []
    by_topic[t].append(q)

final_bank = []
for topic, qlist in by_topic.items():
    for idx, q in enumerate(qlist):
        if idx < 25:
            q['topicPartition'] = "Topic Mock 1"
        elif idx < 50:
            q['topicPartition'] = "Topic Mock 2"
        else:
            q['topicPartition'] = "Topic Practice Session"
            
        q['isSeed'] = True
        final_bank.append(q)

# Save master json
with open('extracted_data/master_question_bank_perfect.json', 'w') as f:
    json.dump(final_bank, f, indent=2)

# Write individual mock files
for m_num in range(1, 6):
    m_qs = [q for q in final_bank if q['id'].startswith(f'MOCK{m_num}-')]
    with open(f'src/data/mock{m_num}Questions.ts', 'w') as f:
        f.write(f"import {{ Question }} from '../types';\n\nexport const MOCK_{m_num}_QUESTIONS: Question[] = {json.dumps(m_qs, indent=2)};\n")
    print(f"Written mock{m_num}Questions.ts: {len(m_qs)} Qs")

# Write curriculum questions
final_curr = [q for q in final_bank if q['id'].startswith('CURR-')]
with open('src/data/curriculumQuestions.ts', 'w') as f:
    f.write(f"import {{ Question }} from '../types';\n\nexport const CURRICULUM_QUESTIONS: Question[] = {json.dumps(final_curr, indent=2)};\n")
print(f"Written curriculumQuestions.ts: {len(final_curr)} Qs")

# Write session 1 and 2
s1 = [q for q in final_bank if q['session'] == 1]
s2 = [q for q in final_bank if q['session'] == 2]
with open('src/data/session1Questions.ts', 'w') as f:
    f.write(f"import {{ Question }} from '../types';\n\nexport const SESSION_1_QUESTIONS: Question[] = {json.dumps(s1, indent=2)};\n")
with open('src/data/session2Questions.ts', 'w') as f:
    f.write(f"import {{ Question }} from '../types';\n\nexport const SESSION_2_QUESTIONS: Question[] = {json.dumps(s2, indent=2)};\n")

# Write seedQuestions.ts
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

print(f"\nCompleted! Total questions in SEED_QUESTIONS: {len(final_bank)}")

