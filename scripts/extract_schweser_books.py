import pypdf, re, json, sys

READING_MAP = [
    # Book 1: Quants (1-13), Eco (14-22), CI (23-26)
    (1, 13, 'Quantitative Methods', 1),
    (14, 22, 'Economics', 1),
    (23, 26, 'Corporate Finance', 1),
    # Book 2: FSA (27-39), Equity (40-46)
    (27, 39, 'Financial Statement Analysis', 1),
    (40, 46, 'Equities', 2),
    # Book 3: Fixed Income (47-62), Derivatives (63-71)
    (47, 62, 'Fixed Income', 2),
    (63, 71, 'Derivatives and Risk Management', 2),
    # Book 4: Alternative Investments (72-80), Portfolio Management (81-88), Ethics (89-93)
    (72, 80, 'Alternative Investments', 2),
    (81, 88, 'Portfolio Construction', 2),
    (89, 93, 'Ethical and Professional Standards', 1),
]

def get_topic_for_module(mod_str):
    try:
        r_num = int(mod_str.split('.')[0])
        for start_r, end_r, topic, sess in READING_MAP:
            if start_r <= r_num <= end_r:
                return topic, sess
    except Exception as e:
        pass
    return None, None

books = [
    (1, 'Resources/CFA_2025_Level_I_-_Quants,_Eco,_CI(Book 1).pdf', 'Book 1'),
    (2, 'Resources/CFA_2025_Level_I_-_FSA,_Equity(Book 2).pdf', 'Book 2'),
    (3, 'Resources/CFA_2025_Level_I_-_FI,_Derivatives(Book 3).pdf', 'Book 3'),
    (4, 'Resources/CFA_2025_Level_I_-_AI,_PM,_Ethics(Book 4).pdf', 'Book 4')
]

all_schweser = []
for b_num, b_path, b_name in books:
    print(f"Processing {b_name}: {b_path}...")
    reader = pypdf.PdfReader(b_path)
    full_text = ''
    for i, page in enumerate(reader.pages):
        full_text += f'\n--- PAGE {i+1} ---\n' + (page.extract_text() or '')

    ans_blocks = re.findall(r'Module Quiz\s+(\d+\.\d+)\s*\n((?:\s*\d+\.\s+[A-C]\b.*?)(?=\n\s*(?:READING|Module Quiz|\Z|LOS|\Z)))', full_text, re.DOTALL)
    ans_dict = {}
    for m_id, a_text in ans_blocks:
        sols = re.split(r'\n(?=\s*\d+\.\s+[A-C]\b)', a_text.strip())
        q_sols = {}
        for s in sols:
            m = re.match(r'^\s*(\d+)\.\s+([A-C])\s*(.*)', s.strip(), re.DOTALL)
            if m:
                q_num = int(m.group(1))
                ans_letter = m.group(2)
                exp = m.group(3).strip()
                q_sols[q_num] = (ans_letter, exp)
        ans_dict[m_id] = q_sols

    q_blocks = re.findall(r'MODULE QUIZ\s+(\d+\.\d+)\s*\n(.*?)(?=\n\s*(?:MODULE\s+\d+\.\d+|KEY CONCEPTS|READING|\Z))', full_text, re.DOTALL)
    book_matched = 0
    for m_id, q_text in q_blocks:
        topic, sess = get_topic_for_module(m_id)
        if not topic or m_id not in ans_dict:
            continue
        items = re.split(r'\n(?=\s*\d+\.\s+)', q_text.strip())
        for it in items:
            it = it.strip()
            m = re.match(r'^\s*(\d+)\.\s+(.*?)(?=\n\s*A\.\s*)(.*)', it, re.DOTALL)
            if m:
                q_num = int(m.group(1))
                stem = m.group(2).strip()
                rest = m.group(3).strip()
                opt_m = re.search(r'^\s*A\.\s*(.*?)\n\s*B\.\s*(.*?)\n\s*C\.\s*(.*)$', rest, re.DOTALL)
                if opt_m and q_num in ans_dict[m_id]:
                    optA = opt_m.group(1).strip()
                    optB = opt_m.group(2).strip()
                    optC = opt_m.group(3).strip()
                    ans_letter, exp = ans_dict[m_id][q_num]
                    # Clean up trailing choices or formatting in optC
                    optC = re.split(r'\n\s*(?:MODULE|\d+\.|\Z)', optC)[0].strip()
                    all_schweser.append({
                        'id': f'SCHW-B{b_num}-M{m_id.replace(".", "_")}-Q{q_num}',
                        'stem': stem,
                        'A': optA,
                        'B': optB,
                        'C': optC,
                        'ans': ans_letter,
                        'sol': f'{ans_letter} is correct. {exp}',
                        'topic': topic,
                        'session': sess,
                        'subtopic': f'Reading {m_id.split(".")[0]} Module {m_id}',
                        'source': f'Schweser CFA Level 1 2025 Book {b_num}'
                    })
                    book_matched += 1
    print(f"  Done {b_name}: {book_matched} questions")

print(f"Total Schweser Questions extracted: {len(all_schweser)}")
from collections import Counter
print("Topic breakdown:", Counter([q['topic'] for q in all_schweser]))
with open('extracted_data/schweser_extracted_raw.json', 'w') as f:
    json.dump(all_schweser, f, indent=2)
print("Saved to extracted_data/schweser_extracted_raw.json")
