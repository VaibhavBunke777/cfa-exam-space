import json
import re
import os

mocks = [
    ('mock6_s2', 'src/data/mock6Questions.ts', 2),
    ('mock7', 'src/data/mock7Questions.ts', None),
    ('mock8', 'src/data/mock8Questions.ts', None),
    ('mock9', 'src/data/mock9Questions.ts', None),
    ('mock10', 'src/data/mock10Questions.ts', None),
]

all_qs = []
for m_name, path, sess in mocks:
    with open(path) as f:
        txt = f.read()
    m = re.search(r'export const \w+: Question\[\] = (\[.*\]);', txt, re.DOTALL)
    if not m:
        continue
    qs = json.loads(m.group(1))
    if sess:
        qs = [q for q in qs if q.get('session') == sess or f'-S{sess}-' in q['id']]
    for q in qs:
        q['_file'] = path
        q['_mock'] = m_name
        all_qs.append(q)

print(f"Total questions loaded across scope: {len(all_qs)}")

# Check for incomplete stems
incomplete = []
for q in all_qs:
    stem = q['questionText'].strip()
    last_char = stem[-1] if stem else ''
    if last_char not in ['?', ':', '.', '"', ')', '%', '’', "'", '|']:
        incomplete.append((q['id'], q['_mock'], stem[-80:]))
    elif 'Year 1:' in stem and 'closest' not in stem.lower() and 'is:' not in stem.lower():
        incomplete.append((q['id'], q['_mock'], stem[-80:]))

print(f"\nPotential incomplete/truncated stems ({len(incomplete)}):")
for qid, m_name, ending in incomplete:
    print(f"  [{qid}] ({m_name}): ...{ending.replace(chr(10), ' ')}")

# Check for calculations where stem lacks numbers
calc_missing = []
for q in all_qs:
    stem = q['questionText']
    expl = q.get('explanation', '')
    has_table = bool(q.get('tableData')) or ('|' in stem and '---' in stem)
    
    # If question asks for numerical value ('closest to' or 'calculate')
    if ('closest to' in stem.lower() or 'calculate' in stem.lower()) and not has_table:
        nums_stem = len(re.findall(r'\b\d+(?:\.\d+)?%?', stem))
        nums_expl = len(re.findall(r'\b\d+(?:\.\d+)?%?', expl))
        if nums_stem <= 1 and nums_expl >= 4:
            calc_missing.append((q['id'], q['_mock'], stem[:100], expl[:100]))

print(f"\nCalculations with missing data in stem ({len(calc_missing)}):")
for qid, m_name, s, e in calc_missing:
    print(f"  [{qid}] ({m_name}): {s.replace(chr(10), ' ')}")
