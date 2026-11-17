import json

questions = []

def add_q(id, session, topic, subtopic, diff, qtype, text, choices, ans, exp, tags, formula=None, table_data=None, chart_data=None):
    q = {
        "id": id,
        "session": session,
        "topic": topic,
        "subtopic": subtopic,
        "difficulty": diff,
        "questionType": qtype,
        "questionText": text,
        "choices": choices,
        "correctAnswer": ans,
        "explanation": exp,
        "tags": tags,
        "isSeed": True
    }
    if formula:
        q["formula"] = formula
    if table_data:
        q["tableData"] = table_data
    if chart_data:
        q["chartData"] = chart_data
    questions.append(q)

# Execute previous parts
exec(open("scripts/build_complete_180_ts.py").read())

# 4. FINANCIAL STATEMENT ANALYSIS (22 questions: FSA-001 to FSA-022)
fsa_data = [
    ("FSA-001", "Revenue Recognition - IFRS 15", "Medium", "standard",
     "Under the core IFRS 15 / ASC 606 revenue recognition framework, revenue is recognized when the entity:",
     {"A": "Receives cash payment from the customer.", "B": "Satisfies a performance obligation by transferring control of promised goods or services to the customer.", "C": "Issues a legally binding sales invoice upon warehouse dispatch."}, "B",
     "Revenue is recognized when (or as) the entity satisfies a performance obligation by transferring control of a promised good or service to a customer.", ["FSA", "Revenue Recognition", "IFRS 15"], None),

    ("FSA-002", "Inventory Valuation - LIFO vs FIFO", "Hard", "table",
     "In a period of consistently rising purchase prices and stable inventory quantities, a company switching from FIFO to LIFO (under US GAAP) will report:",
     {"A": "Higher gross profit margin and lower working capital.", "B": "Lower gross profit margin and higher operating cash flow due to reduced tax payments.", "C": "Higher ending inventory and lower inventory turnover ratio."}, "B",
     "Under inflation, LIFO matches recent higher costs with revenue, lowering reported gross margin and pretax income, which reduces cash taxes and increases after-tax operating cash flow (the LIFO tax shield).", ["FSA", "Inventory", "LIFO"], None,
     {"headers": ["Metric", "FIFO (Inflation)", "LIFO (Inflation)"], "rows": [["COGS", "Lower", "Higher"], ["Ending Inventory", "Higher", "Lower"], ["Net Income", "Higher", "Lower"], ["Operating Cash Flow", "Lower (higher tax)", "Higher (tax shield)"]], "caption": "FIFO vs LIFO during inflationary environment"}),

    ("FSA-003", "Long-Lived Assets - Capitalization vs Expensing", "Medium", "standard",
     "Capitalizing an expenditure rather than expensing it immediately in the period incurred results in:",
     {"A": "Higher initial net income, higher initial operating cash flow (CFO), and higher subsequent depreciation expense.", "B": "Lower initial assets and lower initial return on equity (ROE).", "C": "Higher financing cash outflow in the current period."}, "A",
     "Capitalizing removes the expense from the current income statement (boosting net income) and records the outflow under CFI rather than CFO (boosting CFO). Subsequent periods bear depreciation.", ["FSA", "Capitalization", "Cash Flow"], None),

    ("FSA-004", "Ratio Analysis - DuPont 3-Step Decomposition", "Hard", "calculation",
     "A company has a net profit margin of 8.0%, an asset turnover of 1.25, and a financial leverage ratio (Total Assets / Equity) of 2.0. The company's Return on Equity (ROE) using DuPont decomposition is:",
     {"A": "10.0%", "B": "16.0%", "C": "20.0%"}, "C",
     "ROE = Net Profit Margin * Asset Turnover * Financial Leverage = 0.08 * 1.25 * 2.0 = 0.10 * 2.0 = 20.0%.", ["FSA", "DuPont", "ROE"], "ROE = \\frac{\\text{Net Income}}{\\text{Revenue}} \\times \\frac{\\text{Revenue}}{\\text{Assets}} \\times \\frac{\\text{Assets}}{\\text{Equity}}"),

    ("FSA-005", "Income Taxes - Deferred Tax Asset", "Hard", "standard",
     "A Deferred Tax Asset (DTA) is recognized on the balance sheet when:",
     {"A": "Taxable income in the current year exceeds accounting pretax income due to temporary differences that will reverse in future years.", "B": "Accounting pretax income exceeds taxable income due to accelerated depreciation for tax purposes.", "C": "A permanent non-deductible expense is recognized on the income statement."}, "A",
     "A Deferred Tax Asset arises when taxes payable based on current tax filings exceed income tax expense on the financial statement due to temporary timing differences (e.g. warranty reserves or unearned revenue taxed on receipt).", ["FSA", "Deferred Taxes", "DTA"], None),

    ("FSA-006", "Cash Flow Statement - CFO Indirect Method", "Medium", "calculation",
     "A firm reports net income of $150,000, depreciation expense of $30,000, an increase in accounts receivable of $12,000, a decrease in inventory of $8,000, and a decrease in accounts payable of $5,000. Cash Flow from Operating Activities (CFO) is closest to:",
     {"A": "$151,000", "B": "$171,000", "C": "$179,000"}, "B",
     "CFO = Net Income ($150,000) + Depreciation ($30,000) - Increase in AR ($12,000) + Decrease in Inventory ($8,000) - Decrease in AP ($5,000) = $171,000.", ["FSA", "Cash Flow", "CFO Indirect Method"], "\\text{CFO} = \\text{Net Income} + \\text{Depr} - \\Delta\\text{AR} - \\Delta\\text{Inv} + \\Delta\\text{AP}"),

    ("FSA-007", "Diluted EPS - Treasury Stock Method", "Hard", "calculation",
     "A company has net income of $2,000,000 and 1,000,000 weighted-average common shares outstanding. It also has 100,000 stock options outstanding with an exercise price of $20.00. The average market price of the common stock during the year was $25.00. Diluted Earnings Per Share (Diluted EPS) is closest to:",
     {"A": "$1.92", "B": "$1.96", "C": "$2.00"}, "B",
     "Treasury Stock Method: Option proceeds = 100,000 * $20 = $2,000,000. Shares repurchased = $2,000,000 / $25 = 80,000 shares. Net incremental shares = 100,000 - 80,000 = 20,000 shares. Diluted shares = 1,000,000 + 20,000 = 1,020,000. Diluted EPS = $2,000,000 / 1,020,000 = $1.9608.", ["FSA", "Diluted EPS", "Treasury Stock Method"], "\\text{Incremental Shares} = \\text{Options} \\times \\left(1 - \\frac{\\text{Strike}}{\\text{Market Price}}\\right)"),

    ("FSA-008", "Lease Accounting - IFRS 16 Lessee", "Medium", "standard",
     "Under IFRS 16, a lessee must recognize for virtually all leases on the balance sheet:",
     {"A": "A right-of-use (ROU) asset and a corresponding lease liability.", "B": "An off-balance sheet operating commitment with footnote disclosure only.", "C": "Only the periodic lease expense as an operating cash outflow."}, "A",
     "IFRS 16 eliminates the operating vs finance lease distinction for lessees. Lessees must recognize a Right-of-Use (ROU) asset and a lease liability equal to the present value of future lease payments.", ["FSA", "Leases", "IFRS 16"], None),

    ("FSA-009", "Long-Lived Assets - Impairment under IFRS", "Hard", "standard",
     "Under IFRS, an impairment loss for property, plant, and equipment is recognized when the carrying amount exceeds the:",
     {"A": "Undiscounted future cash flows generated by the asset.", "B": "Recoverable amount, defined as the higher of fair value less costs to sell and value in use (discounted cash flows).", "C": "Historical cost adjusted for straight-line depreciation."}, "B",
     "Under IFRS (IAS 36), an asset is impaired when carrying amount > recoverable amount. Recoverable amount is the higher of Fair Value Less Costs to Sell and Value in Use.", ["FSA", "Impairment", "IFRS"], None),

    ("FSA-010", "LIFO Reserve and FIFO Inventory Conversion", "Hard", "calculation",
     "A company using LIFO reports ending inventory of $450,000 and a LIFO reserve of $80,000. In the previous year, the LIFO reserve was $65,000. LIFO Cost of Goods Sold (COGS) for the current year is $900,000. If the company had used FIFO, ending inventory and COGS would have been:",
     {"A": "Inventory = $530,000; FIFO COGS = $885,000.", "B": "Inventory = $530,000; FIFO COGS = $915,000.", "C": "Inventory = $370,000; FIFO COGS = $885,000."}, "A",
     "FIFO Inventory = LIFO Inventory + LIFO Reserve = $450,000 + $80,000 = $530,000.\nFIFO COGS = LIFO COGS - Delta LIFO Reserve = $900,000 - ($80,000 - $65,000) = $900,000 - $15,000 = $885,000.", ["FSA", "LIFO Reserve", "Inventory Conversion"], "\\text{FIFO COGS} = \\text{LIFO COGS} - \\Delta\\text{LIFO Reserve}"),

    ("FSA-011", "Activity Ratios - Days Sales Outstanding (DSO)", "Medium", "calculation",
     "A company reports annual credit sales of $1,460,000 and average accounts receivable of $160,000. Using a 365-day year, Days Sales Outstanding (DSO) is closest to:",
     {"A": "30.0 days", "B": "40.0 days", "C": "45.6 days"}, "B",
     "Receivables Turnover = 1,460,000 / 160,000 = 9.125 times per year. DSO = 365 / 9.125 = 40.0 days.", ["FSA", "DSO", "Activity Ratios"], "\\text{DSO} = \\frac{365}{\\text{Receivables Turnover}}"),

    ("FSA-012", "Non-Current Liabilities - Bond Amortization", "Hard", "calculation",
     "A company issues $1,000,000 par value of 5-year, 6.0% annual coupon bonds when the market yield to maturity is 7.0%. The bonds are issued for $959,000. Using the effective interest rate method, interest expense in Year 1 is closest to:",
     {"A": "$60,000", "B": "$67,130", "C": "$70,000"}, "B",
     "Interest expense = Carrying Value * Market Yield at issuance = $959,000 * 7.0% = $67,130. Coupon cash paid = $1,000,000 * 6.0% = $60,000. Amortization of discount = $67,130 - $60,000 = $7,130.", ["FSA", "Bonds Payable", "Effective Interest Method"], "\\text{Interest Expense} = \\text{Carrying Value} \\times y"),

    ("FSA-013", "Quality of Financial Reporting - Red Flags", "Medium", "standard",
     "Which of the following signals most strongly indicates aggressive revenue recognition or declining earnings quality?",
     {"A": "Days Sales Outstanding (DSO) increasing significantly faster than revenue growth.", "B": "Cash flow from operations consistently exceeding net income.", "C": "An increase in inventory turnover alongside decreasing days of sales in inventory."}, "A",
     "A rapid expansion in DSO relative to sales growth indicates that revenues are booked before cash is collected or fictitious receivables are recorded, a classic earnings quality red flag.", ["FSA", "Earnings Quality", "Financial Red Flags"], None),

    ("FSA-014", "Solvency Ratios - Interest Coverage", "Easy", "calculation",
     "A corporation has operating income (EBIT) of $600,000, interest expense of $120,000, and a corporate tax rate of 25%. Its interest coverage ratio (times interest earned) is closest to:",
     {"A": "3.75x", "B": "5.00x", "C": "6.25x"}, "B",
     "Interest coverage = EBIT / Interest Expense = $600,000 / $120,000 = 5.00x.", ["FSA", "Solvency", "Interest Coverage"], "\\text{Interest Coverage} = \\frac{\\text{EBIT}}{\\text{Interest Expense}}"),

    ("FSA-015", "IFRS vs US GAAP - Revaluation of Long-Lived Assets", "Medium", "standard",
     "Under IFRS, an entity that applies the revaluation model for property, plant, and equipment records revaluation increases above historical cost directly to:",
     {"A": "Net income on the income statement as a non-operating gain.", "B": "Other Comprehensive Income (OCI) as a Revaluation Surplus in equity.", "C": "Retained earnings as an extraordinary dividend reserve."}, "B",
     "Under IAS 16, upward revaluations above historical cost bypass net income and are recognized in Other Comprehensive Income (OCI) credited to Revaluation Surplus.", ["FSA", "Revaluation Model", "IFRS"], None),

    ("FSA-016", "Double-Declining Balance Depreciation", "Medium", "calculation",
     "A delivery truck is acquired for $80,000 with an estimated 5-year useful life and a residual salvage value of $10,000. Using double-declining balance (DDB) depreciation, depreciation expense in Year 2 is closest to:",
     {"A": "$16,000", "B": "$19,200", "C": "$32,000"}, "B",
     "Straight-line rate = 1/5 = 20%. DDB rate = 2 * 20% = 40%. Year 1 Depr = $80,000 * 40% = $32,000. Book value end Year 1 = $80,000 - $32,000 = $48,000. Year 2 Depr = $48,000 * 40% = $19,200.", ["FSA", "Depreciation", "DDB"], "\\text{DDB Depr} = \\text{Beginning Book Value} \\times \\frac{2}{\\text{Life}}"),

    ("FSA-017", "Cash Flow Classification - IFRS vs US GAAP", "Medium", "table",
     "Under US GAAP, cash interest paid and cash dividends received are classified respectively as:",
     {"A": "Operating cash flow and Operating cash flow.", "B": "Financing cash flow and Investing cash flow.", "C": "Operating cash flow and Investing cash flow."}, "A",
     "Under US GAAP, both interest paid and dividends received are strictly mandated as Operating Cash Flows (CFO). Under IFRS, interest paid can be CFO or CFF, and dividends received can be CFO or CFI.", ["FSA", "Cash Flow Classification", "IFRS vs US GAAP"], None,
     {"headers": ["Cash Flow Item", "US GAAP Treatment", "IFRS Treatment"], "rows": [["Interest Paid", "Operating (CFO)", "Operating or Financing"], ["Interest Received", "Operating (CFO)", "Operating or Investing"], ["Dividends Paid", "Financing (CFF)", "Operating or Financing"], ["Dividends Received", "Operating (CFO)", "Operating or Investing"]], "caption": "Comparison of Cash Flow Classifications"}),

    ("FSA-018", "Valuation Allowance for Deferred Tax Assets", "Hard", "standard",
     "Under US GAAP, if it is 'more likely than not' (> 50% probability) that some portion of a Deferred Tax Asset will not be realized through future taxable profits, the company must:",
     {"A": "Establish a contra-asset valuation allowance, reducing net income in the current period.", "B": "Reclassify the DTA directly into equity surplus.", "C": "Write off all deferred taxes permanently with no future reversal allowed."}, "A",
     "Under US GAAP, a valuation allowance is established to reduce the DTA carrying amount to the realizable portion, creating an immediate increase in income tax expense and reducing net income.", ["FSA", "Valuation Allowance", "Income Taxes"], None),

    ("FSA-019", "Quick Ratio (Acid-Test)", "Easy", "calculation",
     "A company reports: Cash = $50,000, Marketable Securities = $30,000, Accounts Receivable = $70,000, Inventory = $90,000, Prepaid Expenses = $10,000, and Current Liabilities = $100,000. The Quick Ratio is closest to:",
     {"A": "0.80", "B": "1.50", "C": "2.50"}, "B",
     "Quick Ratio = (Cash + Marketable Securities + Receivables) / Current Liabilities = (50,000 + 30,000 + 70,000) / 100,000 = 150,000 / 100,000 = 1.50.", ["FSA", "Quick Ratio", "Liquidity"], "\\text{Quick Ratio} = \\frac{\\text{Cash} + \\text{Marketable Sec} + \\text{AR}}{\\text{Current Liabilities}}"),

    ("FSA-020", "Basic EPS Calculation", "Medium", "calculation",
     "A company had 500,000 common shares outstanding on Jan 1. On July 1, it issued 200,000 new common shares. On October 1, it repurchased 100,000 shares into treasury stock. Net income was $1,500,000 and preferred dividends paid were $150,000. Basic EPS is closest to:",
     {"A": "$2.35", "B": "$2.37", "C": "$2.63"}, "B",
     "Weighted shares = (500,000 * 12/12) + (200,000 * 6/12) - (100,000 * 3/12) = 500,000 + 100,000 - 25,000 = 575,000 shares. Earnings available to common = Net Income ($1,500,000) - Preferred Div ($150,000) = $1,350,000. Basic EPS = $1,350,000 / 575,000 = $2.3478 (approx $2.35).", ["FSA", "Basic EPS", "Weighted Shares"], "\\text{Basic EPS} = \\frac{\\text{Net Income} - \\text{Preferred Div}}{\\text{Weighted Average Shares}}"),

    ("FSA-021", "Inventory Lower of Cost or Net Realizable Value", "Medium", "calculation",
     "Under IFRS, an inventory item has historical cost of $100.00, estimated selling price of $110.00, and estimated selling costs of $15.00. Current replacement cost is $88.00. The inventory item should be carried on the balance sheet at:",
     {"A": "$88.00", "B": "$95.00", "C": "$100.00"}, "B",
     "Under IFRS, inventory is valued at lower of cost ($100) or Net Realizable Value (NRV). NRV = Estimated selling price ($110) - Selling costs ($15) = $95.00. Since $95 < $100, inventory is written down to $95.00.", ["FSA", "Inventory", "NRV"], "\\text{Carrying Value} = \\min(\\text{Cost}, \\text{NRV})"),

    ("FSA-022", "Goodwill Impairment", "Hard", "standard",
     "Under IFRS, goodwill acquired in a business combination is tested for impairment:",
     {"A": "Annually at the cash-generating unit (CGU) level and cannot be subsequently reversed once written down.", "B": "Through straight-line amortization over a mandatory 10-year useful life.", "C": "Only when explicit trigger events occur with full recovery reversals allowed."}, "A",
     "Under IFRS (IAS 36), goodwill is not amortized but tested annually for impairment at the CGU level. Impairment losses recognized on goodwill can never be reversed.", ["FSA", "Goodwill", "Impairment"], None)
]

