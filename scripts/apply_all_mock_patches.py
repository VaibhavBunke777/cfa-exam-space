import json
import re
import os
import sys

# Import patches
sys.path.append('scripts')
from data_patches_mock6 import MOCK6_PATCHES
from data_patches_mock7 import MOCK7_PATCHES
from data_patches_mock8 import MOCK8_PATCHES
from data_patches_mock9 import MOCK9_PATCHES
from data_patches_mock10 import MOCK10_PATCHES

PATCH_MAPS = {
    'mock6': (MOCK6_PATCHES, 2),  # (patch_dict, session_filter: only session 2)
    'mock7': (MOCK7_PATCHES, None),
    'mock8': (MOCK8_PATCHES, None),
    'mock9': (MOCK9_PATCHES, None),
    'mock10': (MOCK10_PATCHES, None),
}

def clean_ocr_text(text):
    if not text:
        return ""
    # Common OCR split patterns
    text = re.sub(r'\bW\s+ith\b', 'With', text)
    text = re.sub(r'\bw\s+ith\b', 'with', text)
    text = re.sub(r'\br\s+isk\b', 'risk', text)
    text = re.sub(r'\br\s+isks\b', 'risks', text)
    text = re.sub(r'\bsover\s+eign\b', 'sovereign', text)
    text = re.sub(r'\bdistr\s+essed\b', 'distressed', text)
    text = re.sub(r'\bGover\s+nment\b', 'Government', text)
    text = re.sub(r'\bgover\s+nment\b', 'government', text)
    text = re.sub(r'\bMaca\s+ulay\b', 'Macaulay', text)
    text = re.sub(r'\buncoll\s+ateralized\b', 'uncollateralized', text)
    text = re.sub(r'\bcost ofequity\b', 'cost of equity', text)
    text = re.sub(r'\barequired\b', 'a required', text)
    text = re.sub(r'\bA\s+R\s*EIT\b', 'A REIT', text)
    text = re.sub(r'\bhighyield\b', 'high-yield', text)
    text = re.sub(r'\bsub\s*-\s*stantially\b', 'substantially', text)
    text = re.sub(r'\bbor\s*-\s*row\s*ing\b', 'borrowing', text)
    text = re.sub(r'\bidenti\s+ies\b', 'identifies', text)
    text = re.sub(r'\bde\s+ined\b', 'defined', text)
    text = re.sub(r'\boft\s+en\b', 'often', text)
    
    # Remove OCR trailing page footers
    text = re.sub(r'\n*© CFA Institute\. For candidate use only\. Not for distribution\.\s*', '', text)
    text = re.sub(r'Learning Module \d+ [A-Za-z\s]+ \d+\s*$', '', text)
    return text.strip()

