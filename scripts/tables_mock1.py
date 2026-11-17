MOCK1_TABLES = {
    'MOCK1-S1-Q069': {
        'headers': ['Year', 'Price (€)'],
        'rows': [['1', '6'], ['2', '10'], ['3', '12']],
        'intro': 'An analyst gathers the following year-end prices for a non-dividend-paying stock that was purchased at the end of Year 1 and sold at the end of Year 3:',
        'prompt': 'Which of the following returns is the largest?'
    },
    'MOCK1-S1-Q038': {
        'headers': ['Variable', 'Coefficient', 'Standard Error'],
        'rows': [['Intercept', '-0.5778', '0.3479'], ['Inflation rate', '1.1300', '0.1806']],
        'caption': 'Simple Linear Regression Results (35 Months)',
        'intro': "An analyst runs a simple linear regression using 35 months of data to assess a country's short-term interest rate as a function of its inflation rate, with the following results:",
        'prompt': 'Critical t-values for a 1% level of significance:\n• One-sided, left side: -2.445\n• One-sided, right side: +2.445\n• Two-sided: ±2.733\n\nAt a 99% confidence level, the analyst should reject the null hypothesis that:'
    },
    'MOCK1-S1-Q064': {
        'headers': ['Year', 'Return'],
        'rows': [['1', '5%'], ['2', '-2%'], ['3', '3%'], ['4', '8%']],
        'intro': 'An analyst gathers the following annual returns on a stock:',
        'prompt': 'If the annual target return is 4%, the sample target semideviation of returns is closest to:'
    },
    'MOCK1-S1-Q082': {
        'headers': ['Year', 'Beginning-of-Year Inflow', 'Beginning-of-Year Outflow', 'Return for Year'],
        'rows': [['1', '€10,000', '€0', '-22%'], ['2', '€0', '€1,000', '24%']],
        'caption': 'Account Cash Flows and Annual Returns',
        'intro': 'An investor has the following cash flows and returns for a new account:',
        'prompt': 'The account balance at the end of the second year is closest to:'
    },
    'MOCK1-S1-Q087': {
        'headers': ['Asset Class', 'Allocation Weight', 'Expected Return', 'Correlation with Equities'],
        'rows': [
            ['Equities', '45%', '16%', '100%'],
            ['Mortgages', '25%', '12%', '30%'],
            ['Cash and equivalents', '30%', '2%', '10%']
        ],
        'caption': 'Portfolio Asset Allocation and Expected Returns',
        'intro': 'The following information is available for a portfolio:',
        'prompt': 'The expected return on the portfolio is closest to:'
    },
    'MOCK1-S1-Q030': {
        'headers': ['Financial Metric', 'Value'],
        'rows': [['ROE', '6%'], ['ROA', '4%'], ['Average total assets', '€600,000']],
        'intro': 'An analyst gathers the following information about a company:',
        'prompt': 'Based only on this information, average total liabilities are:'
    },
    'MOCK1-S1-Q047': {
        'headers': ['Financial Metric', 'Amount'],
        'rows': [
            ['Net income', '$3,100,000'],
            ['Cash dividends paid on common stock', '$775,000'],
            ['Cash dividends paid on preferred stock', '$500,000'],
            ['Common shares outstanding on 1 January', '1,000,000']
        ],
        'caption': 'Company Financial Data for Year Ended 31 December',
        'intro': 'An analyst gathers the following information about a company for the fiscal year ended 31 December:',
        'prompt': 'If a 2-for-1 stock split occurred on 1 July, basic earnings per share for the fiscal year is closest to:'
    },
    'MOCK1-S1-Q051': {
        'headers': ['Contract Item', 'Amount ($ millions)'],
        'rows': [
            ['Contract price', '108'],
            ['Expected total costs', '70'],
            ['Actual costs incurred in Year 1', '28'],
            ['Bonus for on-time completion', '6']
        ],
        'caption': '3-Year Construction Contract Terms',
        'intro': "An analyst gathers the following information (in millions) about a company's 3-year construction contract:",
        'prompt': 'Costs are an appropriate measure of progress toward completion. The construction company has only limited experience with similar contracts and knows that many factors outside its control could cause delay. Assuming it is highly probable that revenue will not be subsequently reversed, revenue (in millions) recognized in Year 1 is most likely:'
    },
    'MOCK1-S1-Q067': {
        'headers': ['Current Asset Item', 'Amount (£ millions)'],
        'rows': [
            ['Cash', '800'],
            ['Short-term marketable securities', '400'],
            ['Receivables', '200'],
            ['Inventories', '700']
        ],
        'caption': 'Current Assets Summary',
        'intro': "An analyst gathers the following information (in £ millions) about a company's current assets:",
        'prompt': 'If current liabilities are £500 million, the quick ratio is:'
    },
    'MOCK1-S1-Q078': {
        'headers': ['Financial Metric', 'Forecasted Value'],
        'rows': [
            ['Net profit margin', '18%'],
            ['Depreciation', '$6 million'],
            ['Decrease in working capital', '$1.5 million'],
            ['Increase in fixed capital', '$6 million'],
            ['Market share', '9%']
        ],
        'caption': 'Company Forecast Data',
        'intro': 'An analyst forecasts the following results for a company:',
        'prompt': "If total industry sales are forecasted to be $3.3 billion and the company has no interest expense, the company's forecasted free cash flow to the firm is closest to:"
    },
    'MOCK1-S1-Q085': {
        'headers': ['Financial Metric (€ thousands)', 'Year 2', 'Year 1'],
        'rows': [
            ['Cost of sales', '1,250', '1,000'],
            ['Cost of inventory', '225', '375'],
            ['Net realizable value of inventory', '300', '325']
        ],
        'caption': 'Inventory and Cost of Sales Data',
        'intro': 'An analyst gathers the following information (in € thousands) about an electronics manufacturing company:',
        'prompt': 'Changes to the allowance for inventory obsolescence have already been reflected in cost of sales. The inventory turnover (based on average inventory) for Year 2 is closest to:'
    },
    'MOCK1-S1-Q083': {
        'headers': ['Parameter', 'Value'],
        'rows': [
            ['Before-tax cost of debt', '5%'],
            ['Marginal tax rate', '30%'],
            ['Cost of equity', '8%'],
            ['Target debt-to-equity ratio', '50%']
        ],
        'caption': 'Capital Structure and Costs',
        'intro': 'An analyst gathers the following information about a company:',
        'prompt': "The company's WACC is equal to:"
    },
    'MOCK1-S1-Q084': {
        'headers': ['Company', 'Year 1 Revenue ($M)', 'Year 2 Revenue ($M)', 'Year 3 Revenue ($M)', 'Year 3 Debt/Capital'],
        'rows': [
            ['Company 1', '10', '11', '9', '0%'],
            ['Company 2', '30', '36', '44', '8%'],
            ['Company 3', '100', '95', '97', '25%']
        ],
        'caption': 'Industry Peer Lifecycle Data',
        'intro': 'An analyst gathers the following information about three companies in the same industry but at different stages of their life cycles:',
        'prompt': 'The company in the growth phase of its lifecycle is most likely:'
    },
    'MOCK1-S1-Q034': {
        'headers': ['Financial Item', 'Amount (€ millions)'],
        'rows': [
            ['Total revenue', '100'],
            ['Total variable costs', '75'],
            ['Total fixed costs', '40']
        ],
        'caption': 'Firm Cost and Revenue Structure',
        'intro': 'An analyst gathers the following information (in € millions) about a firm:',
        'prompt': 'All else being equal, the firm will most likely:'
    },
    'MOCK1-S1-Q039': {
        'headers': ['Economic Variable', 'Rate'],
        'rows': [
            ['Real trend growth rate', '0.5%'],
            ["Central bank's policy rate", '1.5%']
        ],
        'intro': 'An analyst gathers the following data about an economy:',
        'prompt': "If monetary policy is expansionary, the central bank's inflation target is:"
    },
    'MOCK1-S1-Q050': {
        'headers': ['Financial Market Variable', 'Value'],
        'rows': [
            ['EUR/USD spot exchange rate', '0.9876'],
            ['180-day USD risk-free rate', '1.00%'],
            ['180-day EUR risk-free rate', '1.20%']
        ],
        'caption': 'Exchange and Interest Rate Market Data',
        'intro': 'An analyst gathers the following financial market information:\n\n*Note: EUR/USD is quoted as EUR per 1 USD.*',
        'prompt': 'The 180-day EUR/USD forward exchange rate is closest to:'
    },
    'MOCK1-S1-Q074': {
        'headers': ['Market', 'Number of Sellers', 'Non-price Competition'],
        'rows': [
            ['Market 1', 'Many', 'None'],
            ['Market 2', 'Few', 'Strong'],
            ['Market 3', 'Many', 'Strong']
        ],
        'caption': 'Market Structure Characteristics',
        'intro': 'An analyst gathers the following information about three markets:',
        'prompt': 'Which market is most likely monopolistically competitive?'
    },
    'MOCK1-S2-Q066': {
        'headers': ['Hedge Fund Parameter', 'Value'],
        'rows': [
            ['Beginning-of-year assets under management (AUM)', '$100 million'],
            ['High-water mark', '$110 million'],
            ['Annual return before fees', '20%'],
            ['Management fee (based on end-of-year AUM before fees)', '1%'],
            ['Incentive fee', '10%'],
            ['Hurdle rate', '5%']
        ],
        'caption': 'Hedge Fund Fee Terms',
        'intro': 'An analyst gathers the following information about a hedge fund:',
        'prompt': "If incentive fees are based on returns in excess of the hurdle rate and are calculated independent of management fees, the investor's net return for the year is:"
    },
    'MOCK1-S2-Q069': {
        'headers': ['Fee / AUM Metric', 'Value'],
        'rows': [
            ['Assets under management (AUM), beginning of Year 1', '$100 million'],
            ['AUM, end of Year 1', '$125 million'],
            ['AUM, end of Year 2', '$110 million'],
            ['Management fee (calculated on end-of-year AUM)', '2%'],
            ['Performance fee above high-water mark (net of fees)', '20%']
        ],
        'caption': 'Hedge Fund AUM and Fee Schedule',
        'intro': 'An analyst gathers the following information about a hedge fund established at the beginning of Year 1:',
        'prompt': 'The cumulative fee (in $ millions) earned by the hedge fund manager for the two years is closest to:'
    },
    'MOCK1-S2-Q043': {
        'headers': ['Time Period', 'Forward Rate'],
        'rows': [
            ['0y1y', '1.20%'],
            ['1y1y', '1.88%'],
            ['2y1y', '2.46%'],
            ['3y1y', '2.93%']
        ],
        'caption': 'One-Year Forward Curve Rates',
        'intro': 'An analyst gathers the following information about the forward curve for one-year rates:',
        'prompt': 'The price of a three-year, 5% annual-pay bond is closest to:'
    },
    'MOCK1-S2-Q054': {
        'headers': ['Bond', 'Payment Frequency', 'Principal Amortization'],
        'rows': [
            ['Bond 1', 'Monthly', 'Yes'],
            ['Bond 2', 'Quarterly', 'Yes'],
            ['Bond 3', 'Monthly', 'No']
        ],
        'caption': 'Bond Characteristics Comparison',
        'intro': 'An analyst gathers the following information about three bonds:',
        'prompt': 'All else being equal, the bond with the greatest reinvestment risk is most likely:'
    },
    'MOCK1-S2-Q023': {
        'headers': ['Option Parameter', 'Value'],
        'rows': [
            ['Risk-free rate per annum', '1.50%'],
            ['Exercise price', '$9.75'],
            ['9-month call option price', '$3.25']
        ],
        'intro': 'An investor gathers the following information:',
        'prompt': 'According to put-call-forward parity, the price of a 9-month fiduciary call is closest to:'
    },
    'MOCK1-S2-Q007': {
        'headers': ['Parameter', 'Value'],
        'rows': [
            ['Dividend per share (D0)', '$3.00'],
            ['Dividend payout ratio', '25%'],
            ['Equity beta', '1.6'],
            ['Expected risk-free rate of return', '3.5%'],
            ['Expected market rate of return', '9.0%'],
            ['Return on equity (ROE)', '7.0%']
        ],
        'caption': 'Gordon Growth Model Parameters',
        'intro': "An analyst gathers the following information about a company's common stock and the market:",
        'prompt': "Using the Gordon growth model, the stock's intrinsic value is closest to:"
    },
    'MOCK1-S2-Q010': {
        'headers': ['Preferred Share Feature', 'Value'],
        'rows': [
            ['Par value', '$100.00'],
            ['Annual dividend per share', '$6.00'],
            ['Current market price', '$85.71'],
            ['Maturity', '10 years']
        ],
        'caption': 'Preferred Shares Valuation Data',
        'intro': "An analyst gathers the following information about a company's preferred shares:",
        'prompt': "If the required rate of return is 7% and the company's marginal tax rate is 30%, the preferred shares are most likely:"
    },
    'MOCK1-S2-Q018': {
        'headers': ['Portfolio / Benchmark', 'Return', 'Standard Deviation of Returns', 'Beta'],
        'rows': [
            ['Portfolio', '11%', '4%', '1.2'],
            ['Market', '10%', '3%', '1.0']
        ],
        'caption': 'Portfolio vs Market Performance Metrics',
        'intro': 'An investor gathers the following information about a portfolio and the market:',
        'prompt': "If the risk-free rate is 3%, Jensen's alpha for the portfolio is:"
    },
    'MOCK1-S2-Q037': {
        'headers': ['Security', 'Standard Deviation', 'Portfolio Weight'],
        'rows': [
            ['Security A', '16%', '60%'],
            ['Security B', '27%', '40%']
        ],
        'caption': 'Two-Asset Portfolio Characteristics',
        'intro': 'An analyst gathers the following information about a portfolio:',
        'prompt': "If the portfolio's standard deviation of returns is 20.4%, the correlation between the securities is closest to:"
    },
    'MOCK1-S2-Q050': {
        'headers': ['Security', 'Beginning Price', 'Ending Price', 'Shares Outstanding'],
        'rows': [
            ['Security 1', '$50', '$60', '300'],
            ['Security 2', '$75', '$95', '350'],
            ['Security 3', '$60', '$65', '400']
        ],
        'caption': 'Index Constituent Securities',
        'intro': 'An analyst gathers the following information about an index composed of three securities:',
        'prompt': 'If the number of constituent shares is constant, the weighting method that results in the highest return is:'
    },
    'MOCK1-S2-Q021': {
        'headers': ['Financial Metric (£ millions)', 'Amount'],
        'rows': [
            ['Net income', '1,500'],
            ['Average total assets', '11,500'],
            ['Average shareholders\' equity', '7,500']
        ],
        'caption': 'Company Financial Highlights',
        'intro': "An analyst gathers the following information (in £ millions) about a company's fiscal year:",
        'prompt': 'If the dividend payout ratio is 45%, the sustainable growth rate is closest to:'
    },
    'MOCK1-S2-Q088': {
        'headers': ['Bid Volume', 'Limit Price (CHF)', 'Ask Volume'],
        'rows': [
            ['—', '42.76', '6,800'],
            ['—', '42.68', '9,100'],
            ['—', '42.64', '6,600'],
            ['—', '42.60', '2,400'],
            ['2,000', '42.56', '—'],
            ['4,000', '42.52', '—'],
            ['7,100', '42.44', '—'],
            ['5,000', '42.42', '—']
        ],
        'caption': "Trader's Order Book Depth",
        'intro': "The following is a trader's order book for a stock:",
        'prompt': 'She receives an order to sell 9,000 shares with a limit price of CHF42.52. The average price (in CHF) at which the trades will be executed is closest to:'
    }
}
