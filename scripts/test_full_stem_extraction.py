import re

sample_text = """
Level | CFA Program — February 2025 v

4 (>| Question 34 of 90

An analyst gathers the following information (in € millions) about a firm:

Total revenue 100
Total variable costs 75
Total fixed costs 40

Q. All else being equal, the firm will most likely:

A. operate in the long-run.
B. exit the market in the short-run.
C. operate in the short-run and exit the market in the long-run.

Solution
...
"""

def extract_stem(page_text):
    # Everything between Question X of 90 and \nA.\s+
    m = re.search(r'Question\s+\d+\s+of\s+90\s*\n(.*?)(?:\n\s*A\.\s+)', page_text, re.DOTALL)
    if not m:
        return ""
    stem = m.group(1).strip()
    # Clean out stray Q. marker if present on its own line or before question
    stem = re.sub(r'^\s*Q\.\s*', '', stem)
    stem = re.sub(r'\n\s*Q\.\s*', '\n', stem)
    return stem.strip()

print("Extracted Stem:")
print(extract_stem(sample_text))