for row in fsa_data:
    add_q(row[0], 1, "Financial Statement Analysis", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None)

print("FSA done (22)")

# 5. CORPORATE FINANCE (10 questions: CF-001 to CF-010)
cf_data = [
    ("CF-001", "Capital Budgeting - Mutually Exclusive Projects", "Medium", "standard",
     "When evaluating two mutually exclusive capital investment projects with unequal lives and normal cash flows, the most theoretically sound decision rule is to choose the project with the:",
     {"A": "Highest Internal Rate of Return (IRR).", "B": "Highest Net Present Value (NPV) using the equivalent annual annuity (EAA) or common life approach.", "C": "Shortest payback period to minimize liquidity risk."}, "B",
     "When projects are mutually exclusive, NPV is the superior metric. For projects with unequal lives, NPV adjusted by Equivalent Annual Annuity (EAA) ensures an apples-to-apples comparison.", ["Corporate Finance", "Capital Budgeting", "NPV vs IRR"], None),

    ("CF-002", "Cost of Capital - WACC", "Hard", "calculation",
     "A firm has a target capital structure of 40% debt and 60% equity. Its pretax cost of debt is 6.5%, the corporate marginal tax rate is 25%, and its cost of equity is estimated at 12.0%. The firm's Weighted Average Cost of Capital (WACC) is closest to:",
     {"A": "9.15%", "B": "9.80%", "C": "10.45%"}, "A",
     "WACC = (0.40 * 0.065 * (1 - 0.25)) + (0.60 * 0.12) = (0.40 * 0.04875) + 0.0720 = 0.0195 + 0.0720 = 9.15%.", ["Corporate Finance", "WACC", "Cost of Capital"], "WACC = w_d r_d (1 - t) + w_e r_e"),

    ("CF-003", "Working Capital - Cash Conversion Cycle", "Medium", "standard",
     "The Cash Conversion Cycle (CCC) is calculated as:",
     {"A": "Days of Inventory on Hand (DOH) + Days Sales Outstanding (DSO) - Number of Days of Payables (DOP).", "B": "Days Sales Outstanding (DSO) + Number of Days of Payables (DOP) - Days of Inventory on Hand (DOH).", "C": "Operating Cycle + Number of Days of Payables (DOP)."}, "A",
     "The Cash Conversion Cycle measures net time cash is tied up in operating working capital: CCC = DOH + DSO - DOP.", ["Corporate Finance", "Working Capital", "Cash Conversion Cycle"], "CCC = DOH + DSO - DOP"),

    ("CF-004", "Corporate Governance - Executive Compensation", "Easy", "standard",
     "Which of the following corporate governance practices best aligns executive incentives with long-term shareholder interests?",
     {"A": "Granting substantial annual cash bonuses tied exclusively to short-term revenue growth.", "B": "Requiring executive equity compensation with multi-year vesting periods and clawback provisions.", "C": "Combining the roles of Chief Executive Officer (CEO) and Chairman of the Board."}, "B",
     "Multi-year vesting schedules and clawback provisions incentivize sustainable, long-term shareholder value creation rather than myopic risk-taking.", ["Corporate Finance", "Governance", "ESG"], None),

    ("CF-005", "Operating and Financial Leverage - DTL", "Hard", "calculation",
     "A company has a Degree of Operating Leverage (DOL) of 2.5 and a Degree of Financial Leverage (DFL) of 1.6. If company sales increase by 10.0%, Net Income is expected to increase by closest to:",
     {"A": "25.0%", "B": "40.0%", "C": "41.0%"}, "B",
     "Degree of Total Leverage (DTL) = DOL * DFL = 2.5 * 1.6 = 4.0. %Delta Net Income = DTL * %Delta Sales = 4.0 * 10.0% = 40.0%.", ["Corporate Finance", "Leverage", "DTL"], "\\text{DTL} = \\text{DOL} \\times \\text{DFL}"),

    ("CF-006", "Capital Budgeting - Profitability Index", "Medium", "calculation",
     "A project requires an initial cash outlay of $500,000 and generates discounted future cash inflows with a present value of $625,000. The Profitability Index (PI) of the project is closest to:",
     {"A": "0.80", "B": "1.20", "C": "1.25"}, "C",
     "Profitability Index (PI) = PV of Future Cash Flows / Initial Outlay = $625,000 / $500,000 = 1.25. (Since PI > 1.0, project NPV is positive).", ["Corporate Finance", "Profitability Index", "Capital Budgeting"], "PI = \\frac{\\text{PV of Cash Inflows}}{\\text{Initial Outlay}}"),

    ("CF-007", "Pure-Play Beta - Unlevering and Relevering", "Hard", "calculation",
     "A pure-play comparable company has an equity beta of 1.40, a debt-to-equity (D/E) ratio of 0.50, and a tax rate of 30%. The unlevered asset beta (beta_U) is closest to:",
     {"A": "1.04", "B": "1.22", "C": "1.89"}, "A",
     "Asset Beta beta_U = beta_L / [1 + (1 - t) * (D/E)] = 1.40 / [1 + (1 - 0.30) * 0.50] = 1.40 / [1 + 0.35] = 1.40 / 1.35 = 1.037 = 1.04.", ["Corporate Finance", "Pure Play Beta", "Unlevered Beta"], "\\beta_U = \\frac{\\beta_L}{1 + (1 - t)(D/E)}"),

    ("CF-008", "Cost of Trade Credit Discounts", "Hard", "calculation",
     "A supplier offers payment terms of '2/10 net 30'. Assuming a 365-day year, the annualized cost of foregoing the cash discount and paying on Day 30 is closest to:",
     {"A": "24.5%", "B": "37.2%", "C": "44.6%"}, "C",
     "Formula: Cost = [1 + Discount / (100 - Discount)]^(365 / Days past discount) - 1\nCompound Cost = [1 + 2/98]^(365/20) - 1 = (1.020408)^18.25 - 1 = 1.4459 - 1 = 44.59% (approx 44.6%). Nominal cost = (2/98) * (365/20) = 37.24%. On an effective annualized basis, cost is 44.6%.", ["Corporate Finance", "Trade Credit", "Working Capital"], "\\text{Cost} = \\left(1 + \\frac{\\%\\text{disc}}{100 - \\%\\text{disc}}\\right)^{\\frac{365}{\\text{days}}} - 1"),

    ("CF-009", "Cost of Preferred Stock", "Easy", "calculation",
     "A corporation issues perpetual preferred stock paying an annual dividend of $5.00 per share. The stock sells for $62.50 per share with flotation costs of $2.50 per share. The firm's cost of preferred equity is closest to:",
     {"A": "8.00%", "B": "8.33%", "C": "8.65%"}, "B",
     "Cost of preferred stock = Dividend / Net Issuance Price = 5.00 / (62.50 - 2.50) = 5.00 / 60.00 = 8.33%.", ["Corporate Finance", "Preferred Stock", "Cost of Capital"], "r_p = \\frac{D_p}{P_0 - F}"),

    ("CF-010", "Stakeholder Management", "Medium", "standard",
     "Under the stakeholder theory of corporate governance, corporate management has a fiduciary responsibility to balance the interests of:",
     {"A": "Common equity shareholders exclusively.", "B": "Shareholders, creditors, employees, customers, suppliers, and society at large.", "C": "Senior executive management and institutional proxy advisors."}, "B",
     "Stakeholder theory recognizes that sustainable long-term value creation requires managing relationships with all key stakeholders (shareholders, debt holders, employees, customers, suppliers, and broader community).", ["Corporate Finance", "Stakeholder Theory", "Governance"], None)
]

for row in cf_data:
    add_q(row[0], 1, "Corporate Finance", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None)

print("Corporate Finance done (10). Session 1 Total: 90 questions!")
