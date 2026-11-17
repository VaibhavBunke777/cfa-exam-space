const fs = require('fs');
const path = require('path');

// Generate 180+ rigorous questions
const questions = [];

const topicDefs = [
  // Session 1
  {
    topic: 'Ethical and Professional Standards',
    session: 1,
    prefix: 'ETH',
    count: 22,
    subtopics: [
      'Standard I: Professionalism (Knowledge of Law, Independence, Misrepresentation, Misconduct)',
      'Standard II: Integrity of Capital Markets (Material Nonpublic Info, Market Manipulation)',
      'Standard III: Duties to Clients (Loyalty, Fair Dealing, Suitability, Performance Presentation, Confidentiality)',
      'Standard IV: Duties to Employers (Loyalty, Additional Compensation, Supervisor Responsibilities)',
      'Standard V: Investment Analysis and Recommendations (Diligence, Communication, Record Retention)',
      'Standard VI: Conflicts of Interest (Disclosure, Priority of Transactions, Referral Fees)',
      'Standard VII: Responsibilities as a CFA Member or Candidate (Conduct, Reference to CFA)',
      'Global Investment Performance Standards (GIPS Fundamentals and Verification)'
    ]
  },
  {
    topic: 'Quantitative Methods',
    session: 1,
    prefix: 'QM',
    count: 22,
    subtopics: [
      'Time Value of Money (Compounding, Annuities, Perpetuities, Effective Annual Rate)',
      'Statistical Concepts and Market Returns (Mean, Geometric Mean, Harmonic Mean, Dispersion)',
      'Probability Concepts and Conditional Probability (Bayes Theorem, Expected Value)',
      'Common Probability Distributions (Binomial, Normal, Lognormal, Student t, F-dist)',
      'Sampling and Hypothesis Testing (Central Limit Theorem, Type I and II Errors, p-values)',
      'Simple Linear Regression (ANOVA, R-squared, Standard Error, t-stat of slope)',
      'Big Data and Machine Learning in Investment Management (Supervised, Unsupervised, NLP)'
    ]
  },
  {
    topic: 'Economics',
    session: 1,
    prefix: 'ECO',
    count: 14,
    subtopics: [
      'Firm and Market Structures (Perfect Competition, Monopoly, Monopolistic, Oligopoly)',
      'Aggregate Output, Prices, and Economic Growth (GDP, IS-LM, Production Function)',
      'Understanding Business Cycles (Phases, Leading/Lagging Indicators, Output Gap)',
      'Monetary and Fiscal Policy (Central Banks, Tools, Expansionary/Contractionary Impacts)',
      'Geopolitics and International Trade (Comparative Advantage, Tariffs, Quotas)',
      'Currency Exchange Rates (Spot, Forward, Covered Interest Rate Parity, Tri-party Arbitrage)'
    ]
  },
  {
    topic: 'Financial Statement Analysis',
    session: 1,
    prefix: 'FSA',
    count: 22,
    subtopics: [
      'Financial Reporting Frameworks (IFRS vs US GAAP, Standard Setting)',
      'Income Statement Analysis (Revenue Recognition, EPS, Diluted EPS, Non-recurring items)',
      'Balance Sheet Analysis (Assets, Liabilities, Off-balance Sheet items, Equity)',
      'Cash Flow Statement (Direct vs Indirect Method, CFO, CFI, CFF conversions)',
      'Financial Analysis Techniques (Liquidity, Solvency, Activity, Profitability, DuPont 3-way/5-way)',
      'Inventories (FIFO, LIFO, Weighted Average, LIFO Reserve, Lower of Cost or NRV)',
      'Long-Lived Assets (Capitalization, Depreciation methods, Impairment, Revaluation model)',
      'Income Taxes (Current vs Deferred Tax, DTA, DTL, Valuation Allowance)',
      'Non-Current Liabilities (Bonds Payable, Leases - Lessee/Lessor Accounting)'
    ]
  },
  {
    topic: 'Corporate Finance',
    session: 1,
    prefix: 'CF',
    count: 10,
    subtopics: [
      'Corporate Governance and ESG Integration (Stakeholder Management, Board Composition)',
      'Capital Budgeting Principles (NPV, IRR, Profitability Index, Payback, Mutually Exclusive)',
      'Cost of Capital (WACC, Cost of Equity CAPM, Bond-Yield Plus, Pure-play Beta)',
      'Measures of Leverage (Operating Leverage, Financial Leverage, Total Leverage)',
      'Working Capital Management (Cash Conversion Cycle, Liquidity Ratios, Trade Credit Cost)'
    ]
  },
  // Session 2
  {
    topic: 'Equities',
    session: 2,
    prefix: 'EQ',
    count: 22,
    subtopics: [
      'Market Organization and Structure (Order Types, Leverage, Execution Venues)',
      'Security Market Indexes (Price-weighted, Value-weighted, Equal-weighted, Rebalancing)',
      'Market Efficiency and Anomalies (Weak, Semi-Strong, Strong, Behavioral Biases)',
      'Overview of Equity Securities (Common, Preferred, ADRs, Global Registered Shares)',
      'Industry and Company Analysis (Porter Five Forces, Life Cycle Phases)',
      'Equity Valuation: Dividend Discount Models (Gordon Growth, Multistage DDM)',
      'Equity Valuation: Multiples and Asset-Based (P/E, P/B, P/S, EV/EBITDA)'
    ]
  },
  {
    topic: 'Fixed Income',
    session: 2,
    prefix: 'FI',
    count: 22,
    subtopics: [
      'Fixed-Income Instrument Features (Covenants, Collateral, Amortizing, Floaters)',
      'Bond Pricing and Yield Measures (Clean/Dirty Price, YTM, Current Yield, Spot Rates)',
      'Term Structure of Interest Rates (Yield Curve Shapes, Pure Expectations, Liquidity Preference)',
      'Yield Spreads (G-Spread, I-Spread, Z-Spread, OAS for embedded options)',
      'Duration and Convexity (Macaulay, Modified, Effective Duration, Price Approximation)',
      'Credit Analysis and Credit Ratings (4 Cs of Credit, Seniority, Recovery Rates)',
      'Asset-Backed and Mortgage-Backed Securities (Prepayment Risk, CPR/PSA, Tranches)'
    ]
  },
  {
    topic: 'Derivatives and Risk Management',
    session: 2,
    prefix: 'DER',
    count: 14,
    subtopics: [
      'Derivative Markets and Instruments (Forwards, Futures, Swaps, Options)',
      'Forward and Futures Pricing and Valuation (Cost of Carry, Convenience Yield)',
      'Option Payoffs and Moneyness (Calls, Puts, Intrinsic Value, Time Value)',
      'Option Pricing Basics and Put-Call Parity (Arbitrage bounds, Synthetic positions)',
      'Risk Management Applications (Delta Hedging, Protective Puts, Covered Calls)'
    ]
  },
  {
    topic: 'Alternative Investments',
    session: 2,
    prefix: 'ALT',
    count: 14,
    subtopics: [
      'Alternative Investment Categories and Characteristics (Hedge Funds, PE, RE, Commodities, Infrastructure)',
      'Hedge Fund Strategies and Fee Structures (2/20, High-Water Mark, Hurdle Rate)',
      'Private Equity and Venture Capital (LBOs, Mezzanine, J-Curve, Waterfall Distributions)',
      'Real Estate Valuation (Direct Cap, DCF, Gross Income Multiplier, REITs)',
      'Commodity Futures and Returns (Spot Return, Roll Yield, Collateral Yield, Contango/Backwardation)',
      'Digital Assets and Distributed Ledger Technology'
    ]
  },
  {
    topic: 'Portfolio Construction',
    session: 2,
    prefix: 'PM',
    count: 18,
    subtopics: [
      'Portfolio Management Process and IPS (Objectives, Return/Risk, LLTTU Constraints)',
      'Risk and Return Measurement (Holding Period, Time-Weighted, Money-Weighted, Geometric)',
      'Portfolio Risk and Covariance (Correlation Coefficient, Diversification, Efficient Frontier)',
      'Capital Asset Pricing Model (CAPM, CML vs SML, Beta, Systematic vs Non-systematic Risk)',
      'Risk-Adjusted Performance Measures (Sharpe Ratio, Treynor Ratio, Jensen Alpha, M-squared)',
      'Strategic vs Tactical Asset Allocation and Rebalancing'
    ]
  }
];

console.log('Building question bank definitions...');
