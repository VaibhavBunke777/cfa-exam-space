import json, sys, os

sys.path.append('scripts')
from tables_mock1 import MOCK1_TABLES
from tables_mock2 import MOCK2_TABLES
from tables_mock3 import MOCK3_TABLES
from tables_mock4 import MOCK4_TABLES
from tables_mock5 import MOCK5_TABLES
from tables_curr import CURR_TABLES

ALL_TABLES = {}
ALL_TABLES.update(MOCK1_TABLES)
ALL_TABLES.update(MOCK2_TABLES)
ALL_TABLES.update(MOCK3_TABLES)
ALL_TABLES.update(MOCK4_TABLES)
ALL_TABLES.update(MOCK5_TABLES)
ALL_TABLES.update(CURR_TABLES)

print(f"Total structured tables defined: {len(ALL_TABLES)}")

# 1. Validation
errors = []
for qid, t in ALL_TABLES.items():
    headers = t.get('headers', [])
    rows = t.get('rows', [])
    intro = t.get('intro', '').strip()
    prompt = t.get('prompt', '').strip()
    
    if len(headers) < 2:
        errors.append(f"{qid}: headers length < 2 ({len(headers)})")
    if len(rows) < 1:
        errors.append(f"{qid}: rows length < 1 ({len(rows)})")
    for r_idx, r in enumerate(rows):
        if len(r) != len(headers):
            errors.append(f"{qid} row {r_idx}: length {len(r)} != header length {len(headers)}: {r}")
    if not intro:
        errors.append(f"{qid}: empty intro")
    if not prompt:
        errors.append(f"{qid}: empty prompt")

if errors:
    print(f"FATAL: Found {len(errors)} validation errors:")
    for e in errors[:10]:
        print(" ", e)
    sys.exit(1)

print("Validation passed 100%! All tables have matching columns and non-empty text.")

# 2. Check the 5 screenshot questions specifically
screenshots = ['MOCK1-S1-Q084', 'MOCK1-S1-Q047', 'MOCK1-S1-Q078', 'MOCK1-S1-Q082', 'MOCK1-S1-Q051']
for s in screenshots:
    if s not in ALL_TABLES:
        print(f"ERROR: Screenshot question {s} not in ALL_TABLES!")
        sys.exit(1)
    print(f"Verified screenshot issue {s}:")
    print(f"  Headers: {ALL_TABLES[s]['headers']}")
    print(f"  Rows ({len(ALL_TABLES[s]['rows'])}): {ALL_TABLES[s]['rows'][0]} ...")

# 3. Load master question bank and apply updates
with open('extracted_data/master_question_bank_perfect.json') as f:
    master = json.load(f)

updated_count = 0
for q in master:
    qid = q['id']
    if qid in ALL_TABLES:
        t = ALL_TABLES[qid]
        q['questionType'] = 'table'
        q['tableData'] = {
            'headers': t['headers'],
            'rows': t['rows']
        }
        if 'caption' in t and t['caption']:
            q['tableData']['caption'] = t['caption']
        q['questionText'] = f"{t['intro']}\n\n[TABLE]\n\n{t['prompt']}"
        updated_count += 1

print(f"Applied table updates to {updated_count} questions in master question bank.")

# Save master JSON
with open('extracted_data/master_question_bank_perfect.json', 'w') as f:
    json.dump(master, f, indent=2)

# Also update all_official_mocks_cleaned.json if present
if os.path.exists('extracted_data/all_official_mocks_cleaned.json'):
    with open('extracted_data/all_official_mocks_cleaned.json') as f:
        clean_mocks = json.load(f)
    for q in clean_mocks:
        qid = q.get('id')
        if qid in ALL_TABLES:
            t = ALL_TABLES[qid]
            q['questionType'] = 'table'
            q['tableData'] = {
                'headers': t['headers'],
                'rows': t['rows']
            }
            if 'caption' in t and t['caption']:
                q['tableData']['caption'] = t['caption']
            q['questionText'] = f"{t['intro']}\n\n[TABLE]\n\n{t['prompt']}"
    with open('extracted_data/all_official_mocks_cleaned.json', 'w') as f:
        json.dump(clean_mocks, f, indent=2)
    print("Updated all_official_mocks_cleaned.json.")

# 4. Generate TypeScript data files
master_map = {q['id']: q for q in master}

def dump_ts_file(filepath, export_name, questions):
    content = f"import {{ Question }} from '../types';\n\nexport const {export_name}: Question[] = {json.dumps(questions, indent=2)};\n"
    with open(filepath, 'w') as f:
        f.write(content)
    print(f"Wrote {len(questions)} questions to {filepath}")

# Mock 1
m1_qs = [master_map[q['id']] for q in master if q['id'].startswith('MOCK1-')]
dump_ts_file('src/data/mock1Questions.ts', 'mock1Questions', m1_qs)

# Mock 2
m2_qs = [master_map[q['id']] for q in master if q['id'].startswith('MOCK2-')]
dump_ts_file('src/data/mock2Questions.ts', 'mock2Questions', m2_qs)

# Mock 3
m3_qs = [master_map[q['id']] for q in master if q['id'].startswith('MOCK3-')]
dump_ts_file('src/data/mock3Questions.ts', 'mock3Questions', m3_qs)

# Mock 4
m4_qs = [master_map[q['id']] for q in master if q['id'].startswith('MOCK4-')]
dump_ts_file('src/data/mock4Questions.ts', 'mock4Questions', m4_qs)

# Mock 5
m5_qs = [master_map[q['id']] for q in master if q['id'].startswith('MOCK5-')]
dump_ts_file('src/data/mock5Questions.ts', 'mock5Questions', m5_qs)

# Curriculum
curr_qs = [master_map[q['id']] for q in master if q['id'].startswith('CURR-')]
dump_ts_file('src/data/curriculumQuestions.ts', 'curriculumQuestions', curr_qs)

# Session 1 & Session 2 files
s1_qs = [master_map[q['id']] for q in master if '-S1-' in q['id']]
dump_ts_file('src/data/session1Questions.ts', 'session1Questions', s1_qs)

s2_qs = [master_map[q['id']] for q in master if '-S2-' in q['id']]
dump_ts_file('src/data/session2Questions.ts', 'session2Questions', s2_qs)

# Update seedQuestions.ts
seed_content = f"""import {{ Question }} from '../types';
import {{ mock1Questions }} from './mock1Questions';
import {{ mock2Questions }} from './mock2Questions';
import {{ mock3Questions }} from './mock3Questions';
import {{ mock4Questions }} from './mock4Questions';
import {{ mock5Questions }} from './mock5Questions';
import {{ curriculumQuestions }} from './curriculumQuestions';

export const allMockQuestions: Question[] = [
  ...mock1Questions,
  ...mock2Questions,
  ...mock3Questions,
  ...mock4Questions,
  ...mock5Questions,
  ...curriculumQuestions
];

export {{
  mock1Questions,
  mock2Questions,
  mock3Questions,
  mock4Questions,
  mock5Questions,
  curriculumQuestions
}};
"""
with open('src/data/seedQuestions.ts', 'w') as f:
    f.write(seed_content)
print("Updated src/data/seedQuestions.ts successfully.")

print("All tables successfully reconstructed, synced, and validated!")
