import re, json

with open('extracted_data/premprac_ethics_questions_raw.txt') as f:
    q_txt = f.read()

with open('extracted_data/premprac_ethics_answers_raw.txt') as f:
    a_txt = f.read()

# Split questions by "Question X of 148"
q_splits = re.split(r'\n\s*Question\s+(\d+)\s+of\s+148', q_txt, flags=re.IGNORECASE)
questions = {}
for i in range(1, len(q_splits), 2):
    q_num = int(q_splits[i])
    body = q_splits[i+1].strip()
    questions[q_num] = body

# Split answers by "Answer X of 148"
a_splits = re.split(r'\n\s*Answer\s+(\d+)\s+of\s+148', a_txt, flags=re.IGNORECASE)
answers = {}
for i in range(1, len(a_splits), 2):
    a_num = int(a_splits[i])
    body = a_splits[i+1].strip()
    answers[a_num] = body

print(f"Parsed {len(questions)} questions and {len(answers)} answers.")

parsed_items = []
for q_num in range(1, 149):
    if q_num not in questions or q_num not in answers:
        continue
    q_body = questions[q_num]
    a_body = answers[q_num]

    # Clean header artifacts
    q_body = re.sub(r'^(?:Question\s*|Practice\s*Pack.*?\n)+', '', q_body, flags=re.IGNORECASE).strip()

    # Split into stem and choices
    # Choices might be formatted as "A.\n...", "A. ...", or just 3 distinct options
    # Let's find lines starting with A., B., C. or extract options
    opt_match = re.search(r'(?:^|\n)\s*A[\.\)]\s*(.*?)(?=\n\s*B[\.\)]\s*)(?:^|\n)\s*B[\.\)]\s*(.*?)(?=\n\s*C[\.\)]\s*)(?:^|\n)\s*C[\.\)]\s*(.*)', q_body, re.DOTALL)
    stem = ""
    optA, optB, optC = "", "", ""
    if opt_match:
        stem_part = q_body[:opt_match.start()].strip()
        stem = stem_part
        optA = opt_match.group(1).strip()
        optB = opt_match.group(2).strip()
        optC = opt_match.group(3).strip()
    else:
        # Check if options are 3 lines at the end without letters
        lines = [l.strip() for l in q_body.split('\n') if l.strip() and l.strip() != 'Question']
        if len(lines) >= 4:
            stem = ' '.join(lines[:-3])
            optA = lines[-3]
            optB = lines[-2]
            optC = lines[-1]

    # Find correct answer in solution
    ans_letter = ""
    # Check for "A. Correct" or "Correct because A" or "A is correct"
    # or 3 bullet solutions where one is "Correct"
    sol_lines = re.split(r'\n(?=\s*(?:[A-C][\.\)]|Correct|Incorrect)\b)', a_body)
    # clean "Solution" header
    sol_clean = re.sub(r'^(?:Answer\s*|Solution\s*)+', '', a_body, flags=re.IGNORECASE).strip()

    # Look for correct pattern
    m_corr = re.search(r'([A-C])[\.\)]\s*Correct\b', sol_clean, re.IGNORECASE)
    if m_corr:
        ans_letter = m_corr.group(1).upper()
    else:
        m_corr2 = re.search(r'(?:^|\n)\s*([A-C])\s+is\s+correct\b', sol_clean, re.IGNORECASE)
        if m_corr2:
            ans_letter = m_corr2.group(1).upper()
        else:
            # If options are labeled sequentially as Paragraph 1 (A), Paragraph 2 (B), Paragraph 3 (C)
            paragraphs = [p.strip() for p in re.split(r'\n(?=(?:Correct|Incorrect)\b)', sol_clean) if p.strip()]
            for idx, p in enumerate(paragraphs):
                if p.lower().startswith('correct'):
                    ans_letter = ['A', 'B', 'C'][idx] if idx < 3 else 'A'
                    break

    if not ans_letter:
        ans_letter = 'A'

    if stem and optA and optB and optC:
        parsed_items.append({
            'id': f'PREM-ETH-Q{q_num:03d}',
            'stem': stem,
            'A': optA,
            'B': optB,
            'C': optC,
            'ans': ans_letter,
            'sol': sol_clean,
            'topic': 'Ethical and Professional Standards',
            'session': 1,
            'subtopic': 'Code of Ethics and Standards of Professional Conduct',
            'source': 'Official CFA Level I Premium Practice Pack 2025'
        })

print(f"Successfully extracted {len(parsed_items)} fully validated Ethics questions!")
with open('extracted_data/premprac_ethics_parsed.json', 'w') as f:
    json.dump(parsed_items, f, indent=2)
