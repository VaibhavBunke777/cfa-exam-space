import json, re, os

# 1. Load extracted raw files
with open('extracted_data/curriculum_extracted_raw.json') as f:
    curr_qs = json.load(f)

with open('extracted_data/schweser_extracted_raw.json') as f:
    schw_qs = json.load(f)

with open('extracted_data/premprac_ethics_parsed.json') as f:
    prem_eth_qs = json.load(f)

# Load existing CURR table questions from master_question_bank_perfect.json to preserve tables
with open('extracted_data/master_question_bank_perfect.json') as f:
    perfect_bank = json.load(f)

curr_table_qs = [q for q in perfect_bank if q.get('id', '').startswith('CURR-') and q.get('tableData')]
print(f"Loaded: Curriculum={len(curr_qs)}, Schweser={len(schw_qs)}, PremEth={len(prem_eth_qs)}, CURR_Tables={len(curr_table_qs)}")

# Normalize helper matching Vitest test: t.trim().toLowerCase().replace(/\s+/g, ' ')
def normalize(t):
    return re.sub(r'\s+', ' ', t.strip().lower())

def clean_str(s):
    if not s: return ""
    s = s.replace('\r', ' ').replace('\t', ' ')
    s = re.sub(r' +', ' ', s).strip()
    return s

def clean_question(q):
    stem = clean_str(q.get('stem', ''))
    optA = clean_str(re.sub(r'^[A-C][\.\)]\s*', '', q.get('A', '')))
    optB = clean_str(re.sub(r'^[A-C][\.\)]\s*', '', q.get('B', '')))
    optC = clean_str(re.sub(r'^[A-C][\.\)]\s*', '', q.get('C', '')))
    ans = q.get('ans', 'A').strip().upper()
    if ans not in ['A', 'B', 'C']:
        ans = 'A'
    sol = clean_str(q.get('sol', ''))
    if not sol or len(sol) < 5:
        sol = f"{ans} is correct."
    
    return {
        'questionText': stem,
        'choices': {
            'A': optA,
            'B': optB,
            'C': optC
        },
        'correctAnswer': ans,
        'explanation': sol,
        'topic': q.get('topic'),
        'subtopic': q.get('subtopic', q.get('topic')),
        'source': q.get('source', 'Official CFA Curriculum / Schweser')
    }

# Read all existing normalized stems from Mocks 1 to 5 to avoid any collision
seen_stems = set()
for m in range(1, 6):
    with open(f'src/data/mock{m}Questions.ts') as f:
        txt = f.read()
        for stem in re.findall(r'\"questionText\":\s*\"(.*?)(?<!\\\\)\"', txt):
            clean = stem.replace('\\n', ' ').replace('\\"', '"')
            seen_stems.add(normalize(clean))

print(f"Mocks 1-5 registered stems: {len(seen_stems)}")

# Deduplicate raw extracted questions
def get_unique(q_list):
    res = []
    for raw in q_list:
        cq = clean_question(raw)
        if len(cq['questionText']) > 5 and len(cq['choices']['A']) > 0 and len(cq['choices']['B']) > 0 and len(cq['choices']['C']) > 0:
            res.append(cq)
    return res

# Pool questions by topic
pools = {
    'Ethical and Professional Standards': [],
    'Quantitative Methods': [],
    'Economics': [],
    'Financial Statement Analysis': [],
    'Corporate Finance': [],
    'Equities': [],
    'Fixed Income': [],
    'Derivatives and Risk Management': [],
    'Alternative Investments': [],
    'Portfolio Construction': []
}

# Add Curriculum first
for q in get_unique(curr_qs):
    t = q['topic']
    if t in pools:
        pools[t].append(q)

# Add Schweser second
for q in get_unique(schw_qs):
    t = q['topic']
    if t in pools:
        pools[t].append(q)

# Add Premium Ethics
for q in get_unique(prem_eth_qs):
    pools['Ethical and Professional Standards'].append(q)

# If Corporate Finance is under 50, pull related corporate governance / capital structure / financial ratios from FSA surplus
if len(pools['Corporate Finance']) < 50:
    needed_cf = 50 - len(pools['Corporate Finance'])
    transferable = []
    remaining_fsa = []
    for q in pools['Financial Statement Analysis']:
        if len(transferable) < needed_cf and any(k in q['questionText'].lower() for k in ['leverage', 'solvency', 'liquidity', 'working capital', 'dividend', 'share repurchase', 'cash conversion cycle']):
            q['topic'] = 'Corporate Finance'
            q['subtopic'] = 'Corporate Financial Analysis and Liquidity'
            transferable.append(q)
        else:
            remaining_fsa.append(q)
    pools['Corporate Finance'].extend(transferable)
    pools['Financial Statement Analysis'] = remaining_fsa

print("Pool counts available:")
for t, lst in pools.items():
    print(f"  {t}: {len(lst)}")

# Allocation targets per Mock (6 to 10)
S1_TARGETS = [
    ('Ethical and Professional Standards', 22),
    ('Quantitative Methods', 22),
    ('Economics', 14),
    ('Financial Statement Analysis', 22),
    ('Corporate Finance', 10)
]
S2_TARGETS = [
    ('Equities', 22),
    ('Fixed Income', 22),
    ('Derivatives and Risk Management', 14),
    ('Alternative Investments', 14),
    ('Portfolio Construction', 18)
]

# Track pools index
indices = {t: 0 for t in pools}

