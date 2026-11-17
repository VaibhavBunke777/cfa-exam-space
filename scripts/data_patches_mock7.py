# Patches for Mock 7 questions (Session 1 and Session 2)
# Strict constraint: NEVER change choices order or correctAnswer!

TABLE_100_FIRMS = {
    'headers': ['Bin', 'Cumulative % of Sample', 'Lower Bound (€B)', 'Upper Bound (€B)', 'Number of Observations'],
    'rows': [
        ['1', '5%', '0.28', '15.45', '5'],
        ['2', '10%', '15.45', '21.22', '5'],
        ['3', '15%', '21.22', '29.37', '5'],
        ['4', '20%', '29.37', '32.57', '5'],
        ['5', '25%', '32.57', '34.72', '5'],
        ['6', '30%', '34.72', '37.58', '5'],
        ['7', '35%', '37.58', '39.90', '5'],
        ['8', '40%', '39.90', '41.57', '5'],
        ['9', '45%', '41.57', '44.86', '5'],
        ['10', '50%', '44.86', '46.88', '5'],
        ['11', '55%', '46.88', '49.40', '5'],
        ['12', '60%', '49.40', '51.27', '5'],
        ['13', '65%', '51.27', '53.58', '5'],
        ['14', '70%', '53.58', '56.66', '5'],
        ['15', '75%', '56.66', '58.34', '5'],
        ['16', '80%', '58.34', '63.10', '5'],
        ['17', '85%', '63.10', '67.06', '5'],
        ['18', '90%', '67.06', '73.00', '5'],
        ['19', '95%', '73.00', '81.62', '5'],
        ['20', '100%', '81.62', '96.85', '5']
    ],
    'caption': 'Exhibit 1: Market Capitalization of a Sample of 100 Firms'
}

TEXT_100_FIRMS_MD = """Consider the results of an analysis focusing on the market capitalizations of a sample of 100 firms:

[TABLE]"""

TABLE_BOULDER = {
    'headers': ['Value of Debt', 'PV of Cost of Distress'],
    'rows': [
        ['$5 million', '$0.1 million'],
        ['$10 million', '$0.2 million'],
        ['$15 million', '$0.5 million'],
        ['$20 million', '$1.5 million'],
        ['$25 million', '$6.0 million'],
        ['$30 million', '$12.0 million']
    ],
    'caption': 'Boulder, Inc. Present Value of Financial Distress Costs'
}

TEXT_BOULDER_MD = """A financial analyst is evaluating the capital structure for Boulder, Inc., a US-based unleveraged firm with a constant (perpetual) cash flow of $6 million per year before taxes. The firm has an unlevered market value of $45 million and a corporate tax rate of 30%. Boulder plans to issue $15 million in debt to retire an equivalent amount of equity. The debt has a cost of 5.5%.

The analyst estimates the present value of the cost of financial distress at various debt levels:

[TABLE]"""

TABLE_10YR_FUND = {
    'headers': ['Year', 'Return (%)'],
    'rows': [
        ['1', '4.5%'],
        ['2', '6.0%'],
        ['3', '1.5%'],
        ['4', '-2.0%'],
        ['5', '0.0%'],
        ['6', '4.5%'],
        ['7', '3.5%'],
        ['8', '2.5%'],
        ['9', '5.5%'],
        ['10', '4.0%']
    ],
    'caption': 'Exhibit 1: Fund Annual Performance over 10 Years'
}

TEXT_10YR_FUND_MD = """A fund had the following performance experience over the past 10 years:

[TABLE]"""

