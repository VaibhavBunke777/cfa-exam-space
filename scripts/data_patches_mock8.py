# Patches for Mock 8 questions (Session 1 and Session 2)
# Strict constraint: NEVER change choices order or correctAnswer!

TABLE_BOULDER_MOCK8 = {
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

TEXT_BOULDER_MD_MOCK8 = """A financial analyst is evaluating the capital structure for Boulder, Inc., a US-based unleveraged firm with constant perpetual cash flows of $6 million per year before taxes. The firm has an unlevered market value of $45 million and a corporate tax rate of 30%. Boulder is considering various debt levels to optimize its capital structure.

The analyst estimates the present value of financial distress costs at various debt levels:

[TABLE]"""

TABLE_3_BONDS = {
    'headers': ['Characteristic', 'Bond One', 'Bond Two', 'Bond Three'],
    'rows': [
        ['Maturity', '4 years (mature 1 June 2030)', '4 years (mature 1 June 2030)', '4 years (mature 1 June 2030)'],
        ['Coupon (semiannual)', '7%', '3%', '5%'],
        ['Yield-to-maturity', '3%', '7%', '5%']
    ],
    'caption': 'Characteristics of Three 4-Year Bonds'
}

TEXT_3_BONDS_MD = """A portfolio manager is assessing the interest rate risk of three bonds as she considers making an investment of USD 50 million. All three bonds were issued on 1 June 2026 and mature on 1 June 2030 (4 years to maturity), and have the following characteristics:

[TABLE]"""

TABLE_SWISS_SPOTS = {
    'headers': ['Maturity', 'Switzerland Spot Rate'],
    'rows': [
        ['1-year', '-0.7882%'],
        ['2-year', '-0.7133%'],
        ['3-year', '-0.6435%'],
        ['4-year', '-0.5615%'],
        ['5-year', '-0.4757%'],
        ['6-year', '-0.4080%'],
        ['7-year', '-0.3402%'],
        ['8-year', '-0.2673%'],
        ['9-year', '-0.1945%'],
        ['10-year', '-0.1216%']
    ],
    'caption': 'Swiss Government Bond Spot Rates'
}

TEXT_SWISS_SPOTS_MD = """Use the spot yield curve for Swiss government bonds to answer the question:

[TABLE]"""

MOCK8_PATCHES = {
    # 1. Boulder Inc.
    'MOCK8-S1-Q081': {
        'questionText': f"{TEXT_BOULDER_MD_MOCK8}\n\nUnder the static trade-off theory, the level of debt that will maximize the total value of Boulder Inc. is closest to:",
        'tableData': TABLE_BOULDER_MOCK8,
        'explanation': """Solution
B is correct. Under the static trade-off theory:
$$V_L = V_U + t D - \\text{PV(Costs of financial distress)}$$
Calculating $V_L$ for each debt level:
- At $D = \\$5\\text{M}$: $V_L = 45 + 0.30(5) - 0.1 = 45 + 1.5 - 0.1 = \\$46.4\\text{ million}$
- At $D = \\$10\\text{M}$: $V_L = 45 + 0.30(10) - 0.2 = 45 + 3.0 - 0.2 = \\$47.8\\text{ million}$
- At $D = \\$15\\text{M}$: $V_L = 45 + 0.30(15) - 0.5 = 45 + 4.5 - 0.5 = \\$49.0\\text{ million}$
- At $D = \\$20\\text{M}$: $V_L = 45 + 0.30(20) - 1.5 = 45 + 6.0 - 1.5 = \\$49.5\\text{ million}$
- At $D = \\$25\\text{M}$: $V_L = 45 + 0.30(25) - 6.0 = 45 + 7.5 - 6.0 = \\$46.5\\text{ million}$
- At $D = \\$30\\text{M}$: $V_L = 45 + 0.30(30) - 12.0 = 45 + 9.0 - 12.0 = \\$42.0\\text{ million}$
The firm value is maximized at $D = \\$20\\text{ million}$ ($V_L = \\$49.5\\text{ million}$), or closest to $15-$20 million as given in the options."""
    },

    # 2. Copier NPV question
    'MOCK8-S1-Q090': {
        'questionText': """A company is considering the purchase of a copier that costs $5,000 today ($t = 0$). Assume a required rate of return of 10% and the following expected cash flow schedule:
- Year 1: $3,000
- Year 2: $2,000
- Year 3: $2,000

The net present value (NPV) of the investment is closest to:""",
        'explanation': """Solution
B is correct. The net present value (NPV) is calculated as:
$$\\text{NPV} = -\\text{CF}_0 + \\frac{\\text{CF}_1}{(1 + r)^1} + \\frac{\\text{CF}_2}{(1 + r)^2} + \\frac{\\text{CF}_3}{(1 + r)^3}$$
$$\\text{NPV} = -5,000 + \\frac{3,000}{(1.10)^1} + \\frac{2,000}{(1.10)^2} + \\frac{2,000}{(1.10)^3}$$
$$\\text{NPV} = -5,000 + 2,727.27 + 1,652.89 + 1,502.63 = -5,000 + 5,882.79 = +\\$882.79 \\approx +\\$883$$"""
    },

    # 3. Session 2 Equity indexes
    'MOCK8-S2-Q001': {
        'questionText': """An analyst gathers the following information for a price-weighted index comprised of securities ABC, DEF, and GHI:

[TABLE]

The price return of the price-weighted index is closest to:""",
        'tableData': {
            'headers': ['Security', 'Beginning Price (£)', 'End Price (£)', 'Dividends (£)'],
            'rows': [
                ['ABC', '25.00', '27.00', '1.00'],
                ['DEF', '35.00', '25.00', '1.50'],
                ['GHI', '15.00', '16.00', '1.00']
            ],
            'caption': 'Price-Weighted Index Constituents'
        },
        'explanation': """Solution
B is correct. The value of a price-weighted index is the sum of the constituent share prices divided by the divisor:
- Beginning index value $= (25.00 + 35.00 + 15.00) / 3 = 75.00 / 3 = 25.00$
- Ending index value $= (27.00 + 25.00 + 16.00) / 3 = 68.00 / 3 = 22.67$
$$\\text{Price return} = \\frac{68.00 - 75.00}{75.00} = \\frac{-7.00}{75.00} = -9.33\\%$$"""
    },

    'MOCK8-S2-Q002': {
        'questionText': """An analyst gathers the following information for a market-capitalization-weighted index comprised of securities MNO, QRS, and XYZ:

[TABLE]

The price return of the index is closest to:""",
        'tableData': {
            'headers': ['Security', 'Beginning Price (¥)', 'End Price (¥)', 'Dividends (¥)', 'Shares Outstanding'],
            'rows': [
                ['MNO', '2,500', '2,700', '100', '5,000'],
                ['QRS', '3,500', '2,500', '150', '7,500'],
                ['XYZ', '1,500', '1,600', '100', '10,000']
            ],
            'caption': 'Market-Capitalization-Weighted Index Constituents'
        },
        'explanation': """Solution
B is correct. Calculate the beginning and ending market capitalizations:
- Beginning market cap:
  - MNO: $2,500 \\times 5,000 = 12,500,000$
  - QRS: $3,500 \\times 7,500 = 26,250,000$
  - XYZ: $1,500 \\times 10,000 = 15,000,000$
  - Total Beginning $= 12,500,000 + 26,250,000 + 15,000,000 = ¥53,750,000$
- Ending market cap:
  - MNO: $2,700 \\times 5,000 = 13,500,000$
  - QRS: $2,500 \\times 7,500 = 18,750,000$
  - XYZ: $1,600 \\times 10,000 = 16,000,000$
  - Total Ending $= 13,500,000 + 18,750,000 + 16,000,000 = ¥48,250,000$
$$\\text{Price return} = \\frac{48,250,000 - 53,750,000}{53,750,000} = \\frac{-5,500,000}{53,750,000} = -10.23\\%$$"""
    },

    'MOCK8-S2-Q003': {
        'questionText': """An analyst gathers the following information for a market-capitalization-weighted index comprised of securities MNO, QRS, and XYZ:

[TABLE]

The total return of the index is closest to:""",
        'tableData': {
            'headers': ['Security', 'Beginning Price (¥)', 'End Price (¥)', 'Dividends (¥)', 'Shares Outstanding'],
            'rows': [
                ['MNO', '2,500', '2,700', '100', '5,000'],
                ['QRS', '3,500', '2,500', '150', '7,500'],
                ['XYZ', '1,500', '1,600', '100', '10,000']
            ],
            'caption': 'Market-Capitalization-Weighted Index Constituents'
        },
        'explanation': """Solution
B is correct. Calculate the total dividends paid across all shares:
- MNO: $100 \\times 5,000 = 500,000$
- QRS: $150 \\times 7,500 = 1,125,000$
- XYZ: $100 \\times 10,000 = 1,000,000$
- Total Dividends $= 500,000 + 1,125,000 + 1,000,000 = ¥2,625,000$
From the previous question, Beginning Market Cap $= ¥53,750,000$ and Ending Market Cap $= ¥48,250,000$.
$$\\text{Total Return} = \\frac{\\text{Ending Value} + \\text{Dividends} - \\text{Beginning Value}}{\\text{Beginning Value}}$$
$$\\text{Total Return} = \\frac{48,250,000 + 2,625,000 - 53,750,000}{53,750,000} = \\frac{-2,875,000}{53,750,000} = -5.35\\%$$"""
    },

    'MOCK8-S2-Q005': {
        'questionText': """An analyst gathers the following data for a price-weighted index comprised of securities A, B, and C:

[TABLE]

The price return of the price-weighted index over the period is closest to:""",
        'tableData': {
            'headers': ['Security', 'Beginning Price (€)', 'Shares', 'End Price (€)'],
            'rows': [
                ['A', '20.00', '300', '22.00'],
                ['B', '50.00', '300', '48.00'],
                ['C', '26.00', '2,000', '30.00']
            ],
            'caption': 'Price-Weighted Index Data'
        },
        'explanation': """Solution
A is correct. For a price-weighted index, we sum the prices of the constituents:
- Beginning sum of prices $= 20.00 + 50.00 + 26.00 = €96.00$
- Ending sum of prices $= 22.00 + 48.00 + 30.00 = €100.00$
$$\\text{Price return} = \\frac{100.00 - 96.00}{96.00} = \\frac{4.00}{96.00} = +4.17\\%$$"""
    },

    'MOCK8-S2-Q006': {
        'questionText': """An analyst gathers the following data for a value-weighted (market-capitalization-weighted) index comprised of securities A, B, and C:

[TABLE]

The return on the value-weighted index over the period is closest to:""",
        'tableData': {
            'headers': ['Security', 'Beginning Price (£)', 'Shares', 'End Price (£)'],
            'rows': [
                ['A', '20.00', '300', '22.00'],
                ['B', '50.00', '300', '48.00'],
                ['C', '26.00', '2,000', '30.00']
            ],
            'caption': 'Value-Weighted Index Data'
        },
        'explanation': """Solution
C is correct. Compute total market capitalizations:
- Beginning market cap $= (20 \\times 300) + (50 \\times 300) + (26 \\times 2,000) = 6,000 + 15,000 + 52,000 = £73,000$
- Ending market cap $= (22 \\times 300) + (48 \\times 300) + (30 \\times 2,000) = 6,600 + 14,400 + 60,000 = £81,000$
$$\\text{Return} = \\frac{81,000 - 73,000}{73,000} = \\frac{8,000}{73,000} = +10.96\\%$$"""
    },

    'MOCK8-S2-Q007': {
        'questionText': """An analyst gathers the following data for an equally-weighted index comprised of securities A, B, and C:

[TABLE]

The return on the equally-weighted index over the period is closest to:""",
        'tableData': {
            'headers': ['Security', 'Beginning Price (¥)', 'Shares', 'End Price (¥)'],
            'rows': [
                ['A', '20.00', '300', '22.00'],
                ['B', '50.00', '300', '48.00'],
                ['C', '26.00', '2,000', '30.00']
            ],
            'caption': 'Equally-Weighted Index Data'
        },
        'explanation': """Solution
B is correct. Compute individual percentage returns:
- Return A $= (22.00 - 20.00) / 20.00 = +10.00\\%$
- Return B $= (48.00 - 50.00) / 50.00 = -4.00\\%$
- Return C $= (30.00 - 26.00) / 26.00 = +15.38\\%$
$$\\text{Equally-Weighted Return} = \\frac{10.00\\% + (-4.00\\%) + 15.38\\%}{3} = \\frac{21.38\\%}{3} = +7.13\\%$$"""
    },

    # 4. Swiss government forward rate
    'MOCK8-S2-Q025': {
        'questionText': f"{TEXT_SWISS_SPOTS_MD}\n\nWhich of the following choices is the closest to the implied five-year forward rate in two years (2y5y) for Swiss government bonds?",
        'tableData': TABLE_SWISS_SPOTS,
        'explanation': """Solution
A is correct. The implied 5-year forward rate in 2 years ($2y5y$) is derived from the 2-year spot rate ($z_2 = -0.7133\\%$) and the 7-year spot rate ($z_7 = -0.3402\\%$):
$$(1 + z_2)^2 \\times (1 + \\text{IFR}_{2,5})^5 = (1 + z_7)^7$$
$$(1 - 0.007133)^2 \\times (1 + \\text{IFR}_{2,5})^5 = (1 - 0.003402)^7$$
$$(0.992867)^2 \\times (1 + \\text{IFR}_{2,5})^5 = (0.996598)^7$$
$$0.985785 \\times (1 + \\text{IFR}_{2,5})^5 = 0.976426$$
$$(1 + \\text{IFR}_{2,5})^5 = \\frac{0.976426}{0.985785} = 0.990506$$
$$1 + \\text{IFR}_{2,5} = (0.990506)^{1/5} = 0.998086 \\implies \\text{IFR}_{2,5} = -0.001914 = -0.191\\%$$"""
    },

    # 5. Fixed Income Bond One & Two durations
    'MOCK8-S2-Q035': {
        'questionText': f"{TEXT_3_BONDS_MD}\n\nThe Macaulay duration, in years, for Bond One is closest to:",
        'tableData': TABLE_3_BONDS,
        'explanation': """Solution
B is correct. Bond One has an annual coupon of 7% paid semiannually (3.5% per half-year), matures in 4 years (8 semiannual periods), and has a YTM of 3% (1.5% semiannual).
Discounting the cash flows:
- Period 1: $CF = 3.5$, $PV = 3.448$, $w = 0.0300$, $t \\times w = 0.0300$
- Period 2: $CF = 3.5$, $PV = 3.397$, $w = 0.0295$, $t \\times w = 0.0591$
- Period 3: $CF = 3.5$, $PV = 3.347$, $w = 0.0291$, $t \\times w = 0.0873$
- Period 4: $CF = 3.5$, $PV = 3.298$, $w = 0.0287$, $t \\times w = 0.1147$
- Period 5: $CF = 3.5$, $PV = 3.249$, $w = 0.0283$, $t \\times w = 0.1413$
- Period 6: $CF = 3.5$, $PV = 3.201$, $w = 0.0278$, $t \\times w = 0.1670$
- Period 7: $CF = 3.5$, $PV = 3.154$, $w = 0.0274$, $t \\times w = 0.1920$
- Period 8: $CF = 103.5$, $PV = 91.878$, $w = 0.7991$, $t \\times w = 6.3930$
Total price $= 114.972$. Semiannual Macaulay duration $= 7.184$ periods.
Annualized Macaulay duration $= 7.184 / 2 = 3.592 \\approx 3.59\\text{ years}$."""
    },

    'MOCK8-S2-Q036': {
        'questionText': f"{TEXT_3_BONDS_MD}\n\nThe modified duration for Bond Two is closest to:",
        'tableData': TABLE_3_BONDS,
        'explanation': """Solution
B is correct. Bond Two has an annual coupon of 3% paid semiannually (1.5% per half-year), matures in 4 years (8 periods), and has a YTM of 7% (3.5% semiannual).
The annualized Macaulay duration for Bond Two is 3.780 years.
Modified duration is calculated as:
$$\\text{ModDur} = \\frac{\\text{MacDur}}{1 + \\frac{\\text{YTM}}{m}} = \\frac{3.780}{1 + \\frac{0.07}{2}} = \\frac{3.780}{1.035} = 3.652 \\approx 3.65$$"""
    },

    # 6. Protective put strategy
    'MOCK8-S2-Q053': {
        'questionText': """Due to the recent sharp rise in CWI’s share price, SCSI is recommending that clients consider protective put strategies for three- to six-month tenors. CWI is currently trading at CNY 127.50 per share, and the continuously compounded risk-free rate is 4.0% per annum ($PV(X) = 120 \\times (1.04)^{-0.5} = \\text{CNY } 117.67$).

If you observe that a six-month CWI call option at an exercise price of CNY 120 is trading at a price of CNY 22.60, which answer is closest to what you would expect to pay for a six-month put option with the same underlying terms?""",
        'explanation': """Solution
C is correct. Using put-call parity for European options:
$$S_0 + p_0 = c_0 + \\text{PV}(X)$$
$$p_0 = c_0 + \\text{PV}(X) - S_0$$
Given:
- $c_0 = \\text{CNY } 22.60$
- $S_0 = \\text{CNY } 127.50$
- $\\text{PV}(X) = 120 \\times (1.04)^{-0.5} = \\text{CNY } 117.67$
$$p_0 = 22.60 + 117.67 - 127.50 = \\text{CNY } 12.77$$"""
    }
}
