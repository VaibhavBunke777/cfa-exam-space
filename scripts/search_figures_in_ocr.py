import json
import re

with open('extracted_data/all_official_mocks_cleaned.json') as f:
    qs = json.load(f)

print(f"Total questions: {len(qs)}")
fig_qs = []
for q in qs:
    combined = (q['questionText'] + ' ' + q['explanation']).lower()
    if any(w in combined for w in ['figure', 'exhibit', 'diagram', 'graph', 'chart']):
        fig_qs.append(q)

print(f"Questions mentioning figure/exhibit/diagram/graph/chart: {len(fig_qs)}")
for q in fig_qs:
    print(f"ID: {q['id']} ({q['topic']}) - {q['subtopic']}")
    print(f"Question text: {q['questionText'][:250]}")
    print(f"Explanation: {q['explanation'][:250]}")
    print("="*60)
