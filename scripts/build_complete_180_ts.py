import json

questions = []

def add_q(id, session, topic, subtopic, diff, qtype, text, choices, ans, exp, tags, formula=None, table_data=None, chart_data=None):
    q = {
        "id": id,
        "session": session,
        "topic": topic,
        "subtopic": subtopic,
        "difficulty": diff,
        "questionType": qtype,
        "questionText": text,
        "choices": choices,
        "correctAnswer": ans,
        "explanation": exp,
        "tags": tags,
        "isSeed": True
    }
    if formula:
        q["formula"] = formula
    if table_data:
        q["tableData"] = table_data
    if chart_data:
        q["chartData"] = chart_data
    questions.append(q)

# Load Ethics and Quant
exec(open("scripts/build_full_cfa_dataset.py").read())

# 3. ECONOMICS (14 questions: ECO-001 to ECO-014)
eco_data = [
    ("ECO-001", "Market Structures - Monopolistic Competition", "Medium", "standard",
     "Under monopolistic competition, which condition characterizes long-run equilibrium for a representative firm?",
     {"A": "Price equals marginal cost and economic profits are positive.", "B": "Price exceeds marginal cost, and economic profit is zero because price equals average total cost.", "C": "Firms produce at the minimum point of the average total cost curve."}, "B",
     "In monopolistic competition long-run equilibrium, low barriers to entry drive economic profit to zero (P = ATC). Because product differentiation leads to a downward-sloping demand curve, price exceeds marginal cost (P > MC).", ["Economics", "Monopolistic Competition", "Market Structures"], None),

    ("ECO-002", "Currency Exchange Rates - Covered Interest Parity", "Hard", "calculation",
     "The spot exchange rate is 1.3000 USD/EUR. The 1-year risk-free interest rate is 5.0% in the United States and 2.0% in the Eurozone. According to covered interest rate parity, the 1-year forward exchange rate (USD/EUR) is closest to:",
     {"A": "1.2629", "B": "1.3382", "C": "1.3650"}, "B",
     "Formula: F = S * (1 + r_price) / (1 + r_base) = 1.3000 * (1.05 / 1.02) = 1.3000 * 1.029412 = 1.33824.", ["Economics", "Exchange Rates", "Interest Rate Parity"], "F = S \\times \\frac{1 + r_{\\text{price}}}{1 + r_{\\text{base}}}"),

    ("ECO-003", "Monetary Policy - Open Market Operations", "Medium", "standard",
     "When a central bank conducts open market purchases of government bonds, the immediate impact on the banking system is an increase in:",
     {"A": "Bank reserves and a downward pressure on short-term interbank interest rates.", "B": "The statutory reserve requirement ratio.", "C": "The velocity of money and long-term inflation expectations."}, "A",
     "Open market purchases inject cash reserves into commercial banks, expanding loanable funds supply and lowering short-term interest rates.", ["Economics", "Monetary Policy", "Central Bank"], None),

    ("ECO-004", "Aggregate Demand and Supply - Stagflation", "Medium", "standard",
     "An economy experiencing stagflation is best explained by:",
     {"A": "An outward shift in the Aggregate Demand (AD) curve.", "B": "A leftward (inward) shift in the Short-Run Aggregate Supply (SRAS) curve due to a supply shock.", "C": "A decrease in government spending combined with rising imports."}, "B",
     "Stagflation (simultaneous high inflation and declining GDP / rising unemployment) is caused by a negative supply shock that shifts the SRAS curve leftward.", ["Economics", "Macroeconomics", "Stagflation"], None),

    ("ECO-005", "GDP Calculation - Expenditure Approach", "Easy", "calculation",
     "An economy reports the following national income components: Consumer Spending = $600B, Gross Private Investment = $150B, Government Purchases = $180B, Exports = $90B, Imports = $110B. Gross Domestic Product (GDP) is closest to:",
     {"A": "$890 billion", "B": "$910 billion", "C": "$930 billion"}, "B",
     "Formula: GDP = C + I + G + (X - M) = 600 + 150 + 180 + (90 - 110) = 930 - 20 = $910 billion.", ["Economics", "GDP", "National Income"], "GDP = C + I + G + (X - M)"),

    ("ECO-006", "Fiscal Multiplier", "Hard", "calculation",
     "Assuming a marginal propensity to consume (MPC) of 0.80 and a proportional income tax rate of 25%, the fiscal spending multiplier is closest to:",
     {"A": "2.50", "B": "4.00", "C": "5.00"}, "A",
     "Formula: Fiscal Multiplier = 1 / [1 - MPC * (1 - t)] = 1 / [1 - 0.80 * (1 - 0.25)] = 1 / [1 - 0.80 * 0.75] = 1 / [1 - 0.60] = 1 / 0.40 = 2.50.\nDistractor C omits the tax rate: 1 / (1 - 0.80) = 5.0.", ["Economics", "Fiscal Multiplier", "Fiscal Policy"], "\\text{Multiplier} = \\frac{1}{1 - \\text{MPC}(1 - t)}"),

    ("ECO-007", "Market Structures - Oligopoly Kinked Demand", "Medium", "standard",
     "The kinked demand curve model of oligopoly assumes that competing firms will:",
     {"A": "Match price decreases but ignore price increases initiated by a rival firm.", "B": "Match price increases but ignore price decreases.", "C": "Collude openly to fix monopoly market prices."}, "A",
     "The kinked demand curve model posits that rivals match price cuts (making demand inelastic below the prevailing price) but do not follow price increases (making demand elastic above the prevailing price).", ["Economics", "Oligopoly", "Kinked Demand"], None),

    ("ECO-008", "Money Creation - Multiplier", "Easy", "calculation",
     "If the central bank imposes a required reserve ratio of 8.0% and commercial banks hold no excess reserves, the potential money multiplier is closest to:",
     {"A": "8.00", "B": "12.50", "C": "16.67"}, "B",
     "Money multiplier = 1 / Reserve Requirement = 1 / 0.08 = 12.50.", ["Economics", "Money Multiplier", "Banking"], "\\text{Money Multiplier} = \\frac{1}{\\text{Reserve Ratio}}"),

    ("ECO-009", "International Trade - Tariffs vs Quotas", "Medium", "standard",
     "A key economic difference between an import tariff and an equivalent import quota is that:",
     {"A": "Tariffs generate government tax revenue, whereas import quota rents may accrue to foreign exporters if import licenses are not auctioned.", "B": "Quotas produce no deadweight loss for the domestic economy.", "C": "Tariffs increase domestic consumer surplus while quotas reduce it."}, "A",
     "Both tariffs and quotas raise domestic prices and reduce consumption, creating deadweight losses. However, tariffs generate direct tax revenue for the domestic government, while quota rents can flow to foreign producers unless license rights are auctioned by the government.", ["Economics", "Trade Policy", "Tariffs vs Quotas"], None),

    ("ECO-010", "Business Cycles - Leading Indicators", "Medium", "standard",
     "Which of the following macroeconomic variables is classified as a leading economic indicator of the business cycle?",
     {"A": "Average duration of unemployment.", "B": "S&P 500 stock index returns and average weekly manufacturing hours.", "C": "Ratio of commercial and industrial loans outstanding to GDP."}, "B",
     "Stock prices and average weekly manufacturing hours lead the business cycle because financial markets and production scheduling anticipate economic turns. Unemployment duration and loan ratios are lagging indicators.", ["Economics", "Business Cycles", "Leading Indicators"], None),

    ("ECO-011", "Elasticity of Demand", "Medium", "calculation",
     "When the price of a luxury watch increases from $5,000 to $6,000, quantity demanded declines from 1,000 units to 700 units. Using the midpoint (arc) elasticity method, the price elasticity of demand is closest to:",
     {"A": "-1.50", "B": "-1.93", "C": "-2.33"}, "B",
     "Midpoint formula: %Delta Q = (700 - 1000)/850 = -300/850 = -0.35294. %Delta P = (6000 - 5000)/5500 = 1000/5500 = 0.18182. Elasticity = -0.35294 / 0.18182 = -1.931 (elastic).", ["Economics", "Elasticity", "Demand"], "E_p = \\frac{\\Delta Q / Q_{\\text{avg}}}{\\Delta P / P_{\\text{avg}}}"),

    ("ECO-012", "Real Exchange Rate", "Hard", "calculation",
     "The nominal exchange rate is 1.2500 USD per GBP. The price level index is 120 in the UK (base currency) and 105 in the US (price currency). The real exchange rate (USD/GBP) is closest to:",
     {"A": "1.0938", "B": "1.4286", "C": "1.5625"}, "B",
     "Formula: Real Exchange Rate = S_(USD/GBP) * (P_UK / P_US) = 1.2500 * (120 / 105) = 1.2500 * 1.142857 = 1.4286.", ["Economics", "Real Exchange Rate", "Purchasing Power"], "\\text{Real S} = S \\times \\frac{P_{\\text{base}}}{P_{\\text{price}}}"),

    ("ECO-013", "Comparative Advantage", "Easy", "standard",
     "According to the theory of comparative advantage, two nations will mutually gain from trade if each specializes in the production of goods for which it has:",
     {"A": "The lowest absolute labor cost.", "B": "The lowest opportunity cost.", "C": "The largest domestic consumer demand."}, "B",
     "Comparative advantage arises from differences in opportunity costs, not absolute production costs.", ["Economics", "Comparative Advantage", "Trade"], None),

    ("ECO-014", "IS-LM Curve Shifts", "Hard", "standard",
     "In the IS-LM macroeconomic model, an expansionary fiscal policy accompanied by a contractionary monetary policy will unambiguously cause:",
     {"A": "A higher real interest rate, while the net change in real output depends on relative curve shifts.", "B": "A decline in real interest rates and an increase in real output.", "C": "An increase in real output with no change in interest rates."}, "A",
     "Expansionary fiscal shifts IS curve right (raising interest rate and output); contractionary monetary shifts LM curve left (raising interest rate and reducing output). Both policies push the interest rate higher, while output impact depends on the magnitude of the respective shifts.", ["Economics", "IS-LM", "Macroeconomics"], None)
]

for row in eco_data:
    add_q(row[0], 1, "Economics", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None)

print("Economics done (14)")
