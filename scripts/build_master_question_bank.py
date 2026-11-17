import json
import re
import os
import pypdf

# Load current 900 official mock questions
with open('extracted_data/all_official_mocks_cleaned.json') as f:
    mock_questions = json.load(f)

print(f"Loaded {len(mock_questions)} official mock questions.")

VOLUMES = [
    (1, 'Quantitative Methods', 1, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 1 - QUANTITATIVE METHODS 1 (2025, CFA Institute) - libgen.li.pdf'),
    (2, 'Economics', 1, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 2 - ECONOMICS (2025, CFA Institute) - libgen.li.pdf'),
    (3, 'Corporate Finance', 1, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 3 - CORPORATE ISSUER (2025, CFA Institute) - libgen.li.pdf'),
    (4, 'Financial Statement Analysis', 1, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 4 - FINANCIAL STATEMENT ANALYSIS (2025, CFA Institute) - libgen.li.pdf'),
    (5, 'Equities', 2, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 5 - EQUITY INVESTMENTS (2025, CFA Institute) - libgen.li.pdf'),
    (6, 'Fixed Income', 2, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 6 - FIXED INCOME (2025, CFA Institute) - libgen.li.pdf'),
    (7, 'Derivatives and Risk Management', 2, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 7 - DERIVATIVES (2025, CFA Institute) - libgen.li.pdf'),
    (8, 'Alternative Investments', 2, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 8 - ALTERNATIVE INVESTMENTS (2025, CFA Institute) - libgen.li.pdf'),
    (9, 'Portfolio Construction', 2, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 9 - PORTFOLIO MANAGEMENT (2025, CFA Institute) - libgen.li.pdf'),
    (10, 'Ethical and Professional Standards', 1, 'CFA Institute - 2025 CFA© Program Curriculum Level I Volume 10 - ETHICS (2025, CFA Institute) - libgen.li.pdf'),
]

def extract_curriculum_questions(v_num, topic_name, session_num, pdf_filename, max_needed=35):
    pdf_path = os.path.join('Resources', pdf_filename)
    if not os.path.exists(pdf_path):
        return []
    reader = pypdf.PdfReader(pdf_path)
    full_text = ""
    for idx, page in enumerate(reader.pages):
        t = page.extract_text() or ""
        full_text += f"\n--- PAGE {idx+1} ---\n" + t
        
    parts = re.split(r'\nPRACTICE PROBLEMS\s*\n', full_text)
    extracted = []
    
    for i in range(1, len(parts)):
        chunk = parts[i]
        sol_split = re.split(r'\nSOLUTIONS\s*\n', chunk)
        if len(sol_split) < 2:
            continue
            
        prob_part = sol_split[0]
        sol_part = sol_split[1].split("\nLearning Module")[0].split("\n--- PAGE")[0] if "\nLearning Module" in sol_split[1] else sol_split[1]
        
        q_raws = re.split(r'\n(?=\d+\.\s+)', prob_part)
        sol_raws = re.split(r'\n(?=\d+\.\s+)', sol_part)
        sol_dict = {}
        for s in sol_raws:
            s_clean = s.strip()
            num_m = re.match(r'^(\d+)\.\s*(.*)', s_clean, re.DOTALL)
            if num_m:
                sol_dict[int(num_m.group(1))] = num_m.group(2).strip()
                
        for q_raw in q_raws:
            q_clean = q_raw.strip()
            num_m = re.match(r'^(\d+)\.\s*(.*)', q_clean, re.DOTALL)
            if not num_m:
                continue
            q_num = int(num_m.group(1))
            body = num_m.group(2).strip()
            
            # Check choices
            opt_m = re.search(r'(?:^|\n)\s*A\.\s*(.*?)(?:\n\s*B\.\s*)(.*?)(?:\n\s*C\.\s*)(.*)$', body, re.DOTALL)
            if opt_m:
                stem = body[:opt_m.start()].strip()
                optA = opt_m.group(1).strip()
                optB = opt_m.group(2).strip()
                optC = opt_m.group(3).strip()
                
                sol_content = sol_dict.get(q_num, "")
                ans_key = 'A'
                if re.search(r'^[A-C]\s+is\s+correct', sol_content, re.IGNORECASE):
                    ans_key = sol_content[0].upper()
                elif 'A is correct' in sol_content: ans_key = 'A'
                elif 'B is correct' in sol_content: ans_key = 'B'
                elif 'C is correct' in sol_content: ans_key = 'C'
                
                stem = re.sub(r'Practice Problems\s*\d+', '', stem).strip()
                stem = re.sub(r'Learning Module\s*\d+.*?\n', '', stem).strip()
                stem = re.sub(r'--- PAGE \d+ ---\s*', '', stem).strip()
                
                # Check for formula in stem (user requirement: never provide formula to solve question if part of curriculum)
                # Strip out any formula giveaways
                stem = re.sub(r'\(Formula:.*?\)', '', stem, flags=re.IGNORECASE).strip()
                
                if len(optA) < 500 and len(optB) < 500 and len(optC) < 500 and len(stem) > 25 and len(sol_content) > 10:
                    q_id = f"CURR-V{v_num:02d}-Q{len(extracted)+1:03d}"
                    difficulty = 'Medium'
                    if any(w in stem.lower() for w in ['calculate', 'compute', 'price', 'yield', 'duration', 'cash flow', 'npv']):
                        difficulty = 'Hard' if len(stem) > 250 else 'Medium'
                    elif any(w in stem.lower() for w in ['least likely', 'most likely', 'defined as']):
                        difficulty = 'Easy' if len(stem) < 150 else 'Medium'
                        
                    extracted.append({
                        'id': q_id,
                        'session': session_num,
                        'topic': topic_name,
                        'subtopic': f"Curriculum Module Practice - {topic_name}",
                        'difficulty': difficulty,
                        'questionText': stem,
                        'questionType': 'calculation' if any(w in stem.lower() for w in ['calculate', 'compute', 'value of', 'equals']) else 'standard',
                        'choices': {
                            'A': optA,
                            'B': optB,
                            'C': optC
                        },
                        'correctAnswer': ans_key,
                        'explanation': sol_content,
                        'source': f"Official 2025 CFA Institute Curriculum Level I (Volume {v_num})",
                        'tags': [topic_name, f"Volume {v_num}", "2025/2026 CFA Level I", "Curriculum Practice Problem"],
                        'isSeed': True
                    })
                    if len(extracted) >= max_needed:
                        break
        if len(extracted) >= max_needed:
            break
            
    print(f"Volume {v_num:2d} ({topic_name:35s}): Added {len(extracted)} practice questions.")
    return extracted

# Extract needed curriculum practice questions for each topic
extra_by_topic = {}
# For topics needing additional depth to reach 90-100+ questions:
extra_counts = {
    'Quantitative Methods': 40,
    'Corporate Finance': 30,
    'Economics': 35,
    'Alternative Investments': 35,
    'Derivatives and Risk Management': 30,
    'Fixed Income': 20,
    'Equities': 20,
    'Portfolio Construction': 20,
    'Financial Statement Analysis': 20,
    'Ethical and Professional Standards': 15
}

for v_num, topic, sess, fn in VOLUMES:
    needed = extra_counts.get(topic, 20)
    extra_qs = extract_curriculum_questions(v_num, topic, sess, fn, max_needed=needed)
    extra_by_topic[topic] = extra_qs

# Master bank combines 900 official mock questions + extra curriculum practice questions
all_master_questions = list(mock_questions)
for topic, qlist in extra_by_topic.items():
    all_master_questions.extend(qlist)

with open('extracted_data/master_question_bank.json', 'w') as f:
    json.dump(all_master_questions, f, indent=2)

from collections import Counter
counts = Counter(q['topic'] for q in all_master_questions)
print("\n=== MASTER QUESTION BANK DISTRIBUTION (TOTAL: %d) ===" % len(all_master_questions))
for t, c in sorted(counts.items(), key=lambda x: -x[1]):
    print(f"  {t:35s}: {c:3d} questions")

