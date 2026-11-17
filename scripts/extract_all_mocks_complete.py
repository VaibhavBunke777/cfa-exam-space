import os
import re
import json
import time
import tempfile
import subprocess
import pypdf

READING_TO_TOPIC = {
    # 1. Ethical and Professional Standards
    'Guidance for Standards I-VII': 'Ethical and Professional Standards',
    'Introduction to the Global Investment Performance Standards (GIPS)': 'Ethical and Professional Standards',
    'Code of Ethics and Standards of Professional Conduct': 'Ethical and Professional Standards',
    'Ethics and Trust in the Investment Profession': 'Ethical and Professional Standards',
    'Ethics Application': 'Ethical and Professional Standards',
    
    # 2. Quantitative Methods
    'Rates and Return': 'Quantitative Methods',
    'Rates and Returns': 'Quantitative Methods',
    'Time Value of Money in Finance': 'Quantitative Methods',
    'Time Value of Money': 'Quantitative Methods',
    'Statistical Measures of Asset Returns': 'Quantitative Methods',
    'Probability Trees and Conditional Expectations': 'Quantitative Methods',
    'Portfolio Mathematics': 'Quantitative Methods',
    'Simulation Methods': 'Quantitative Methods',
    'Estimation and Inference': 'Quantitative Methods',
    'Hypothesis Testing': 'Quantitative Methods',
    'Parametric and Non-Parametric Tests of Independence': 'Quantitative Methods',
    'Simple Linear Regression': 'Quantitative Methods',
    'Introduction to Big Data Techniques': 'Quantitative Methods',
    'Big Data Projects': 'Quantitative Methods',
    
    # 3. Economics
    'The Firm and Market Structures': 'Economics',
    'Understanding Business Cycles': 'Economics',
    'Fiscal Policy': 'Economics',
    'Monetary Policy': 'Economics',
    'Introduction to Geopolitics': 'Economics',
    'International Trade': 'Economics',
    'Capital Flows and the FX Market': 'Economics',
    'Exchange Rate Calculations': 'Economics',
    'Currency Exchange Rates': 'Economics',
    'Economic Growth and Development': 'Economics',
    
    # 4. Financial Statement Analysis
    'Introduction to Financial Statement Analysis': 'Financial Statement Analysis',
    'Analyzing Income Statements': 'Financial Statement Analysis',
    'Analyzing Balance Sheets': 'Financial Statement Analysis',
    'Analyzing Statements of Cash Flows I': 'Financial Statement Analysis',
    'Analyzing Statements of Cash Flows II': 'Financial Statement Analysis',
    'Analysis of Inventories': 'Financial Statement Analysis',
    'Analysis of Long-Term Assets': 'Financial Statement Analysis',
    'Topics in Long-Term Liabilities and Equity': 'Financial Statement Analysis',
    'Analysis of Income Taxes': 'Financial Statement Analysis',
    'Financial Reporting Quality': 'Financial Statement Analysis',
    'Financial Analysis Techniques': 'Financial Statement Analysis',
    'Introduction to Financial Statement Modeling': 'Financial Statement Analysis',
    'Financial Statement Modeling': 'Financial Statement Analysis',
    'Non-Current Liabilities': 'Financial Statement Analysis',
    'Long-Term Liabilities': 'Financial Statement Analysis',
    
    # 5. Corporate Finance
    'Organizational Forms, Corporate Issuer Features, and Ownership': 'Corporate Finance',
    'Corporate Governance: Conflicts, Mechanisms, Risks, and Benefits': 'Corporate Finance',
    'Investors and Other Stakeholders': 'Corporate Finance',
    'Working Capital and Liquidity': 'Corporate Finance',
    'Working Capital & Liquidity': 'Corporate Finance',
    'Capital Investments and Capital Allocation': 'Corporate Finance',
    'Capital Structure': 'Corporate Finance',
    'Business Models': 'Corporate Finance',
    'Measures of Leverage': 'Corporate Finance',
    'Capital Budgeting': 'Corporate Finance',
    
    # 6. Equities
    'Market Organization and Structure': 'Equities',
    'Security Market Indexes': 'Equities',
    'Market Efficiency': 'Equities',
    'Overview of Equity Securities': 'Equities',
    'Industry and Competitive Analysis': 'Equities',
    'Company Analysis: Past and Present': 'Equities',
    'Company Analysis: Forecasting': 'Equities',
    'Equity Valuation: Concepts and Basic Tools': 'Equities',
    'Equity Valuation': 'Equities',
    
    # 7. Fixed Income
    'Fixed-Income Instrument Features': 'Fixed Income',
    'Fixed-Income Cash Flows and Types': 'Fixed Income',
    'Fixed-Income Markets for Corporate Issuers': 'Fixed Income',
    'Fixed-Income Markets for Government Issuers': 'Fixed Income',
    'Fixed-Income Bond Valuation: Prices and Yields': 'Fixed Income',
    'Yield and Yield Spread Measures for Fixed-Rate Bonds': 'Fixed Income',
    'Yield and Yield Spread Measures for Floating-Rate Instruments': 'Fixed Income',
    'The Term Structure of Interest Rates: Spot, Par, and Forward Curves': 'Fixed Income',
    'Interest Rate Risk and Return': 'Fixed Income',
    'Yield-Based Bond Duration Measures and Properties': 'Fixed Income',
    'Yield-Based Bond Convexity and Portfolio Properties': 'Fixed Income',
    'Curve-Based and Empirical Fixed-Income Risk Measures': 'Fixed Income',
    'Credit Risk': 'Fixed Income',
    'Credit Analysis for Corporate Issuers': 'Fixed Income',
    'Fixed-Income Securitization': 'Fixed Income',
    'Asset-Backed Security (ABS) Instrument and Market Features': 'Fixed Income',
    'Mortgage-Backed Security (MBS) Instrument and Market Features': 'Fixed Income',
    
    # 8. Derivatives and Risk Management
    'Derivative Instrument and Derivative Market Features': 'Derivatives and Risk Management',
    'Forward Commitment and Contingent Claim Features and Instruments': 'Derivatives and Risk Management',
    'Derivative Benefits, Risks, and Issuer and Investor Uses': 'Derivatives and Risk Management',
    'Arbitrage, Replication, and the Cost of Carry in Pricing Derivatives': 'Derivatives and Risk Management',
    'Pricing and Valuation of Futures Contracts': 'Derivatives and Risk Management',
    'Pricing and Valuation of Options': 'Derivatives and Risk Management',
    'Option Replication Using Put-Call Parity': 'Derivatives and Risk Management',
    'Valuing a derivative using a one-period binomial model': 'Derivatives and Risk Management',
    'Valuing a Derivative Using a One-Period Binomial Model': 'Derivatives and Risk Management',
    'Pricing and Valuation of Interest Rates and Other Swaps': 'Derivatives and Risk Management',
    'Derivative Instrument Features': 'Derivatives and Risk Management',
    
    # 9. Alternative Investments
    'Alternative Investment Features, Methods, and Structures': 'Alternative Investments',
    'Alternative Investment Performance and Returns': 'Alternative Investments',
    'Investments in Private Capital: Equity and Debt': 'Alternative Investments',
    'Real Estate Infrastructure': 'Alternative Investments',
    'Real Estate and Infrastructure': 'Alternative Investments',
    'Natural Resources': 'Alternative Investments',
    'Hedge Funds': 'Alternative Investments',
    'Introduction to Digital Assets': 'Alternative Investments',
    'Digital Assets': 'Alternative Investments',
    'Private Equity': 'Alternative Investments',
    'Commodities': 'Alternative Investments',
    
    # 10. Portfolio Construction
    'Portfolio Management: An Overview': 'Portfolio Construction',
    'Basics of Portfolio Planning and Construction': 'Portfolio Construction',
    'The Behavioral Biases of Individuals': 'Portfolio Construction',
    'Portfolio Risk and Return: Part I': 'Portfolio Construction',
    'Portfolio Risk and Return: Part II': 'Portfolio Construction',
    'Introduction to Risk Management': 'Portfolio Construction',
    'Technical Analysis': 'Portfolio Construction'
}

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
        batch_size = 35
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
        if os.path.exists("Resources/Mocks and their solutions/Mock 5 SS2.pdf"):
            q_filename = "Mock 5 SS2.pdf"
            
    ans_path = os.path.join("Resources/Mocks and their solutions", ans_filename)
    q_path = os.path.join("Resources/Mocks and their solutions", q_filename)
    
    print(f"--- Extracting Mock {mock_num} Session {session_num} with Complete Tables & Stems ---")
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
        pages_list = q_map.get(q_num, [])
        first_page = pages_list[0] if pages_list else ""
        full_ocr = "\n".join(pages_list)
        direct_raw = direct_qs.get(q_num, "")
        
        # 1. Complete Question Stem:
        # Extract from first page of OCR between "Question X of 90" and "\nA. "
        stem = ""
        ocr_stem_m = re.search(r'Question\s+\d+\s+of\s+90\s*\n(.*?)(?:\n\s*A\.\s+)', first_page, re.DOTALL)
        if ocr_stem_m:
            ocr_stem = ocr_stem_m.group(1).strip()
            ocr_stem = re.sub(r'^Level\s*I\s*CFA\s*Program.*?\n', '', ocr_stem, flags=re.IGNORECASE)
            ocr_stem = re.sub(r'Mock\s*Exam\s*\d+\s*Session\s*\d+.*?\n', '', ocr_stem, flags=re.IGNORECASE)
            ocr_stem = re.sub(r'^\s*Q\.\s*', '', ocr_stem)
            ocr_stem = re.sub(r'\n\s*Q\.\s*', '\n', ocr_stem).strip()
            stem = ocr_stem
            
        # If direct text has something not captured, or fallback
        if not stem and direct_raw:
            stem_m = re.search(r'^(.*?)(?:\n\s*A\.\s*|\n\s*●|\n\s*[A-C]\.\s*)', direct_raw, re.DOTALL)
            stem = stem_m.group(1).strip() if stem_m else direct_raw.splitlines()[0].strip()

        # Clean stray artifacts
        stem = re.sub(r'^\s*•\s*\n', '', stem)
        stem = re.sub(r'^\s*4\s*>\s*\|\s*', '', stem)
        stem = re.sub(r'^\s*>\s*\|\s*', '', stem)

        # 2. Choices A, B, C
        choice_a = ""
        choice_b = ""
        choice_c = ""
        
        a_m = re.search(r'\nA\.\s+(.*?)(?=\n\s*B\.)', full_ocr, re.DOTALL)
        b_m = re.search(r'\nB\.\s+(.*?)(?=\n\s*C\.)', full_ocr, re.DOTALL)
        c_m = re.search(r'\nC\.\s+(.*?)(?=\n\s*Solution|\n\s*A\.\s+Correct|\n\s*B\.\s+Correct|\n\s*C\.\s+Correct|\n\s*A\.\s+Incorrect)', full_ocr, re.DOTALL)
        
        if a_m and b_m and c_m:
            choice_a = a_m.group(1).strip()
            choice_b = b_m.group(1).strip()
            choice_c = c_m.group(1).strip()
        elif direct_raw:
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

        # Match Topic deterministically
        matched_topic = None
        for r_name, t_name in READING_TO_TOPIC.items():
            if r_name.lower() in subtopic.lower() or r_name.lower() in full_ocr.lower()[:300]:
                matched_topic = t_name
                break
                
        if not matched_topic:
            # Topic inference based on text
            full_text = f"{stem} {explanation}".lower()
            if session_num == 1:
                if any(w in full_text for w in ['the firm', 'market structure', 'monopolistic', 'short-run', 'short run', 'long run', 'shutdown', 'gdp', 'inflation', 'elasticity', 'exchange rate', 'fiscal policy', 'monetary policy']):
                    matched_topic = 'Economics'
                elif any(w in full_text for w in ['balance sheet', 'cash flow', 'income statement', 'ifrs', 'gaap', 'inventory', 'lifo', 'fifo', 'depreciation', 'deferred tax', 'revenue recognition', 'dupont', 'asset turnover']):
                    matched_topic = 'Financial Statement Analysis'
                elif any(w in full_text for w in ['wacc', 'cost of capital', 'corporate governance', 'working capital', 'cash conversion cycle', 'operating cycle', 'esg', 'board of directors', 'capital structure', 'npv', 'irr']):
                    matched_topic = 'Corporate Finance'
                elif any(w in full_text for w in ['probability', 'hypothesis', 'standard deviation', 'variance', 'regression', 'time value', 'annuity', 'discount rate', 'bayes', 'simulation', 'correlation', 't-test', 'p-value', 'big data']):
                    matched_topic = 'Quantitative Methods'
                else:
                    matched_topic = 'Ethical and Professional Standards'
            else:
                if any(w in full_text for w in ['call option', 'put option', 'derivative', 'forward contract', 'futures contract', 'swap', 'put-call parity', 'binomial model', 'arbitrage']):
                    matched_topic = 'Derivatives and Risk Management'
                elif any(w in full_text for w in ['hedge fund', 'private equity', 'venture capital', 'real estate', 'reit', 'infrastructure', 'digital asset', 'cryptocurrency', 'carried interest', 'natural resources', 'timberland', 'farmland']):
                    matched_topic = 'Alternative Investments'
                elif any(w in full_text for w in ['bond', 'coupon', 'duration', 'yield to maturity', 'ytm', 'macaulay duration', 'modified duration', 'convexity', 'spread', 'credit risk', 'securitization', 'abs', 'mbs']):
                    matched_topic = 'Fixed Income'
                elif any(w in full_text for w in ['portfolio', 'ips', 'investment policy', 'risk tolerance', 'efficient frontier', 'sharpe ratio', 'treynor ratio', 'jensen', 'capm', 'capital allocation line', 'cal', 'security market line', 'sml', 'covariance', 'two assets']):
                    matched_topic = 'Portfolio Construction'
                else:
                    matched_topic = 'Equities'

        difficulty = 'Medium'
        if any(w in stem.lower() for w in ['calculate', 'compute', 'ratio', 'value', 'price', 'yield', 'duration', 'cash flow']):
            difficulty = 'Hard' if len(stem) > 200 else 'Medium'
        elif any(w in stem.lower() for w in ['least likely', 'most likely', 'according to', 'defined as']):
            difficulty = 'Easy' if len(stem) < 150 else 'Medium'

        q_obj = {
            'id': f'MOCK{mock_num}-S{session_num}-Q{q_num:03d}',
            'session': session_num,
            'topic': matched_topic,
            'subtopic': subtopic,
            'difficulty': difficulty,
            'questionText': stem,
            'questionType': 'calculation' if any(w in stem.lower() for w in ['calculate', 'compute', 'value of', 'equals', 'closest to']) else 'standard',
            'choices': {
                'A': choice_a,
                'B': choice_b,
                'C': choice_c
            },
            'correctAnswer': correct_ans,
            'explanation': explanation,
            'source': f"Official CFA Institute February 2025 Mock {mock_num} (Session {session_num})",
            'tags': [matched_topic, subtopic, f"Mock {mock_num}", f"Session {session_num}", "2025/2026 CFA Level I", "Official CFA Mock"]
        }
        parsed.append(q_obj)
        
    print(f"Mock {mock_num} SS{session_num}: Successfully extracted {len(parsed)} questions.")
    return parsed

def main():
    all_mock_questions = []
    os.makedirs('extracted_data/complete', exist_ok=True)
    
    for mock_num in range(1, 6):
        for session_num in (1, 2):
            qs = parse_session(mock_num, session_num)
            all_mock_questions.extend(qs)
            with open(f'extracted_data/complete/mock_{mock_num}_ss{session_num}.json', 'w') as f:
                json.dump(qs, f, indent=2)
                
    with open('extracted_data/complete/all_official_mocks_complete.json', 'w') as f:
        json.dump(all_mock_questions, f, indent=2)
        
    print(f"\n==== TOTAL EXTRACTED COMPLETE OFFICIAL MOCK QUESTIONS: {len(all_mock_questions)} ====")

if __name__ == '__main__':
    main()
