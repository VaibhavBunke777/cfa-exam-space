import pypdf
import re
import os

def extract_volume_problems(pdf_path, topic_name, session_num, start_id_num=1):
    reader = pypdf.PdfReader(pdf_path)
    print(f"Reading {os.path.basename(pdf_path)} ({len(reader.pages)} pages)...")
    
    full_text = ""
    for idx, page in enumerate(reader.pages):
        t = page.extract_text() or ""
        full_text += f"\n--- PAGE {idx+1} ---\n" + t
        
    # Split into modules by "PRACTICE PROBLEMS"
    parts = re.split(r'\nPRACTICE PROBLEMS\s*\n', full_text)
    extracted = []
    
    for i in range(1, len(parts)):
        chunk = parts[i]
        # Look for SOLUTIONS
        sol_split = re.split(r'\nSOLUTIONS\s*\n', chunk)
        if len(sol_split) < 2:
            continue
            
        prob_part = sol_split[0]
        sol_part = sol_split[1].split("\nLearning Module")[0].split("\n--- PAGE")[0] if "\nLearning Module" in sol_split[1] else sol_split[1]
        
        # Parse questions from prob_part: regex: \n(\d+)\.\s+
        q_raws = re.split(r'\n(?=\d+\.\s+)', prob_part)
        
        # Parse solutions from sol_part: regex: \n(\d+)\.\s+([A-C])\s+is\s+correct
        # Or \n(\d+)\.\s+
        sol_raws = re.split(r'\n(?=\d+\.\s+)', sol_part)
        sol_dict = {}
        for s in sol_raws:
            s_clean = s.strip()
            num_m = re.match(r'^(\d+)\.\s*(.*)', s_clean, re.DOTALL)
            if num_m:
                sol_num = int(num_m.group(1))
                sol_text = num_m.group(2).strip()
                sol_dict[sol_num] = sol_text
                
        for q_raw in q_raws:
            q_clean = q_raw.strip()
            num_m = re.match(r'^(\d+)\.\s*(.*)', q_clean, re.DOTALL)
            if not num_m:
                continue
            q_num = int(num_m.group(1))
            body = num_m.group(2).strip()
            
            # Extract choices A, B, C
            # Options in curriculum usually start with \nA.\s+ or \nA\.\s*\n
            opt_m = re.search(r'\n\s*A\.\s*(.*?)\n\s*B\.\s*(.*?)\n\s*C\.\s*(.*?)$', body, re.DOTALL)
            if not opt_m:
                # Try without newlines or alternative formatting
                opt_m = re.search(r'(?:^|\n)\s*A\.\s*(.*?)(?:\n\s*B\.\s*)(.*?)(?:\n\s*C\.\s*)(.*)$', body, re.DOTALL)
                
            if opt_m:
                stem = body[:opt_m.start()].strip()
                optA = opt_m.group(1).strip()
                optB = opt_m.group(2).strip()
                optC = opt_m.group(3).strip()
                
                # Check solution
                sol_content = sol_dict.get(q_num, "")
                ans_key = 'A'
                if re.search(r'^[A-C]\s+is\s+correct', sol_content, re.IGNORECASE):
                    ans_key = sol_content[0].upper()
                elif 'A is correct' in sol_content: ans_key = 'A'
                elif 'B is correct' in sol_content: ans_key = 'B'
                elif 'C is correct' in sol_content: ans_key = 'C'
                
                # Clean stem from header artifacts
                stem = re.sub(r'Practice Problems\s*\d+', '', stem).strip()
                stem = re.sub(r'Learning Module\s*\d+.*?\n', '', stem).strip()
                
                if len(stem) > 20 and len(optA) > 0 and len(optB) > 0 and len(optC) > 0:
                    extracted.append({
                        'stem': stem,
                        'A': optA,
                        'B': optB,
                        'C': optC,
                        'ans': ans_key,
                        'sol': sol_content
                    })
                    
    print(f"Extracted {len(extracted)} valid questions from {os.path.basename(pdf_path)}")
    return extracted

v1 = extract_volume_problems('Resources/CFA Institute - 2025 CFA© Program Curriculum Level I Volume 1 - QUANTITATIVE METHODS 1 (2025, CFA Institute) - libgen.li.pdf', 'Quantitative Methods', 1)
v3 = extract_volume_problems('Resources/CFA Institute - 2025 CFA© Program Curriculum Level I Volume 3 - CORPORATE ISSUER (2025, CFA Institute) - libgen.li.pdf', 'Corporate Finance', 1)
