import { CFATopic } from '../types';

export interface SecretSauceLOS {
  id: string; // e.g. 'QM-01', 'ECON-03', 'FI-10', 'ETH-03'
  number: number; // 1 to 93
  topic: CFATopic;
  chapter: string;
  title: string;
  page: number; // Page in Schweser Secret Sauce 2025 PDF
  aliases: string[];
}

export const SECRET_SAUCE_LOS_LIST: SecretSauceLOS[] = [
  // ==========================================
  // CHAPTER 1: QUANTITATIVE METHODS (11 LESSONS)
  // ==========================================
  {
    id: 'QM-01',
    number: 1,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Rates and Returns',
    page: 6,
    aliases: ['rates and returns', 'rates and return', 'holding period return', 'money-weighted', 'time-weighted', 'annualized return', 'effective annual rate', 'compounding frequency', 'continuously compounded return', 'bank discount yield']
  },
  {
    id: 'QM-02',
    number: 2,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Time Value of Money in Finance',
    page: 8,
    aliases: ['time value of money in finance', 'time value of money', 'tvm in finance', 'tvm', 'present value', 'future value', 'annuity', 'perpetuity', 'ordinary annuity', 'annuity due', 'mortgage payment', 'cash flow additivity']
  },
  {
    id: 'QM-03',
    number: 3,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Statistical Measures of Asset Returns',
    page: 10,
    aliases: ['statistical measures of asset returns', 'statistical measures', 'mean', 'variance', 'standard deviation', 'skewness', 'kurtosis', 'dispersion', 'chebyshev', 'geometric mean', 'harmonic mean', 'coefficient of variation', 'excess kurtosis']
  },
  {
    id: 'QM-04',
    number: 4,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Probability Trees and Conditional Expectations',
    page: 13,
    aliases: ['probability trees and conditional expectations', 'probability trees', 'bayes', "bayes' formula", 'conditional expectation', 'total probability', 'expected value', 'multiplication rule', 'addition rule', 'conditional probability']
  },
  {
    id: 'QM-05',
    number: 5,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Portfolio Mathematics',
    page: 14,
    aliases: ['portfolio mathematics', 'covariance', 'correlation', 'two-asset portfolio', 'portfolio variance', 'portfolio standard deviation', 'diversification benefit', 'joint probability']
  },
  {
    id: 'QM-06',
    number: 6,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Simulation Methods',
    page: 14,
    aliases: ['simulation methods', 'monte carlo', 'monte carlo simulation', 'historical simulation', 'resampling', 'bootstrap', 'continuous distributions']
  },
  {
    id: 'QM-07',
    number: 7,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Estimation and Inference',
    page: 15,
    aliases: ['estimation and inference', 'central limit theorem', 'standard error', 'confidence interval', 't-distribution', 'sampling error', 'point estimate', 'degrees of freedom', 'student t']
  },
  {
    id: 'QM-08',
    number: 8,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Hypothesis Testing',
    page: 17,
    aliases: ['hypothesis testing', 'null hypothesis', 'alternative hypothesis', 'type i error', 'type ii error', 'p-value', 'power of a test', 'level of significance', 'critical value', 'one-tailed test', 'two-tailed test']
  },
  {
    id: 'QM-09',
    number: 9,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Parametric and Non-Parametric Tests of Independence',
    page: 18,
    aliases: ['parametric and non-parametric tests of independence', 'parametric and non-parametric', 'tests of independence', 'chi-square', 'spearman', 'contingency table', 'rank correlation', 'spearman rank']
  },
  {
    id: 'QM-10',
    number: 10,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Simple Linear Regression',
    page: 19,
    aliases: ['simple linear regression', 'r-squared', 'anova', 'slope coefficient', 'intercept', 'standard error of estimate', 'f-statistic', 'homoskedasticity', 'sum of squared errors', 'coefficient of determination']
  },
  {
    id: 'QM-11',
    number: 11,
    topic: 'Quantitative Methods',
    chapter: 'Chapter 1: Quantitative Methods',
    title: 'Big Data Techniques',
    page: 22,
    aliases: ['big data techniques', 'introduction to big data techniques', 'big data', 'machine learning', 'supervised', 'unsupervised', 'nlp', 'natural language processing', 'neural networks', 'deep learning', 'structured vs unstructured data']
  },

  // ==========================================
  // CHAPTER 2: ECONOMICS (8 LESSONS)
  // ==========================================
  {
    id: 'ECON-01',
    number: 12,
    topic: 'Economics',
    chapter: 'Chapter 2: Economics',
    title: 'Firms and Market Structures',
    page: 24,
    aliases: ['firms and market structures', 'the firm and market structures', 'perfect competition', 'monopolistic competition', 'oligopoly', 'monopoly', 'elasticity', 'price elasticity', 'marginal revenue', 'marginal cost', 'shutdown point', 'kinked demand', 'nash equilibrium']
  },
  {
    id: 'ECON-02',
    number: 13,
    topic: 'Economics',
    chapter: 'Chapter 2: Economics',
    title: 'Understanding Business Cycles',
    page: 28,
    aliases: ['understanding business cycles', 'business cycles', 'recession', 'trough', 'expansion', 'peak', 'unemployment', 'inflation', 'cpi', 'gdp deflator', 'leading indicators', 'coincident indicators', 'lagging indicators', 'cyclical unemployment']
  },
  {
    id: 'ECON-03',
    number: 14,
    topic: 'Economics',
    chapter: 'Chapter 2: Economics',
    title: 'Fiscal Policy',
    page: 29,
    aliases: ['fiscal policy', 'government spending', 'taxes', 'budget deficit', 'ricardian equivalence', 'crowding out', 'fiscal multiplier', 'structural deficit', 'automatic stabilizers', 'national debt']
  },
  {
    id: 'ECON-04',
    number: 15,
    topic: 'Economics',
    chapter: 'Chapter 2: Economics',
    title: 'Monetary Policy',
    page: 31,
    aliases: ['monetary policy', 'central bank', 'policy rate', 'interest rate target', 'money supply', 'reserve requirements', 'open market operations', 'transmission mechanism', 'inflation targeting', 'neutral rate']
  },
  {
    id: 'ECON-05',
    number: 16,
    topic: 'Economics',
    chapter: 'Chapter 2: Economics',
    title: 'Introduction to Geopolitics',
    page: 32,
    aliases: ['introduction to geopolitics', 'geopolitics', 'national interests', 'geopolitical risk', 'sanctions', 'trade barriers', 'globalization', 'nationalism', 'multilateralism']
  },
  {
    id: 'ECON-06',
    number: 17,
    topic: 'Economics',
    chapter: 'Chapter 2: Economics',
    title: 'International Trade',
    page: 34,
    aliases: ['international trade', 'comparative advantage', 'absolute advantage', 'heckscher-ohlin', 'tariffs', 'quotas', 'balance of payments', 'current account', 'capital account', 'trade deficit']
  },
  {
    id: 'ECON-07',
    number: 18,
    topic: 'Economics',
    chapter: 'Chapter 2: Economics',
    title: 'Capital Flows and the FX Market',
    page: 36,
    aliases: ['capital flows and the fx market', 'foreign exchange market', 'spot rate', 'forward rate', 'nominal exchange rate', 'real exchange rate', 'appreciation', 'depreciation', 'fx regime', 'fixed exchange rate', 'floating exchange rate']
  },
  {
    id: 'ECON-08',
    number: 19,
    topic: 'Economics',
    chapter: 'Chapter 2: Economics',
    title: 'Exchange Rate Calculations',
    page: 38,
    aliases: ['exchange rate calculations', 'cross rate', 'triangular arbitrage', 'covered interest parity', 'uncovered interest parity', 'forward premium', 'forward discount', 'bid-ask spread in fx', 'cirp', 'uip']
  },

  // ==========================================
  // CHAPTER 3: CORPORATE ISSUERS (7 LESSONS)
  // ==========================================
  {
    id: 'CI-01',
    number: 20,
    topic: 'Corporate Finance',
    chapter: 'Chapter 3: Corporate Issuers',
    title: 'Organizational Forms, Corporate Issuer Features, and Ownership',
    page: 40,
    aliases: ['organizational forms, corporate issuer features, and ownership', 'organizational forms', 'corporate issuer features', 'corporate ownership', 'sole proprietorship', 'partnership', 'corporation', 'limited liability', 'public vs private']
  },
  {
    id: 'CI-02',
    number: 21,
    topic: 'Corporate Finance',
    chapter: 'Chapter 3: Corporate Issuers',
    title: 'Investors and Other Stakeholders',
    page: 41,
    aliases: ['investors and other stakeholders', 'stakeholder groups', 'shareholders', 'creditors', 'managers', 'board of directors', 'stakeholder management', 'employees', 'customers', 'suppliers']
  },
  {
    id: 'CI-03',
    number: 22,
    topic: 'Corporate Finance',
    chapter: 'Chapter 3: Corporate Issuers',
    title: 'Corporate Governance: Conflicts, Mechanisms, Risks, and Benefits',
    page: 43,
    aliases: ['corporate governance: conflicts, mechanisms, risks, and benefits', 'corporate governance', 'agency conflict', 'principal-agent', 'board committees', 'audit committee', 'remuneration', 'esg', 'shareholder voting', 'proxy contest']
  },
  {
    id: 'CI-04',
    number: 23,
    topic: 'Corporate Finance',
    chapter: 'Chapter 3: Corporate Issuers',
    title: 'Working Capital and Liquidity',
    page: 45,
    aliases: ['working capital and liquidity', 'working capital', 'corporate financial analysis and liquidity', 'cash conversion cycle', 'operating cycle', 'cash management', 'inventory management', 'accounts receivable', 'current ratio', 'quick ratio', 'short-term funding']
  },
  {
    id: 'CI-05',
    number: 24,
    topic: 'Corporate Finance',
    chapter: 'Chapter 3: Corporate Issuers',
    title: 'Capital Allocation',
    page: 46,
    aliases: ['capital allocation', 'capital investments and capital allocation', 'capital budgeting', 'npv', 'irr', 'net present value', 'internal rate of return', 'payback period', 'profitability index', 'wacc', 'marginal cost of capital', 'hurdle rate']
  },
  {
    id: 'CI-06',
    number: 25,
    topic: 'Corporate Finance',
    chapter: 'Chapter 3: Corporate Issuers',
    title: 'Capital Structure',
    page: 49,
    aliases: ['capital structure', 'mm proposition', 'modigliani-miller', 'pecking order', 'financial distress', 'optimal capital structure', 'cost of debt', 'cost of equity', 'financial leverage', 'operating leverage', 'business risk']
  },
  {
    id: 'CI-07',
    number: 26,
    topic: 'Corporate Finance',
    chapter: 'Chapter 3: Corporate Issuers',
    title: 'Business Models',
    page: 53,
    aliases: ['business models', 'revenue model', 'cost structure', 'pricing models', 'value proposition', 'network effects', 'subscription model', 'crowdsourcing', 'freemium', 'channel partners']
  },

  // ==========================================
  // CHAPTER 4: FINANCIAL STATEMENT ANALYSIS (12 LESSONS)
  // ==========================================
  {
    id: 'FSA-01',
    number: 27,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Introduction to Financial Statement Analysis',
    page: 54,
    aliases: ['introduction to financial statement analysis', 'financial reporting framework', 'ifrs', 'us gaap', 'audit opinions', 'unqualified opinion', 'qualified opinion', 'adverse opinion', 'notes to financial statements', 'mda', 'management discussion and analysis']
  },
  {
    id: 'FSA-02',
    number: 28,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Analyzing Income Statements',
    page: 57,
    aliases: ['analyzing income statements', 'revenue recognition', 'matching principle', 'eps', 'basic eps', 'diluted eps', 'gross profit', 'operating income', 'ebit', 'ebitda', 'non-recurring items', 'restructuring', 'comprehensive income', 'other comprehensive income']
  },
  {
    id: 'FSA-03',
    number: 29,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Analyzing Balance Sheets',
    page: 62,
    aliases: ['analyzing balance sheets', 'current assets', 'current liabilities', 'retained earnings', 'intangible assets', 'goodwill', 'shareholders equity', 'treasury stock', 'marketable securities', 'fair value hierarchy', 'working capital']
  },
  {
    id: 'FSA-04',
    number: 30,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Analyzing Statements of Cash Flows I',
    page: 65,
    aliases: ['analyzing statements of cash flows i', 'statements of cash flows', 'cash flow statement', 'cfo', 'cfi', 'cff', 'cash flow from operations', 'cash flow from investing', 'cash flow from financing', 'direct method', 'indirect method']
  },
  {
    id: 'FSA-05',
    number: 31,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Analyzing Statements of Cash Flows II',
    page: 67,
    aliases: ['analyzing statements of cash flows ii', 'free cash flow', 'fcff', 'fcfe', 'free cash flow to firm', 'free cash flow to equity', 'cash flow ratios', 'cash flow adequacy', 'reinvestment ratio']
  },
  {
    id: 'FSA-06',
    number: 32,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Analysis of Inventories',
    page: 69,
    aliases: ['analysis of inventories', 'inventories', 'fifo', 'lifo', 'weighted average cost', 'lower of cost or net realizable value', 'nrv', 'inventory write-down', 'lifo reserve', 'lifo liquidation', 'inventory turnover']
  },
  {
    id: 'FSA-07',
    number: 33,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Analysis of Long-Term Assets',
    page: 71,
    aliases: ['analysis of long-term assets', 'long-term assets', 'capitalization vs expensing', 'depreciation', 'straight-line', 'accelerated depreciation', 'impairment', 'revaluation model', 'derecognition', 'carrying value', 'amortization of intangibles']
  },
  {
    id: 'FSA-08',
    number: 34,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Analysis of Long-Term Liabilities and Equity',
    page: 73,
    aliases: ['analysis of long-term liabilities and equity', 'analysis of long-term liabilities', 'bonds payable', 'effective interest rate method', 'amortization of bond premium', 'bond discount', 'leases', 'finance lease', 'operating lease', 'pensions', 'debt covenants']
  },
  {
    id: 'FSA-09',
    number: 35,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Analysis of Income Taxes',
    page: 76,
    aliases: ['analysis of income taxes', 'income taxes', 'deferred tax asset', 'dta', 'deferred tax liability', 'dtl', 'temporary differences', 'permanent differences', 'valuation allowance', 'effective tax rate', 'statutory tax rate']
  },
  {
    id: 'FSA-10',
    number: 36,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Financial Reporting Quality',
    page: 77,
    aliases: ['financial reporting quality', 'earnings quality', 'accruals', 'accounting warning signs', 'conservative accounting', 'aggressive accounting', 'beneish m-score', 'cookie jar reserves', 'channel stuffing', 'non-gaap measures']
  },
  {
    id: 'FSA-11',
    number: 37,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Financial Analysis Techniques',
    page: 83,
    aliases: ['financial analysis techniques', 'dupont analysis', 'dupont', 'activity ratios', 'liquidity ratios', 'solvency ratios', 'profitability ratios', 'common-size statements', 'interest coverage', 'debt to equity', 'asset turnover', 'inventory turnover']
  },
  {
    id: 'FSA-12',
    number: 38,
    topic: 'Financial Statement Analysis',
    chapter: 'Chapter 4: Financial Statement Analysis',
    title: 'Introduction to Financial Statement Modeling',
    page: 87,
    aliases: ['introduction to financial statement modeling', 'financial statement modeling', 'revenue forecasting', 'cost forecasting', 'capex forecasting', 'scenario analysis', 'sensitivity analysis', 'pro forma statements']
  },

  // ==========================================
  // CHAPTER 5: EQUITIES (8 LESSONS)
  // ==========================================
  {
    id: 'EQ-01',
    number: 39,
    topic: 'Equities',
    chapter: 'Chapter 5: Equity Investments',
    title: 'Market Organization and Structure',
    page: 89,
    aliases: ['market organization and structure', 'order types', 'limit order', 'market order', 'stop order', 'margin call', 'short sale', 'financial intermediaries', 'primary market', 'secondary market', 'order-driven', 'quote-driven', 'leverage ratio']
  },
  {
    id: 'EQ-02',
    number: 40,
    topic: 'Equities',
    chapter: 'Chapter 5: Equity Investments',
    title: 'Security Indexes',
    page: 94,
    aliases: ['security indexes', 'index weighting', 'price-weighted', 'value-weighted', 'equal-weighted', 'market-cap weighted', 'rebalancing', 'reconstitution', 'index construction', 'float-adjusted']
  },
  {
    id: 'EQ-03',
    number: 41,
    topic: 'Equities',
    chapter: 'Chapter 5: Equity Investments',
    title: 'Market Efficiency',
    page: 97,
    aliases: ['market efficiency', 'efficient market hypothesis', 'emh', 'weak-form', 'semi-strong form', 'strong-form', 'market anomalies', 'calendar anomalies', 'value anomaly', 'size effect', 'fundamental anomaly']
  },
  {
    id: 'EQ-04',
    number: 42,
    topic: 'Equities',
    chapter: 'Chapter 5: Equity Investments',
    title: 'Overview of Equity Securities',
    page: 99,
    aliases: ['overview of equity securities', 'common shares', 'preference shares', 'preferred stock', 'participating preference', 'adr', 'american depository receipts', 'global depository receipts', 'book value of equity', 'voting rights']
  },
  {
    id: 'EQ-05',
    number: 43,
    topic: 'Equities',
    chapter: 'Chapter 5: Equity Investments',
    title: 'Company Analysis: Past and Present',
    page: 101,
    aliases: ['company analysis: past and present', 'company past performance', 'roe decomposition', 'return on equity', 'peer comparison', 'competitive position', 'operating performance']
  },
  {
    id: 'EQ-06',
    number: 44,
    topic: 'Equities',
    chapter: 'Chapter 5: Equity Investments',
    title: 'Industry and Competitive Analysis',
    page: 103,
    aliases: ['industry and competitive analysis', 'porter five forces', 'industry life cycle', 'embryonic', 'growth', 'shakeout', 'mature', 'declining', 'barriers to entry', 'market concentration', 'herfindahl', 'hhi']
  },
  {
    id: 'EQ-07',
    number: 45,
    topic: 'Equities',
    chapter: 'Chapter 5: Equity Investments',
    title: 'Company Analysis: Forecasting',
    page: 106,
    aliases: ['company analysis: forecasting', 'revenue projection', 'cogs forecast', 'capex projection', 'forecast horizon', 'top-down forecasting', 'bottom-up forecasting']
  },
  {
    id: 'EQ-08',
    number: 46,
    topic: 'Equities',
    chapter: 'Chapter 5: Equity Investments',
    title: 'Equity Valuation: Concepts and Basic Tools',
    page: 109,
    aliases: ['equity valuation: concepts and basic tools', 'equity valuation', 'ddm', 'dividend discount model', 'gordon growth model', 'justified p/e', 'p/e ratio', 'p/b ratio', 'p/s ratio', 'ev/ebitda', 'enterprise value', 'asset-based valuation', 'terminal value']
  },

  // ==========================================
  // CHAPTER 6: FIXED INCOME (19 LESSONS)
  // ==========================================
  {
    id: 'FI-01',
    number: 47,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Fixed-Income Instrument Features',
    page: 117,
    aliases: ['fixed-income instrument features', 'coupon', 'par value', 'maturity', 'bond indenture', 'affirmative covenants', 'negative covenants', 'bearer bond', 'registered bond', 'trustee']
  },
  {
    id: 'FI-02',
    number: 48,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Fixed-Income Cash Flows and Types',
    page: 118,
    aliases: ['fixed-income cash flows and types', 'cash flows and types', 'plain vanilla', 'zero-coupon bond', 'floating-rate notes', 'frn', 'step-up notes', 'index-linked bonds', 'tips', 'deferred coupon', 'amortizing bond', 'bullet bond']
  },
  {
    id: 'FI-03',
    number: 49,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Fixed-Income Issuance and Trading',
    page: 120,
    aliases: ['fixed-income issuance and trading', 'primary bond market', 'secondary bond market', 'public offering', 'private placement', 'underwriting', 'dealer market', 'clearing system', 'settlement', 'sovereign issuance']
  },
  {
    id: 'FI-04',
    number: 50,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Fixed-Income Markets for Corporate Issuers',
    page: 123,
    aliases: ['fixed-income markets for corporate issuers', 'corporate bonds', 'commercial paper', 'medium-term notes', 'mtn', 'bank debt', 'syndicated loan', 'bridge financing', 'corporate debt']
  },
  {
    id: 'FI-05',
    number: 51,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Fixed-Income Markets for Government Issuers',
    page: 126,
    aliases: ['fixed-income markets for government issuers', 'sovereign bonds', 't-bills', 't-notes', 't-bonds', 'non-sovereign government bonds', 'quasi-government bonds', 'supranational bonds', 'municipal bonds']
  },
  {
    id: 'FI-06',
    number: 52,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Fixed-Income Bond Valuation: Prices and Yields',
    page: 127,
    aliases: ['fixed-income bond valuation: prices and yields', 'bond valuation: prices and yields', 'ytm', 'yield to maturity', 'price-yield relationship', 'flat price', 'clean price', 'dirty price', 'full price', 'accrued interest', 'matrix pricing', 'semiannual bond basis']
  },
  {
    id: 'FI-07',
    number: 53,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Yield and Spread Measures for Fixed-Rate Bonds',
    page: 129,
    aliases: ['yield and spread measures for fixed-rate bonds', 'yield and spread measures for fixed-rate', 'effective annual yield', 'current yield', 'g-spread', 'i-spread', 'z-spread', 'zero-volatility spread', 'option-adjusted spread', 'oas']
  },
  {
    id: 'FI-08',
    number: 54,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Yield and Spread Measures for Floating-Rate Instruments',
    page: 130,
    aliases: ['yield and spread measures for floating-rate instruments', 'floating-rate instruments', 'quoted margin', 'discount margin', 'reference rate', 'frn valuation', 'index margin']
  },
  {
    id: 'FI-09',
    number: 55,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'The Term Structure of Interest Rates: Spot, Par, and Forward Curves',
    page: 130,
    aliases: ['the term structure of interest rates: spot, par, and forward curves', 'term structure', 'spot curve', 'spot rate', 'par curve', 'par yield', 'forward curve', 'forward rate', 'yield curve', 'implied forward rate']
  },
  {
    id: 'FI-10',
    number: 56,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Interest Rate Risk and Return',
    page: 132,
    aliases: ['interest rate risk and return', 'horizon yield', 'reinvestment risk', 'price risk', 'duration gap', 'investment horizon', 'coupon reinvestment']
  },
  {
    id: 'FI-11',
    number: 57,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Yield-Based Bond Duration Measures and Properties',
    page: 133,
    aliases: ['yield-based bond duration measures and properties', 'bond duration measures', 'macaulay duration', 'modified duration', 'approximate duration', 'effective duration', 'money duration', 'pvbp', 'dv01', 'annmoddur']
  },
  {
    id: 'FI-12',
    number: 58,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Yield-Based Bond Convexity and Properties',
    page: 134,
    aliases: ['yield-based bond convexity and properties', 'bond convexity', 'convexity adjustment', 'approximate convexity', 'effective convexity', 'positive convexity', 'negative convexity']
  },
  {
    id: 'FI-13',
    number: 59,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Curve-Based and Empirical Fixed-Income Risk Measures',
    page: 134,
    aliases: ['curve-based and empirical fixed-income risk measures', 'curve-based', 'key rate duration', 'empirical duration', 'non-parallel shift', 'flattening', 'steepening', 'shaping risk']
  },
  {
    id: 'FI-14',
    number: 60,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Credit Risk',
    page: 135,
    aliases: ['credit risk', 'default probability', 'expected loss', 'loss given default', 'lgd', 'recovery rate', 'credit rating', 'seniority ranking', 'cross-default', 'pari passu', 'credit migration']
  },
  {
    id: 'FI-15',
    number: 61,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Credit Analysis for Government Issuers',
    page: 139,
    aliases: ['credit analysis for government issuers', 'sovereign credit analysis', 'sovereign credit rating', 'debt-to-gdp', 'monetary stability', 'foreign reserve', 'political risk in sovereigns']
  },
  {
    id: 'FI-16',
    number: 62,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Credit Analysis for Corporate Issuers',
    page: 140,
    aliases: ['credit analysis for corporate issuers', '4 cs of credit', 'capacity', 'collateral', 'covenants', 'character', 'debt-to-ebitda', 'ffo', 'interest coverage ratio', 'business profile']
  },
  {
    id: 'FI-17',
    number: 63,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Introduction to Asset-Backed Securities (Securitization)',
    page: 142,
    aliases: ['introduction to asset-backed securities (securitization)', 'fixed-income securitization', 'securitization', 'spv', 'special purpose vehicle', 'originator', 'servicer', 'credit tranching', 'time tranching', 'bankruptcy remote']
  },
  {
    id: 'FI-18',
    number: 64,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Asset-Backed Security (ABS) Instrument and Tranche Features',
    page: 143,
    aliases: ['asset-backed security (abs) instrument and tranche features', 'asset-backed security (abs) instrument and market features', 'auto loan abs', 'credit card abs', 'external credit enhancement', 'internal credit enhancement', 'overcollateralization', 'excess spread', 'subordination']
  },
  {
    id: 'FI-19',
    number: 65,
    topic: 'Fixed Income',
    chapter: 'Chapter 6: Fixed Income',
    title: 'Mortgage-Backed Security (MBS) Instrument and Tranche Features',
    page: 145,
    aliases: ['mortgage-backed security (mbs) instrument and tranche features', 'mortgage-backed security (mbs) instrument and market features', 'rmbs', 'cmbs', 'prepayment risk', 'contraction risk', 'extension risk', 'cpr', 'psa', 'cmo', 'sequential pay', 'pac', 'planned amortization class', 'support tranche']
  },

  // ==========================================
  // CHAPTER 7: DERIVATIVES (10 LESSONS)
  // ==========================================
  {
    id: 'DER-01',
    number: 66,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Derivative Instrument and Market Features',
    page: 149,
    aliases: ['derivative instrument and market features', 'derivative instrument and derivative market features', 'otc derivatives', 'exchange-traded derivatives', 'clearinghouse', 'counterparty risk', 'standardized contracts']
  },
  {
    id: 'DER-02',
    number: 67,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Forward Commitment and Contingent Claim Features and Instruments',
    page: 150,
    aliases: ['forward commitment and contingent claim features and instruments', 'forward commitment', 'contingent claim', 'forward', 'futures', 'swap', 'call option', 'put option', 'credit default swap', 'option premium']
  },
  {
    id: 'DER-03',
    number: 68,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Derivative Benefits, Risks, and Synthetic Positions',
    page: 154,
    aliases: ['derivative benefits, risks, and synthetic positions', 'derivative benefits, risks, and issuer and investor uses', 'synthetic long', 'synthetic short', 'leverage in derivatives', 'risk management with derivatives', 'operational advantages']
  },
  {
    id: 'DER-04',
    number: 69,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Arbitrage, Replication, and the Cost of Carry in Pricing Derivatives',
    page: 155,
    aliases: ['arbitrage, replication, and the cost of carry in pricing derivatives', 'arbitrage', 'law of one price', 'replication', 'cost of carry', 'financing cost', 'convenience yield', 'storage cost', 'no-arbitrage pricing']
  },
  {
    id: 'DER-05',
    number: 70,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Pricing and Valuation of Forward Contracts',
    page: 156,
    aliases: ['pricing and valuation of forward contracts', 'forward price', 'forward value', 'forward rate agreement', 'fra', 'underlying asset with income', 'value at initiation', 'value at expiration']
  },
  {
    id: 'DER-06',
    number: 71,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Pricing and Valuation of Futures Contracts',
    page: 157,
    aliases: ['pricing and valuation of futures contracts', 'futures price', 'initial margin', 'maintenance margin', 'margin call in futures', 'mark to market', 'futures settlement', 'basis in futures']
  },
  {
    id: 'DER-07',
    number: 72,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Pricing and Valuation of Interest Rate and Other Swaps',
    page: 158,
    aliases: ['pricing and valuation of interest rate and other swaps', 'pricing and valuation of interest rates and other swaps', 'swap rate', 'interest rate swap', 'fixed rate payer', 'floating rate payer', 'swap valuation', 'netting']
  },
  {
    id: 'DER-08',
    number: 73,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Pricing and Valuation of Options',
    page: 158,
    aliases: ['pricing and valuation of options', 'intrinsic value of option', 'time value of option', 'in-the-money', 'at-the-money', 'out-of-the-money', 'moneyness', 'option payoff', 'american vs european options']
  },
  {
    id: 'DER-09',
    number: 74,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Option Replication Using Put-Call Parity',
    page: 160,
    aliases: ['option replication using put-call parity', 'put-call parity', 'fiduciary call', 'protective put', 'put-call-forward parity', 'synthetic call', 'synthetic put', 'put-call parity formula']
  },
  {
    id: 'DER-10',
    number: 75,
    topic: 'Derivatives and Risk Management',
    chapter: 'Chapter 7: Derivatives',
    title: 'Valuing a Derivative Using a One-Period Binomial Model',
    page: 161,
    aliases: ['valuing a derivative using a one-period binomial model', 'one-period binomial model', 'binomial model', 'binomial valuation', 'risk-neutral probability', 'up factor', 'down factor', 'hedge ratio', 'delta']
  },

  // ==========================================
  // CHAPTER 8: ALTERNATIVE INVESTMENTS (7 LESSONS)
  // ==========================================
  {
    id: 'ALT-01',
    number: 76,
    topic: 'Alternative Investments',
    chapter: 'Chapter 8: Alternative Investments',
    title: 'Alternative Investment Features and Methods of Investment',
    page: 163,
    aliases: ['alternative investment features and methods of investment', 'alternative investment features, methods, and structures', 'alternative investment features', 'direct investment', 'co-investment', 'fund investing', 'due diligence', 'illiquidity premium', 'partnership structure']
  },
  {
    id: 'ALT-02',
    number: 77,
    topic: 'Alternative Investments',
    chapter: 'Chapter 8: Alternative Investments',
    title: 'Alternative Investment Performance and Returns',
    page: 165,
    aliases: ['alternative investment performance and returns', 'irr', 'moic', 'nav', 'net asset value', 'hurdle rate', 'high-water mark', 'carried interest', 'management fee', 'clawback', 'catch-up clause']
  },
  {
    id: 'ALT-03',
    number: 78,
    topic: 'Alternative Investments',
    chapter: 'Chapter 8: Alternative Investments',
    title: 'Investments in Private Capital: Equity and Debt',
    page: 168,
    aliases: ['investments in private capital: equity and debt', 'private capital', 'private equity', 'venture capital', 'lbo', 'leveraged buyout', 'private debt', 'mezzanine financing', 'distressed debt', 'dry powder']
  },
  {
    id: 'ALT-04',
    number: 79,
    topic: 'Alternative Investments',
    chapter: 'Chapter 8: Alternative Investments',
    title: 'Real Estate and Infrastructure',
    page: 169,
    aliases: ['real estate and infrastructure', 'real estate', 'infrastructure', 'reit', 'cap rate', 'capitalization rate', 'direct real estate', 'greenfield', 'brownfield', 'core infrastructure', 'net operating income']
  },
  {
    id: 'ALT-05',
    number: 80,
    topic: 'Alternative Investments',
    chapter: 'Chapter 8: Alternative Investments',
    title: 'Natural Resources',
    page: 171,
    aliases: ['natural resources', 'commodities', 'commodity futures', 'timberland', 'farmland', 'contango', 'backwardation', 'roll yield', 'collateral yield', 'convenience yield in commodities']
  },
  {
    id: 'ALT-06',
    number: 81,
    topic: 'Alternative Investments',
    chapter: 'Chapter 8: Alternative Investments',
    title: 'Hedge Funds',
    page: 172,
    aliases: ['hedge funds', 'long/short equity', 'market neutral', 'event-driven', 'merger arbitrage', 'macro strategy', 'distressed securities', 'fund of funds', 'lockup period']
  },
  {
    id: 'ALT-07',
    number: 82,
    topic: 'Alternative Investments',
    chapter: 'Chapter 8: Alternative Investments',
    title: 'Introduction to Digital Assets',
    page: 174,
    aliases: ['introduction to digital assets', 'digital assets', 'cryptocurrency', 'bitcoin', 'blockchain', 'consensus mechanism', 'proof of work', 'proof of stake', 'smart contracts', 'defi', 'stablecoins']
  },

  // ==========================================
  // CHAPTER 9: PORTFOLIO CONSTRUCTION (6 LESSONS)
  // ==========================================
  {
    id: 'PM-01',
    number: 83,
    topic: 'Portfolio Construction',
    chapter: 'Chapter 9: Portfolio Construction',
    title: 'Portfolio Risk and Return: Part I',
    page: 179,
    aliases: ['portfolio risk and return: part i', 'portfolio risk and return: part 1', 'indifference curves', 'risk aversion', 'risk seeking', 'utility function', 'capital allocation line', 'cal', 'efficient frontier', 'two-asset diversification']
  },
  {
    id: 'PM-02',
    number: 84,
    topic: 'Portfolio Construction',
    chapter: 'Chapter 9: Portfolio Construction',
    title: 'Portfolio Risk and Return: Part II',
    page: 184,
    aliases: ['portfolio risk and return: part ii', 'portfolio risk and return: part 2', 'capm', 'capital asset pricing model', 'beta', 'security market line', 'sml', 'systematic risk', 'unsystematic risk', 'sharpe ratio', 'treynor ratio', 'jensen alpha', 'm-squared']
  },
  {
    id: 'PM-03',
    number: 85,
    topic: 'Portfolio Construction',
    chapter: 'Chapter 9: Portfolio Construction',
    title: 'Portfolio Management: An Overview',
    page: 190,
    aliases: ['portfolio management: an overview', 'defined benefit pension', 'defined contribution', 'endowments', 'foundations', 'life insurance', 'banks', 'sovereign wealth funds', 'pooled investment vehicles', 'mutual funds']
  },
  {
    id: 'PM-04',
    number: 86,
    topic: 'Portfolio Construction',
    chapter: 'Chapter 9: Portfolio Construction',
    title: 'Basics of Portfolio Planning and Construction',
    page: 193,
    aliases: ['basics of portfolio planning and construction', 'ips', 'investment policy statement', 'investment objectives', 'return objective', 'risk objective', 'investment constraints', 'strategic asset allocation', 'tactical asset allocation', 'rebalancing policy']
  },
  {
    id: 'PM-05',
    number: 87,
    topic: 'Portfolio Construction',
    chapter: 'Chapter 9: Portfolio Construction',
    title: 'Behavioral Biases of Individuals',
    page: 195,
    aliases: ['behavioral biases of individuals', 'behavioral biases', 'cognitive errors', 'emotional biases', 'overconfidence bias', 'loss aversion', 'anchoring', 'mental accounting', 'framing', 'availability bias', 'herding', 'confirmation bias']
  },
  {
    id: 'PM-06',
    number: 88,
    topic: 'Portfolio Construction',
    chapter: 'Chapter 9: Portfolio Construction',
    title: 'Introduction to Risk Management',
    page: 197,
    aliases: ['introduction to risk management', 'risk management framework', 'risk tolerance', 'risk budgeting', 'var', 'value at risk', 'financial risk', 'non-financial risk', 'risk mitigation', 'enterprise risk management']
  },

  // ==========================================
  // CHAPTER 10: ETHICAL AND PROFESSIONAL STANDARDS (5 LESSONS)
  // ==========================================
  {
    id: 'ETH-01',
    number: 89,
    topic: 'Ethical and Professional Standards',
    chapter: 'Chapter 10: Ethical and Professional Standards',
    title: 'Ethics and Trust in the Investment Profession',
    page: 201,
    aliases: ['ethics and trust in the investment profession', 'ethics and trust', 'code of ethics vs legal', 'ethical framework', 'trust in investment', 'ethical dilemmas', 'situational influences']
  },
  {
    id: 'ETH-02',
    number: 90,
    topic: 'Ethical and Professional Standards',
    chapter: 'Chapter 10: Ethical and Professional Standards',
    title: 'Code of Ethics and Standards of Professional Conduct',
    page: 203,
    aliases: ['code of ethics and standards of professional conduct', 'code of ethics and standards', 'six components of code of ethics', 'standards structure', 'professional conduct', 'cfa institute code']
  },
  {
    id: 'ETH-03',
    number: 91,
    topic: 'Ethical and Professional Standards',
    chapter: 'Chapter 10: Ethical and Professional Standards',
    title: 'Guidance for Standards I–VII',
    page: 204,
    aliases: ['guidance for standards i-vii', 'guidance for standards i–vii', 'standard i', 'standard ii', 'standard iii', 'standard iv', 'standard v', 'standard vi', 'standard vii', 'professionalism', 'integrity of capital markets', 'duties to clients', 'duties to employers', 'investment analysis', 'conflicts of interest', 'responsibilities of cfa member', 'material nonpublic', 'market manipulation', 'loyalty', 'fair dealing', 'suitability', 'performance presentation', 'preservation of confidentiality', 'independence and objectivity', 'misrepresentation', 'misconduct', 'supervisor', 'additional compensation', 'diligence and reasonable basis', 'communication with clients', 'record retention', 'disclosure of conflicts', 'priority of transactions', 'referral fees']
  },
  {
    id: 'ETH-04',
    number: 92,
    topic: 'Ethical and Professional Standards',
    chapter: 'Chapter 10: Ethical and Professional Standards',
    title: 'Introduction to the Global Investment Performance Standards (GIPS)',
    page: 207,
    aliases: ['introduction to the global investment performance standards (gips)', 'global investment performance standards', 'gips', 'composites', 'verification', 'gips compliance', 'survivorship bias', 'representative accounts', 'gips standards']
  },
  {
    id: 'ETH-05',
    number: 93,
    topic: 'Ethical and Professional Standards',
    chapter: 'Chapter 10: Ethical and Professional Standards',
    title: 'Ethics Application',
    page: 208,
    aliases: ['ethics application', 'case studies', 'situational influences', 'ethical decision-making framework', 'application of standards']
  }
];

export const SECRET_SAUCE_LOS_MAP: Record<string, SecretSauceLOS> = SECRET_SAUCE_LOS_LIST.reduce(
  (acc, los) => {
    acc[los.id] = los;
    return acc;
  },
  {} as Record<string, SecretSauceLOS>
);

export const TOPIC_TO_LOS_MAP: Record<CFATopic, SecretSauceLOS[]> = SECRET_SAUCE_LOS_LIST.reduce(
  (acc, los) => {
    if (!acc[los.topic]) {
      acc[los.topic] = [];
    }
    acc[los.topic].push(los);
    return acc;
  },
  {} as Record<CFATopic, SecretSauceLOS[]>
);
