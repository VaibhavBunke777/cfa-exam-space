# Patches for Mock 9 questions (Session 1 and Session 2)
# Strict constraint: NEVER change choices order or correctAnswer!

TABLE_MCCOIN_REGRESSION = {
    'headers': ['Statistic / Source', 'df', 'SS', 'MS', 'F', 'p-Value'],
    'rows': [
        ['R-squared: 0.7436 | SE: 0.0213 | n: 24', '-', '-', '-', '-', '-'],
        ['Regression', '1', '0.029', '0.029000', '63.81', '0.0000'],
        ['Residual', '22', '0.010', '0.000455', '-', '-'],
        ['Total', '23', '0.040', '-', '-', '-'],
        ['Intercept (b0)', 'Coeff: 0.077', 'SE: 0.007', 't: 11.328', 'p: 0.0000', '-'],
        ['Net income to sales % (b1)', 'Coeff: 0.826', 'SE: 0.103', 't: 7.988', 'p: 0.0000', '-']
    ],
    'caption': 'Exhibit 1: Restaurant CFO-to-Sales Regression Results'
}

TEXT_MCCOIN_MD = """Kenneth McCoin, CFA, is evaluating job applicants using a simple linear regression analysis. The independent variable is the ratio of net income to sales (in %) for restaurants with market cap > $100M, and the dependent variable is the ratio of cash flow from operations (CFO) to sales:

[TABLE]"""

TABLE_GROFF_CRUX = {
    'headers': ['Financial Metric (USD millions)', 'Crux (LIFO)', 'Rolby (FIFO)', 'Mikko (LIFO)'],
    'rows': [
        ['Inventory, gross (2018)', '480', '620', '510'],
        ['Valuation allowance (2018)', '20', '25', '14'],
        ['Inventory, net (2018)', '460', '595', '496'],
        ['Total debt (2018)', '1,122', '850', '732'],
        ['Total shareholders equity (2018)', '2,543', '2,403', '2,091'],
        ['Inventory, gross (2017)', '465', '602', '401'],
        ['Valuation allowance (2017)', '23', '15', '12'],
        ['Inventory, net (2017)', '442', '587', '389'],
        ['Revenues (2018)', '4,609', '5,442', '3,503'],
        ['Cost of goods sold (2018)', '3,120', '3,782', '2,550'],
        ['Inventory write-downs in COGS', '13', '15', '15'],
        ['Net income (2018)', '229', '327', '205'],
        ['LIFO reserve 2018', '55', '0', '77'],
        ['LIFO reserve 2017', '72', '0', '50'],
        ['Effective tax rate', '30%', '30%', '30%']
    ],
    'caption': 'Exhibit 1: Selected Financial Information for Crux, Rolby, and Mikko'
}

TEXT_GROFF_MD = """Robert Groff, an equity analyst, is preparing a report on Crux Corp. and its two main competitors, Rolby Corp. and Mikko Inc. Crux and Mikko report under US GAAP (using LIFO), and Rolby reports under IFRS (using FIFO). Groff converts LIFO figures to FIFO and assumes no valuation allowance is recognized:

[TABLE]"""

TABLE_ZP_CORP = {
    'headers': ['Financial Statement Item (JPY millions)', '31 Dec 2017', '31 Dec 2018'],
    'rows': [
        ['Inventories (reported under LIFO/weighted avg)', 'JPY 608,572', 'JPY 486,465'],
        ['Cash and cash equivalents', '542,849', '814,760'],
        ['Total current assets', '4,028,742', '3,766,309'],
        ['Total assets', '10,819,440', '9,687,346'],
        ['Total current liabilities', '3,980,247', '3,529,765'],
        ['Note 2: Inventories valued on LIFO basis', '94,578', '50,037'],
        ['Note 2: LIFO reserve', '10,120', '7,200']
    ],
    'caption': 'Exhibit 1 & 2: ZP Corporation Financial Statement Excerpts'
}

TEXT_ZP_MD = """ZP Corporation is a multinational corporation headquartered in Japan preparing financial statements under US GAAP. Excerpts from ZP’s 2018 annual report are presented below:

[TABLE]

**Note 2 Disclosures:**
- "Inventories valued on the LIFO basis totaled JPY 94,578 million and JPY 50,037 million at 31 December 2017 and 2018, respectively."
- The LIFO reserve was JPY 10,120 million at 31 December 2017.
- MD&A states: "Inventories decreased during fiscal 2018 by JPY 122.1 billion to JPY 486.5 billion due to decreased sales volume and foreign currency translation."
- Risk factors state: "Increased competition may lead to lower unit sales and excess production capacity and inventory, creating downward price pressure." """

