import json
import re
import os

# Let's inspect extracted_data/mock_1_ss1.json etc. if they exist or check master_question_bank
with open('extracted_data/master_question_bank.json') as f:
    master_qs = json.load(f)

print(f"Total master questions: {len(master_qs)}")
