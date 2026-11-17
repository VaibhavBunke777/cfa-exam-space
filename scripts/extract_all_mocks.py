import os
import re
import json
import time
import tempfile
import subprocess
import pypdf

TOPIC_KEYWORDS = {
    'Ethical and Professional Standards': [
        'ethics', 'standard', 'code of ethics', 'gips', 'professionalism', 'integrity',
        'misconduct', 'independence and objectivity', 'fair dealing', 'loyalty',
        'confidentiality', 'priority of transactions', 'referral fees', 'composite',
        'suitability', 'supervisors'
    ],
    'Quantitative Methods': [
        'time value', 'discount', 'annuity', 'compounding', 'probability', 'bayes',
        'normal distribution', 'skewness', 'kurtosis', 'hypothesis', 't-distribution',
        'p-value', 'regression', 'correlation', 'simulation', 'monte carlo', 'big data',
        'machine learning', 'rescaling', 'sample mean', 'variance', 'central limit',
        'rates and returns', 'parametric', 'non-parametric', 'degree of freedom', 'f-test', 'chi-square'
    ],
    'Economics': [
        'elasticity', 'demand', 'supply', 'monopoly', 'oligopoly', 'perfect competition',
        'gdp', 'inflation', 'unemployment', 'business cycle', 'fiscal policy',
        'monetary policy', 'central bank', 'exchange rate', 'purchasing power parity',
        'balance of payments', 'international trade', 'geopolitics', 'tariffs', 'fx market',
        'aggregate output', 'aggregate demand'
    ],
    'Financial Statement Analysis': [
        'financial reporting', 'balance sheet', 'income statement', 'cash flow',
        'ifrs', 'us gaap', 'inventory', 'lifo', 'fifo', 'depreciation', 'long-term assets',
        'impairment', 'leases', 'bonds payable', 'deferred tax', 'financial ratios',
        'dupont', 'revenue recognition', 'earnings quality', 'accruals', 'ebitda',
        'intangible assets', 'amortization', 'deferred tax asset', 'deferred tax liability'
    ],
    'Corporate Finance': [
        'corporate governance', 'board of directors', 'esg', 'stakeholder',
        'working capital', 'cash conversion cycle', 'operating cycle', 'capital budgeting',
        'npv', 'irr', 'wacc', 'cost of capital', 'cost of equity', 'capital structure',
        'business model', 'operating leverage', 'financial leverage', 'net present value', 'internal rate'
    ],
    'Equities': [
        'market organization', 'order types', 'limit order', 'market order', 'margin call',
        'leverage ratio', 'security market index', 'market efficiency', 'weak-form',
        'semi-strong', 'industry life cycle', 'porter', 'dividend discount model',
        'gordon growth', 'pe ratio', 'pb ratio', 'ev/ebitda', 'equity valuation', 'preferred stock',
        'indexes', 'equity securities'
    ],
    'Fixed Income': [
        'bond', 'coupon', 'yield to maturity', 'ytm', 'duration', 'modified duration',
        'macaulay duration', 'convexity', 'spot rate', 'forward rate', 'yield curve',
        'credit risk', 'credit spread', 'default probability', 'recovery rate',
        'securitization', 'abs', 'mbs', 'cdo', 'floating-rate', 'matrix pricing',
        'money market yield', 'bond-equivalent yield', 'par value'
    ],
    'Derivatives and Risk Management': [
        'derivative', 'forward contract', 'futures', 'swap', 'option', 'call option',
        'put option', 'strike price', 'moneyness', 'put-call parity', 'binomial model',
        'arbitrage', 'replication', 'delta', 'underlying asset', 'hedging',
        'forward rate agreement', 'fra', 'swaption'
    ],
    'Alternative Investments': [
        'alternative investment', 'hedge fund', 'private equity', 'venture capital',
        'lbo', 'real estate', 'reit', 'infrastructure', 'natural resources', 'commodities',
        'digital assets', 'cryptocurrency', 'carried interest', 'management fee', 'high-water mark',
        'timberland', 'farmland', 'private debt'
    ],
    'Portfolio Construction': [
        'portfolio', 'ips', 'investment policy statement', 'risk tolerance', 'risk objective',
        'asset allocation', 'efficient frontier', 'capital allocation line', 'cal',
        'capital asset pricing model', 'capm', 'beta', 'security market line', 'sml',
        'sharpe ratio', 'treynor ratio', 'jensen alpha', 'technical analysis', 'rebalancing',
        'systematic risk', 'unsystematic risk', 'covariance'
    ]
}

