MOCK5_TABLES = {
    'MOCK5-S1-Q041': {
        'headers': ['Source', 'Degrees of Freedom', 'Sum of Squares', 'Mean Square'],
        'rows': [
            ['Regression', '1', '144', '144'],
            ['Error', '4', '48', '12'],
            ['Total', '5', '192', '—']
        ],
        'caption': 'ANOVA Table for Simple Linear Regression',
        'intro': 'An analyst computes the following analysis of variance (ANOVA) table for a simple linear regression:',
        'prompt': 'The standard error of the estimate for the regression is closest to:'
    },
    'MOCK5-S1-Q046': {
        'headers': ['Foreign Portfolio Return (Rp)', 'Foreign Currency Return (Rc)', 'Joint Probability'],
        'rows': [
            ['Rp = -10%', 'Rc = -15%', '0.60'],
            ['Rp = 25%', 'Rc = 30%', '0.40']
        ],
        'caption': 'Joint Return Probability Distribution',
        'intro': 'A portfolio manager considers the following joint probability function:',
        'prompt': 'The covariance (in % squared) between the returns on the foreign portfolio and the foreign currency is closest to:'
    },
    'MOCK5-S1-Q055': {
        'headers': ['Sample Statistic', 'Value'],
        'rows': [
            ['Sample correlation coefficient (r)', '0.40'],
            ['Sample size (n)', '30']
        ],
        'caption': 'Correlation Test Parameters',
        'intro': 'An analyst gathers the following information to test whether the population correlation coefficient equals zero:',
        'prompt': 'The test statistic is closest to:'
    },
    'MOCK5-S1-Q051': {
        'headers': ['Solvency Metric ($ millions)', 'Year 2', 'Year 1'],
        'rows': [
            ['Total debt', '2,300', '—'],
            ['Total shareholders\' equity', '17,000', '—'],
            ['Total assets', '20,000', '—'],
            ['Net income', '375', '—'],
            ['Interest payments / expense', '200', '—'],
            ['Taxes paid', '125', '—'],
            ['Debt-to-capital ratio', '—', '12.7%'],
            ['Interest coverage ratio', '—', '2.9x']
        ],
        'caption': 'Two-Year Solvency Comparison',
        'intro': 'An analyst is comparing the solvency of a company over the past two years using the information below:',
        'prompt': "The best conclusion the analyst can make about Year 2 is that compared with Year 1, the company's solvency has:"
    },
    'MOCK5-S1-Q065': {
        'headers': ['Financial Item', 'Value'],
        'rows': [
            ['Net income', '$2,500,000'],
            ['Weighted average common shares outstanding', '1,000,000'],
            ['Convertible preferred shares (dividends paid)', '$200,000'],
            ['Convertible into common shares', '200,000 shares']
        ],
        'caption': 'Capital Structure for Diluted EPS',
        'intro': "An analyst gathers the following information for a company's fiscal year:",
        'prompt': 'The reported diluted EPS is closest to:'
    },
    'MOCK5-S1-Q076': {
        'headers': ['Cash Flow Component', 'Amount ($ millions)'],
        'rows': [
            ['Cash flow from operating activities', '45'],
            ['Cash flow from investing activities', '-30'],
            ['Cash flow from financing activities', '-10']
        ],
        'caption': 'Statement of Cash Flows Summary',
        'intro': 'An analyst collects the following information about a company:',
        'prompt': "The company's net change in cash for the year is:"
    },
    'MOCK5-S1-Q079': {
        'headers': ['Item (€ thousands)', 'Year 2', 'Year 1'],
        'rows': [
            ['Net revenue', '2,611', '2,325'],
            ['Cost of goods sold', '1,700', '1,550'],
            ['Gross profit', '930', '775'],
            ['Selling, general administrative expense', '295', '260'],
            ['Operating income', '635', '515'],
            ['Interest expense', '55', '55'],
            ['Pre-tax income', '580', '460'],
            ['Income tax', '155', '120'],
            ['Net income', '425', '340']
        ],
        'caption': 'Two-Year Manufacturing Income Statement',
        'intro': 'The following table summarizes income statement data for a manufacturing company (in € thousands):',
        'prompt': 'Compared with Year 1, the Year 2 common-size income statement may indicate:'
    },
    'MOCK5-S1-Q081': {
        'headers': ['Capital Source', 'Market Value ($M)', 'Before-Tax Cost'],
        'rows': [
            ['Senior debt', '100', '5.0%'],
            ['Subordinated debt', '50', '7.0%'],
            ['Common equity', '250', '12.0%']
        ],
        'caption': 'Company Capital Structure and Financing Costs',
        'intro': 'An analyst gathers the following information about a company:\n\n*Marginal tax rate: 30%*',
        'prompt': "Based on this information, the company's WACC is closest to:"
    },
    'MOCK5-S1-Q054': {
        'headers': ['FX Quote Variable', 'Value'],
        'rows': [
            ['USD/GBP spot exchange rate', '1.3000'],
            ['1-year USD risk-free rate', '2.0%'],
            ['1-year GBP risk-free rate', '4.0%']
        ],
        'caption': 'USD/GBP Foreign Exchange Market Data',
        'intro': 'An analyst gathers the following USD/GBP exchange rate information:\n\n*Note: USD/GBP is USD per 1 GBP.*',
        'prompt': 'The 1-year forward points are closest to:'
    },
    'MOCK5-S2-Q077': {
        'headers': ['Hedge Fund Term', 'Value'],
        'rows': [
            ['Beginning assets under management', '$150 million'],
            ['Annual gross return', '18%'],
            ['Management fee (on ending AUM)', '1.5%'],
            ['Incentive fee', '20%'],
            ['Hurdle rate', '6%']
        ],
        'caption': 'Hedge Fund Fee Structure',
        'intro': 'An analyst gathers the following information about a hedge fund:',
        'prompt': 'If the incentive fee is calculated independently of the management fee, total fees earned by the fund are closest to:'
    },
    'MOCK5-S2-Q082': {
        'headers': ['Private Equity Waterfall Metric', 'Amount ($ millions)'],
        'rows': [
            ['Total capital committed', '100'],
            ['Total capital invested to date', '80'],
            ['Realized proceeds from exits', '120'],
            ['Carried interest percentage', '20%']
        ],
        'caption': 'American-Style Waterfall Schedule',
        'intro': 'An analyst gathers the following information (in $ millions) for a private equity fund:',
        'prompt': 'The carried interest paid to the general partner (in $ millions) under an American-style waterfall is:'
    },
    'MOCK5-S2-Q031': {
        'headers': ['Bond', 'Time to Maturity', 'Yield to Maturity'],
        'rows': [
            ['Bond 1', '4 years', '3.3%'],
            ['Bond 2', '7 years', '5.1%']
        ],
        'caption': 'Benchmark Bond Yield Curve Data',
        'intro': 'An analyst gathers the following information:',
        'prompt': 'Based only on this information, the estimated market discount rate for a 6-year bond with similar credit quality is:'
    },
    'MOCK5-S2-Q040': {
        'headers': ['Period', 'Annual Spot Rate'],
        'rows': [
            ['1 year', '2.50%'],
            ['2 years', '3.00%'],
            ['3 years', '3.50%']
        ],
        'caption': 'Zero-Coupon Treasury Spot Rate Curve',
        'intro': 'An analyst gathers the following information about spot rates:',
        'prompt': 'For a 3-year, 2% annual coupon payment bond, the price is closest to:'
    },
    'MOCK5-S2-Q054': {
        'headers': ['Option Characteristic', 'Value'],
        'rows': [
            ['Put option premium', '$50'],
            ['Exercise (strike) price', '$1,640']
        ],
        'caption': 'European Put Option Terms',
        'intro': 'An investor sells a European put option with the following characteristics:',
        'prompt': 'If the price of the underlying at expiration is $1,670, the profit for the seller is:'
    },
    'MOCK5-S2-Q020': {
        'headers': ['Asset', 'Expected Return', 'Standard Deviation'],
        'rows': [
            ['Asset 1', '6%', '10%'],
            ['Asset 2', '10%', '16%']
        ],
        'caption': 'Two-Asset Risk and Return Profiles',
        'intro': 'An analyst gathers the following information about two assets:',
        'prompt': 'If the correlation between the two assets is zero, the standard deviation of an equally weighted portfolio of the assets is closest to:'
    },
    'MOCK5-S2-Q018': {
        'headers': ['Balance Sheet Item ($ millions)', 'Reported Book Value'],
        'rows': [
            ['Cash', '2.5'],
            ['Accounts receivable', '7.5'],
            ['Inventories', '15.0'],
            ['Net fixed assets', '25.0'],
            ['Total assets', '50.0'],
            ['Total liabilities', '22.5'],
            ['Common shareholders\' equity', '27.5'],
            ['Total liabilities and equity', '50.0']
        ],
        'caption': 'Company Balance Sheet Breakdown',
        'intro': 'An analyst gathers the following balance sheet information (in $ millions) for a company:\n\n*The market value of inventories is 110% of reported value and the market value of net fixed assets is 115% of reported value. All other values are as reported. There are 2.0 million shares outstanding and the current share price is $18.00.*',
        'prompt': 'Using an asset-based valuation approach, the company\'s shares are most likely:'
    },
    'MOCK5-S2-Q019': {
        'headers': ['Stock', 'Market Capitalization', 'Price per Share'],
        'rows': [
            ['Stock 1', '$200 million', '$30.00'],
            ['Stock 2', '$100 million', '$90.00']
        ],
        'caption': 'Index Constituent Stocks',
        'intro': 'A manager gathers the following information about two non-dividend paying stocks that constitute a market-capitalization weighted index:',
        'prompt': 'If there are no other securities in the index and the price of each stock increases by 10%, the index\'s return will most likely be:'
    },
    'MOCK5-S2-Q053': {
        'headers': ['Company', 'Next Year Dividend (D1)', 'Dividend Payout Ratio'],
        'rows': [
            ['Company 1', '$1.00', '10%'],
            ['Company 2', '$1.00', '20%'],
            ['Company 3', '$1.25', '15%']
        ],
        'caption': 'Dividend Projections Across Peers',
        'intro': 'An analyst gathers the following information about three companies and their common shares:\n\n*All three companies have the same ROE of 10% and required return of 10%.*',
        'prompt': 'Using the Gordon growth model, the company with the highest intrinsic value is:'
    },
    'MOCK5-S2-Q060': {
        'headers': ['Forecast Parameter', 'Value'],
        'rows': [
            ['Earnings retention rate', '40%'],
            ['Dividend growth rate', '3%']
        ],
        'caption': 'Gordon Growth Model Forecast Assumptions',
        'intro': 'An analyst gathers the following estimates about a company:',
        'prompt': 'If the justified forward P/E is 10 based on the Gordon growth model, the required rate of return is:'
    },
    'MOCK5-S2-Q070': {
        'headers': ['Margin Trading Parameter', 'Value'],
        'rows': [
            ['Purchase price of stock', '€50.00'],
            ['Leverage ratio', '2.5'],
            ['Price below which first margin call received', '€40.00']
        ],
        'caption': 'Margin Account Position Data',
        'intro': 'An analyst gathers the following information about a stock purchased on margin:',
        'prompt': 'The maintenance margin requirement is:'
    },
    'MOCK5-S2-Q086': {
        'headers': ['Valuation Parameter', 'Value'],
        'rows': [
            ['Current dividend per share (D0)', '$2.00'],
            ['Dividend payout ratio', '55%'],
            ['Return on equity (ROE)', '9%']
        ],
        'caption': 'Company Dividend and Return Profile',
        'intro': 'An analyst gathers the following information about a company and its common stock:',
        'prompt': 'If the required return is 8%, the intrinsic value per share using the Gordon growth model is closest to:'
    },
    'MOCK5-S2-Q090': {
        'headers': ['Preference Share Feature', 'Preference Share 1', 'Preference Share 2'],
        'rows': [
            ['Par value', '$100', '$100'],
            ['Required rate of return', '8%', '11%'],
            ['Annual dividend per share', '$6', '$8']
        ],
        'caption': 'Perpetual Preference Shares Comparison',
        'intro': "An analyst gathers the following information about two companies' non-callable, non-convertible perpetual preference shares:",
        'prompt': 'The value of Preference Share 1 is:'
    }
}