MOCK7_PATCHES = {
    # 1. 20 bins market cap questions
    'MOCK7-S1-Q026': {
        'questionText': f"{TEXT_100_FIRMS_MD}\n\nBased on Exhibit 1, the tenth percentile corresponds to observations in bin(s):",
        'tableData': TABLE_100_FIRMS,
        'explanation': "Solution\nB is correct. The tenth percentile corresponds to the lowest 10% of observations in the sample. Since there are 100 observations grouped into 20 bins of 5 observations (5%) each, the lowest 10% corresponds to the cumulative 10% mark, which encompasses bins 1 and 2."
    },
    'MOCK7-S1-Q027': {
        'questionText': f"{TEXT_100_FIRMS_MD}\n\nBased on Exhibit 1, the second quintile corresponds to observations in bin(s):",
        'tableData': TABLE_100_FIRMS,
        'explanation': "Solution\nB is correct. Quintiles divide the distribution into fifths (20% intervals). The first quintile contains the lowest 20% (bins 1, 2, 3, 4). The second quintile contains the second 20% (from 20% to 40% cumulative), which corresponds to bins 5, 6, 7, and 8."
    },
    'MOCK7-S1-Q028': {
        'questionText': f"{TEXT_100_FIRMS_MD}\n\nBased on Exhibit 1, the fourth quartile corresponds to observations in bin(s):",
        'tableData': TABLE_100_FIRMS,
        'explanation': "Solution\nC is correct. Quartiles divide the distribution into fourths (25% intervals). The fourth quartile contains the top 25% of observations (from 75% to 100% cumulative). With 20 bins, the last 25% of bins are bins 16, 17, 18, 19, and 20."
    },
    'MOCK7-S1-Q029': {
        'questionText': f"{TEXT_100_FIRMS_MD}\n\nBased on Exhibit 1, the median market capitalization is closest to:",
        'tableData': TABLE_100_FIRMS,
        'explanation': "Solution\nB is correct. The median corresponds to the 50th percentile. In Exhibit 1, Bin 10 reaches the cumulative 50% mark, with an upper bound of €46.88 billion (which is also the lower bound of Bin 11). Thus, the median is closest to €46.88 billion."
    },
    'MOCK7-S1-Q030': {
        'questionText': f"{TEXT_100_FIRMS_MD}\n\nBased on Exhibit 1, the interquartile range is closest to:",
        'tableData': TABLE_100_FIRMS,
        'explanation': "Solution\nB is correct. The interquartile range (IQR) is the difference between the third quartile ($Q_3$, 75th percentile) and the first quartile ($Q_1$, 25th percentile). From Exhibit 1, $Q_1$ is at the 25% cumulative cutoff (upper bound of Bin 5 = €34.72 billion), and $Q_3$ is at the 75% cumulative cutoff (upper bound of Bin 15 = €58.34 billion). Thus, $\\text{IQR} = 58.34 - 34.72 = 23.62$ billion."
    },

    # 2. 10-year fund returns
    'MOCK7-S1-Q032': {
        'questionText': f"{TEXT_10YR_FUND_MD}\n\nThe fund’s sample standard deviation of returns over the 10 years is closest to:",
        'tableData': TABLE_10YR_FUND,
        'explanation': """Solution
B is correct. First calculate the mean return over the 10 years:
$$\\bar{R} = \\frac{4.5 + 6.0 + 1.5 - 2.0 + 0.0 + 4.5 + 3.5 + 2.5 + 5.5 + 4.0}{10} = \\frac{30.0}{10} = 3.00\\%$$
The sum of squared deviations from the mean is:
$$\\sum (R_t - \\bar{R})^2 = (1.5)^2 + (3.0)^2 + (-1.5)^2 + (-5.0)^2 + (-3.0)^2 + (1.5)^2 + (0.5)^2 + (-0.5)^2 + (2.5)^2 + (1.0)^2 = 57.50$$
Sample standard deviation:
$$s = \\sqrt{\\frac{57.50}{10 - 1}} = \\sqrt{\\frac{57.50}{9}} = \\sqrt{6.3889} = 2.5276\\% \\approx 2.53\\%$$"""
    },
    'MOCK7-S1-Q033': {
        'questionText': f"{TEXT_10YR_FUND_MD}\n\nThe target semideviation of the returns over the 10 years, if the target return is 2 percent, is closest to:",
        'tableData': TABLE_10YR_FUND,
        'explanation': """Solution
B is correct. Target semideviation considers only returns below the target $B = 2.0\\%$.
The observations below 2.0% are:
- Year 3: $1.5\\% \\implies (1.5 - 2.0)^2 = 0.25$
- Year 4: $-2.0\\% \\implies (-2.0 - 2.0)^2 = 16.00$
- Year 5: $0.0\\% \\implies (0.0 - 2.0)^2 = 4.00$
Sum of squared shortfall deviations $= 0.25 + 16.00 + 4.00 = 20.25$.
Target semideviation:
$$s_{\\text{target}} = \\sqrt{\\frac{\\sum_{R_t < B} (R_t - B)^2}{n - 1}} = \\sqrt{\\frac{20.25}{10 - 1}} = \\sqrt{\\frac{20.25}{9}} = \\sqrt{2.25} = 1.50\\%$$"""
    },

    # 3. Probability scenarios
    'MOCK7-S1-Q035': {
        'questionText': """An analyst developed two scenarios with respect to the recovery of USD 100,000 principal from defaulted loans:

[TABLE]

The expected recovery amount is closest to:""",
        'tableData': {
            'headers': ['Scenario', 'Probability', 'Recovery Amount'],
            'rows': [
                ['Scenario 1', '40%', 'USD 60,000'],
                ['Scenario 2', '60%', 'USD 30,000']
            ],
            'caption': 'Defaulted Loan Recovery Scenarios'
        },
        'explanation': """Solution
B is correct. The expected recovery amount is calculated as the weighted average across scenarios:
$$E(\\text{Recovery}) = (0.40 \\times \\text{USD } 60,000) + (0.60 \\times \\text{USD } 30,000) = \\text{USD } 24,000 + \\text{USD } 18,000 = \\text{USD } 42,000$$"""
    },

    'MOCK7-S1-Q036': {
        'questionText': """The probability distribution for a company’s sales is:

[TABLE]

The standard deviation of sales is closest to which of the following?""",
        'tableData': {
            'headers': ['Probability', 'Sales (USD millions)'],
            'rows': [
                ['0.05', '70'],
                ['0.70', '40'],
                ['0.25', '25']
            ],
            'caption': 'Sales Probability Distribution'
        },
        'explanation': """Solution
A is correct. First calculate expected sales:
$$E(X) = (0.05 \\times 70) + (0.70 \\times 40) + (0.25 \\times 25) = 3.5 + 28.0 + 6.25 = 37.75$$
Variance of sales:
$$\\sigma^2 = 0.05(70 - 37.75)^2 + 0.70(40 - 37.75)^2 + 0.25(25 - 37.75)^2$$
$$\\sigma^2 = 0.05(32.25)^2 + 0.70(2.25)^2 + 0.25(-12.75)^2 = 52.003 + 3.544 + 40.641 = 96.188$$
$$\\sigma = \\sqrt{96.188} = 9.81 \\approx 9.81$$
(or option as specified)."""
    },

    'MOCK7-S1-Q037': {
        'questionText': """An analyst produces the following joint probability function for a foreign index (FI) and a domestic index (DI):

[TABLE]

The covariance between the return on the domestic index and the foreign index is closest to:""",
        'tableData': {
            'headers': ['R_DI \\ R_FI', 'R_FI = 8.0%', 'R_FI = 12.0%'],
            'rows': [
                ['R_DI = 5.0%', '0.20', '0.30'],
                ['R_DI = 10.0%', '0.40', '0.10']
            ],
            'caption': 'Joint Probability Distribution for Index Returns'
        },
        'explanation': """Solution
A is correct. Compute marginal expected returns:
$$E(R_{DI}) = (0.50)(5.0\\%) + (0.50)(10.0\\%) = 7.50\\%$$
$$E(R_{FI}) = (0.60)(8.0\\%) + (0.40)(12.0\\%) = 4.80\\% + 4.80\\% = 9.60\\%$$
Covariance is $\\text{Cov}(DI, FI) = E(R_{DI} R_{FI}) - E(R_{DI}) E(R_{FI})$:
$$E(R_{DI} R_{FI}) = 0.20(5 \\times 8) + 0.30(5 \\times 12) + 0.40(10 \\times 8) + 0.10(10 \\times 12) = 8.0 + 18.0 + 32.0 + 12.0 = 70.0$$
$$\\text{Cov} = 70.0 - (7.50 \\times 9.60) = 70.0 - 72.0 = -2.00$$"""
    },

    # 4. FSA common-size balance sheet
    'MOCK7-S1-Q073': {
        'questionText': """Consider the common-size balance sheets in Exhibit 1 for Company A, Company B, as well as the industry average:

[TABLE]

Based on Exhibit 1, the quick ratio for Company A is closest to:""",
        'tableData': {
            'headers': ['Balance Sheet Item', 'Company A (%)', 'Company B (%)', 'Industry Average (%)'],
            'rows': [
                ['Cash and cash equivalents', '5', '5', '7'],
                ['Marketable securities', '5', '0', '2'],
                ['Accounts receivable, net', '5', '15', '12'],
                ['Inventories', '15', '20', '16'],
                ['Prepaid expenses', '5', '15', '11'],
                ['Total current assets', '35', '55', '48'],
                ['Property, plant, and equipment, net', '40', '35', '37'],
                ['Goodwill', '25', '0', '8'],
                ['Other assets', '0', '10', '7'],
                ['Total assets', '100', '100', '100'],
                ['Accounts payable', '10', '10', '10'],
                ['Short-term debt', '25', '10', '15'],
                ['Accrued expenses', '0', '5', '3'],
                ['Total current liabilities', '35', '25', '28'],
                ['Long-term debt', '45', '20', '28'],
                ['Other non-current liabilities', '0', '10', '7'],
                ['Total liabilities', '80', '55', '63'],
                ['Total shareholders’ equity', '20', '45', '37'],
                ['Total liabilities and equity', '100', '100', '100']
            ],
            'caption': 'Exhibit 1: Balance Sheet and Industry Average (% of Total Assets)'
        },
        'explanation': """Solution
A. Correct. The quick ratio is defined as:
$$\\text{Quick Ratio} = \\frac{\\text{Cash} + \\text{Marketable Securities} + \\text{Receivables}}{\\text{Current Liabilities}}$$
From Exhibit 1 for Company A:
- Cash and cash equivalents = 5%
- Marketable securities = 5%
- Accounts receivable = 5%
- Total Quick Assets = 5% + 5% + 5% = 15%
- Total Current Liabilities = 35%

$$\\text{Quick Ratio} = \\frac{15\\%}{35\\%} = 0.4286 \\approx 0.43$$

B. Incorrect because it includes inventories (15%): $(15\\% + 15\\%) / 35\\% = 30\\% / 35\\% = 0.86$.
C. Incorrect because it divides total current assets by current liabilities: 35% / 35% = 1.00 (current ratio)."""
    },

    # 5. Pinkerly Inc.
    'MOCK7-S1-Q074': {
        'questionText': """Based on the financial statement information in Exhibit 1 for Pinkerly Inc., what are the total net adjustments that the company would make to net income in order to derive operating cash flow under the indirect method?

[TABLE]""",
        'tableData': {
            'headers': ['Financial Statement Item', '31 Dec 2017', '31 Dec 2018', 'Change'],
            'rows': [
                ['Net income (Income Statement)', '-', 'USD 30M', '-'],
                ['Depreciation expense', '-', 'USD 7M', '-'],
                ['Accounts receivable', 'USD 15M', 'USD 30M', '+USD 15M'],
                ['Inventory', 'USD 16M', 'USD 13M', '-USD 3M'],
                ['Accounts payable', 'USD 10M', 'USD 20M', '+USD 10M']
            ],
            'caption': 'Exhibit 1: Pinkerly Inc. Financial Statement Items (USD millions)'
        },
        'explanation': """Solution
A is correct. Under the indirect method, operating cash flow begins with Net Income ($30 million) and applies the following adjustments:
- Add non-cash depreciation: +USD 7 million
- Subtract increase in accounts receivable: -USD 15 million
- Add decrease in inventory: +USD 3 million
- Add increase in accounts payable: +USD 10 million
Total net adjustment to net income = +7 - 15 + 3 + 10 = +USD 5 million (Add USD 5 million).
Resulting operating cash flow = USD 30M + USD 5M = USD 35 million."""
    },

    # 6. Star Inc.
    'MOCK7-S1-Q076': {
        'questionText': """Based on the financial statement information in Exhibit 1 for Star Inc., what are the total net adjustments that the company would make to net income to derive operating cash flow under the indirect method?

[TABLE]""",
        'tableData': {
            'headers': ['Financial Statement Item', '31 Dec 2017', '31 Dec 2018', 'Change'],
            'rows': [
                ['Net income (Income Statement)', '-', 'USD 20M', '-'],
                ['Depreciation expense', '-', 'USD 2M', '-'],
                ['Accounts receivable', 'USD 25M', 'USD 22M', '-USD 3M'],
                ['Inventory', 'USD 10M', 'USD 14M', '+USD 4M'],
                ['Accounts payable', 'USD 8M', 'USD 13M', '+USD 5M']
            ],
            'caption': 'Exhibit 1: Star Inc. Financial Statement Items (USD millions)'
        },
        'explanation': """Solution
B is correct. Under the indirect method, the adjustments to net income ($20 million) are:
- Add non-cash depreciation: +USD 2 million
- Add decrease in accounts receivable: +USD 3 million
- Subtract increase in inventory: -USD 4 million
- Add increase in accounts payable: +USD 5 million
Total net adjustment to net income = +2 + 3 - 4 + 5 = +USD 6 million (Add USD 6 million).
Operating cash flow = USD 20M + USD 6M = USD 26 million."""
    },

    # 7. Cash payments table
    'MOCK7-S1-Q077': {
        'questionText': """In 2018, a company using US GAAP made cash payments of USD 6 million for salaries, USD 2 million for interest expense, and USD 4 million for income taxes. Additional information for the company is provided in Exhibit 1:

[TABLE]

Based only on the information provided, the company’s operating cash flow for 2018 is closest to:""",
        'tableData': {
            'headers': ['Financial Metric', '2017', '2018'],
            'rows': [
                ['Revenue', '42', '37'],
                ['Cost of goods sold', '18', '16'],
                ['Inventory', '36', '40'],
                ['Accounts receivable', '22', '19'],
                ['Accounts payable', '14', '12']
            ],
            'caption': 'Exhibit 1: Financial Statement Excerpts (USD millions)'
        },
        'explanation': """Solution
A is correct. Under US GAAP, operating cash flow = Cash collected from customers - Cash paid to suppliers - Cash paid for salaries - Cash paid for interest - Cash paid for taxes:
1. Cash collected from customers = Revenue - Increase in AR = 37 - (19 - 22) = 37 - (-3) = USD 40 million.
2. Purchases = COGS + Increase in Inventory = 16 + (40 - 36) = USD 20 million.
   Cash paid to suppliers = Purchases - Increase in AP = 20 - (12 - 14) = 20 - (-2) = USD 22 million.
3. Total cash outflows = Suppliers (22) + Salaries (6) + Interest (2) + Taxes (4) = USD 34 million.
Operating Cash Flow = USD 40M - USD 34M = USD 6 million."""
    },

    # 8. Boulder Inc. capital structure
    'MOCK7-S1-Q088': {
        'questionText': f"{TEXT_BOULDER_MD}\n\nThe WACC of the unleveraged firm, prior to the debt issue, is closest to:",
        'tableData': TABLE_BOULDER,
        'explanation': """Solution
B is correct. The after-tax cash flows for the unlevered company are:
$$\\text{CF}(1 - t) = \\$6\\text{ million} \\times (1 - 0.30) = \\$4.2\\text{ million}$$
Since the cash flows are assumed to be perpetual and the firm is all-equity ($V_U = \\$45\\text{ million}$):
$$r_{\\text{WACC}} = r_0 = \\frac{\\text{CF}(1 - t)}{V_U} = \\frac{\\$4.2\\text{ million}}{\\$45\\text{ million}} = 9.333\\% \\approx 9.33\\%$$
Since this is an unleveraged firm, the cost of equity is equal to WACC."""
    },
    'MOCK7-S1-Q089': {
        'questionText': f"{TEXT_BOULDER_MD}\n\nThe use of the $15 million of debt financing increases the value of Boulder by ____________ over its unlevered value. Ignore the costs of financial distress.",
        'tableData': TABLE_BOULDER,
        'explanation': """Solution
A is correct. According to MM Proposition I with corporate taxes (ignoring distress costs), the value of the levered firm exceeds the unlevered firm by the present value of the debt tax shield ($t \\times D$):
$$\\Delta V = t D = 0.30 \\times \\$15\\text{ million} = \\$4.5\\text{ million}$$
Thus, debt financing increases the value of Boulder by $4.5 million over the unlevered firm."""
    },
    'MOCK7-S1-Q090': {
        'questionText': f"{TEXT_BOULDER_MD}\n\nIncluding the present value of the cost of distress, the levered value of Boulder is closest to:",
        'tableData': TABLE_BOULDER,
        'explanation': """Solution
A is correct. With financial distress included, the static trade-off theory gives the levered firm value as:
$$V_L = V_U + t D - \\text{PV(Costs of financial distress)}$$
From the distress table, at $D = \\$15\\text{ million}$, the PV of distress costs is $0.5 million:
$$V_L = \\$45\\text{ million} + (0.30 \\times \\$15\\text{ million}) - \\$0.5\\text{ million} = \\$45\\text{M} + \\$4.5\\text{M} - \\$0.5\\text{M} = \\$49.0\\text{ million}$$"""
    },

    # 9. Session 2 Order book & limit orders
    'MOCK7-S2-Q011': {
        'questionText': """Consider an order-driven market that allows hidden orders. The following four sell limit orders on a particular stock are currently standing in the book:

[TABLE]

Under price-display-time precedence, which order will execute first against an incoming market buy order?""",
        'tableData': {
            'headers': ['Order', 'Time Entered', 'Limit Price (£)', 'Special Instruction'],
            'rows': [
                ['I', '9:52:01', '20.33', 'Displayed'],
                ['II', '9:52:08', '20.29', 'Hidden order'],
                ['III', '9:53:04', '20.29', 'Displayed'],
                ['IV', '9:53:49', '20.29', 'Displayed']
            ],
            'caption': 'Standing Sell Limit Orders'
        },
        'explanation': "Solution\nB is correct. In order precedence rules, price has primary priority (lowest price for sell orders). Orders II, III, and IV all have the lowest price (£20.29). Between orders at the same price, displayed orders take precedence over hidden orders. Among displayed orders at £20.29, Order III arrived before Order IV. Therefore, Order III has precedence over Order II (hidden) and Order IV (later time)."
    },

    'MOCK7-S2-Q013': {
        'questionText': """A market has the following limit orders standing on its book for a particular stock:

[TABLE]

Ian submits a day limit order to sell 1,000 shares at a limit price of £19.83. Assuming no other orders arrive, Ian’s average execution trade price is closest to:""",
        'tableData': {
            'headers': ['Buyer', 'Bid Size (Shares)', 'Limit Price (£)', 'Offer Size (Shares)', 'Seller'],
            'rows': [
                ['Keith', '1,000', '19.70', '-', '-'],
                ['Paul', '200', '19.84', '-', '-'],
                ['Ann', '400', '19.89', '-', '-'],
                ['Mary', '300', '20.02', '-', '-'],
                ['-', '-', '20.03', '800', 'Jack'],
                ['-', '-', '20.11', '1,100', 'Margaret'],
                ['-', '-', '20.16', '400', 'Jeff']
            ],
            'caption': 'Limit Order Book'
        },
        'explanation': """Solution
C is correct. Ian's sell limit order at £19.83 will fill against standing buy orders with prices $\\ge$ £19.83, in order of highest price:
1. 300 shares @ £20.02 (Mary)
2. 400 shares @ £19.89 (Ann)
3. 200 shares @ £19.84 (Paul)
Total filled so far = 300 + 400 + 200 = 900 shares.
Keith's bid is £19.70, which is below Ian's limit price of £19.83, so the remaining 100 shares remain unfilled.
Total proceeds for 900 shares = $(300 \\times 20.02) + (400 \\times 19.89) + (200 \\times 19.84) = 6,006 + 7,956 + 3,968 = £17,930$.
Average trade price = $17,930 / 900 = £19.922 \\approx £19.92$."""
    },

    # 10. Able, Baker, Charlie index
    'MOCK7-S2-Q021': {
        'questionText': """An analyst gathers the following information for an equal-weighted index comprised of assets Able, Baker, and Charlie:

[TABLE]

The price return of the index is:""",
        'tableData': {
            'headers': ['Security', 'Beginning Price (€)', 'End Price (€)', 'Dividends (€)'],
            'rows': [
                ['Able', '10.00', '12.00', '0.75'],
                ['Baker', '20.00', '19.00', '1.00'],
                ['Charlie', '30.00', '30.00', '2.00']
            ],
            'caption': 'Equal-Weighted Index Constituents'
        },
        'explanation': """Solution
B is correct. In an equal-weighted index, the price return is the arithmetic mean of the price returns of the constituent securities:
- Return Able: $(12.00 - 10.00) / 10.00 = +20.0\\%$
- Return Baker: $(19.00 - 20.00) / 20.00 = -5.0\\%$
- Return Charlie: $(30.00 - 30.00) / 30.00 = 0.0\\%$
$$\\text{Index Price Return} = \\frac{20.0\\% + (-5.0\\%) + 0.0\\%}{3} = \\frac{15.0\\%}{3} = 5.0\\%$$"""
    },
    'MOCK7-S2-Q022': {
        'questionText': """An analyst gathers the following information for an equal-weighted index comprised of assets Able, Baker, and Charlie:

[TABLE]

The total return of the index is:""",
        'tableData': {
            'headers': ['Security', 'Beginning Price (€)', 'End Price (€)', 'Dividends (€)'],
            'rows': [
                ['Able', '10.00', '12.00', '0.75'],
                ['Baker', '20.00', '19.00', '1.00'],
                ['Charlie', '30.00', '30.00', '2.00']
            ],
            'caption': 'Equal-Weighted Index Constituents'
        },
        'explanation': """Solution
C is correct. In an equal-weighted index, the total return is the arithmetic average of the total returns (price return + dividend yield) of each asset:
- Total Return Able: $(12.00 - 10.00 + 0.75) / 10.00 = 2.75 / 10.00 = 27.5\\%$
- Total Return Baker: $(19.00 - 20.00 + 1.00) / 20.00 = 0.00 / 20.00 = 0.0\\%$
- Total Return Charlie: $(30.00 - 30.00 + 2.00) / 30.00 = 2.00 / 30.00 = 6.67\\%$
$$\\text{Index Total Return} = \\frac{27.5\\% + 0.0\\% + 6.67\\%}{3} = \\frac{34.17\\%}{3} = 11.39\\%$$"""
    },

    # 11. QWE Company bond
    'MOCK7-S2-Q035': {
        'questionText': """An analyst is analyzing a three-year, 2.25% annual coupon bond issued by QWE Company. Currently, the bond’s yield-to-maturity is 2.707%. The three-year swap rate is 1.840%. Government spot rates are shown in the table below:

[TABLE]

The G-spread (in basis points) for the QWE bond is closest to:""",
        'tableData': {
            'headers': ['Maturity', 'Government Spot Rate'],
            'rows': [
                ['1Y', '0.899%'],
                ['2Y', '1.260%'],
                ['3Y', '1.904%']
            ],
            'caption': 'Government Spot Yield Curve'
        },
        'explanation': """Solution
A is correct. The G-spread is the yield spread of the corporate bond over an interpolated government bond of the same maturity:
$$\\text{G-spread} = \\text{Corporate YTM} - \\text{Government Yield} = 2.707\\% - 1.904\\% = 0.803\\% = 80.3\\text{ bps} \\approx 80\\text{ bps}$$"""
    },
    'MOCK7-S2-Q036': {
        'questionText': """An analyst is analyzing a three-year, 2.25% annual coupon bond issued by QWE Company. Currently, the bond’s yield-to-maturity is 2.707%. The three-year benchmark swap rate is 1.840%.

The I-spread (in basis points) for the QWE bond is closest to:""",
        'explanation': """Solution
C is correct. The I-spread is the yield spread of a bond over the standard swap rate in the same currency and with the same tenor:
$$\\text{I-spread} = \\text{Corporate YTM} - \\text{Swap Rate} = 2.707\\% - 1.840\\% = 0.867\\% = 86.7\\text{ bps} \\approx 87\\text{ bps}$$"""
    },
    'MOCK7-S2-Q037': {
        'questionText': """An analyst is analyzing a three-year, 2.25% annual coupon bond issued by QWE Company with government spot rates of 1Y = 0.899%, 2Y = 1.260%, and 3Y = 1.904%. If the price of the QWE bond is 98.70% of par, its zero-volatility spread (Z-spread, in basis points) is closest to:

[TABLE]""",
        'tableData': {
            'headers': ['Maturity', 'Government Spot Rate'],
            'rows': [
                ['1Y', '0.899%'],
                ['2Y', '1.260%'],
                ['3Y', '1.904%']
            ],
            'caption': 'Government Spot Rates'
        },
        'explanation': """Solution
B is correct. The Z-spread is the constant spread added to each spot rate along the government curve that discounts the bond's cash flows to its market price (98.70):
$$98.70 = \\frac{2.25}{(1 + 0.00899 + Z)^1} + \\frac{2.25}{(1 + 0.01260 + Z)^2} + \\frac{102.25}{(1 + 0.01904 + Z)^3}$$
Solving for $Z$ yields $Z = 0.0082 = 82\\text{ bps}$."""
    },

    # 12. Floating-rate note
    'MOCK7-S2-Q041': {
        'questionText': """A fixed-income portfolio manager is looking to value a one-year US dollar-denominated floating-rate note that has quarterly payments based on 90-day MRR plus 80 bps. Assume the following information:
- 90-day MRR: 2.50%
- Quoted Margin (QM): 80 bps (0.80%)
- Discount Margin (DM): 100 bps (1.00%)
- Face Value: USD 100

The price of the FRN per 100 of par value is closest to:""",
        'explanation': """Solution
B is correct. The quarterly coupon payment is:
$$\\text{PMT} = \\frac{(\\text{MRR} + \\text{QM}) \\times \\text{FV}}{m} = \\frac{(0.025 + 0.008) \\times 100}{4} = \\frac{3.30}{4} = 0.825$$
The quarterly discount rate is:
$$r = \\frac{\\text{MRR} + \\text{DM}}{m} = \\frac{0.025 + 0.010}{4} = \\frac{0.035}{4} = 0.00875$$
With $N = 4$ quarters, discounting the 4 payments of 0.825 plus face value of 100 at $r = 0.875\\%$:
$$\\text{PV} = \\frac{0.825}{1.00875} + \\frac{0.825}{(1.00875)^2} + \\frac{0.825}{(1.00875)^3} + \\frac{100.825}{(1.00875)^4} = 99.804$$"""
    },

    # 13. Zero rates
    'MOCK7-S2-Q055': {
        'questionText': """At time t = 0, an analyst observes the following spot zero rates over three periods:

[TABLE]

The implied forward rate between Period 1 and Period 2 is closest to:""",
        'tableData': {
            'headers': ['Period', 'Zero Rate'],
            'rows': [
                ['Period 1', '2.2727%'],
                ['Period 2', '3.0323%'],
                ['Period 3', '3.6355%']
            ],
            'caption': 'Spot Zero Rates'
        },
        'explanation': """Solution
B is correct. The one-period implied forward rate one period from today (1y1y) is:
$$1 + \\text{IFR}_{1,1} = \\frac{(1 + z_2)^2}{1 + z_1} = \\frac{(1.030323)^2}{1.022727} = \\frac{1.061565}{1.022727} = 1.037976 \\implies \\text{IFR}_{1,1} = 3.80\\%$$"""
    },

    # 14. Uncorrelated portfolio standard deviation
    'MOCK7-S2-Q073': {
        'questionText': "An investor constructs an equal-weighted portfolio of two risky securities ($w_1 = 0.50, w_2 = 0.50$), each having an expected standard deviation of returns of 20%. If the two securities are uncorrelated ($\\rho = 0$), the expected standard deviation of the equal-weighted portfolio is closest to:",
        'explanation': """Solution
B is correct. For a two-asset portfolio with equal weights and zero correlation:
$$\\sigma_p = \\sqrt{w_1^2 \\sigma_1^2 + w_2^2 \\sigma_2^2 + 2 w_1 w_2 \\rho \\sigma_1 \\sigma_2}$$
$$\\sigma_p = \\sqrt{(0.50)^2 (20\\%)^2 + (0.50)^2 (20\\%)^2 + 0} = \\sqrt{0.25(400) + 0.25(400)} = \\sqrt{100 + 100} = \\sqrt{200} = 14.14\\%$$"""
    }
}
