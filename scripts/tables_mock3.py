MOCK3_TABLES = {
    'MOCK3-S1-Q034': {
        'headers': ['Probability', 'Earnings ($ millions)'],
        'rows': [
            ['0.25', '100'],
            ['0.70', '300'],
            ['0.05', '600']
        ],
        'caption': 'Company Earnings Probability Distribution',
        'intro': "An analyst gathers the following probability distribution of a company's earnings:",
        'prompt': "The standard deviation of the company's earnings is closest to:"
    },
    'MOCK3-S1-Q042': {
        'headers': ['Rank #', 'Value', 'Rank #', 'Value'],
        'rows': [
            ['1', '-41', '11', '11'],
            ['2', '-18', '12', '12'],
            ['3', '-17', '13', '20'],
            ['4', '-9', '14', '21'],
            ['5', '-8', '15', '21'],
            ['6', '-6', '16', '61'],
            ['7', '-5', '17', '—'],
            ['8', '—', '18', '—']
        ],
        'caption': 'Ordered Observations Dataset',
        'intro': 'Consider the following 20 items listed in ascending order:\n-41, -18, -17, -9, -8, -6, -5, 11, 12, 20, 21, 21, 61',
        'prompt': 'The median value of the items is closest to:'
    },
    'MOCK3-S1-Q057': {
        'headers': ['Quarter', 'Return (%)'],
        'rows': [
            ['1', '8%'],
            ['2', '3%'],
            ['3', '-2%'],
            ['4', '10%'],
            ['5', '8%'],
            ['6', '-3%'],
            ['7', '12%'],
            ['8', '—']
        ],
        'caption': 'Client Portfolio Quarterly Returns',
        'intro': "An analyst examines the following quarterly returns for a client's portfolio:",
        'prompt': 'If the target return is 5% per quarter, the target downside deviation is closest to:'
    },
    'MOCK3-S1-Q065': {
        'headers': ['Sample Metric', 'Value'],
        'rows': [
            ['Variance of X', '9'],
            ['Variance of Y', '15'],
            ['Covariance of Y and X', '12']
        ],
        'caption': 'Bivariate Sample Statistics',
        'intro': 'An analyst calculates the following metrics about a sample of paired observations of a dependent variable Y and an independent variable X:',
        'prompt': 'Based on the sample, the slope coefficient of the simple linear regression of Y to X is closest to:'
    },
    'MOCK3-S1-Q089': {
        'headers': ['Year', 'Equity Return', 'Fixed Income Return'],
        'rows': [
            ['1', '7.20%', '2.10%'],
            ['2', '9.60%', '-4.60%'],
            ['3', '-14.20%', '4.70%']
        ],
        'caption': 'Asset Class Annual Returns',
        'intro': 'An analyst gathers the following information about a portfolio:',
        'prompt': "If the equity weighting is 70%, the fixed-income weighting is 30% and the portfolio is rebalanced annually, the portfolio's annual geometric mean return is closest to:"
    },
    'MOCK3-S1-Q029': {
        'headers': ['Financial Item ($ millions)', 'Amount'],
        'rows': [
            ['Total assets', '500'],
            ['Net income', '40'],
            ['Total liabilities', '300']
        ],
        'caption': 'Company Balance Sheet Highlights',
        'intro': 'An analyst gathers the following information (in $ millions) about a company:',
        'prompt': 'The company\'s return on equity (ROE) is closest to:'
    },
    'MOCK3-S1-Q033': {
        'headers': ['Financial Metric (€ thousands)', 'Year 1', 'Year 2'],
        'rows': [
            ['Revenue', '5,000', '6,200'],
            ['Gross profit', '1,800', '2,400'],
            ['Ending inventory', '800', '1,100']
        ],
        'caption': 'Manufacturing Financial Highlights',
        'intro': 'An analyst gathers the following information (in € thousands) for a manufacturing company:',
        'prompt': 'Compared to Year 1, the inventory turnover ratio for Year 2 indicates:'
    },
    'MOCK3-S1-Q049': {
        'headers': ['Intangible Asset (€ millions)', 'Carrying Value'],
        'rows': [
            ['Licenses', '15'],
            ['Patents', '25'],
            ['Trademarks', '10']
        ],
        'caption': 'Intangible Assets Footnote Excerpt',
        'intro': 'The following is an excerpt from the note to the financial statements on intangible assets for a company:',
        'prompt': 'Under IFRS, which of the intangible assets must be tested annually for impairment?'
    },
    'MOCK3-S1-Q053': {
        'headers': ['Company', 'Debt-to-Capital', 'Financial Leverage (Assets/Equity)'],
        'rows': [
            ['Company 1', '0.40', '1.67'],
            ['Company 2', '0.50', '2.00'],
            ['Company 3', '0.60', '2.50']
        ],
        'caption': 'Capital Structure Comparison Across Peers',
        'intro': "An analyst gathers the following leverage metrics for three peer companies:",
        'prompt': "Based on each company's debt-to-capital and financial leverage, Company 3 has the:"
    },
    'MOCK3-S1-Q062': {
        'headers': ['Valuation Stage', 'Amount (€ millions)'],
        'rows': [
            ['Original cost', '12'],
            ['Fair market value at initial revaluation (31 Dec Year 1)', '17'],
            ['Fair market value at second revaluation (31 Dec Year 2)', '12']
        ],
        'caption': 'Land Revaluation Model Timeline',
        'intro': "An analyst gathers the following information (in € millions) about a company's land reported under the revaluation model:",
        'prompt': 'As a result of the second revaluation, the company recognizes in Year 2:'
    },
    'MOCK3-S1-Q074': {
        'headers': ['R&D Expense Item (£ thousands)', 'Year 1', 'Year 2'],
        'rows': [
            ['Research activities expense', '400', '500'],
            ['Development activities meeting capitalization criteria', '600', '800']
        ],
        'caption': 'Research and Development Costs',
        'intro': 'An analyst gathers the following information (in £ thousands) regarding development costs for a software firm under IFRS:',
        'prompt': 'The total amount capitalized on the balance sheet across the two years is:'
    },
    'MOCK3-S1-Q028': {
        'headers': ['Project', 'Initial Outlay ($)', 'Net Present Value ($)'],
        'rows': [
            ['Project A', '300', '80'],
            ['Project B', '400', '110'],
            ['Project C', '500', '120'],
            ['Project D', '200', '50']
        ],
        'caption': 'Capital Budgeting Opportunities (Budget = $1,100)',
        'intro': 'A company has a fixed $1,100 capital budget and has the opportunity to invest in the following independent projects:',
        'prompt': 'To maximize shareholder wealth within the budget, the company should accept projects:'
    },
    'MOCK3-S1-Q079': {
        'headers': ['Capital Component', 'Amount ($ millions)', 'Component Cost'],
        'rows': [
            ['Debt', '200', '6%'],
            ['Common equity', '300', '11%']
        ],
        'caption': 'Corporate Capital Structure and Costs',
        'intro': 'An analyst gathers the following information about a company:',
        'prompt': 'If the marginal tax rate is 25%, the company\'s WACC is closest to:'
    },
    'MOCK3-S1-Q052': {
        'headers': ['Economic Variable', 'Percentage Increase'],
        'rows': [
            ['Real domestic exchange rate (USD/EUR)', '5%'],
            ['Eurozone price level', '3%'],
            ['US price level', '2%']
        ],
        'caption': 'Macroeconomic and Exchange Rate Shifts',
        'intro': 'Assume the percentage increases in each of the following listed items:',
        'prompt': 'The predicted change in the nominal US spot exchange rate is closest to:'
    },
    'MOCK3-S2-Q035': {
        'headers': ['Hedge Fund Metric', 'Value'],
        'rows': [
            ['Initial investment capital', '$100 million'],
            ['Return at the end of one year', '15%'],
            ['Management fee based on assets under management at year end', '2%'],
            ['Incentive fee based on returns', '20%']
        ],
        'caption': 'Hedge Fund Capital and Fee Terms',
        'intro': 'A hedge fund has the following terms for a new investor:',
        'prompt': 'If incentive fees are calculated net of management fees, the net investor return is closest to:'
    },
    'MOCK3-S2-Q051': {
        'headers': ['Operational / Fee Parameter', 'Value'],
        'rows': [
            ['Beginning-of-year assets under management', '$100,000,000'],
            ['Management fee (based on end-of-year AUM)', '2%'],
            ['Incentive fee (calculated net of management fee)', '20%'],
            ['Annual gross return', '15%'],
            ['Soft hurdle rate', '5%']
        ],
        'caption': 'Hedge Fund Performance and Fees',
        'intro': "An analyst gathers the following information about a hedge fund's first year of operations:",
        'prompt': 'The total fees (in $ millions) earned by the hedge fund in Year 1 are:'
    },
    'MOCK3-S2-Q034': {
        'headers': ['Bond Characteristic', 'Value'],
        'rows': [
            ['Yield to maturity', '6.57%'],
            ['Annual coupon rate (paid semiannually)', '6.00%'],
            ['Market value', '$1,000.00'],
            ['Annualized modified duration', '4.25']
        ],
        'caption': 'Fixed-Rate Bond Valuation Parameters',
        'intro': 'Consider the following information for a fixed-rate bond:',
        'prompt': "If the bond's yield to maturity increases to 7.25%, the bond's estimated market value will be closest to:"
    },
    'MOCK3-S2-Q060': {
        'headers': ['Credit Ratio', 'Company 1', 'Company 2', 'Industry'],
        'rows': [
            ['Operating profit margin', '13.7%', '12.1%', '11.8%'],
            ['Debt/EBITDA', '1.21x', '2.89x', '3.00x'],
            ['EBITDA/interest expense', '15.6x', '6.9x', '6.9x']
        ],
        'caption': 'Peer Credit and Solvency Measures',
        'intro': 'An analyst gathers the following credit measures for two companies and their industry:',
        'prompt': 'Using these ratios, credit quality is strongest for:'
    },
    'MOCK3-S2-Q056': {
        'headers': ['Option Parameter', 'Value'],
        'rows': [
            ['Put price', '$15'],
            ['Exercise price', '$250']
        ],
        'caption': 'European Put Option Terms',
        'intro': 'An investor sells a European put option with the following characteristics:',
        'prompt': 'If the price of the underlying at expiration is 260, the profit for the seller is:'
    },
    'MOCK3-S2-Q010': {
        'headers': ['Asset', 'Expected Return', 'Standard Deviation', 'Portfolio Weight'],
        'rows': [
            ['Asset 1', '8%', '12%', '60%'],
            ['Asset 2', '12%', '20%', '40%']
        ],
        'caption': 'Two-Asset Portfolio Characteristics',
        'intro': 'A portfolio consists of the following two assets:',
        'prompt': 'If the covariance between the returns of the two assets is 0.0048, the portfolio variance is closest to:'
    },
    'MOCK3-S2-Q086': {
        'headers': ['Risk Measure', 'Asset 1', 'Asset 2', 'Asset 3'],
        'rows': [
            ['Systematic risk (Beta)', '0.10', '0.30', '0.25'],
            ['Nonsystematic risk', '0.25', '0.10', '0.20'],
            ['Total risk', '0.35', '0.40', '0.45']
        ],
        'caption': 'Assets Risk Decomposition',
        'intro': 'An analyst gathers the following information about three assets:',
        'prompt': 'According to capital market theory, which asset should have the highest expected return?'
    },
    'MOCK3-S2-Q013': {
        'headers': ['Company / Peer', 'P/E', 'P/CF', 'P/S', 'P/BV'],
        'rows': [
            ['Company A', '17.0', '8.2', '3.1', '1.2'],
            ['Company B', '12.7', '5.4', '2.4', '0.8'],
            ['Company C', '14.4', '6.5', '3.4', '1.4'],
            ['Industry average', '15.8', '7.4', '2.6', '1.1']
        ],
        'caption': 'Industry Valuation Multiples Matrix',
        'intro': 'Consider the following set of valuation multiples for three firms among seven in a particular industry sector:',
        'prompt': 'Based solely on the P/E and P/CF ratios, which company appears overvalued?'
    },
    'MOCK3-S2-Q018': {
        'headers': ['Scenario', 'Dividend Payout Ratio', 'Financial Leverage'],
        'rows': [
            ['Scenario 1', '60%', '3.0'],
            ['Scenario 2', '40%', '2.5']
        ],
        'caption': 'Dividend Policy and Leverage Scenarios',
        'intro': 'An analyst gathers the following information to evaluate the effect of dividends and leverage on future growth:',
        'prompt': 'If return on assets is the same for each scenario, the sustainable growth rate is:'
    },
    'MOCK3-S2-Q024': {
        'headers': ['Investment Parameter', 'Value'],
        'rows': [
            ['Purchase price', '$100/share'],
            ['Sales price', '$110/share'],
            ['Shares purchased and subsequently sold', '10,000'],
            ['Leverage ratio', '2.5'],
            ['Call money rate, per annum', '5%'],
            ['Dividends received', '$5/share'],
            ['Holding period', '1 year']
        ],
        'caption': 'Leveraged Investment Schedule',
        'intro': 'The following information relates to a leveraged investment:',
        'prompt': 'The return on investment is closest to:'
    },
    'MOCK3-S2-Q043': {
        'headers': ['Period', 'Quarterly Price Returns (%)', 'Dividend Income (%)', 'Value of Index'],
        'rows': [
            ['At the beginning of the year', '—', '—', '1,000.00 (Base)'],
            ['Quarter 1', '3.0%', '1.5%', '—'],
            ['Quarter 2', '2.0%', '—', '—'],
            ['Quarter 3', '-5.0%', '—', '—']
        ],
        'caption': 'Market Index Performance Timeline',
        'intro': 'A market index has the following information:',
        'prompt': 'By the end of Quarter 3, which of the following statements is most accurate?'
    },
    'MOCK3-S2-Q054': {
        'headers': ['Equity Characteristic', 'Value'],
        'rows': [
            ['Current dividend per share', '$3.00'],
            ['Historical annual dividend growth rate', '4%'],
            ['Expected annual dividend growth rate (next 3 years)', '8%'],
            ['Expected stock value per share at end of Year 3', '$33.00']
        ],
        'caption': 'Multistage Dividend Forecast Data',
        'intro': 'An investor gathers the following information about a company:',
        'prompt': 'If the investors\' required rate of return is 15%, the current estimate of the intrinsic value per share is closest to:'
    }
}
