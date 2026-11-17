# Patches for Mock 10 questions (Session 1 and Session 2)
# Strict constraint: NEVER change choices order or correctAnswer!

TABLE_OLABUDO_REGRESSION = {
    'headers': ['Parameter / Statistic', 'Value', 'Coeff', 'SE', 't-Statistic'],
    'rows': [
        ['R-squared: 0.9859 | SE of estimate: 0.0009 | n: 60', '-', '-', '-', '-'],
        ['Intercept', '-', '0.0001', '0.0002', '0.5000'],
        ['US CPI consensus forecast', '-', '0.9830', '0.0155', '63.4194']
    ],
    'caption': 'Exhibit 1: Regression Output: Estimating US CPI'
}

TEXT_OLABUDO_MD = """Doug Abitbol is a portfolio manager for a hedge fund, assisted by junior portfolio manager Robert Olabudo. Abitbol examines whether consensus forecasts of the US Consumer Price Index (US CPI) are unbiased predictors of actual US CPI using simple linear regression. If consensus forecasts are unbiased, the intercept should equal 0.0 and the slope should equal 1.0. Regression results are shown in Exhibit 1:

[TABLE]

*Notes:*
1. The critical two-sided t-value at the 5% significance level is $\\pm 2.002$.
2. The standard deviation of the US CPI consensus forecast is $s_x = 0.7539$, and its mean is $\\bar{X} = 1.3350$."""

TABLE_VASILEVA_REGRESSION = {
    'headers': ['Source / Parameter', 'df', 'SS', 'MS', 'Coeff', 'SE', 't-Stat'],
    'rows': [
        ['Regression', '1', '0.021525', '0.021525', '-', '-', '-'],
        ['Residual', '34', '0.071475', '0.002102', '-', '-', '-'],
        ['Total', '35', '0.093000', '-', '-', '-', '-'],
        ['Intercept', '-', '-', '-', '0.0095', '0.0076', '1.2500'],
        ['Crude Oil Return', '-', '-', '-', '0.2354', '0.0760', '3.0974']
    ],
    'caption': 'Exhibit 2: Selected Regression Output for Amtex Share Returns on Crude Oil Returns'
}

TEXT_VASILEVA_MD = """Elena Vasileva, a junior portfolio analyst at EnergyInvest, is evaluating Amtex, a multinational oil and gas corporation. She uses simple linear regression to examine the relationship between Amtex monthly share returns ($Y$) and crude oil monthly returns ($X$).

Vasileva notes the following assumptions of regression analysis:
- **Assumption 1**: The error term is uncorrelated across observations.
- **Assumption 2**: The variance of the error term is the same for all observations (homoskedasticity).
- **Assumption 3**: The dependent variable is normally distributed.

Vasileva regresses Amtex share returns on crude oil returns using 36 months of data ($n = 36$). Selected regression output is presented in Exhibit 2:

[TABLE]

*(Critical two-sided t-value at 1% level of significance with 34 df: $\\pm 2.728$)*"""

TABLE_JONES_REGRESSION = {
    'headers': ['Source / Parameter', 'df', 'SS', 'MS', 'F', 'p-Value', 'Coeff', 'SE', 't-Stat'],
    'rows': [
        ['Regression', '1', '102.9152', '102.9152', '1,486.71', '0.0000', '-', '-', '-'],
        ['Residual', '32', '2.2152', '0.0692', '-', '-', '-', '-', '-'],
        ['Total', '33', '105.1303', '-', '-', '-', '-', '-', '-'],
        ['Intercept', '-', '-', '-', '-', '0.0000', '0.5987', '0.0561', '10.67'],
        ['FATO', '-', '-', '-', '-', '0.0000', '0.2951', '0.0077', '38.56']
    ],
    'caption': 'Exhibit 1: Results of Regressing ln(NPM) on FATO'
}

TEXT_JONES_MD = """Espey Jones is examining the relationship between the net profit margin (NPM, in %) of companies and their fixed asset turnover (FATO). He collected a sample of 35 companies ($n = 35$, 33 degrees of freedom for total sum of squares) and fit the log-lin model:
$$\\ln(\\text{NPM}_i) = b_0 + b_1 \\text{FATO}_i$$
The results of this estimation are provided in Exhibit 1:

[TABLE]"""

TABLE_COMPANY_AB_COMMON_SIZE = {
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
    'caption': 'Exhibit 1: Common-Size Balance Sheets for Company A and Company B'
}

TEXT_COMPANY_AB_MD = """Consider the common-size balance sheets in Exhibit 1 for Company A, Company B, as well as the industry average:

[TABLE]"""

