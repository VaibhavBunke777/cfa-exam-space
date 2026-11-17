import json
import re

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

def clean_and_classify():
    with open('extracted_data/all_official_mocks.json') as f:
        questions = json.load(f)

    for q in questions:
        # Match subtopic to canonical mapping
        matched_topic = None
        for r_name, t_name in READING_TO_TOPIC.items():
            if r_name.lower() in q['subtopic'].lower():
                matched_topic = t_name
                break
                
        if matched_topic:
            q['topic'] = matched_topic
        else:
            # Topic inference based on text
            session = q['session']
            full_text = f"{q['questionText']} {q['explanation']}".lower()
            
            if session == 1:
                if any(w in full_text for w in ['standard', 'ethics', 'gips', 'cfa institute', 'misconduct', 'independence', 'fair dealing', 'loyalty', 'confidentiality', 'referral fee']):
                    q['topic'] = 'Ethical and Professional Standards'
                elif any(w in full_text for w in ['balance sheet', 'cash flow', 'income statement', 'ifrs', 'gaap', 'inventory', 'lifo', 'fifo', 'depreciation', 'deferred tax', 'revenue recognition', 'dupont', 'asset turnover', 'operating lease']):
                    q['topic'] = 'Financial Statement Analysis'
                elif any(w in full_text for w in ['monetary policy', 'fiscal policy', 'central bank', 'inflation', 'gdp', 'elasticity', 'exchange rate', 'currency', 'business cycle', 'trade deficit', 'geopolitics']):
                    q['topic'] = 'Economics'
                elif any(w in full_text for w in ['wacc', 'cost of capital', 'corporate governance', 'working capital', 'cash conversion cycle', 'operating cycle', 'esg', 'board of directors', 'capital structure', 'npv', 'irr']):
                    q['topic'] = 'Corporate Finance'
                elif any(w in full_text for w in ['probability', 'hypothesis', 'standard deviation', 'variance', 'regression', 'time value', 'annuity', 'discount rate', 'bayes', 'simulation', 'correlation', 't-test', 'p-value', 'big data']):
                    q['topic'] = 'Quantitative Methods'
                else:
                    q['topic'] = 'Ethical and Professional Standards'
            else:
                if any(w in full_text for w in ['call option', 'put option', 'derivative', 'forward contract', 'futures contract', 'swap', 'put-call parity', 'binomial model', 'arbitrage', 'exercise price', 'strike']):
                    q['topic'] = 'Derivatives and Risk Management'
                elif any(w in full_text for w in ['hedge fund', 'private equity', 'venture capital', 'real estate', 'reit', 'infrastructure', 'digital asset', 'cryptocurrency', 'carried interest', 'natural resources', 'timberland', 'farmland', 'private debt', 'lbo']):
                    q['topic'] = 'Alternative Investments'
                elif any(w in full_text for w in ['bond', 'coupon', 'duration', 'yield to maturity', 'ytm', 'macaulay duration', 'modified duration', 'convexity', 'spread', 'credit risk', 'securitization', 'abs', 'mbs', 'spot rate', 'forward rate']):
                    q['topic'] = 'Fixed Income'
                elif any(w in full_text for w in ['portfolio', 'ips', 'investment policy', 'risk tolerance', 'efficient frontier', 'sharpe ratio', 'treynor ratio', 'jensen', 'capm', 'capital allocation line', 'cal', 'security market line', 'sml', 'behavioral bias', 'loss aversion', 'overconfidence']):
                    q['topic'] = 'Portfolio Construction'
                elif any(w in full_text for w in ['dividend discount', 'gordon growth', 'p/e', 'p/b', 'ev/ebitda', 'market efficiency', 'weak form', 'semi-strong', 'order', 'margin', 'limit order', 'common stock', 'preferred stock', 'industry life cycle', 'porter']):
                    q['topic'] = 'Equities'
                else:
                    q['topic'] = 'Equities'

        # Special Fix for MOCK2-S1-Q028
        if q['id'] == 'MOCK2-S1-Q028':
            q['questionText'] = "An analyst gathers the following information about a company:\n\n• Tax burden: 0.4\n• Interest burden: 0.75\n• Pretax margin: 10.0%\n• Total asset turnover: 1.5\n• Financial leverage: 1.2\n\nROE is closest to:"
            q['topic'] = 'Financial Statement Analysis'
            q['subtopic'] = 'Financial Analysis Techniques'
            q['choices']['A'] = '5.4%.'
            q['choices']['B'] = '6.0%.'
            q['choices']['C'] = '7.2%.'
            q['correctAnswer'] = 'C'

        # Update tags
        q['tags'] = [
            q['topic'],
            q['subtopic'],
            f"Mock {q['id'].split('-')[0].replace('MOCK', '')}",
            f"Session {q['session']}",
            "2025/2026 CFA Level I",
            "Official CFA Mock Question"
        ]

    with open('extracted_data/all_official_mocks_cleaned.json', 'w') as f:
        json.dump(questions, f, indent=2)

    from collections import Counter
    counts = Counter(q['topic'] for q in questions)
    print("--- Updated Topic Distribution across 900 Official Questions ---")
    for t, c in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"  {t:35s}: {c:3d} questions")

if __name__ == '__main__':
    clean_and_classify()