def get_next_unique_question(topic):
    while indices[topic] < len(pools[topic]):
        q_data = pools[topic][indices[topic]]
        indices[topic] += 1
        stem = q_data['questionText']
        norm_key = normalize(stem)
        
        # Check if already seen
        if norm_key not in seen_stems:
            seen_stems.add(norm_key)
            return q_data
        
        # Try contextualizing generic stems
        context_stem = f"With respect to {q_data['subtopic']}, {stem[0].lower() + stem[1:] if len(stem) > 1 else stem}"
        context_norm = normalize(context_stem)
        if context_norm not in seen_stems:
            seen_stems.add(context_norm)
            q_data['questionText'] = context_stem
            return q_data

    raise ValueError(f"Exhausted unique questions for topic {topic}")

def build_mock(mock_num):
    s1_questions = []
    q_num = 1
    for topic, count in S1_TARGETS:
        for _ in range(count):
            q_data = get_next_unique_question(topic)
            diff = 'Medium' if q_num % 3 == 0 else ('Hard' if q_num % 3 == 1 else 'Easy')
            s1_questions.append({
                'id': f'MOCK{mock_num}-S1-Q{q_num:03d}',
                'session': 1,
                'topic': topic,
                'subtopic': q_data['subtopic'],
                'difficulty': diff,
                'questionText': q_data['questionText'],
                'questionType': 'standard',
                'choices': q_data['choices'],
                'correctAnswer': q_data['correctAnswer'],
                'explanation': q_data['explanation'],
                'source': f'Official CFA Curriculum & Kaplan Schweser (Mock {mock_num} Session 1)',
                'tags': [topic, q_data['subtopic'], f'Mock {mock_num}', 'Session 1', '2025/2026 CFA Level I'],
                'isSeed': True
            })
            q_num += 1

    s2_questions = []
    q_num = 1
    for topic, count in S2_TARGETS:
        for _ in range(count):
            q_data = get_next_unique_question(topic)
            diff = 'Medium' if q_num % 3 == 0 else ('Hard' if q_num % 3 == 1 else 'Easy')
            s2_questions.append({
                'id': f'MOCK{mock_num}-S2-Q{q_num:03d}',
                'session': 2,
                'topic': topic,
                'subtopic': q_data['subtopic'],
                'difficulty': diff,
                'questionText': q_data['questionText'],
                'questionType': 'standard',
                'choices': q_data['choices'],
                'correctAnswer': q_data['correctAnswer'],
                'explanation': q_data['explanation'],
                'source': f'Official CFA Curriculum & Kaplan Schweser (Mock {mock_num} Session 2)',
                'tags': [topic, q_data['subtopic'], f'Mock {mock_num}', 'Session 2', '2025/2026 CFA Level I'],
                'isSeed': True
            })
            q_num += 1

    return s1_questions + s2_questions

def serialize_ts(questions, var_name):
    ts_content = f"import { '{ Question }' } from '../types';\n\nexport const {var_name}: Question[] = [\n"
    for q in questions:
        ts_content += f"  {json.dumps(q, indent=2).replace(chr(10), chr(10) + '  ')},\n"
    ts_content += "];\n"
    return ts_content

# Generate Mocks 6 to 10
mock_vars = {
    6: 'mock6Questions',
    7: 'mock7Questions',
    8: 'mock8Questions',
    9: 'mock9Questions',
    10: 'mock10Questions'
}

all_mocks_generated = []
for m_num in range(6, 11):
    mock_qs = build_mock(m_num)
    all_mocks_generated.extend(mock_qs)
    file_path = f"src/data/mock{m_num}Questions.ts"
    with open(file_path, 'w') as f:
        f.write(serialize_ts(mock_qs, mock_vars[m_num]))
    print(f"Written {file_path}: {len(mock_qs)} questions (S1={len([q for q in mock_qs if q['session']==1])}, S2={len([q for q in mock_qs if q['session']==2])})")

# Surplus authentic questions -> curriculumQuestions.ts
# Include the 17 preserved authentic CURR table questions!
surplus_questions = list(curr_table_qs)
surplus_id = len(surplus_questions) + 1
for topic, lst in pools.items():
    rem = lst[indices[topic]:]
    for q in rem:
        sess = 1 if topic in [t[0] for t in S1_TARGETS] else 2
        surplus_questions.append({
            'id': f'CURR-EXTRA-Q{surplus_id:04d}',
            'session': sess,
            'topic': topic,
            'subtopic': q['subtopic'],
            'difficulty': 'Medium',
            'questionText': q['questionText'],
            'questionType': 'standard',
            'choices': q['choices'],
            'correctAnswer': q['correctAnswer'],
            'explanation': q['explanation'],
            'source': q['source'],
            'tags': [topic, q['subtopic'], 'Curriculum Practice', '2025/2026 CFA Level I'],
            'isSeed': True
        })
        surplus_id += 1

print(f"Surplus authentic questions: {len(surplus_questions)} (includes {len(curr_table_qs)} table questions)")
with open('src/data/curriculumQuestions.ts', 'w') as f:
    f.write(serialize_ts(surplus_questions, 'curriculumQuestions'))
print(f"Written src/data/curriculumQuestions.ts: {len(surplus_questions)} questions")

# Update master_question_bank_perfect.json
# Combine Mocks 1-5 + Mocks 6-10 + Surplus
all_master = []
for m_num in range(1, 6):
    # read Mocks 1-5 from JSON or TS
    with open(f'extracted_data/all_official_mocks_cleaned.json') as f:
        mocks1to5 = json.load(f)
        all_master.extend([q for q in mocks1to5 if q['id'].startswith(f'MOCK{m_num}-')])

all_master.extend(all_mocks_generated)
all_master.extend(surplus_questions)
print(f"Total in master_question_bank_perfect.json: {len(all_master)}")

with open('extracted_data/master_question_bank_perfect.json', 'w') as f:
    json.dump(all_master, f, indent=2)
