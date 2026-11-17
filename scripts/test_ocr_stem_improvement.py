import json
import re
import os

with open('extracted_data/mock_1_ss1.json') as f:
    qs = json.load(f)

for q in qs:
    if q['id'] in ['MOCK1-S1-Q030', 'MOCK1-S1-Q034', 'MOCK1-S1-Q038', 'MOCK1-S1-Q050']:
        print(f"=== {q['id']} CURRENT STEM ===")
        print(q['questionText'])
