MOCK4_TABLES = {
    'MOCK4-S1-Q053': {
        'headers': ['Contract Item', 'Value'],
        'rows': [
            ['Contract price', '€1,000,000'],
            ['Estimated total costs', '€800,000'],
            ['Cash received in Year 1', '€270,000'],
            ['Work performed in Year 1', '30%']
        ],
        'caption': '2-Year Construction Contract Terms',
        'intro': 'An analyst gathers the following information about a 2-year construction contract:',
        'prompt': 'Work performed provides an appropriate measure of progress towards completing the contract and the performance obligations are satisfied over time. Assuming it is highly probable that revenue will not be subsequently reversed, revenue recognized in Year 1 is:'
    },
    'MOCK4-S1-Q067': {
        'headers': ['Observation #', 'Value'],
        'rows': [
            ['1', '1.0'],
            ['2', '2.0'],
            ['3', '2.0'],
            ['4', '3.0'],
            ['5', '4.0']
        ],
        'caption': 'Sample Variable Observations',
        'intro': 'An analyst gathers the following observations of a variable:',
        'prompt': 'The second quartile of the observations is closest to:'
    },
    'MOCK4-S1-Q036': {
        'headers': ['Risk Premium Component', 'Rate'],
        'rows': [
            ['Inflation premium', '1.5%'],
            ['Default risk premium', '2.0%'],
            ['Liquidity premium', '1.0%'],
            ['Maturity premium', '1.5%']
        ],
        'caption': 'Corporate Bond Risk Premiums',
        'intro': 'An analyst estimates the following risk premiums for a long-term corporate bond:',
        'prompt': 'If the short-term nominal risk-free interest rate is 4.0%, the yield on the bond is closest to:'
    },
    'MOCK4-S1-Q041': {
        'headers': ['Time Horizon', 'Continuously Compounded Return'],
        'rows': [
            ['r(0, 1)', '4.2%'],
            ['r(1, 2)', '3.0%'],
            ['r(2, 3)', '-1.0%']
        ],
        'caption': 'One-Period Returns Over Time',
        'intro': 'An analyst gathers the following one-period continuously compounded returns:',
        'prompt': 'The continuously compounded return from time t = 0 to time t = 3 is closest to:'
    },
    'MOCK4-S1-Q059': {
        'headers': ['Source', 'Degrees of Freedom', 'Sums of Squares', 'Mean Square'],
        'rows': [
            ['Regression', '1', '17.3009', '17.3009'],
            ['Error', '33', '20.2299', '0.6130'],
            ['Total', '34', '37.5308', '—']
        ],
        'caption': 'Simple Linear Regression ANOVA Table (n = 35 Months)',
        'intro': "An analyst runs a simple linear regression using 35 months of data to assess a country's short-term interest rate as a function of its inflation rate, with the following results:",
        'prompt': 'The value of the standard error of the estimate is closest to:'
    },
    'MOCK4-S1-Q062': {
        'headers': ['Probability', 'EPS ($)'],
        'rows': [
            ['0.10', '22.0'],
            ['0.90', '30.0']
        ],
        'caption': 'Company EPS Probability Distribution',
        'intro': "An analyst gathers the following probability distribution of a company's EPS:",
        'prompt': 'The standard deviation of EPS is closest to:'
    },
    'MOCK4-S1-Q066': {
        'headers': ['Sample Parameter', 'Value'],
        'rows': [
            ['Sample size', '30'],
            ['Sample mean', '2.27'],
            ['Sum of squared deviations from sample mean', '12.00']
        ],
        'caption': 'Lognormal Population Sample Statistics',
        'intro': 'An analyst gathers the following information about a sample from a population with a lognormal distribution:',
        'prompt': 'The standard error of the sample mean is closest to:'
    },
    'MOCK4-S1-Q072': {
        'headers': ['Year', 'Net Return (%)'],
        'rows': [
            ['2008', '-34.8%'],
            ['2009', '32.2%'],
            ['2010', '11.1%'],
            ['2011', '-1.4%']
        ],
        'caption': 'Large-Cap Equity Portfolio Annual Net Returns',
        'intro': 'An asset management firm generated the following annual returns in their US large-cap equity portfolio:',
        'prompt': 'The 2012 return needed to achieve a trailing five-year geometric mean annualized return of 5% when calculated at the end of 2012 is closest to:'
    },
    'MOCK4-S1-Q038': {
        'headers': ['Financial Item', 'Amount ($ millions)'],
        'rows': [
            ['Total assets', '1,200'],
            ['Total liabilities', '700'],
            ['Operating profit (EBIT)', '150'],
            ['Interest expense', '30']
        ],
        'caption': 'Selected Year-End Balance Sheet Data',
        'intro': 'Selected year-end financial data for a company is as follows:',
        'prompt': 'The interest coverage ratio is closest to:'
    },
    'MOCK4-S1-Q040': {
        'headers': ['Forecast Metric', 'Value'],
        'rows': [
            ['Projected unit sales growth', '5%'],
            ['Projected selling price change', '+2%'],
            ['Projected unit cost of goods sold change', '+3%']
        ],
        'caption': 'Company Operating Forecast Assumptions',
        'intro': 'An analyst uses the following information to forecast a company\'s operating results:',
        'prompt': "The analyst's gross margin forecast would be closest to:"
    },
    'MOCK4-S1-Q064': {
        'headers': ['Balance Sheet Item ($ millions)', 'Amount'],
        'rows': [
            ['Total assets', '120'],
            ['Total shareholders\' equity', '40'],
            ['Total liabilities', '80']
        ],
        'caption': 'Corporate Capitalization Summary',
        'intro': 'An analyst gathers the following information (in $ millions) about a company:',
        'prompt': 'The financial leverage ratio is:'
    },
    'MOCK4-S1-Q070': {
        'headers': ['Market Capitalization Metric (£ millions)', 'Amount'],
        'rows': [
            ['Current share price', '£25.00'],
            ['Shares outstanding', '40 million'],
            ['Total debt at market value', '£200 million']
        ],
        'caption': 'Company Market Capitalization Data',
        'intro': 'An analyst gathers the following information (in £ millions) about a company:',
        'prompt': 'The company\'s enterprise value is closest to:'
    },
    'MOCK4-S1-Q085': {
        'headers': ['Income Statement Metric', 'Amount ($)'],
        'rows': [
            ['Net sales', '10,000,000'],
            ['Cost of goods sold', '6,000,000'],
            ['Operating expenses', '2,500,000'],
            ['Net income', '900,000']
        ],
        'caption': 'Company Financial Data',
        'intro': 'The following data are available on a company:',
        'prompt': 'Under a common-size analysis, the value used for net sales is:'
    },
    'MOCK4-S1-Q043': {
        'headers': ['Capital Cost Input', 'Value'],
        'rows': [
            ['Cost of equity', '10.5%'],
            ['Pre-tax cost of debt', '6.0%'],
            ['Weight of debt (D/V)', '40%'],
            ['Marginal tax rate', '25%']
        ],
        'caption': 'WACC Estimation Parameters',
        'intro': 'An analyst gathers the following information about a company:',
        'prompt': "The company's WACC is closest to:"
    },
    'MOCK4-S1-Q054': {
        'headers': ['Company', 'Year 1 Revenue ($M)', 'Year 2 Revenue ($M)', 'Year 3 Revenue ($M)', 'Year 3 Debt/Capital'],
        'rows': [
            ['Company 1', '10', '11', '9', '0%'],
            ['Company 2', '30', '36', '44', '8%'],
            ['Company 3', '100', '95', '97', '25%']
        ],
        'caption': 'Industry Peer Revenue and Leverage Comparison',
        'intro': 'An analyst gathers the following information about three companies in the same industry but at different stages of their life cycles:',
        'prompt': 'Based only on this information, the company with the greatest capacity to absorb additional leverage in Year 4 is most likely:'
    },
    'MOCK4-S1-Q065': {
        'headers': ['Current Item (€ millions)', 'Company 1', 'Company 2', 'Company 3'],
        'rows': [
            ['Cash and short-term securities', '50', '60', '90'],
            ['Accounts receivable', '30', '70', '40'],
            ['Inventory', '40', '20', '60'],
            ['Current liabilities', '60', '90', '100']
        ],
        'caption': 'Three Companies Working Capital Comparison',
        'intro': 'An analyst gathers the following information (in € millions) about three companies:',
        'prompt': 'The company with the highest quick ratio is:'
    },
    'MOCK4-S1-Q083': {
        'headers': ['Period', 'After-Tax Cash Flow ($)'],
        'rows': [
            ['Year 0 (Outlay)', '-50,000'],
            ['Year 1', '15,000'],
            ['Year 2', '20,000'],
            ['Year 3', '25,000'],
            ['Year 4', '10,000']
        ],
        'caption': 'Capital Project Cash Flows',
        'intro': 'A project offers the following incremental after-tax cash flows:',
        'prompt': 'If the required rate of return is 10%, the project\'s net present value (NPV) is closest to:'
    },
    'MOCK4-S1-Q081': {
        'headers': ['Exchange Rate Pair', 'Spot Rate'],
        'rows': [
            ['AUD/USD', '1.3889'],
            ['AUD/EUR', '1.6393']
        ],
        'caption': 'Spot Exchange Rates',
        'intro': 'An analyst gathers the following exchange rate information:\n\n*Note: Quotes are given as units of AUD per 1 foreign currency unit.*',
        'prompt': 'The USD is expected to depreciate against:'
    },
    'MOCK4-S1-Q086': {
        'headers': ['Financial Statement Metric', 'Amount ($ thousands)'],
        'rows': [
            ['Net income', '1,200'],
            ['Depreciation', '400'],
            ['Cash flow from operations', '1,500'],
            ['Average total assets', '10,000']
        ],
        'caption': 'Operating and Asset Data',
        'intro': 'The following financial statement data are available for a company:',
        'prompt': "The company's cash return on assets ratio is closest to:"
    },
    'MOCK4-S1-Q090': {
        'headers': ['FX Quote Component', 'Value'],
        'rows': [
            ['CAD/EUR spot rate', '1.4500'],
            ['CAD/EUR 12-month forward points', '85.0']
        ],
        'caption': 'CAD/EUR Exchange Market Data',
        'intro': 'An analyst gathers the following information:\n\n*Note: CAD/EUR quote is CAD per EUR.*',
        'prompt': 'The CAD/EUR 12-month forward rate is closest to:'
    },
    'MOCK4-S2-Q025': {
        'headers': ['Bond', 'Market Value ($)', 'Modified Duration'],
        'rows': [
            ['Bond 1', '2,000,000', '3.5'],
            ['Bond 2', '3,000,000', '5.2'],
            ['Bond 3', '4,000,000', '7.8'],
            ['Bond 4', '1,000,000', '2.0']
        ],
        'caption': 'Bond Portfolio Duration Schedule',
        'intro': 'An analyst gathers the following information for a portfolio of four bonds:',
        'prompt': 'The average (annual) modified duration of the portfolio is closest to:'
    },
    'MOCK4-S2-Q027': {
        'headers': ['Bond Type', 'Yield to Maturity', 'Maturity'],
        'rows': [
            ['Corporate bond', '5.80%', '5 years'],
            ['Benchmark US Treasury note', '4.20%', '5 years']
        ],
        'caption': 'Bond Yields and Benchmarks',
        'intro': 'An analyst gathers the following information about US bonds:',
        'prompt': 'Assuming annual interest payments, the G-spread is closest to:'
    },
    'MOCK4-S2-Q063': {
        'headers': ['Operating Metric ($ thousands)', 'Year 1', 'Year 2'],
        'rows': [
            ['Operating income', '255', '234'],
            ['Depreciation and amortization', '432', '677'],
            ['Interest expense', '170', '156']
        ],
        'caption': 'Operating and Debt Service Data',
        'intro': 'An analyst gathers the following information about a company (in $ thousands):',
        'prompt': "Based on the interest coverage ratio using EBITDA, the company's creditworthiness has:"
    },
    'MOCK4-S2-Q029': {
        'headers': ['Option Variable', 'Value'],
        'rows': [
            ['Forward price', '1.2000 USD/EUR'],
            ['Strike price', '1.2250 USD/EUR'],
            ['Risk-free rate', '5%'],
            ['Call premium', '0.0500 USD/EUR']
        ],
        'caption': '2-Year FX Option Contract Terms',
        'intro': 'An analyst gathers the following data for a 2-year option contract:\n\n*Note: USD/EUR is USD per 1 EUR.*',
        'prompt': 'The put premium is closest to:'
    },
    'MOCK4-S2-Q051': {
        'headers': ['Security', 'Security A', 'Security B', 'Security C'],
        'rows': [
            ['Security A', '1.00', '0.40', '-0.20'],
            ['Security B', '0.40', '1.00', '0.60'],
            ['Security C', '-0.20', '0.60', '1.00']
        ],
        'caption': 'Returns Correlation Matrix',
        'intro': 'A correlation matrix of the returns for securities A, B, and C is given below:',
        'prompt': 'An equal allocation of which two securities will achieve the lowest portfolio risk?'
    },
    'MOCK4-S2-Q067': {
        'headers': ['Asset / Portfolio', 'Expected Return', 'Beta'],
        'rows': [
            ['Existing portfolio', '10%', '1.0'],
            ['New asset', '14%', '1.5']
        ],
        'caption': 'Portfolio Enhancement Analysis',
        'intro': 'An analyst gathers the following information about adding an asset to an existing portfolio:',
        'prompt': "If the asset is added to the portfolio, the portfolio's beta will:"
    },
    'MOCK4-S2-Q011': {
        'headers': ['Forecast Outcome', 'Bear Case', 'Base Case', 'Bull Case'],
        'rows': [
            ['Sales (in € millions)', '280', '350', '400'],
            ['EBITDA margin (%)', '10%', '18%', '25%'],
            ['Debt to capital (%)', '75%', '60%', '55%']
        ],
        'caption': 'Forecast Outcome Scenarios',
        'intro': 'An analyst forecasts different outcomes for a company next year:',
        'prompt': 'This forecast table is best described as a:'
    },
    'MOCK4-S2-Q017': {
        'headers': ['Stock', 'Shares Outstanding', '% in Market Float', 'Beginning Price ($)', 'Ending Price ($)', 'Dividends ($)'],
        'rows': [
            ['Stock A', '5,000', '90%', '40.00', '45.00', '1.00'],
            ['Stock B', '2,000', '100%', '68.00', '60.00', '0.50']
        ],
        'caption': 'Float-Adjusted Index Stocks Data',
        'intro': 'The data for two stocks in an index are as follows:',
        'prompt': 'Assuming the beginning value of the float-adjusted market-capitalization-weighted equity index is 100, the ending value is closest to:'
    },
    'MOCK4-S2-Q035': {
        'headers': ['Financial Ratio', 'Value'],
        'rows': [
            ['Return on assets (ROA)', '8%'],
            ['Financial leverage ratio', '1.2'],
            ['Dividend payout ratio', '35%']
        ],
        'caption': 'Corporate Ratios Summary',
        'intro': 'An analyst gathers the following information about a company:',
        'prompt': 'The sustainable growth rate is closest to:'
    },
    'MOCK4-S2-Q041': {
        'headers': ['Metric', 'Value'],
        'rows': [
            ['Current earnings per share (EPS)', '$5.00'],
            ['Current dividend per share (DPS)', '$3.00'],
            ['Required rate of return', '15.0%'],
            ['Return on equity (ROE)', '17.5%']
        ],
        'caption': 'Dividend Discount Model Inputs',
        'intro': 'An investor gathers the following information about a company:',
        'prompt': "Using the dividend discount model, the value of the company's stock is closest to:"
    }
}