def process_mock(mock_num, export_name, ts_path, patches, session_filter=None):
    print(f"\nProcessing Mock {mock_num} ({ts_path})...")
    with open(ts_path) as f:
        file_content = f.read()
        
    m = re.search(r'export const \w+: Question\[\] = (\[.*\]);', file_content, re.DOTALL)
    if not m:
        raise ValueError(f"Could not parse questions array in {ts_path}")
        
    questions = json.loads(m.group(1))
    print(f"Loaded {len(questions)} questions from {ts_path}")
    
    # Snapshot original choices and answer keys for strict validation
    snapshot = {q['id']: (q['correctAnswer'], dict(q['choices'])) for q in questions}
    
    updated_count = 0
    ocr_cleaned_count = 0
    
    for q in questions:
        qid = q['id']
        is_target = True
        if session_filter:
            is_target = (q.get('session') == session_filter or f'-S{session_filter}-' in qid)
            
        if not is_target:
            continue
            
        # 1. Apply specific patch if present
        if qid in patches:
            patch = patches[qid]
            if 'questionText' in patch:
                q['questionText'] = patch['questionText']
            if 'tableData' in patch:
                q['tableData'] = patch['tableData']
                q['questionType'] = 'table'
            if 'explanation' in patch:
                q['explanation'] = patch['explanation']
            updated_count += 1
            
        # 2. General OCR cleanup
        cleaned_stem = clean_ocr_text(q['questionText'])
        if cleaned_stem != q['questionText']:
            q['questionText'] = cleaned_stem
            ocr_cleaned_count += 1
            
        cleaned_expl = clean_ocr_text(q.get('explanation', ''))
        if cleaned_expl != q.get('explanation', ''):
            q['explanation'] = cleaned_expl

    # STRICT PRESERVATION VALIDATION
    for q in questions:
        qid = q['id']
        orig_ans, orig_choices = snapshot[qid]
        if q['correctAnswer'] != orig_ans:
            raise ValueError(f"FATAL: Answer key modified for {qid}! Was {orig_ans}, now {q['correctAnswer']}")
        if list(q['choices'].keys()) != list(orig_choices.keys()):
            raise ValueError(f"FATAL: Choice keys changed for {qid}!")
        for k in ['A', 'B', 'C']:
            if q['choices'][k] != orig_choices[k]:
                raise ValueError(f"FATAL: Choice {k} modified for {qid}!")
                
    print(f"Validation 100% PASSED: 0 changes to choices order or answer keys for Mock {mock_num}.")
    print(f"Applied {updated_count} substantive patches and {ocr_cleaned_count} OCR cleanups.")
    
    # Write back to TS file
    new_ts_content = f"import {{ Question }} from '../types';\n\nexport const {export_name}: Question[] = {json.dumps(questions, indent=2)};\n"
    with open(ts_path, 'w') as f:
        f.write(new_ts_content)
    print(f"Successfully saved {ts_path}")
    
    return questions

def update_master_json(all_updated_questions):
    master_path = 'extracted_data/master_question_bank_perfect.json'
    if not os.path.exists(master_path):
        print("master_question_bank_perfect.json not found, skipping master JSON update.")
        return
        
    print(f"\nUpdating {master_path}...")
    with open(master_path) as f:
        master = json.load(f)
        
    updated_map = {q['id']: q for q in all_updated_questions}
    sync_count = 0
    for mq in master:
        qid = mq['id']
        if qid in updated_map:
            uq = updated_map[qid]
            mq['questionText'] = uq['questionText']
            mq['explanation'] = uq['explanation']
            if 'tableData' in uq:
                mq['tableData'] = uq['tableData']
                mq['questionType'] = uq.get('questionType', 'table')
            sync_count += 1
            
    with open(master_path, 'w') as f:
        json.dump(master, f, indent=2)
    print(f"Successfully synced {sync_count} questions into {master_path}")

def main():
    all_updated = []
    
    # Mock 6 Session 2
    q6 = process_mock(6, 'mock6Questions', 'src/data/mock6Questions.ts', MOCK6_PATCHES, session_filter=2)
    all_updated.extend([q for q in q6 if '-S2-' in q['id']])
    
    # Mock 7
    q7 = process_mock(7, 'mock7Questions', 'src/data/mock7Questions.ts', MOCK7_PATCHES)
    all_updated.extend(q7)
    
    # Mock 8
    q8 = process_mock(8, 'mock8Questions', 'src/data/mock8Questions.ts', MOCK8_PATCHES)
    all_updated.extend(q8)
    
    # Mock 9
    q9 = process_mock(9, 'mock9Questions', 'src/data/mock9Questions.ts', MOCK9_PATCHES)
    all_updated.extend(q9)
    
    # Mock 10
    q10 = process_mock(10, 'mock10Questions', 'src/data/mock10Questions.ts', MOCK10_PATCHES)
    all_updated.extend(q10)
    
    update_master_json(all_updated)
    print("\nAll mocks 6 through 10 successfully updated, validated, and synced!")

if __name__ == '__main__':
    main()