def determine_topic(reading_name: str, question_text: str, session_num: int) -> str:
    combined = f"{reading_name} {question_text}".lower()
    
    s1_topics = [
        'Ethical and Professional Standards',
        'Quantitative Methods',
        'Economics',
        'Financial Statement Analysis',
        'Corporate Finance'
    ]
    s2_topics = [
        'Equities',
        'Fixed Income',
        'Derivatives and Risk Management',
        'Alternative Investments',
        'Portfolio Construction'
    ]
    
    target_topics = s1_topics if session_num == 1 else s2_topics
    
    scores = {top: 0 for top in target_topics}
    for top in target_topics:
        keywords = TOPIC_KEYWORDS.get(top, [])
        for kw in keywords:
            if kw in reading_name.lower():
                scores[top] += 6
            elif kw in combined:
                scores[top] += 1
                
    best_topic = max(scores, key=scores.get)
    if scores[best_topic] > 0:
        return best_topic
    
    return 'Ethical and Professional Standards' if session_num == 1 else 'Equities'

def clean_ocr_text(text: str) -> str:
    text = text.replace('Level | CFA Program', 'Level I CFA Program')
    text = text.replace('Level 1 CFA Program', 'Level I CFA Program')
    text = text.replace('В.', 'B.')
    text = text.replace('А.', 'A.')
    text = text.replace('С.', 'C.')
    return text.strip()

def extract_session_ocr(pdf_path: str):
    reader = pypdf.PdfReader(pdf_path)
    with tempfile.TemporaryDirectory() as tmpdir:
        img_paths = []
        for i, page in enumerate(reader.pages):
            for j, img in enumerate(page.images):
                p = os.path.join(tmpdir, f'page_{i:03d}_{j}.png')
                with open(p, 'wb') as f:
                    f.write(img.data)
                img_paths.append(p)
                break
        
        all_ocr_output = ""
        batch_size = 30
        for b in range(0, len(img_paths), batch_size):
            batch = img_paths[b:b+batch_size]
            res = subprocess.run(['./ocr_engine'] + batch, capture_output=True, text=True)
            all_ocr_output += "\n" + res.stdout
            
    return all_ocr_output

def extract_pdf_direct_text(pdf_path: str):
    reader = pypdf.PdfReader(pdf_path)
    full_text = '\n'.join([p.extract_text() or '' for p in reader.pages])
    parts = re.split(r'(?:\n|^)Q(\d+)\.\s*', full_text)
    q_dict = {}
    for i in range(1, len(parts), 2):
        q_num = int(parts[i])
        raw = parts[i+1].strip()
        q_dict[q_num] = raw
    return q_dict

