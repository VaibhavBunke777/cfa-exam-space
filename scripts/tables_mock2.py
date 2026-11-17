MOCK2_TABLES = {
    'MOCK2-S1-Q048': {
        'headers': ['Portfolio', 'Expected Annual Return', 'Standard Deviation of Returns'],
        'rows': [
            ['Portfolio X', '10%', '12%'],
            ['Portfolio Y', '12%', '16%'],
            ['Portfolio Z', '14%', '20%']
        ],
        'caption': 'Three Portfolios Return and Risk Data',
        'intro': 'An analyst gathers the following information about three portfolios:',
        'prompt': 'If the shortfall level is 5%, which portfolio has the largest safety-first ratio?'
    },
    'MOCK2-S1-Q072': {
        'headers': ['Probability Event', 'Value'],
        'rows': [
            ['Prior probability of X', '0.70'],
            ['Probability of the new information given X', '0.50'],
            ['Unconditional probability of the new information', '0.60']
        ],
        'intro': 'An analyst gathers the following probabilities concerning Event X and some new information:',
        'prompt': "Using Bayes' formula, the updated probability of X given the new information is closest to:"
    },
    'MOCK2-S1-Q074': {
        'headers': ['Account', 'Stated Annual Interest Rate', 'Compounding Frequency'],
        'rows': [
            ['Account 1', '6.1%', 'Daily'],
            ['Account 2', '6.3%', 'Annual'],
            ['Account 3', '6.2%', 'Quarterly']
        ],
        'caption': 'Deposit Accounts Comparison',
        'intro': 'An investor gathers the following information:',
        'prompt': 'If a $1,000 deposit is made today, the future value in one year will be greatest for:'
    },
    'MOCK2-S1-Q075': {
        'headers': ['Regression Parameter', 'Value'],
        'rows': [
            ['Intercept', '1.0'],
            ['Slope coefficient', '1.5'],
            ['Standard error of the regression', '0.5']
        ],
        'caption': 'Simple Linear Regression Parameters',
        'intro': 'An analyst gathers the following information about a simple linear regression:',
        'prompt': 'If the value of the independent variable is 2.0, the value of the dependent variable predicted by the regression is closest to:'
    },
    'MOCK2-S1-Q090': {
        'headers': ['ANOVA Metric', 'Value'],
        'rows': [
            ['Sum of squares regression (SSR)', '50'],
            ['Sum of squares error (SSE)', '16']
        ],
        'caption': 'Regression Sum of Squares (n = 30)',
        'intro': 'An analyst gathers the following information from a simple linear regression model with 30 observation pairs:',
        'prompt': 'The F-statistic for the test of fit is closest to:'
    },
    'MOCK2-S1-Q030': {
        'headers': ['Balance Sheet Item', 'Amount ($)'],
        'rows': [
            ['Cash', '1,000'],
            ['Accounts receivable', '2,000'],
            ['Inventories', '4,000'],
            ['Current liabilities', '3,000']
        ],
        'caption': 'Company Current Assets and Liabilities',
        'intro': 'An analyst gathers the following data about a company:',
        'prompt': 'The quick ratio is closest to:'
    },
    'MOCK2-S1-Q033': {
        'headers': ['Machine Asset Item', 'Value'],
        'rows': [
            ['Cost of machine', '$100,000'],
            ['Residual value', '$10,000'],
            ['Estimated useful life', '5 years'],
            ['Year 1 straight-line depreciation', '$18,000']
        ],
        'caption': 'Machine Depreciation Parameters',
        'intro': 'An analyst gathers the following information about a company that purchased a machine at the beginning of Year 1:',
        'prompt': 'If the double declining balance method had been used instead of straight line, Year 1 depreciation would have been higher by:'
    },
    'MOCK2-S1-Q045': {
        'headers': ['Retained Earnings Item', 'Amount (€ thousands)'],
        'rows': [
            ['Beginning retained earnings', '1,500'],
            ['Ending retained earnings', '2,000'],
            ['Dividends declared and paid', '400']
        ],
        'caption': 'Shareholders\' Equity Changes',
        'intro': 'An analyst gathers the following information (in € thousands) about a company:',
        'prompt': 'If there are no other items affecting shareholders\' equity, net income (in € thousands) is:'
    },
    'MOCK2-S1-Q051': {
        'headers': ['Impairment Metric', 'Amount (€ millions)'],
        'rows': [
            ['Carrying amount prior to impairment', '50'],
            ['Present value of expected future cash flows', '42'],
            ['Undiscounted expected future cash flows', '48'],
            ['Costs to sell', '2'],
            ['Impairment loss', '10']
        ],
        'caption': 'Machine Impairment Test Data (IFRS)',
        'intro': "An analyst gathers the following information (in € millions) about a company's machine:",
        'prompt': 'The fair value of the machine (in € millions) is:'
    },
    'MOCK2-S1-Q078': {
        'headers': ['Cash Flow Item', 'Amount (€ millions)'],
        'rows': [
            ['Net income', '108'],
            ['Depreciation expense', '20'],
            ['Interest expense', '15'],
            ['Capital expenditures', '30'],
            ['Working capital increase', '10']
        ],
        'caption': 'Company Financial and Cash Flow Results',
        'intro': 'An analyst gathers the following information (in € millions) about a company:',
        'prompt': 'If the income tax rate is 30%, FCFF is:'
    },
    'MOCK2-S1-Q080': {
        'headers': ['Lease Item', 'Operating Lease', 'Finance Lease'],
        'rows': [
            ['Initial balance sheet liability', 'Recognized', 'Recognized'],
            ['Total cash outflow over lease term', 'Equal', 'Equal'],
            ['EBIT in early years', 'Lower', 'Higher']
        ],
        'caption': 'IFRS 16 Lease Accounting Effects',
        'intro': 'An analyst is evaluating the effects of lease classification for a lessee under IFRS 16:',
        'prompt': 'Compared to the previous operating lease standard, the recognition of right-of-use assets results in an interest coverage ratio that is:'
    },
    'MOCK2-S1-Q085': {
        'headers': ['Bond Liability Item', 'Value'],
        'rows': [
            ['Face value of bonds issued', '$10,000,000'],
            ['Carrying value on balance sheet', '$9,500,000'],
            ['Annual coupon rate', '6%'],
            ['Market yield at issuance', '7%']
        ],
        'caption': 'Bonds Payable Balance Sheet Profile',
        'intro': 'A company issues bonds at a discount. An analyst gathers the following data:',
        'prompt': 'The interest expense recognized on the income statement in Year 1 under the effective interest method is closest to:'
    },
    'MOCK2-S1-Q070': {
        'headers': ['Financial Parameter', 'Value'],
        'rows': [
            ['Company value ($ billions)', '2.5'],
            ['Value of debt ($ billions)', '1.0'],
            ['Cost of equity', '12%'],
            ['Pre-tax cost of debt', '6%']
        ],
        'caption': 'Company Capital Structure',
        'intro': 'An analyst gathers the following information about a company:',
        'prompt': 'If the marginal tax rate is 25%, the company\'s WACC is closest to:'
    },
    'MOCK2-S1-Q076': {
        'headers': ['Period', 'Cash Flow'],
        'rows': [
            ['Year 0', '-$1,000'],
            ['Year 1', '$100'],
            ['Year 2', '$100'],
            ['Year 3', '$100'],
            ['Year 4', '$1,100']
        ],
        'caption': 'Project Incremental Cash Flows',
        'intro': 'A project has the following cash flows:',
        'prompt': 'The internal rate of return (IRR) for the project is closest to:'
    },
    'MOCK2-S1-Q084': {
        'headers': ['Source of Capital', 'Market Value ($ millions)', 'Cost of Capital'],
        'rows': [
            ['Debt', '40', '6%'],
            ['Preferred stock', '10', '8%'],
            ['Common equity', '50', '12%']
        ],
        'caption': 'Sources of Capital Breakdown',
        'intro': "An analyst gathers the following information about a company's sources of capital:",
        'prompt': 'If the corporate tax rate is 30%, the company\'s WACC is closest to:'
    },
    'MOCK2-S1-Q086': {
        'headers': ['Parameter', 'Value'],
        'rows': [
            ['Cost of equity', '12%'],
            ['Pre-tax cost of debt', '8%'],
            ['Debt-to-equity ratio (D/E)', '0.50']
        ],
        'caption': 'Capital Cost Inputs',
        'intro': 'An analyst gathers the following information for a company:',
        'prompt': 'If interest is tax-deductible, a 35% marginal tax rate results in a WACC closest to:'
    },
    'MOCK2-S1-Q073': {
        'headers': ['FX Quote Variable', 'Value'],
        'rows': [
            ['USD/EUR spot rate', '1.0993'],
            ['USD/EUR 6-month forward points', '11.7']
        ],
        'caption': 'Foreign Exchange Market Quotes (USD per EUR)',
        'intro': 'An analyst gathers the following exchange rate information:\n\n*Note: USD/EUR quote convention is USD per 1 EUR.*',
        'prompt': 'The USD/EUR 6-month forward rate is closest to:'
    },
    'MOCK2-S1-Q087': {
        'headers': ['Exchange Rate Pair', '1 January Year 1', '1 January Year 2'],
        'rows': [
            ['USD/EUR', '1.4025', '1.3600'],
            ['CAD/USD', '1.0800', '1.0450']
        ],
        'caption': 'FX Spot Price Quotes',
        'intro': 'An analyst gathers the following information about foreign exchange spot prices:\n\n*Note: USD/EUR is USD per EUR; CAD/USD is CAD per USD.*',
        'prompt': 'The percentage appreciation of the EUR/CAD is closest to:'
    },
    'MOCK2-S1-Q088': {
        'headers': ['Forecast Variable', 'Rate'],
        'rows': [
            ['Inflation rate on the cost of sales', '10%'],
            ['Increase in average selling price per unit', '7%'],
            ['Decrease in volumes sold', '3%']
        ],
        'caption': 'Projected Cost and Revenue Changes',
        'intro': 'An analyst estimates the following data about a company for the next year:',
        'prompt': "If the company's cost of sales is 60% for the current year, the company's projected gross profit margin for next year is closest to:"
    },
    'MOCK2-S2-Q062': {
        'headers': ['Hedge Fund Fee Parameter', 'Rate'],
        'rows': [
            ['Annual management fee', '2%'],
            ['Incentive fee', '20%'],
            ['Hard hurdle rate', '3%']
        ],
        'caption': 'Hedge Fund Fee Terms ($100M Starting AUM)',
        'intro': 'An analyst observes the fee structure and performance of a hedge fund with $100 million assets under management at the beginning of the year:',
        'prompt': 'The annual management fee is based on the year-end valuation, and the incentive fee is calculated net of the management fee. If the fund return before fees is 10% at year end, the total annual fee earned by the fund manager is closest to:'
    },
    'MOCK2-S2-Q083': {
        'headers': ['Hedge Fund Metric', 'Value'],
        'rows': [
            ['Assets under management (AUM), beginning of period', '$80 million'],
            ['Management fee, based on year-end AUM', '2%'],
            ['Incentive fee', '20%']
        ],
        'caption': 'Hedge Fund AUM and Fee Structure',
        'intro': "An analyst gathers the following information about a hedge fund's fee structure:",
        'prompt': 'The management and incentive fees are calculated independently. If the hedge fund generates a gross return of 25%, the assets under management after fees at the end of the period are closest to:'
    },
    'MOCK2-S2-Q023': {
        'headers': ['Time Period', 'Forward Rate'],
        'rows': [
            ['0y1y', '0.60%'],
            ['1y1y', '1.05%'],
            ['2y1y', '2.90%'],
            ['3y1y', '2.69%']
        ],
        'caption': 'Forward Rate Curve for One-Year Rates',
        'intro': 'An analyst gathers the following information about a forward curve for one-year rates:',
        'prompt': 'The three-year implied spot rate is closest to:'
    },
    'MOCK2-S2-Q048': {
        'headers': ['Bond Characteristic', 'Value'],
        'rows': [
            ['Yield to maturity', '10%'],
            ['Modified duration', '5.7']
        ],
        'intro': 'An investor holds a bond with the following characteristics:',
        'prompt': 'If the duration gap is zero, the investment horizon is closest to:'
    },
    'MOCK2-S2-Q060': {
        'headers': ['Price', 'Yield-to-Maturity (%)'],
        'rows': [
            ['96.44', '5.8%'],
            ['96.79', '4.2%']
        ],
        'caption': 'Bond Price / Yield Sensitivity',
        'intro': 'An analyst gathers the following information about a bond:',
        'prompt': 'If the bond currently trades at a price of 96.63 with a yield-to-maturity of 5.0%, the approximate convexity is closest to:'
    },
    'MOCK2-S2-Q027': {
        'headers': ['Option Parameter', 'Value'],
        'rows': [
            ['Current stock price', '$112'],
            ['Strike price of option', '$115'],
            ['Current call option price', '$4'],
            ['1-year risk-free rate', '2.5%']
        ],
        'caption': 'European Call Option Parameters (9-Month Expiration)',
        'intro': 'An investor gathers the following information about a European call option with 9 months until expiration:',
        'prompt': 'According to put-call parity, the current price of a put option with the same maturity and strike price is closest to:'
    },
    'MOCK2-S2-Q072': {
        'headers': ['Option Characteristic', 'Amount'],
        'rows': [
            ['Stock price at initiation', '$110'],
            ['Strike price', '$105'],
            ['Option premium', '$4.50']
        ],
        'caption': 'Put Option Data',
        'intro': 'An investor collects the following information about a put option:',
        'prompt': "At expiration, if the price of the stock is $100, the investor's profit from selling the put is:"
    },
    'MOCK2-S2-Q001': {
        'headers': ['Parameter', 'Value'],
        'rows': [
            ['Expected dividend per share (D1)', '$2.00'],
            ['Estimated dividend growth rate', '4%'],
            ['Return on equity (ROE)', '9%']
        ],
        'caption': 'Common Stock Dividend Growth Metrics',
        'intro': 'An analyst gathers the following information about a company and its common stock:',
        'prompt': 'Based on the Gordon growth model, if the required rate of return increases from 8% to 14%, the value of the stock decreases by:'
    },
    'MOCK2-S2-Q003': {
        'headers': ['Metric ($ millions)', 'Company X', 'Company Y'],
        'rows': [
            ['Operating income', '10', '12'],
            ['Depreciation and amortization', '2', '1'],
            ['Interest expense', '1', '3'],
            ['Debt', '50', '60']
        ],
        'caption': 'Peer Operating and Debt Metrics',
        'intro': 'An analyst gathers the following information (in $ millions) about two companies for the year just ended:',
        'prompt': 'Based on an assessment of leverage, Company X has:'
    },
    'MOCK2-S2-Q047': {
        'headers': ['Performance / Risk Metric', 'Value'],
        'rows': [
            ['Average portfolio return', '8.50%'],
            ['Portfolio standard deviation of returns', '16.00%'],
            ['Portfolio beta', '1.10'],
            ['Risk-free asset return', '1.75%']
        ],
        'caption': 'Portfolio Performance Profile',
        'intro': 'An investor gathers the following information about a portfolio and the risk-free asset:',
        'prompt': "The portfolio's Sharpe ratio is closest to:"
    },
    'MOCK2-S2-Q055': {
        'headers': ['Preferred Stock Metric', 'Value'],
        'rows': [
            ['Growth rate in earnings', '2%'],
            ['Annual preferred dividend', '€4.70'],
            ['Required rate of return on preferred shares', '8%']
        ],
        'caption': 'Perpetual Preferred Stock Valuation Data',
        'intro': 'An analyst gathers the following information about a company and its perpetual preferred stock:',
        'prompt': "The preferred stock's intrinsic value is closest to:"
    },
    'MOCK2-S2-Q035': {
        'headers': ['Stock', 'Share Price', 'Shares Outstanding', '% of Shares in Market Float'],
        'rows': [
            ['Stock 1', '$42', '8,500', '100%'],
            ['Stock 2', '$69', '10,000', '75%'],
            ['Stock 3', '$95', '4,000', '100%']
        ],
        'caption': 'Float-Adjusted Index Components',
        'intro': 'An analyst gathers the following information about a float-adjusted market-capitalization-weighted index composed of three stocks:',
        'prompt': "Stock 1's weighting in the index is closest to:"
    },
    'MOCK2-S2-Q038': {
        'headers': ['Bids (€ per share)', 'Asks (€ per share)'],
        'rows': [
            ['—', '48.20'],
            ['—', '48.00'],
            ['47.85', '—'],
            ['47.70', '—']
        ],
        'caption': 'Limit Order Book Depth',
        'intro': 'A limit order book (in € per share) has the following order prices:',
        'prompt': 'A sell order is behind the market at a price of:'
    },
    'MOCK2-S2-Q041': {
        'headers': ['Metric', 'Company 1', 'Company 2', 'Company 3'],
        'rows': [
            ['Market price per share', '$34', '$12', '$56'],
            ['Book value of shareholders\' equity ($ millions)', '$452', '$302', '$98'],
            ['Number of shares outstanding (millions)', '45', '105', '12']
        ],
        'caption': 'Three Companies Valuation Metrics',
        'intro': 'An analyst gathers the following information about three companies and their common shares:',
        'prompt': 'Which company has the lowest price-to-book value per share?'
    },
    'MOCK2-S2-Q054': {
        'headers': ['Dividend / Growth Parameter', 'Value'],
        'rows': [
            ['Earnings per share, most recent year', '$2.50'],
            ['Dividend payout ratio, most recent year', '60%'],
            ['Dividend growth rate expected during years 1 & 2', '25%'],
            ['Dividend growth rate expected after year 2', '5%'],
            ['Investors\' required rate of return', '12%']
        ],
        'caption': 'Two-Stage DDM Parameters',
        'intro': 'An investor has gathered the following data for a common stock:',
        'prompt': 'Using the two-stage dividend discount model, the value per share of this common stock is closest to:'
    }
}