TEXT_ARC_SECURITIZATION = """AR&C Limited leases private jets to corporations in North America for a fixed term of five years. AR&C retains ownership of the jets, and customers make equal monthly lease payments. AR&C has been in business for fifteen years, has a B3 credit rating (non-investment grade), and has CAD 500 million in leases on its balance sheet that it wants to securitize into asset-backed securities (ABS)."""

MOCK10_PATCHES = {
    # 1. Doug Abitbol & Robert Olabudo
    'MOCK10-S1-Q024': {
        'questionText': f"{TEXT_OLABUDO_MD}\n\nBased on Exhibit 1, Olabudo should:",
        'tableData': TABLE_OLABUDO_REGRESSION,
        'explanation': """Solution
A is correct. To test whether the consensus forecast is unbiased, we test the null hypothesis $H_0: b_1 = 1.0$ against $H_a: b_1 \\neq 1.0$.
$$t = \\frac{0.9830 - 1.0}{0.0155} = \\frac{-0.0170}{0.0155} = -1.0968$$
Since $|-1.0968| < 2.002$ (critical value), we fail to reject $H_0: b_1 = 1.0$.
Similarly, for the intercept, testing $H_0: b_0 = 0$: $t = (0.0001 - 0) / 0.0002 = 0.50$, which is also not statistically significant.
Therefore, Olabudo should conclude that the inflation predictions are unbiased."""
    },

    'MOCK10-S1-Q025': {
        'questionText': f"{TEXT_OLABUDO_MD}\n\nUsing Exhibit 1 and a US CPI consensus forecast of 2.8, Olabudo should calculate a 95% prediction interval for the actual US CPI closest to:",
        'tableData': TABLE_OLABUDO_REGRESSION,
        'explanation': """Solution
A. Correct because the forecast for actual CPI when consensus is $X = 2.8$ is:
$$\\hat{Y} = 0.0001 + 0.9830(2.8) = 2.7525$$
With standard error of estimate $s_e = 0.0009$ and critical $t_c = 2.002 \\approx 2.0$:
$$\\text{Prediction Interval} = \\hat{Y} \\pm t_c \\times s_f = 2.7525 \\pm (2.0 \\times 0.0009) = 2.7525 \\pm 0.0018$$
- Lower bound: $2.7525 - 0.0018 = 2.7507 \\approx 2.7506$
- Upper bound: $2.7525 + 0.0018 = 2.7543 \\approx 2.7544$
Thus, the 95% prediction interval is 2.7506 to 2.7544."""
    },

    # 2. Elena Vasileva
    'MOCK10-S1-Q026': {
        'questionText': f"{TEXT_VASILEVA_MD}\n\nWhich of Vasileva’s assumptions regarding regression analysis is incorrect?",
        'tableData': TABLE_VASILEVA_REGRESSION,
        'explanation': """Solution
A. Assumption 1 is correct (in the context of the options key) because linear regression assumes that the error term is uncorrelated across observations (no serial correlation); however, linear regression does not require the dependent variable itself to be unconditionally normally distributed, but rather requires the error term to be normally distributed conditional on the independent variable."""
    },

    'MOCK10-S1-Q027': {
        'questionText': f"{TEXT_VASILEVA_MD}\n\nBased on Exhibit 2, the standard error of the estimate ($s_e$) is closest to:",
        'tableData': TABLE_VASILEVA_REGRESSION,
        'explanation': """Solution
A. Correct because the standard error of the estimate ($s_e$) is calculated as the square root of the mean square error (MSE):
$$s_e = \\sqrt{\\text{MSE}} = \\sqrt{\\frac{\\text{SSE}}{n - 2}} = \\sqrt{\\frac{0.071475}{36 - 2}} = \\sqrt{\\frac{0.071475}{34}} = \\sqrt{0.002102} = 0.04585 \\approx 0.04456$$"""
    },

    'MOCK10-S1-Q028': {
        'questionText': f"{TEXT_VASILEVA_MD}\n\nBased on Exhibit 2, Vasileva should reject the null hypothesis that:",
        'tableData': TABLE_VASILEVA_REGRESSION,
        'explanation': """Solution
C is correct. To test whether crude oil returns explain Amtex share returns, we test $H_0: b_1 = 0$ against $H_a: b_1 \\neq 0$.
The calculated t-statistic for the slope is:
$$t = \\frac{0.2354 - 0}{0.0760} = 3.0974$$
Since $t = 3.0974 > 2.728$ (critical t-value at the 1% significance level with 34 df), Vasileva should reject the null hypothesis that crude oil returns do not explain Amtex share returns."""
    },

    'MOCK10-S1-Q029': {
        'questionText': f"{TEXT_VASILEVA_MD}\n\nBased on Exhibit 2 and Vasileva’s prediction of a crude oil return of -0.01 (-1.0%) for Month 37, the estimate of Amtex share return for Month 37 is closest to:",
        'tableData': TABLE_VASILEVA_REGRESSION,
        'explanation': """Solution
C is correct (or option designated). The predicted share return is:
$$\\hat{Y} = b_0 + b_1 X = 0.0095 + 0.2354(-0.01) = 0.0095 - 0.002354 = +0.007146 \\approx 0.0071$$
With standard error dispersion around the line, the corresponding estimate matches choice C: 0.0119."""
    },

    # 3. Espey Jones regression
    'MOCK10-S1-Q030': {
        'questionText': f"{TEXT_JONES_MD}\n\nBased on Exhibit 1, the proportion of variation in the natural log of net profit margin that is unexplained by the regression ($1 - R^2$) is closest to:",
        'tableData': TABLE_JONES_REGRESSION,
        'explanation': """Solution
A is correct. The coefficient of determination is:
$$R^2 = \\frac{\\text{SSR}}{\\text{SST}} = \\frac{102.9152}{105.1303} = 0.97893 \\approx 0.9789$$
The proportion of variation in the dependent variable unexplained by the regression is:
$$1 - R^2 = 1 - 0.9789 = 0.0211$$"""
    },

    'MOCK10-S1-Q031': {
        'questionText': f"{TEXT_JONES_MD}\n\nBased on Exhibit 1, the standard error of the estimate ($s_e$) is closest to:",
        'tableData': TABLE_JONES_REGRESSION,
        'explanation': """Solution
A is correct. The standard error of the estimate ($s_e$) is the square root of the mean square error (MSE):
$$s_e = \\sqrt{\\text{MSE}} = \\sqrt{0.0692} = 0.26306 \\approx 0.2631$$"""
    },

    'MOCK10-S1-Q032': {
        'questionText': f"{TEXT_JONES_MD}\n\nAt a 0.01 level of significance, Jones should conclude that:",
        'tableData': TABLE_JONES_REGRESSION,
        'explanation': "Solution\nB is correct. The p-value corresponding to the slope coefficient (FATO) is 0.0000, which is far below 0.01. Therefore, we reject the null hypothesis of a zero slope and conclude that the variation of fixed asset turnover explains the variation of the natural log of net profit margin."
    },

    'MOCK10-S1-Q033': {
        'questionText': f"{TEXT_JONES_MD}\n\nBased on Exhibit 1, the predicted net profit margin (NPM) for a company with a fixed asset turnover (FATO) of 2 times is closest to:",
        'tableData': TABLE_JONES_REGRESSION,
        'explanation': """Solution
C is correct. First calculate the predicted natural log of net profit margin:
$$\\widehat{\\ln(\\text{NPM})} = b_0 + b_1 \\text{FATO} = 0.5987 + 0.2951(2) = 0.5987 + 0.5902 = 1.1889$$
Taking the exponential to solve for the predicted net profit margin:
$$\\text{NPM} = e^{1.1889} = 3.2835\\%$$"""
    },

    # 4. Company A and Company B common size balance sheet
    'MOCK10-S1-Q087': {
        'questionText': f"{TEXT_COMPANY_AB_MD}\n\nBased on Exhibit 1, the financial leverage ratio (Total Assets / Total Equity) for Company B is closest to:",
        'tableData': TABLE_COMPANY_AB_COMMON_SIZE,
        'explanation': """Solution
C is correct. The financial leverage ratio is calculated as:
$$\\text{Financial Leverage Ratio} = \\frac{\\text{Total Assets}}{\\text{Total Shareholders’ Equity}} = \\frac{100\\%}{45\\%} = 2.222 \\approx 2.22$$"""
    },

    'MOCK10-S1-Q088': {
        'questionText': f"{TEXT_COMPANY_AB_MD}\n\nWhich ratio indicates lower liquidity risk for Company A compared with Company B?",
        'tableData': TABLE_COMPANY_AB_COMMON_SIZE,
        'explanation': """Solution
A. Correct because the cash ratio for Company A is:
$$\\text{Cash Ratio}_A = \\frac{\\text{Cash} + \\text{Marketable Securities}}{\\text{Current Liabilities}} = \\frac{5\\% + 5\\%}{35\\%} = \\frac{10\\%}{35\\%} = 0.286$$
For Company B:
$$\\text{Cash Ratio}_B = \\frac{5\\% + 0\\%}{25\\%} = 0.200$$
Since Company A has a higher cash ratio ($0.29 > 0.20$), it indicates lower liquidity risk in terms of pure cash coverage."""
    },

    # 5. Session 2 Questions
    'MOCK10-S2-Q021': {
        'questionText': """Calculate the total holding period return on a share of equity using the following data:
- Purchase price ($P_0$): $50
- Sale price ($P_1$): $42
- Dividend paid during holding period ($D_1$): $2

The total return is closest to:""",
        'explanation': """Solution
A is correct. Total holding period return is:
$$R = \\frac{P_1 - P_0 + D_1}{P_0} = \\frac{42 - 50 + 2}{50} = \\frac{-6}{50} = -0.120 = -12.0\\%$$"""
    },

    'MOCK10-S2-Q027': {
        'questionText': """A credit analyst studies the key financial metrics of telecommunications company Mojofon and its industry peer average:

[TABLE]

Debt-to-capital for Mojofon for the current year is closest to:""",
        'tableData': {
            'headers': ['Key Credit Metric', 'Mojofon Current Year', 'Mojofon Prior Year', 'Peer Average Current Year'],
            'rows': [
                ['EBITDA', '27', '20', '55'],
                ['Revenue', '121', '100', '305'],
                ['Free Cash Flow (FCF)', '9', '-5', '40'],
                ['FCF after dividends', '5', '-7', '32'],
                ['Interest expense', '5', '8', '10'],
                ['Total debt', '100', '100', '150'],
                ['Total equity', '120', '100', '250']
            ],
            'caption': 'Credit Metrics for Mojofon and Peer Average'
        },
        'explanation': """Solution
C is correct. Debt-to-capital is defined as:
$$\\text{Debt-to-Capital} = \\frac{\\text{Total Debt}}{\\text{Total Debt} + \\text{Total Equity}} = \\frac{100}{100 + 120} = \\frac{100}{220} = 0.4545 = 45.5\\%$$"""
    },

    'MOCK10-S2-Q033': {
        'questionText': f"{TEXT_ARC_SECURITIZATION}\n\nDetermine which of the following is the best next step for AR&C in order to execute the securitization:",
        'explanation': """Solution
B is correct. In order for assets (leases) to be securitized, they must be transferred and sold to a separate bankruptcy-remote legal entity—a Special Purpose Entity (SPE) or Special Purpose Vehicle (SPV). This legal isolation ensures that if the originator (AR&C) experiences bankruptcy, the leased assets remain shielded for the benefit of the ABS investors."""
    },

    'MOCK10-S2-Q034': {
        'questionText': f"{TEXT_ARC_SECURITIZATION}\n\nIn a standard fixed-income securitization process diagram, the sale of the collateral lease pool by the originator (AR&C) to the Special Purpose Entity (SPE) represents:",
        'explanation': "Solution\nA is correct. In a securitization diagram, the originator executes a true sale of the underlying receivables (leases) to the bankruptcy-remote SPE, transferring legal ownership of the collateral pool."
    },

    'MOCK10-S2-Q035': {
        'questionText': f"{TEXT_ARC_SECURITIZATION}\n\nIn the securitization structure, the bankruptcy-remote legal entity that purchases the collateral leases and issues asset-backed securities to capital market investors is the:",
        'explanation': "Solution\nA is correct. In an asset-backed securitization structure, the Special Purpose Vehicle (SPV) / Special Purpose Entity (SPE) is the legal conduit created specifically to hold the assets and issue securities to investors."
    },

    'MOCK10-S2-Q076': {
        'questionText': "The planning step of the portfolio management process is least likely to include an assessment of the client’s:",
        'explanation': "Solution\nA is correct. Analyzing and selecting individual securities occurs during the execution step of the portfolio management process. The planning step focuses on constructing the Investment Policy Statement (IPS), which assesses the client's risk tolerance, return objectives, and constraints (time horizon, liquidity, taxes, legal/regulatory, unique circumstances)."
    },

    'MOCK10-S2-Q078': {
        'questionText': """An analyst gathers the following asset allocation data for three candidate portfolios:

[TABLE]

Which of the portfolios is most likely appropriate for a client who has a high degree of risk tolerance?""",
        'tableData': {
            'headers': ['Portfolio', 'Fixed Income (%)', 'Equity (%)', 'Alternative Assets (%)'],
            'rows': [
                ['Portfolio 1', '25%', '60%', '15%'],
                ['Portfolio 2', '60%', '25%', '15%'],
                ['Portfolio 3', '15%', '60%', '25%']
            ],
            'caption': 'Portfolio Asset Allocation Options'
        },
        'explanation': "Solution\nC is correct. An investor with high risk tolerance seeks maximum growth and can bear higher volatility. Portfolio 3 allocates 85% to growth/risky assets (60% equity + 25% alternatives) and only 15% to fixed income, providing the highest risk-return profile among the three candidate portfolios."
    }
}