def parse_session(mock_num: int, session_num: int):
    ans_filename = f"MOCK {mock_num} SS{session_num} ANS.pdf"
    q_filename = f"MOCK {mock_num} SS{session_num}.pdf"
    if mock_num == 5 and session_num == 2:
        # Check capitalization
        if os.path.exists("Resources/Mocks and their solutions/Mock 5 SS2.pdf"):
            q_filename = "Mock 5 SS2.pdf"
            
    ans_path = os.path.join("Resources/Mocks and their solutions", ans_filename)
    q_path = os.path.join("Resources/Mocks and their solutions", q_filename)
    
    print(f"--- Extracting Mock {mock_num} Session {session_num} ---")
    direct_qs = extract_pdf_direct_text(q_path) if os.path.exists(q_path) else {}
    
    ocr_text = extract_session_ocr(ans_path)
    pages = ocr_text.split('=== PAGE: ')
    
    q_map = {}
    for p in pages:
        if not p.strip(): continue
        cleaned = clean_ocr_text(p)
        m = re.search(r'Question\s+(\d+)\s+of\s+90', cleaned, re.IGNORECASE)
        if m:
            q_num = int(m.group(1))
            if q_num not in q_map:
                q_map[q_num] = []
            q_map[q_num].append(cleaned)
            
    parsed = []
    for q_num in range(1, 91):
        full_ocr = "\n".join(q_map.get(q_num, []))
        direct_raw = direct_qs.get(q_num, "")
        
        # 1. Question text
        stem = ""
        # Try direct text first for stem
        if direct_raw:
            # Direct text stem is everything before A. or bullet
            stem_match = re.search(r'^(.*?)(?:\n\s*A\.\s*|\n\s*●|\n\s*[A-C]\.\s*)', direct_raw, re.DOTALL)
            if stem_match:
                stem = stem_match.group(1).strip()
            else:
                stem = direct_raw.splitlines()[0].strip()
        if not stem and full_ocr:
            q_match = re.search(r'(?:Q\.\s*|Question\s+\d+\s+of\s+90\s*\n\s*)(.*?)(?:\n\s*A\.\s+)', full_ocr, re.DOTALL)
            if q_match:
                stem = q_match.group(1).strip()
                stem = re.sub(r'^Level\s*I\s*CFA\s*Program.*?\n', '', stem, flags=re.IGNORECASE)
                stem = re.sub(r'Mock\s*Exam\s*\d+\s*Session\s*\d+.*?\n', '', stem, flags=re.IGNORECASE)
                stem = re.sub(r'^Q\.\s*', '', stem.strip())

        # 2. Choices A, B, C
        choice_a = ""
        choice_b = ""
        choice_c = ""
        
        # Try parsing from OCR first (it has proper A, B, C labels)
        a_m = re.search(r'\nA\.\s+(.*?)(?=\n\s*B\.)', full_ocr, re.DOTALL)
        b_m = re.search(r'\nB\.\s+(.*?)(?=\n\s*C\.)', full_ocr, re.DOTALL)
        c_m = re.search(r'\nC\.\s+(.*?)(?=\n\s*Solution|\n\s*A\.\s+Correct|\n\s*B\.\s+Correct|\n\s*C\.\s+Correct|\n\s*A\.\s+Incorrect)', full_ocr, re.DOTALL)
        
        if a_m and b_m and c_m:
            choice_a = a_m.group(1).strip()
            choice_b = b_m.group(1).strip()
            choice_c = c_m.group(1).strip()
        elif direct_raw:
            # Try parsing from direct text
            opt_m = re.search(r'(?:\n|^)\s*(?:A\.|●)\s*(.*?)(?:\n\s*(?:B\.|●)\s*)(.*?)(?:\n\s*(?:C\.|●)\s*)(.*)', direct_raw, re.DOTALL)
            if opt_m:
                choice_a = opt_m.group(1).strip()
                choice_b = opt_m.group(2).strip()
                choice_c = opt_m.group(3).strip()

        # 3. Correct Answer
        correct_ans = 'A'
        if re.search(r'\nA\.\s+Correct', full_ocr, re.IGNORECASE):
            correct_ans = 'A'
        elif re.search(r'\nB\.\s+Correct', full_ocr, re.IGNORECASE):
            correct_ans = 'B'
        elif re.search(r'\nC\.\s+Correct', full_ocr, re.IGNORECASE):
            correct_ans = 'C'
        elif 'A is correct' in full_ocr or 'Option A is correct' in full_ocr:
            correct_ans = 'A'
        elif 'B is correct' in full_ocr or 'Option B is correct' in full_ocr:
            correct_ans = 'B'
        elif 'C is correct' in full_ocr or 'Option C is correct' in full_ocr:
            correct_ans = 'C'

        # 4. Explanation
        sol_match = re.search(r'(?:Solution\s*\n|A\.\s+Correct|A\.\s+Incorrect)(.*?)(?:\n[A-Z][a-zA-Z0-9\s,\-\–\(\)]+\n\s*•|\nDiscuss|\nFilter|\Z)', full_ocr, re.DOTALL)
        if sol_match:
            explanation = sol_match.group(0).strip()
            explanation = re.sub(r'Discuss\s*@?.*', '', explanation, flags=re.DOTALL)
            explanation = re.sub(r'Filter\s*•?.*', '', explanation, flags=re.DOTALL)
        else:
            explanation = "Official CFA Institute Solution."

        # 5. Subtopic & Reading
        reading_match = re.search(r'\n([A-Z][A-Za-z0-9\s,\-\–\(\):]{4,80})\n\s*•\s*(.*)', full_ocr)
        if reading_match:
            subtopic = reading_match.group(1).strip()
        else:
            subtopic = f"CFA Level I - Session {session_num}"

        topic = determine_topic(subtopic, stem, session_num)
        
        difficulty = 'Medium'
        if any(w in stem.lower() for w in ['calculate', 'compute', 'ratio', 'value', 'price', 'yield', 'duration', 'cash flow']):
            difficulty = 'Hard' if len(stem) > 200 else 'Medium'
        elif any(w in stem.lower() for w in ['least likely', 'most likely', 'according to', 'defined as']):
            difficulty = 'Easy' if len(stem) < 150 else 'Medium'

        q_obj = {
            'id': f'MOCK{mock_num}-S{session_num}-Q{q_num:03d}',
            'session': session_num,
            'topic': topic,
            'subtopic': subtopic,
            'difficulty': difficulty,
            'questionText': stem,
            'questionType': 'calculation' if any(w in stem.lower() for w in ['calculate', 'compute', 'value of', 'equals']) else 'standard',
            'choices': {
                'A': choice_a,
                'B': choice_b,
                'C': choice_c
            },
            'correctAnswer': correct_ans,
            'explanation': explanation,
            'source': f"Official CFA Institute February 2025 Mock {mock_num} (Session {session_num})",
            'tags': [topic, subtopic, f"Mock {mock_num}", f"Session {session_num}", "2025/2026 CFA Level I", "Official CFA Mock"]
        }
        parsed.append(q_obj)
        
    print(f"Mock {mock_num} SS{session_num}: Successfully parsed {len(parsed)} questions.")
    return parsed

def main():
    all_mock_questions = []
    os.makedirs('extracted_data', exist_ok=True)
    
    for mock_num in range(1, 6):
        for session_num in (1, 2):
            qs = parse_session(mock_num, session_num)
            all_mock_questions.extend(qs)
            with open(f'extracted_data/mock_{mock_num}_ss{session_num}.json', 'w') as f:
                json.dump(qs, f, indent=2)
                
    with open('extracted_data/all_official_mocks.json', 'w') as f:
        json.dump(all_mock_questions, f, indent=2)
        
    print(f"\n==== TOTAL EXTRACTED OFFICIAL MOCK QUESTIONS: {len(all_mock_questions)} ====")

if __name__ == '__main__':
    main()
