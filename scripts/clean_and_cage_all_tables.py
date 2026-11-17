import json, re, os, glob

with open('extracted_data/master_question_bank_perfect.json') as f:
    master = json.load(f)

q_map = {q['id']: q for q in master}

# 1. Custom pristine solutions for Mock 1 multi-page questions with calculation tables and formulas
EXPLICIT_SOLUTIONS = {}

EXPLICIT_SOLUTIONS['MOCK1-S1-Q064'] = """Solution
A. Incorrect because it wrongly uses n, not n - 1, as denominator in calculating the target semideviation. Hence, target semideviation = $\\sqrt{0.0037 / 4} = 0.0304 \\approx 3.0\\%$.
B. Correct because the target downside deviation, also referred to as the target semideviation, is a measure of dispersion of the observations (here, returns) below the target. The target semideviation, $S_{\\text{Target}}$, is:
$$S_{\\text{Target}} = \\sqrt{\\frac{\\sum_{X_i \\le B} (X_i - B)^2}{n - 1}}$$

Calculation as below:

| Year | Observation | Deviation from the 4% Target | Deviations below the Target | Squared Deviations below the Target |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 5% | 1% | — | — |
| 2 | -2% | -6% | -6% | 0.0036 |
| 3 | 3% | -1% | -1% | 0.0001 |
| 4 | 8% | 4% | — | — |
| **Sum** | | | | **0.0037** |

Hence, target semideviation = $\\sqrt{0.0037 / 3} = 0.0351 \\approx 3.5\\%$.
C. Incorrect because it is the standard deviation, not the target semideviation. The mean is $(5\\% + (-2\\%) + 3\\% + 8\\%) / 4 = 3.5\\%$. The standard deviation is:
$$\\sqrt{\\frac{(5\\% - 3.5\\%)^2 + (-2\\% - 3.5\\%)^2 + (3\\% - 3.5\\%)^2 + (8\\% - 3.5\\%)^2}{3}} = \\sqrt{\\frac{0.0053}{3}} = 0.0420 \\approx 4.2\\%.$$
Statistical Measures of Asset Returns
• calculate, interpret, and evaluate measures of dispersion to address an investment problem"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q069'] = """Solution
A. Incorrect because the geometric mean return is 41.42%, less than the two-year holding period return of 100%.
B. Incorrect because the arithmetic mean return is 43.34%, less than the two-year holding period return of 100%.
C. Correct because the two-year holding period return is the largest of the three returns. The annual HPRs over the first and second years are, respectively:
$R_1 = P_1 / P_0 - 1 = €10 / €6 - 1 = 66.67\\%$ and $R_2 = P_2 / P_1 - 1 = €12 / €10 - 1 = 20\\%$.
Two-year HPR = $P_2 / P_0 - 1 = €12 / €6 - 1 = 100\\%$.
Geometric mean return $R_G = \\sqrt{(1 + R_1) \\times (1 + R_2)} - 1 = \\sqrt{(1 + 0.6667) \\times (1 + 0.20)} - 1 = 41.42\\%$.
Arithmetic mean return $R_A = (R_1 + R_2) / 2 = (66.67\\% + 20\\%) / 2 = 43.34\\%$.
Rates and Return
• calculate and interpret major return measures and describe their appropriate uses"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q038'] = """Solution
A. Incorrect because the calculated t-statistic for testing whether the intercept is zero is $t = (-0.5778 - 0.0000) / 0.3479 = -1.6608$, which is within the critical bounds of $\\pm 2.733$ (two-sided hypothesis test at 1% significance level). Thus, the analyst fails to reject the null hypothesis that the intercept is zero.
B. Incorrect because the calculated t-statistic for testing the slope against 0.7500 is $t = (1.1300 - 0.7500) / 0.1806 = 2.1041$, which is less than the critical value of $+2.445$ (one-sided hypothesis test at 1% significance level). Thus, the analyst fails to reject the null hypothesis that the slope is less than or equal to 0.7500.
C. Correct because we reject the null hypothesis that there is no linear relationship between the two variables (i.e., that the slope of the linear regression is zero, $H_0: b_1 = 0$) if the calculated t-statistic is less than -2.733 or greater than +2.733. In this case, $t = (1.1300 - 0.0000) / 0.1806 = 6.2569$, which is strictly greater than $+2.733$. Therefore, at the 99% confidence level, the analyst should reject the null hypothesis that the slope is zero.
Simple Linear Regression
• explain the use of hypothesis testing in simple linear regression and calculate and interpret the t-statistic"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q030'] = """Solution
A. Correct because $\\text{ROE} = \\text{ROA} \\times \\text{Leverage}$. Accordingly, $\\text{Leverage} = \\text{ROE} / \\text{ROA} = 6\\% / 4\\% = 1.5$.
In addition, $\\text{Leverage} = \\frac{\\text{Average Total Assets}}{\\text{Average Shareholders' Equity}} = 1.5$, which gives:
$$\\text{Average Shareholders' Equity} = \\frac{€600,000}{1.5} = €400,000.$$
Since $\\text{Assets} - \\text{Liabilities} = \\text{Equity}$:
$$\\text{Average Total Liabilities} = \\text{Average Total Assets} - \\text{Average Shareholders' Equity} = €600,000 - €400,000 = €200,000.$$
B. Incorrect because it misinterprets the Leverage ratio as Average Shareholders' Equity / Average Total Assets ($= 4\\% / 6\\% = 0.67$), arriving at €600,000 × 0.67 = €400,000 in equity and €200,000 error.
C. Incorrect because €400,000 is Average Shareholders' Equity, not Average Total Liabilities.
Financial Analysis Techniques
• calculate and interpret ratios used to evaluate a company's leverage"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q051'] = """Solution
A. Incorrect because it assumes that the company is not allowed to recognize any revenue due to the limited experience and many factors outside its control that could cause delay.
B. Correct because it excludes the bonus for on-time completion. A company is only allowed to recognize variable consideration if it can conclude that it will not have to reverse the cumulative revenue in the future. In this case, Builder Co. does not recognize any of the bonus in Year 1 because it cannot reach the non-reversible conclusion given its limited experience with similar contracts and potential factors outside its control that could cause delay. Progress toward completion measured by costs is:
$$\\text{Progress} = \\frac{\\text{Actual Costs Incurred in Year 1}}{\\text{Expected Total Costs}} = \\frac{\\$28\\text{M}}{\\$70\\text{M}} = 40\\%.$$
Revenue recognized in Year 1:
$$\\text{Revenue} = 40\\% \\times \\$108\\text{M} = \\$43.2\\text{ million}.$$
C. Incorrect because it incorrectly includes the $6 million bonus in the transaction price: $40\\% \\times (\\$108\\text{M} + \\$6\\text{M}) = 40\\% \\times \\$114\\text{M} = \\$45.6\\text{ million}$.
Analyzing Income Statements
• describe general principles of revenue recognition, specific revenue recognition applications, and implications of revenue recognition choices for financial analysis"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q078'] = """Solution
A. Incorrect because depreciation is subtracted from, rather than added to, net income: $53.5 - 6 - 6 + 1.5 = \\$43\\text{ million}$.
B. Incorrect because the decrease in working capital is subtracted from, rather than added to, net income: $53.5 + 6 - 6 - 1.5 = \\$52\\text{ million}$.
C. Correct because:
$$\\text{Forecasted Company Sales} = \\text{Market Share} \\times \\text{Total Industry Sales} = 9\\% \\times \\$3,300\\text{ million} = \\$297\\text{ million}.$$
$$\\text{Forecasted Net Income} = \\text{Net Profit Margin} \\times \\text{Sales} = 18\\% \\times \\$297\\text{ million} = \\$53.46 \\approx \\$53.5\\text{ million}.$$
Free Cash Flow to the Firm (FCFF) is calculated as:
$$\\text{FCFF} = \\text{Net Income} + \\text{Depreciation} + \\text{Interest}(1 - \\text{Tax Rate}) - \\text{Capital Expenditures} - \\Delta\\text{Working Capital}$$
Given no interest expense and a decrease in working capital of $1.5 million (which adds cash):
$$\\text{FCFF} = \\$53.5\\text{M} + \\$6\\text{M} + 0 - \\$6\\text{M} - (-\\$1.5\\text{M}) = \\$53.5\\text{M} + \\$1.5\\text{M} = \\$55.0\\text{ million}.$$
Analyzing Statements of Cash Flows II
• calculate and interpret free cash flow to the firm, free cash flow to equity, and performance and coverage cash flow ratios"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q088'] = """Solution
A. Incorrect. This is the limit price (CHF42.52), but it is not the weighted execution price of the executed trades.
B. Incorrect. This is the average price that would be generated if the order was an unconstrained market order executing across all bids down to CHF42.44:
$$\\frac{(2,000 \\times 42.56) + (4,000 \\times 42.52) + (3,000 \\times 42.44)}{2,000 + 4,000 + 3,000} = \\text{CHF}42.50.$$
C. Correct. The trader specified a limit price of CHF42.52 to sell. Therefore, the trader cannot execute below CHF42.52. Only 6,000 shares can be filled against available bids at or above the limit price:

| Order Execution Tier | Traded Shares | Limit Price (CHF) | Total Value (CHF) |
| :--- | :---: | :---: | :---: |
| Tier 1 (Best Bid) | 2,000 | 42.56 | 85,120 |
| Tier 2 (Limit Match) | 4,000 | 42.52 | 170,080 |
| **Total Executed** | **6,000** | — | **255,200** |

The average execution price is:
$$\\text{Average Price} = \\frac{\\text{CHF}255,200}{6,000 \\text{ shares}} = \\text{CHF}42.533 \\approx \\text{CHF}42.53.$$
Market Organization and Structure
• describe how securities, contracts, and currencies are traded in quote-driven, order-driven, and brokered markets"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q050'] = """Solution
A. Correct because the price return under a price-weighting method is closest to 18.9%:
$$\\text{Beginning Index Value} = 50 + 75 + 60 = 185$$
$$\\text{Ending Index Value} = 60 + 95 + 65 = 220$$
$$\\text{Price Return} = \\frac{220 - 185}{185} = \\frac{35}{185} \\approx 18.92\\%.$$

Comparison of Index Returns under All Weighting Methods:

| Index Weighting Method | Calculation Method | Resulting Return |
| :--- | :--- | :---: |
| **Price-Weighted** | $\\frac{60 + 95 + 65}{50 + 75 + 60} - 1 = \\frac{220}{185} - 1$ | **18.9%** |
| **Equal-Weighted** | $\\frac{[(60/50 - 1) + (95/75 - 1) + (65/60 - 1)]}{3} = \\frac{20\\% + 26.67\\% + 8.33\\%}{3}$ | **18.3%** |
| **Value-Weighted (Market Cap)** | $\\frac{(60 \\times 200) + (95 \\times 350) + (65 \\times 490)}{(50 \\times 200) + (75 \\times 350) + (60 \\times 490)} - 1 = \\frac{77,100}{65,650} - 1$ | **18.4%** |

B. Incorrect because 18.3% is the return under equal weighting.
C. Incorrect because 18.4% is the return under value (market-cap) weighting.
Security Market Indexes
• calculate and interpret the value, price return, and total return of an index"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q069'] = """Solution
A. Incorrect because it assumes management and performance fees are calculated cumulatively over the two years rather than on a year-by-year basis.
B. Incorrect because it includes a clawback of the performance fee in Year 2:
Management fee Year 1: $125 \\times 2\\% = \\$2.5\\text{M}$
Performance fee Year 1: $(125 - 2.5 - 100) \\times 20\\% = \\$4.5\\text{M}$
AUM at beginning of Year 2: $125 - 2.5 - 4.5 = \\$118\\text{M}$ (new high-water mark)
Management fee Year 2: $110 \\times 2\\% = \\$2.2\\text{M}$
If performance fee clawback applied: $(110 - 2.2 - 118) \\times 20\\% = -\\$2.0\\text{M}$, giving $2.5 + 4.5 + 2.2 - 2.0 = \\$7.2\\text{M}$.
C. Correct because hedge fund fees are determined year-by-year with a high-water mark and no clawback:

Fee Schedule Breakdown:

| Year | Beginning AUM | Ending AUM | Management Fee (2%) | High-Water Mark | Gain Above HWM | Performance Fee (20%) | Total Fees Earned |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Year 1** | $100M | $125M | $2.5M | $100M | $22.5M | $4.5M | **$7.0M** |
| **Year 2** | $118M | $110M | $2.2M | $118M | $0 (Loss) | $0.0M | **$2.2M** |
| **Total** | — | — | **$4.7M** | — | — | **$4.5M** | **$9.2M** |

Total cumulative fees earned over the two years = $\\$2.5\\text{M} + \\$4.5\\text{M} + \\$2.2\\text{M} + \\$0\\text{M} = \\$9.2\\text{ million}$.
Alternative Investment Performance and Returns
• calculate and interpret alternative investment returns both before and after fees"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q066'] = """Solution
A. Incorrect because it left out the high-water mark in the calculation: $[\\$120 - (\\$100 \\times 1.05)] \\times 10\\% = \\$1.5\\text{ million}$, resulting in 17.30% return.
B. Incorrect because it treated the hard hurdle rate as a soft hurdle rate. Under a hard hurdle rate, the GP earns fees only on returns in excess of the hurdle rate.
C. Correct because:
1. Management fee = $\\$120\\text{M} \\times 1\\% = \\$1.2\\text{ million}$.
2. The fund has a hard hurdle rate of 5% and a high-water mark of $110 million. Since year-end AUM ($120M) exceeds the high-water mark ($110M), the manager earns an incentive fee only on gains exceeding the 5% hurdle applied to the high-water mark:
$$\\text{Hurdle Baseline} = \\$110\\text{M} \\times (1 + 0.05) = \\$115.5\\text{ million}.$$
$$\\text{Incentive Fee} = (\\$120\\text{M} - \\$115.5\\text{M}) \\times 10\\% = \\$4.5\\text{M} \\times 10\\% = \\$0.45\\text{ million}.$$
3. Net return to the investor for the year:
$$\\text{Net Return} = \\frac{\\$120\\text{M} - \\$1.2\\text{M} - \\$0.45\\text{M}}{\\$100\\text{M}} - 1 = \\frac{\\$118.35\\text{M}}{\\$100\\text{M}} - 1 = 18.35\\%.$$

Summary Fee and Return Schedule:

| Metric | Amount | Description |
| :--- | :---: | :--- |
| Year-End Fund Value | $120.00M | Pre-fee year-end AUM |
| High-Water Mark Baseline | $110.00M | Previous crystallization benchmark |
| Hurdle Value (5% Hard Hurdle) | $115.50M | $110M \\times 1.05$ |
| Management Fee (1%) | $1.20M | $120M \\times 1% |
| Incentive Fee (10% over Hurdle) | $0.45M | ($120M - $115.5M) \\times 10% |
| **Total Fees Deducted** | **$1.65M** | Management + Incentive fees |
| **Net Investor Return** | **18.35%** | ($120M - $1.65M) / $100M - 1 |

Alternative Investment Performance and Returns
• calculate and interpret alternative investment returns both before and after fees"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q007'] = """Solution
A. Correct because the Code of Ethics and Standards of Professional Conduct do not explicitly require disclosure of details of commission arrangements on front-end load mutual funds unless there is an additional conflict of interest or compensation arrangement that would impair independence and objectivity.
B. Incorrect because Standard VI(A), Disclosure of Conflicts, requires members and candidates to make full and fair disclosure of all matters that could reasonably be expected to impair their independence and objectivity or interfere with respective duties to their clients, prospective clients, and employer.
C. Incorrect because Standard VI(A) requires disclosure of any compensation or benefits received from third parties that could affect advice given to clients.
Guidance for Standards I-VII
• demonstrate the application of the Code of Ethics and Standards of Professional Conduct to situations involving conflicts of interest"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q013'] = """Solution
A. Incorrect because according to Standard I(D), Misconduct, the Code and Standards are primarily aimed at conduct and actions related to a member's or candidate's professional life. Also, personal bankruptcy may not reflect on the integrity or trustworthiness of the person declaring bankruptcy, but if the circumstances of the bankruptcy involve fraudulent or deceitful business conduct, the bankruptcy may be a violation of this standard. Therefore, a member does not violate Standard I(D), Misconduct, by declaring personal bankruptcy because of a large loss from investing in a startup company.
B. Correct because Standard I(D), Misconduct, addresses all conduct that reflects poorly on the professional integrity, good reputation, or competence of members and candidates. Any act that involves lying, cheating, stealing, or other dishonest conduct is a violation of this standard if the offense reflects adversely on a member's or candidate's professional activities. Accepting allocation of shares from an issuer in an oversubscribed IPO for her personal account reflects poorly on the member's professional integrity. Therefore, the member violates Standard I(D).
The member's conduct also violates Standard I(B), Independence and Objectivity. One type of benefit is the allocation of shares in oversubscribed IPOs to investment managers for their personal accounts. This practice affords managers the opportunity to make quick profits that may not be available to their clients. Such a practice is prohibited under Standard I(B).
C. Incorrect because Action 2 violates both Standard I(D) and Standard I(B), while Action 1 (personal bankruptcy without fraud) does not constitute a violation of Standard I(D).
Guidance for Standards I-VII
• demonstrate the application of the Code of Ethics and Standards of Professional Conduct to situations involving issues of professional integrity"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q020'] = """Solution
A. Incorrect because Chung also violated Standard V(B), Communication with Clients and Prospective Clients.
B. Incorrect because Standard I(C), Misrepresentation, prohibits members and candidates from guaranteeing clients any specific return on volatile investments. Most investments contain some element of risk that makes their return inherently unpredictable. For such investments, guaranteeing either a particular rate of return or a guaranteed preservation of investment capital is misleading to investors. Chung states "ATC is scheduled to announce a substantial stock repurchase program and its stock price will increase significantly" and does not clarify that it is based on his opinion. Therefore, Chung has violated Standard I(C).
C. Correct because according to Standard I(C), Misrepresentation, members and candidates are prohibited from guaranteeing clients any specific return on volatile investments.
In addition, Standard V(B), Communication with Clients and Prospective Clients, requires members and candidates to explicitly discuss with clients and prospective clients the assumptions used in the investment models and processes to generate the analysis. Caution should be used in promoting the perceived accuracy of any model or process to clients because the ultimate output is merely an estimate of future results and not a certainty.
Chung states "ATC is scheduled to announce a substantial stock repurchase program and its stock price will increase significantly" and does not clarify that it is based on his opinion. Therefore, Chung has violated both Standard I(C) and Standard V(B).
Guidance for Standards I-VII
• demonstrate the application of the Code of Ethics and Standards of Professional Conduct to situations involving communications with clients"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q022'] = """Solution
A. Incorrect because the mosaic theory allows analysts to reach investment conclusions by combining non-material non-public information with public information without violating Standard II(A).
B. Incorrect because material non-public information must not be used to trade or induce others to trade, but public information and non-material information can be analyzed freely.
C. Correct because Standard II(A), Material Nonpublic Information, does not prohibit analysts from using their expertise and insight to combine public information with non-material non-public information to form an investment opinion. This practice is known as the mosaic theory.
Guidance for Standards I-VII
• demonstrate the application of the Code of Ethics and Standards of Professional Conduct to situations involving material non-public information"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q024'] = """Solution
A. Incorrect because Standard V(B) applies to both clients and prospective clients, and covers both oral and written communications.
B. Incorrect because Standard V(B) is not limited to communication with current clients only.
C. Correct because Standard V(B), Communication with Clients and Prospective Clients, requires members and candidates to communicate the significant factors that were instrumental in making investment recommendations and to maintain appropriate records supporting the recommendations.
Guidance for Standards I-VII
• demonstrate the application of the Code of Ethics and Standards of Professional Conduct to situations involving diligence and reasonable basis"""

EXPLICIT_SOLUTIONS['MOCK1-S1-Q027'] = """Solution
A. Incorrect because Chan has also violated Standard II(B), Market Manipulation. Standard II(B) requires that members and candidates uphold market integrity by prohibiting market manipulation. Market manipulation includes practices that distort security prices or trading volume with the intent to deceive people or entities that rely on information in the market. Information-based manipulation includes, but is not limited to, spreading false rumors to induce trading by others. Chan spreads false and misleading information to push up WPC's stock price.
B. Incorrect because Chan has also violated Standard I(C), Misrepresentation. Standard I(C) states that CFA Institute members and candidates must not knowingly make any misrepresentation relating to professional or investment activities. Chan's post was based on prediction and contrary to the facts. Chan knew or should have known that his statements were false and misleading. The online or interactive aspects of social media do not remove the need to be open and honest about the information being distributed.
C. Correct because Standard I(C), Misrepresentation, states that CFA Institute members and candidates must not knowingly make any misrepresentation relating to professional or investment activities. Chan's post was based on prediction and contrary to facts, violating Standard I(C).
In addition, Standard II(B), Market Manipulation, requires that members and candidates uphold market integrity by prohibiting market manipulation. Chan spreads false and misleading information on social media with the intent to push up WPC's stock price, which constitutes information-based market manipulation violating Standard II(B).
Ethics Application
• explain how the practices, policies, and conduct do or do not violate the CFA Institute Code of Ethics and Standards of Professional Conduct"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q007'] = """Solution
A. Incorrect because this answer incorrectly calculates the required rate of return. Instead of applying the CAPM formula as: $r = R_f + \\beta_i [E(R_M) - R_f]$, the formula is incorrectly applied as: $r = R_f + \\beta_i [E(R_M)] = 3.5\\% + 1.6 \\times (9.0\\%) = 17.90\\%$. Applying this incorrect $r$: $V_0 = 3.1575 / (17.90\\% - 5.25\\%) = \\$24.96$.
B. Incorrect because this answer incorrectly applies $D_0$ (instead of $D_1$) in the Gordon growth formula: $V_0 = D_0 / (r - g) = 3.0 / (12.3\\% - 5.25\\%) = \\$42.55$.
C. Correct because the intrinsic value of common stock using the Gordon growth model is:
$$V_0 = \\frac{D_1}{r - g} = \\frac{D_0 (1 + g)}{r - g}$$
Step 1: Calculate $g$, where $g = b \\times \\text{ROE} = (1 - \\text{dividend payout ratio}) \\times \\text{ROE} = (1 - 0.25) \\times 7\\% = 0.75 \\times 7\\% = 5.25\\%$.
Step 2: Calculate $D_1 = D_0 \\times (1 + g) = \\$3 \\times (1 + 0.0525) = \\$3.1575$.
Step 3: Calculate $r$ using the CAPM:
$$r = R_f + \\beta_i [E(R_M) - R_f] = 3.5\\% + 1.6 \\times (9.0\\% - 3.5\\%) = 3.5\\% + 1.6 \\times 5.5\\% = 12.3\\%.$$
Step 4: Calculate intrinsic value:
$$V_0 = \\frac{\\$3.1575}{12.3\\% - 5.25\\%} = \\frac{\\$3.1575}{7.05\\%} = \\$44.79.$$
Portfolio Construction
• calculate and interpret the intrinsic value of common stock using dividend discount models"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q010'] = """Solution
A. Correct because the intrinsic value of a finite-maturity preferred stock with annual dividend $D$ and par $F$ is:
$$V_0 = \\sum_{t=1}^n \\frac{D}{(1 + r)^t} + \\frac{F}{(1 + r)^n}$$
Given:
- Annual dividend $D = 6\\% \\times \\$100 = \\$6$
- Par value $F = \\$100$
- Maturity $n = 10\\text{ years}$
- Required return $r = 7\\%$

Using the financial calculator ($N = 10, I/Y = 7, PMT = 6, FV = 100$, compute $PV$):
$$V_0 = \\$92.98.$$
Given the market price of the preferred shares is $\\$85.71$ and the intrinsic value is $\\$92.98$, the preferred shares are **undervalued** ($V_0 > P$).
B. Incorrect because the formula for perpetual preferred shares is used instead: $V_0 = D / r = \\$6 / 0.07 = \\$85.71$, which equals the market price and falsely implies fair valuation.
C. Incorrect because a 30% tax rate is incorrectly subtracted from the dividend ($D = \\$6 \\times 0.70 = \\$4.20$), giving $V_0 = \\$80.33$, falsely implying the shares are overvalued.
Equity Valuation: Concepts and Basic Tools
• calculate the intrinsic value of a non-callable, non-convertible preferred stock"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q012'] = """Solution
A. Incorrect because for rating agencies, likelihood of default (default risk) is the primary factor in assigning issuer ratings, with priority of payment and loss severity determining issue-level notching. Duration is a measure of interest rate sensitivity, not default risk or structural subordination.
B. Correct because structural subordination arises when a corporation with a holding company structure has debt at both its parent holding company and operating subsidiaries. Debt at the operating subsidiaries will be serviced by the cash flows and assets of the subsidiaries before funds can be upstreamed (as dividends) to the holding company to service debt at the parent level. Recognizing different payment priorities and higher loss severity in default, rating agencies notch debt ratings up or down from the issuer rating. Therefore, parent company debt is structurally subordinated and will most likely have a lower credit rating than subsidiary debt.
C. Incorrect because cross-default provisions establish that default on one debt obligation triggers default on others, which equalizes default probability across obligations rather than creating rating differences.
Credit Analysis for Corporate Issuers
• describe the seniority rankings of debt, secured versus unsecured debt and the priority of claims in bankruptcy, and their impact on credit ratings"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q018'] = """Solution
A. Incorrect because the market return ($10\\%$) is used instead of the market risk premium ($10\\% - 3\\% = 7\\%$):
$$\\alpha_p = R_p - [R_f + \\beta_p (R_M)] = 11\\% - [3\\% + 1.2 \\times 10\\%] = 11\\% - 15\\% = -4.0\\%.$$
B. Correct because Jensen's alpha is the difference between the actual portfolio return and the return required by the CAPM:
$$\\alpha_p = R_p - [R_f + \\beta_p (R_M - R_f)]$$
$$\\alpha_p = 11\\% - [3\\% + 1.2 \\times (10\\% - 3\\%)] = 11\\% - [3\\% + 8.4\\%] = 11\\% - 11.4\\% = -0.4\\%.$$
C. Incorrect because the portfolio's actual return and required return are reversed:
$$\\alpha_p = [R_f + \\beta_p (R_M - R_f)] - R_p = 11.4\\% - 11.0\\% = +0.4\\%.$$
Portfolio Risk and Return: Part II
• calculate and interpret the Sharpe ratio, Treynor ratio, M2, and Jensen's alpha"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q020'] = """Solution
A. Correct because the constituents of equity indexes are more liquid than those of fixed-income indexes. The number of fixed-income securities is many times larger than the number of equity securities. Fixed-income markets are predominantly dealer markets, which means that dealers are assigned to specific securities and create liquidity by purchasing and selling from their inventory. In addition, many fixed-income securities do not trade frequently and are relatively illiquid. Index providers must contact dealers to obtain current quotes or use matrix pricing models. In contrast, equity securities trade actively on centralized exchanges with transparent, continuous prices.
B. Incorrect because fixed-income securities trade in dealer markets and are relatively illiquid, making them harder to price than equities, not easier.
C. Incorrect because the universe of fixed-income securities is much larger than the universe of equity securities, due to multiple bond issues per issuer with varying maturities, coupons, and covenants.
Security Market Indexes
• compare the characteristics of equity and fixed-income indexes"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q023'] = """Solution
A. Correct because according to put-call-forward parity, the cost of a fiduciary call equals the cost of a synthetic protective put:
$$\\text{Fiduciary Call} = c_0 + \\frac{X}{(1 + r)^T}$$
$$\\text{Protective Put} = p_0 + \\frac{F_0(T)}{(1 + r)^T}$$
By put-call-forward parity:
$$\\frac{F_0(T)}{(1 + r)^T} + p_0 = c_0 + \\frac{X}{(1 + r)^T}$$
Given:
- European call price $c_0 = \\$3.25$
- Exercise price $X = \\$10$
- Forward price $F_0(T) = \\$9.75$
- Risk-free rate $r = 1.5\\%$
- Time to expiration $T = 9/12 = 0.75\\text{ year}$

$$\\text{Price of Fiduciary Call} = c_0 + \\frac{X}{(1 + r)^T} = \\$3.25 + \\frac{\\$10}{(1 + 0.015)^{9/12}} = \\$3.25 + \\frac{\\$10}{1.01121} = \\$3.25 + \\$9.89 = \\$13.14.$$
Alternatively, using the forward contract:
$$c_0 + \\frac{X}{(1 + r)^T} = \\$3.25 + \\$9.86 = \\$13.11.$$
Option Replication Using Put-Call Parity
• explain put-call parity and put-call-forward parity for European options"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q079'] = """Solution
A. Incorrect because risk monitoring and mitigation is the operational stage that evaluates ongoing risk exposures against established risk policies and procedures.
B. Correct because risk tolerance, a key element of good risk governance, delineates which risks are acceptable, which are unacceptable, and how much risk the overall organization can be exposed to. The risk tolerance decision begins with two different analyses that must be integrated: an 'inside' view and an 'outside' view. In the inside view, the board identifies shortfalls within an organization that would cause it to fail or fail to achieve critical goals. The governance body (board) defines the goals of the organization and, in turn, decides on its risk tolerance.
C. Incorrect because risk budgeting quantifies and allocates tolerable risk across business units and investment activities, which is an implementation function carried out by management once risk tolerance has been set by the board.
Introduction to Risk Management
• explain how risk tolerance affects risk management"""

EXPLICIT_SOLUTIONS['MOCK1-S2-Q082'] = """Solution
A. Incorrect because security selection is an attempt to generate higher returns than the asset class benchmark by selecting misvalued securities. It is not rewarded with a long-run systematic risk premium and represents an active management decision.
B. Incorrect because tactical asset allocation is the decision to deliberately deviate from policy asset weights based on near-term capital market expectations to add value, not long-term expectations.
C. Correct because strategic asset allocation results from combining the constraints and objectives articulated in the Investment Policy Statement (IPS) with long-term capital market expectations regarding asset classes. Capital market expectations are the investor's expectations concerning the risk and return prospects of asset classes over the long horizon. Combining these expectations with client objectives produces the strategic asset allocation that serves as the benchmark portfolio.
Basics of Portfolio Planning and Construction
• describe the process of portfolio planning and the role of strategic asset allocation"""

# Apply explicit solutions
for qid, sol in EXPLICIT_SOLUTIONS.items():
    if qid in q_map:
        q_map[qid]['explanation'] = sol

print(f"Applied {len(EXPLICIT_SOLUTIONS)} pristine explicit solutions.")

# 2. General cleaner for any remaining /var/folders/ leaks across ALL questions
pattern = r'/var/folders/[^\n]+===.*?\n(?:Level\s*[I|1]\s*CFA\s*Program[^\n]*\n)?(?:•\s*\n)?(?:Question\s*\d+\s*of\s*90\s*\n)?'

def general_clean_explanation(exp):
    if '/var/folders/' not in exp:
        return exp
    chunks = re.split(pattern, exp, flags=re.IGNORECASE)
    last_chunk = chunks[-1].strip()
    idx = last_chunk.find('Solution')
    if idx != -1:
        cand = last_chunk[idx:].strip()
        if len(cand) > 300:
            return cand
    
    c0 = chunks[0].strip()
    c_last = chunks[-1].strip()
    for line_len in range(80, 20, -10):
        probe = c_last[:line_len]
        if probe in c0:
            pos = c0.find(probe)
            c0 = c0[:pos].strip()
            break
    
    merged = f"{c0}\n{c_last}"
    merged = re.sub(r'/var/folders/[^\n]+', '', merged)
    merged = re.sub(r'Level\s*[I|1]\s*CFA\s*Program[^\n]*', '', merged, flags=re.IGNORECASE)
    merged = re.sub(r'Question\s*\d+\s*of\s*90', '', merged, flags=re.IGNORECASE)
    merged = re.sub(r'Mock\s*Exam\s*\d+\s*Session\s*\d+', '', merged, flags=re.IGNORECASE)
    return merged.strip()

cleaned_count = 0
for q in master:
    exp = q.get('explanation', '')
    if '/var/folders/' in exp:
        q['explanation'] = general_clean_explanation(exp)
        cleaned_count += 1

print(f"General leak cleaner processed {cleaned_count} questions.")

# Verify 0 leaks in master
remaining_leaks = sum(1 for q in master if '/var/folders/' in q.get('explanation', '') or '/var/folders/' in q.get('questionText', ''))
print(f"Remaining /var/folders/ leaks in master question bank: {remaining_leaks}")

# Save master JSON
with open('extracted_data/master_question_bank_perfect.json', 'w') as f:
    json.dump(master, f, indent=2)

print("Saved extracted_data/master_question_bank_perfect.json")

# 3. Rebuild all TS files
master_dict = {q['id']: q for q in master}

def write_ts_file(path, var_name, questions):
    content = f"import {{ Question }} from '../types';\n\nexport const {var_name}: Question[] = {json.dumps(questions, indent=2)};\n"
    with open(path, 'w') as f:
        f.write(content)
    print(f"Wrote {len(questions)} questions to {path}")

# Mock 1-5
for i in range(1, 6):
    qs = [master_dict[q['id']] for q in master if q['id'].startswith(f'MOCK{i}-')]
    write_ts_file(f'src/data/mock{i}Questions.ts', f'mock{i}Questions', qs)

# Curriculum
curr_qs = [master_dict[q['id']] for q in master if q['id'].startswith('CURR-')]
write_ts_file('src/data/curriculumQuestions.ts', 'curriculumQuestions', curr_qs)

# Session 1 & 2
s1_qs = [master_dict[q['id']] for q in master if '-S1-' in q['id']]
write_ts_file('src/data/session1Questions.ts', 'session1Questions', s1_qs)

s2_qs = [master_dict[q['id']] for q in master if '-S2-' in q['id']]
write_ts_file('src/data/session2Questions.ts', 'session2Questions', s2_qs)

print("All TypeScript data files successfully regenerated!")