TABLE_CAPM_BETAS = {
    'headers': ['Security', 'Expected Standard Deviation (%)', 'Beta'],
    'rows': [
        ['Security 1', '25%', '1.50'],
        ['Security 2', '15%', '1.40'],
        ['Security 3', '20%', '1.60']
    ],
    'caption': 'Exhibit 1: Risk and Return Parameters for Three Securities'
}

TEXT_CAPM_BETAS_MD = """An analyst gathers the following risk and return parameters for three securities:

[TABLE]"""

MOCK9_PATCHES = {
    # 1. Ethics truncated stem
    'MOCK9-S1-Q017': {
        'questionText': "Which of the following statements most likely reflects one of the six components of the CFA Institute Code of Ethics? Members and candidates must:",
        'explanation': """Solution
A is correct. Under the CFA Institute Code of Ethics, members and candidates must place the integrity of the investment profession and the interests of clients above their own personal interests. Promoting the global capital markets must be for the ultimate benefit of society, not for the employer's benefit (B is incorrect). Members and candidates cannot ignore unprofessional conduct (C is incorrect)."""
    },

    # 2. Regression questions
    'MOCK9-S1-Q025': {
        'questionText': """An analyst estimates a simple linear regression model to predict a company's return on equity (ROE, in %) based on its growth opportunities (GO, in %):
$$\\text{ROE} = 4.0 + 1.8 \\times \\text{GO}$$
The predicted value of the company’s ROE if its GO is 10 percent is closest to:""",
        'explanation': "Solution\nC is correct. Using the estimated regression equation:\n$$\\hat{Y} = 4.0 + 1.8(10) = 4.0 + 18.0 = 22.0\\%$$"
    },

    'MOCK9-S1-Q027': {
        'questionText': """An analyst estimates the regression model $\\text{ROE} = 4.0 + 1.8 \\times \\text{GO}$. The residual in the case of a company with a GO of 8 percent and an observed actual ROE of 21 percent is closest to:""",
        'explanation': """Solution
C is correct. The predicted ROE is:
$$\\hat{Y} = 4.0 + (1.8 \\times 8) = 4.0 + 14.4 = 18.4\\%$$
The residual is the actual value minus the predicted value:
$$e_i = Y_i - \\hat{Y}_i = 21.0 - 18.4 = +2.6$$"""
    },

    'MOCK9-S1-Q031': {
        'questionText': f"{TEXT_MCCOIN_MD}\n\nBased on Exhibit 1, the coefficient of determination ($R^2$) is closest to:",
        'tableData': TABLE_MCCOIN_REGRESSION,
        'explanation': "Solution\nA is correct. From Exhibit 1, the coefficient of determination is $R^2 = 0.7436$, which measures the proportion of variation in the dependent variable explained by the independent variable."
    },

    'MOCK9-S1-Q032': {
        'questionText': f"{TEXT_MCCOIN_MD}\n\nBased on Exhibit 1, the correlation between $X$ and $Y$ is closest to:",
        'tableData': TABLE_MCCOIN_REGRESSION,
        'explanation': """Solution
C is correct. In a simple linear regression, the correlation $r$ is the square root of $R^2$. Because the slope coefficient $b_1 = +0.826$ is positive, the correlation must be positive:
$$r = +\\sqrt{R^2} = +\\sqrt{0.7436} = +0.8623$$"""
    },

    'MOCK9-S1-Q035': {
        'questionText': """An analyst estimates a regression model for the return on Stellar common stock:
$$\\text{Expected return} = 0.0138 - 0.6486 \\times \\Delta\\text{CPIENG}$$
Based on the regression, if the energy CPI (CPIENG) decreases by 1.0 percent ($\\Delta\\text{CPIENG} = -0.01$), the expected return on Stellar common stock during the next period is closest to:""",
        'explanation': """Solution
C is correct. Substituting $\\Delta\\text{CPIENG} = -0.01$ into the regression model:
$$\\text{Expected return} = 0.0138 - 0.6486(-0.01) = 0.0138 + 0.006486 = 0.020286 \\approx 0.0203\\text{ (or 2.03\\%)}$$"""
    },

    # 3. Robert Groff - Crux, Rolby, Mikko
    'MOCK9-S1-Q063': {
        'questionText': f"{TEXT_GROFF_MD}\n\nCrux’s inventory turnover ratio computed as of 31 December 2018, after the adjustments suggested by Groff, is closest to:",
        'tableData': TABLE_GROFF_CRUX,
        'explanation': """Solution
B is correct.
1. Adjusted COGS under FIFO (excluding valuation write-downs):
   $$\\text{COGS}_{\\text{adj}} = \\text{COGS}_{\\text{LIFO}} - \\text{Write-downs} - \\Delta\\text{LIFO reserve}$$
   $$\\text{COGS}_{\\text{adj}} = 3,120 - 13 - (55 - 72) = 3,107 - (-17) = \\text{USD } 3,124\\text{ million}$$
2. FIFO ending inventories:
   - 2018: Gross inventory (480) + LIFO reserve (55) = USD 535 million
   - 2017: Gross inventory (465) + LIFO reserve (72) = USD 537 million
   - Average inventory $= (535 + 537) / 2 = \\text{USD } 536\\text{ million}$
$$\\text{Inventory Turnover} = \\frac{\\text{COGS}_{\\text{adj}}}{\\text{Average Inventory}} = \\frac{3,124}{536} = 5.828 \\approx 5.83$$"""
    },

    'MOCK9-S1-Q064': {
        'questionText': f"{TEXT_GROFF_MD}\n\nRolby’s net profit margin for the year ended 31 December 2018, after the adjustments suggested by Groff, is closest to:",
        'tableData': TABLE_GROFF_CRUX,
        'explanation': """Solution
B is correct. Rolby reports under FIFO. To adjust for no valuation allowance, add back the write-down charges included in COGS, net of tax:
$$\\text{Adjusted Net Income} = \\text{Net Income} + [\\text{Write-down} \\times (1 - t)] = 327 + [15 \\times (1 - 0.30)] = 327 + 10.5 = \\text{USD } 337.5\\text{ million}$$
$$\\text{Adjusted Net Profit Margin} = \\frac{\\text{Adjusted Net Income}}{\\text{Revenues}} = \\frac{337.5}{5,442} = 6.2017\\% \\approx 6.20\\%$$"""
    },

    'MOCK9-S1-Q065': {
        'questionText': f"{TEXT_GROFF_MD}\n\nCompared with its unadjusted debt-to-equity ratio, Mikko’s debt-to-equity ratio as of 31 December 2018, after the adjustments suggested by Groff, is:",
        'tableData': TABLE_GROFF_CRUX,
        'explanation': "Solution\nA is correct. Adjusting from LIFO to FIFO increases ending inventory by the LIFO reserve ($77M), which increases shareholders' equity by the LIFO reserve net of tax ($77 \\times (1 - 0.30) = $53.9M), while total debt remains unchanged. A higher equity denominator with unchanged debt numerator reduces the debt-to-equity ratio."
    },

    'MOCK9-S1-Q066': {
        'questionText': f"{TEXT_GROFF_MD}\n\nWhich company’s gross profit margin would best reflect the current costs of the industry?",
        'tableData': TABLE_GROFF_CRUX,
        'explanation': "Solution\nA is correct. Crux and Mikko use LIFO, which matches recent purchases (current costs) against current revenues. Crux experienced a decrease in LIFO reserve (LIFO liquidation), which distorts COGS; however, generally LIFO best reflects current costs compared to FIFO."
    },

    'MOCK9-S1-Q067': {
        'questionText': f"{TEXT_GROFF_MD}\n\nWould Rolby’s FIFO valuation method show a higher gross profit margin than Crux’s LIFO method under an inflationary, a deflationary, or a stable price scenario?",
        'tableData': TABLE_GROFF_CRUX,
        'explanation': "Solution\nB is correct. In an inflationary environment (rising prices), FIFO allocates older, cheaper inventory costs to COGS, resulting in lower COGS and a higher gross profit margin than LIFO."
    },

    # 4. ZP Corporation
    'MOCK9-S1-Q069': {
        'questionText': f"{TEXT_ZP_MD}\n\nAccording to Exhibit 1 and Exhibit 2, if ZP Corporation had used the FIFO inventory valuation method instead of the LIFO method for that portion of its inventory, the 2017 inventory value would be closest to:",
        'tableData': TABLE_ZP_CORP,
        'explanation': """Solution
C is correct. Under US GAAP:
$$\\text{FIFO Inventory} = \\text{Reported LIFO Inventory} + \\text{LIFO Reserve}$$
From Exhibit 1 & 2:
- 2017 Reported Inventory $= \\text{JPY } 608,572\\text{ million}$
- 2017 LIFO Reserve $= \\text{JPY } 10,120\\text{ million}$
$$\\text{FIFO Inventory} = 608,572 + 10,120 = \\text{JPY } 618,692\\text{ million}$$"""
    },

    'MOCK9-S1-Q072': {
        'questionText': f"{TEXT_ZP_MD}\n\nWhich observation is most likely a result of looking at the inventory breakdown reported in Exhibit 2, Note 9?",
        'tableData': TABLE_ZP_CORP,
        'explanation': "Solution\nC is correct. The finished goods and raw materials inventory disclosures indicate inventory reductions reflecting management's expectations regarding sales volumes."
    },

    'MOCK9-S1-Q073': {
        'questionText': f"{TEXT_ZP_MD}\n\nExhibit 2, Note 2, indicates that “inventories valued on the LIFO basis totaled JPY 94,578 million and JPY 50,037 million at 31 December 2017 and 2018, respectively.” Based on this decrease in LIFO inventory, LIFO liquidation has occurred, and the LIFO reserve should most likely:",
        'tableData': TABLE_ZP_CORP,
        'explanation': "Solution\nB is correct. When LIFO inventory balances decrease during the year (from JPY 94,578 million to JPY 50,037 million), older and lower-cost inventory layers are liquidated and charged to COGS. Consequently, the LIFO reserve decreases."
    },

    'MOCK9-S1-Q074': {
        'questionText': f"{TEXT_ZP_MD}\n\nIn Exhibit 2, the Industry and Business Risk excerpt states that, “Increased competition may lead to lower unit sales and excess production capacity and excess inventory. This may result in a further downward price pressure.” If market prices have been decreasing, inventory write-downs are least likely to have a significant effect under:",
        'tableData': TABLE_ZP_CORP,
        'explanation': "Solution\nB is correct. If prices have been decreasing (deflationary environment), FIFO inventory reflects the most recent (lower) purchase prices, so its carrying value is already close to current net realizable value. Hence, write-downs under FIFO are least likely to be significant compared to weighted average."
    },

    # 5. Alpaca WACC
    'MOCK9-S1-Q085': {
        'questionText': "Alpaca’s capital structure is 60% debt with an interest rate of 6%. Alpaca’s cost of equity is 12%, and the corporate tax rate is 15%. Alpaca’s WACC is closest to:",
        'explanation': """Solution
B is correct.
$$r_{\\text{WACC}} = w_d r_d (1 - t) + w_e r_e = [0.60 \\times 0.06 \\times (1 - 0.15)] + (0.40 \\times 0.12) = 0.0306 + 0.0480 = 7.86\\% \\approx 7.9\\%$$"""
    },

    # 6. Session 2 fixes
    'MOCK9-S2-Q036': {
        'questionText': """An uncollateralized USD 200,000 note has the following credit risk characteristics:
- Recovery rate: 95%
- Exposure at default: USD 150,000

If the note’s expected loss in the event of default is USD 2,500, its probability of default is closest to:""",
        'explanation': """Solution
C is correct. Expected loss is:
$$\\text{EL} = \\text{POD} \\times \\text{EAD} \\times (1 - \\text{RR})$$
$$2,500 = \\text{POD} \\times 150,000 \\times (1 - 0.95)$$
$$2,500 = \\text{POD} \\times 150,000 \\times 0.05 = \\text{POD} \\times 7,500$$
$$\\text{POD} = \\frac{2,500}{7,500} = 0.3333 = 33.3\\% \\approx 33\\%$$"""
    },

    'MOCK9-S2-Q041': {
        'questionText': """An analyst evaluates the creditworthiness of a general obligation bond issued by a state government based on various economic and fiscal indicators. Which of the following indicators has a positive impact on the bond's creditworthiness?""",
        'explanation': """Solution
A is correct. Low unemployment indicates a productive, income-generating population and a robust tax base, which has a positive impact on credit quality. Low per capita income (B) and high debt/post-retirement obligations (C) have negative impacts on creditworthiness."""
    },

    'MOCK9-S2-Q042': {
        'questionText': """Based upon the economic statistics in the table below, which country is expected to be assigned the lowest sovereign credit rating?

[TABLE]""",
        'tableData': {
            'headers': ['Country Economic Statistics', 'Costa Rica', 'Dominican Republic', 'El Salvador'],
            'rows': [
                ['Long-term external debt/GDP (%)', '39.6%', '35.7%', '57.0%'],
                ['GDP growth (%)', '2.06%', '5.07%', '2.39%'],
                ['Currency reserves (% of GDP)', '13.9%', '8.1%', '12.4%']
            ],
            'caption': 'Sovereign Credit Economic Statistics'
        },
        'explanation': "Solution\nC is correct. El Salvador has significantly higher long-term external debt relative to GDP (57.0% vs. ~36–40% for peers) coupled with modest GDP growth (2.39%), giving it the highest credit risk and lowest expected sovereign credit rating."
    },

    'MOCK9-S2-Q045': {
        'questionText': """Kleinert's analyst evaluates one-year European put options on SparCoin stock. The stock is currently trading at $S_0 = €105.25$, and over the year it can either move up to $S_1^u = €117.88$ or down to $S_1^d = €94.73$. The one-year risk-free rate is 0.37%.

If Kleinert’s clients observe that the one-year put option with a €100 exercise price is trading at €2.50, which of the following statements best describes how Kleinert’s clients could take advantage of this to earn an arbitrage return greater than the risk-free rate?""",
        'explanation': """Solution
A is correct. The no-arbitrage hedge ratio $h^*$ for a put option is:
$$h^* = \\frac{p_1^u - p_1^d}{S_1^u - S_1^d} = \\frac{0 - 5.27}{117.88 - 94.73} = \\frac{-5.27}{23.15} = -0.2276 \\approx -0.23$$
A negative hedge ratio indicates purchasing both the undervalued put option and purchasing $0.23$ shares of the underlying stock to construct a riskless synthetic asset."""
    },

    'MOCK9-S2-Q074': {
        'questionText': "With respect to capital market theory, correctly priced individual assets can be plotted on the:",
        'explanation': "Solution\nB is correct. In capital market theory, all correctly priced individual assets and portfolios plot on the Security Market Line (SML), which graphs expected return against systematic risk (beta). In contrast, only efficient portfolios plot on the Capital Market Line (CML)."
    },

    # 7. CAPM 3-securities table
    'MOCK9-S2-Q075': {
        'questionText': f"{TEXT_CAPM_BETAS_MD}\n\nWith respect to the capital asset pricing model (CAPM), if the expected market risk premium is 6% and the risk-free rate is 3%, the expected return for Security 1 is closest to:",
        'tableData': TABLE_CAPM_BETAS,
        'explanation': """Solution
B is correct. Under CAPM:
$$E(R_1) = R_f + \\beta_1 [E(R_m) - R_f] = 3.0\\% + 1.50(6.0\\%) = 3.0\\% + 9.0\\% = 12.0\\%$$"""
    },

    'MOCK9-S2-Q076': {
        'questionText': f"{TEXT_CAPM_BETAS_MD}\n\nWith respect to the capital asset pricing model (CAPM), if the expected return for Security 2 is equal to 11.4% and the risk-free rate is 3%, the expected return for the market portfolio is closest to:",
        'tableData': TABLE_CAPM_BETAS,
        'explanation': """Solution
B is correct. Under CAPM for Security 2 ($\\beta_2 = 1.40$):
$$E(R_2) = R_f + \\beta_2 [E(R_m) - R_f]$$
$$11.4\\% = 3.0\\% + 1.40 [E(R_m) - 3.0\\%]$$
$$8.4\\% = 1.40 [E(R_m) - 3.0\\%] \\implies E(R_m) - 3.0\\% = \\frac{8.4\\%}{1.40} = 6.0\\%$$
$$E(R_m) = 3.0\\% + 6.0\\% = 9.0\\%$$"""
    },

    'MOCK9-S2-Q077': {
        'questionText': f"{TEXT_CAPM_BETAS_MD}\n\nWith respect to the capital asset pricing model (CAPM), if the expected market risk premium is 6%, the security with the highest expected return is:",
        'tableData': TABLE_CAPM_BETAS,
        'explanation': "Solution\nC is correct. When the market risk premium is positive ($6\\% > 0$), expected return increases monotonically with beta. Security 3 has the highest beta ($\\beta_3 = 1.60$), so it must have the highest expected return under CAPM."
    },

    'MOCK9-S2-Q078': {
        'questionText': f"{TEXT_CAPM_BETAS_MD}\n\nWith respect to the capital asset pricing model (CAPM), a decline in the expected market return will have the greatest impact on the expected return of:",
        'tableData': TABLE_CAPM_BETAS,
        'explanation': "Solution\nC is correct. Beta measures the sensitivity of an asset's return to changes in the market return. Security 3 has the highest beta ($\beta = 1.60$) and is therefore the most sensitive to market movements."
    }
}
