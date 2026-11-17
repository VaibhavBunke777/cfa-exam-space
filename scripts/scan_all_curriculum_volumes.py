import pypdf
import re
import os

VOLUMES = [
    (1, 'Quantitative Methods', 1),
    (2, 'Economics', 1),
    (3, 'Corporate Finance', 1),
    (4, 'Financial Statement Analysis', 1),
    (5, 'Equities', 2),
    (6, 'Fixed Income', 2),
    (7, 'Derivatives and Risk Management', 2),
    (8, 'Alternative Investments', 2),
    (9, 'Portfolio Construction', 2),
    (10, 'Ethical and Professional Standards', 1),
]

def find_pdf_for_vol(vol_num):
    for fn in os.listdir('Resources'):
        if f'Volume {vol_num} -' in fn and fn.endswith('.pdf'):
            return os.path.join('Resources', fn)
    return None

def extract_from_vol(pdf_path, topic_name, session_num):
    if not pdf_path or not os.path.exists(pdf_path):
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
            
            # Check if there are options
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
                
                # Check that options are not crazy long (e.g. malformed regex)
                if len(optA) < 500 and len(optB) < 500 and len(optC) < 500 and len(stem) > 20:
                    extracted.append({
                        'stem': stem,
                        'A': optA,
                        'B': optB,
                        'C': optC,
                        'ans': ans_key,
                        'sol': sol_content if sol_content else "Official CFA Institute Curriculum Solution.",
                        'topic': topic_name,
                        'session': session_num
                    })
    return extracted

for v_num, topic, sess in VOLUMES:
    pdf = find_pdf_for_vol(v_num)
    res = extract_from_vol(pdf, topic, sess)
    print(f"Volume {v_num:2d} ({topic:35s}): {len(res)} valid questions")
