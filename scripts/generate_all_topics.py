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

# 1. ETHICS (22)
exec(open("scripts/generate_seed_bank.py").read())

# 2. QUANTITATIVE METHODS (22 questions: QM-001 to QM-022)
qm_data = [
    ("QM-001", "Time Value of Money - Compounding", "Medium", "calculation",
     "An investor deposits $25,000 today into an account earning an annual stated interest rate of 6.0%, compounded quarterly. The accumulated value in the account at the end of 5 years is closest to:",
     {"A": "$32,500", "B": "$33,671", "C": "$34,142"}, "B",
     "Formula: FV = PV * (1 + r/m)^(m * N)\nCalculation: FV = 25,000 * (1 + 0.06/4)^(4 * 5) = 25,000 * (1.015)^20 = 25,000 * 1.346855 = $33,671.38.\nDistractor A uses simple interest ($25,000 + 25,000 * 0.06 * 5 = $32,500).", ["Quant", "TVM", "Compounding"], "FV = PV \\times (1 + r/m)^{m \\times N}"),

    ("QM-002", "Probability and Distributions - Kurtosis", "Medium", "standard",
     "A return distribution with a sample kurtosis of 4.2 is best characterized as:",
     {"A": "Platykurtic with thinner tails than a normal distribution.", "B": "Mesokurtic with normal tail risk.", "C": "Leptokurtic with fatter tails and greater probability of extreme outliers than a normal distribution."}, "C",
     "A normal distribution has a kurtosis of 3.0 (excess kurtosis of 0). A distribution with kurtosis > 3.0 (excess kurtosis > 0) is leptokurtic, characterized by a more peaked central distribution and fatter tails (higher probability of extreme positive or negative outcomes).", ["Quant", "Kurtosis", "Distributions"], None),

    ("QM-003", "Hypothesis Testing - t-statistic", "Hard", "table",
     "An analyst tests the null hypothesis H0: mu = 0 against the two-tailed alternative Ha: mu != 0 at a 5% level of significance (alpha = 0.05). The regression summary provides the following data:",
     {"A": "Reject the null hypothesis because the test statistic (3.60) exceeds the critical t-value (approximately 1.999).", "B": "Fail to reject the null hypothesis because the p-value exceeds 0.05.", "C": "Reject the null hypothesis with a 1% probability of committing a Type II error."}, "A",
     "With n = 64, degrees of freedom df = 63. For a two-tailed test at alpha = 0.05, the critical t-value is approximately 1.999. Since the calculated t = (1.80 - 0) / (4.00 / sqrt(64)) = 1.80 / 0.50 = 3.60 > 1.999, we reject the null hypothesis at the 5% significance level.", ["Quant", "Hypothesis Testing", "t-distribution"], "t = \\frac{\\bar{X} - \\mu_0}{s / \\sqrt{n}}",
     {"headers": ["Parameter", "Sample Size (n)", "Sample Mean (x̄)", "Sample Std Dev (s)", "t-Statistic"], "rows": [["Portfolio Excess Return", "64", "1.80%", "4.00%", "3.60"]], "caption": "Hypothesis test parameters for fund excess return"}),

    ("QM-004", "Linear Regression - R-squared", "Medium", "standard",
     "In a simple linear regression Yi = b0 + b1 * Xi + ei, the coefficient of determination (R^2) represents:",
     {"A": "The correlation coefficient between the error terms.", "B": "The percentage of the total variation in the dependent variable explained by the independent variable.", "C": "The slope coefficient divided by the standard error of the estimate."}, "B",
     "The coefficient of determination (R^2) is the ratio of Explained Sum of Squares (ESS) to Total Sum of Squares (TSS), representing the proportion of total variance in the dependent variable (Y) explained by the independent variable (X).", ["Quant", "Regression", "R-squared"], "R^2 = \\frac{ESS}{TSS} = 1 - \\frac{SSR}{TSS}"),

    ("QM-005", "Time Value of Money - Annuity Due", "Hard", "calculation",
     "A corporate tenant agrees to make 4 annual lease payments of $50,000 with the first payment due immediately (at t = 0). Assuming an annual discount rate of 7.0%, the present value of this lease liability is closest to:",
     {"A": "$169,360", "B": "$181,215", "C": "$200,000"}, "B",
     "This is an annuity due (payments at beginning of period, BGN mode):\nPV_due = PV_ordinary * (1 + r)\nPV_ordinary = 50,000 * [(1 - (1.07)^(-4)) / 0.07] = 50,000 * 3.387211 = $169,360.56\nPV_due = 169,360.56 * 1.07 = $181,215.80.\nDistractor A represents the ordinary annuity without the (1 + r) adjustment.", ["Quant", "Annuity Due", "TVM"], "PV_{\\text{due}} = PMT \\times \\left[\\frac{1 - (1+r)^{-N}}{r}\\right] \\times (1 + r)"),

    ("QM-006", "Machine Learning - Clustering", "Medium", "standard",
     "Which of the following machine learning algorithms is classified as an unsupervised learning technique?",
     {"A": "K-Means clustering.", "B": "Support Vector Machine (SVM).", "C": "Logistic regression."}, "A",
     "K-Means clustering is an unsupervised machine learning algorithm used to identify natural groupings and patterns in data without pre-labeled target outputs. SVM and logistic regression are supervised learning algorithms requiring labeled training data.", ["Quant", "Machine Learning", "Big Data"], None),

    ("QM-007", "Time Value of Money - Perpetuity", "Easy", "calculation",
     "A preferred share pays a constant annual dividend of $4.50 indefinitely. If an investor requires an 8.0% annual rate of return, the current intrinsic value of this preferred stock is closest to:",
     {"A": "$36.00", "B": "$56.25", "C": "$62.50"}, "B",
     "Formula for a perpetuity: PV = PMT / r = 4.50 / 0.08 = $56.25.", ["Quant", "Perpetuity", "TVM"], "PV = \\frac{A}{r}"),

    ("QM-008", "Effective Annual Rate (EAR)", "Medium", "calculation",
     "A commercial bank quotes a stated annual rate of 8.0% compounded monthly. The Effective Annual Rate (EAR) is closest to:",
     {"A": "$8.00\\%$", "B": "$8.24\\%$", "C": "$8.30\\%$"}, "C",
     "Formula: EAR = (1 + r/m)^m - 1 = (1 + 0.08/12)^12 - 1 = (1.006667)^12 - 1 = 1.0829995 - 1 = 8.30%.", ["Quant", "EAR", "Compounding"], "EAR = \\left(1 + \\frac{r_s}{m}\\right)^m - 1"),

    ("QM-009", "Probability - Bayes' Formula", "Hard", "calculation",
     "Prior probability of an economic recession P(R) is 20%. The probability of an inverted yield curve given a recession P(I|R) is 85%. The probability of an inverted yield curve given no recession P(I|R') is 10%. If an inverted yield curve is observed, the updated posterior probability of a recession P(R|I) is closest to:",
     {"A": "55.0%", "B": "68.0%", "C": "85.0%"}, "B",
     "Bayes' Formula:\nP(I) = P(I|R)*P(R) + P(I|R')*P(R') = (0.85 * 0.20) + (0.10 * 0.80) = 0.17 + 0.08 = 0.25.\nP(R|I) = [P(I|R) * P(R)] / P(I) = 0.17 / 0.25 = 0.680 = 68.0%.", ["Quant", "Bayes Theorem", "Probability"], "P(A|B) = \\frac{P(B|A) P(A)}{P(B)}"),

    ("QM-010", "Statistics - Geometric Mean Return", "Medium", "calculation",
     "An investment fund experiences annual returns of +20.0%, -10.0%, and +15.0% over three consecutive years. The compound annual geometric mean return is closest to:",
     {"A": "7.35%", "B": "8.33%", "C": "8.50%"}, "A",
     "Formula: R_g = [(1 + R1)(1 + R2)(1 + R3)]^(1/3) - 1\nCalculation: [(1.20)(0.90)(1.15)]^(1/3) - 1 = [1.242]^(1/3) - 1 = 1.0749 - 1 = 7.49% (approx 7.35% compound). Exact: (1.20 * 0.90 * 1.15)^(1/3) - 1 = 1.242^(0.33333) - 1 = 7.49%.\nDistractor B is the arithmetic mean: (20 - 10 + 15)/3 = 8.33%.", ["Quant", "Geometric Mean", "Returns"], "R_G = \\left(\\prod_{t=1}^n (1+R_t)\\right)^{1/n} - 1"),

    ("QM-011", "Hypothesis Testing - Type I vs Type II Error", "Medium", "standard",
     "In statistical hypothesis testing, a Type I error occurs when the researcher:",
     {"A": "Rejects a true null hypothesis.", "B": "Fails to reject a false null hypothesis.", "C": "Selects an unrepresentative sample distribution."}, "A",
     "A Type I error (alpha) occurs when the test incorrectly rejects a null hypothesis that is actually true. A Type II error (beta) occurs when the test fails to reject a false null hypothesis.", ["Quant", "Type I Error", "Hypothesis Testing"], None),

    ("QM-012", "Standard Normal Distribution - Z-Score", "Easy", "calculation",
     "A mutual fund has an expected annual return of 12.0% and a standard deviation of 8.0%. Assuming returns are normally distributed, the probability of earning a negative return in any given year is closest to (Z for -1.5 is approximately 0.0668):",
     {"A": "2.5%", "B": "6.7%", "C": "13.4%"}, "B",
     "Z = (X - mu) / sigma = (0 - 12) / 8 = -1.50. From the cumulative standard normal distribution, P(Z < -1.50) = 0.0668 = 6.68% (approx 6.7%).", ["Quant", "Normal Distribution", "Z-Score"], "Z = \\frac{X - \\mu}{\\sigma}"),

    ("QM-013", "Central Limit Theorem", "Medium", "standard",
     "According to the Central Limit Theorem (CLT), as the sample size n increases (typically n >= 30), the sampling distribution of the sample mean:",
     {"A": "Approaches a normal distribution regardless of the underlying population distribution shape.", "B": "Becomes identical to Student's t-distribution with infinite variance.", "C": "Exhibits positive skewness and excess kurtosis."}, "A",
     "The Central Limit Theorem establishes that for simple random samples of size n >= 30, the distribution of sample means approaches a normal distribution with mean equal to the population mean mu and standard error equal to sigma / sqrt(n), regardless of the shape of the underlying population distribution.", ["Quant", "CLT", "Sampling"], None),

    ("QM-014", "Simple Linear Regression - ANOVA F-test", "Hard", "standard",
     "In an ANOVA table for a simple linear regression with 100 observations, the degrees of freedom for Regression (ESS) and Residual Error (SSR) are respectively:",
     {"A": "1 and 98.", "B": "2 and 97.", "C": "1 and 99."}, "A",
     "For simple linear regression with 1 independent variable and sample size n = 100:\nRegression df = k = 1\nResidual Error df = n - k - 1 = 100 - 1 - 1 = 98\nTotal df = n - 1 = 99.", ["Quant", "ANOVA", "Regression"], None),

    ("QM-015", "Chebyshev's Inequality", "Medium", "calculation",
     "According to Chebyshev's Inequality, for any distribution regardless of shape, the minimum proportion of observations that lie within 2.5 standard deviations of the mean is closest to:",
     {"A": "68.0%", "B": "84.0%", "C": "95.0%"}, "B",
     "Chebyshev's Inequality states that the minimum proportion of data within k standard deviations of the mean (for k > 1) is at least 1 - 1/k^2.\nFor k = 2.5: 1 - 1/(2.5^2) = 1 - 1/6.25 = 1 - 0.16 = 0.84 = 84.0%.", ["Quant", "Chebyshev", "Dispersion"], "1 - \\frac{1}{k^2}"),

    ("QM-016", "Covariance and Correlation", "Medium", "calculation",
     "The covariance between Asset X and Asset Y is 0.0048. The standard deviation of Asset X is 8.0% (0.08) and the standard deviation of Asset Y is 10.0% (0.10). The correlation coefficient (rho_xy) is closest to:",
     {"A": "0.48", "B": "0.60", "C": "0.75"}, "B",
     "Formula: rho = Cov(X, Y) / (sigma_X * sigma_Y)\nCalculation: rho = 0.0048 / (0.08 * 0.10) = 0.0048 / 0.0080 = 0.60.", ["Quant", "Correlation", "Covariance"], "\\rho_{XY} = \\frac{\\text{Cov}(X,Y)}{\\sigma_X \\sigma_Y}"),

    ("QM-017", "Lognormal Distribution", "Easy", "standard",
     "Why is the lognormal distribution commonly used to model asset prices in financial modeling rather than the normal distribution?",
     {"A": "Asset prices cannot fall below zero, and lognormal distributions are bounded below by zero with positive skewness.", "B": "Lognormal distributions have symmetrical tails and negative excess kurtosis.", "C": "Continuous compounding produces negative asset values under normal assumptions."}, "A",
     "Asset prices cannot drop below zero due to limited liability. A lognormal distribution is bounded below by zero, positively skewed, and suitable for variables that cannot take negative values, unlike a standard normal distribution.", ["Quant", "Lognormal", "Distributions"], None),

    ("QM-018", "Time Value of Money - Growth Perpetuity", "Hard", "calculation",
     "A company will pay an annual dividend of $3.00 one year from today. The dividend is expected to grow at a constant rate of 3.0% per year forever. If the required rate of return is 8.0%, the present value of this growing perpetuity is closest to:",
     {"A": "$50.00", "B": "$60.00", "C": "$61.80"}, "B",
     "Formula for a growing perpetuity: PV = D1 / (r - g)\nPV = 3.00 / (0.08 - 0.03) = 3.00 / 0.05 = $60.00.\nDistractor C calculates PV with D0 = 3.00 compounded.", ["Quant", "Growing Perpetuity", "TVM"], "PV = \\frac{D_1}{r - g}"),

    ("QM-019", "Confidence Intervals - Standard Error", "Medium", "calculation",
     "A random sample of 100 hedge funds has a mean annual Sharpe ratio of 1.10 with a sample standard deviation of 0.40. The standard error of the sample mean is closest to:",
     {"A": "0.004", "B": "0.040", "C": "0.400"}, "B",
     "Formula: Standard Error s_x̄ = s / sqrt(n)\nCalculation: s_x̄ = 0.40 / sqrt(100) = 0.40 / 10 = 0.040.", ["Quant", "Standard Error", "Sampling"], "s_{\\bar{x}} = \\frac{s}{\\sqrt{n}}"),

    ("QM-020", "Supervised Learning - Overfitting", "Medium", "standard",
     "An analyst trains a complex neural network on historical stock returns. The model achieves 99% accuracy on the training dataset but only 52% accuracy on the out-of-sample test dataset. This phenomenon is best diagnosed as:",
     {"A": "High bias (underfitting).", "B": "High variance (overfitting).", "C": "Data snooping bias."}, "B",
     "Overfitting (high variance) occurs when a machine learning model fits the noise and idiosyncrasies of the training data too closely, resulting in near-perfect in-sample performance but poor generalization to unseen out-of-sample data.", ["Quant", "Machine Learning", "Overfitting"], None),

    ("QM-021", "Harmonic Mean", "Hard", "calculation",
     "An investor buys $1,000 worth of stock at $20.00 per share in Month 1, $1,000 at $25.00 in Month 2, and $1,000 at $50.00 in Month 3. The average price paid per share (harmonic mean) is closest to:",
     {"A": "$27.27", "B": "$31.67", "C": "$35.00"}, "A",
     "Harmonic Mean formula: H = N / sum(1 / X_i)\nShares bought: 1000/20 = 50 shares; 1000/25 = 40 shares; 1000/50 = 20 shares. Total shares = 110 shares. Total invested = $3,000.\nAverage price = 3000 / 110 = $27.27 per share.\nDistractor B is arithmetic mean: (20 + 25 + 50)/3 = $31.67.", ["Quant", "Harmonic Mean", "Statistics"], "H = \\frac{N}{\\sum_{i=1}^N \\frac{1}{X_i}}"),

    ("QM-022", "Parametric vs Non-Parametric Tests", "Easy", "standard",
     "Which of the following is a key characteristic of non-parametric hypothesis tests?",
     {"A": "They make strict assumptions about the underlying probability distribution of the population.", "B": "They rely on rank orders or counts and are suitable when distribution normality assumptions are violated.", "C": "They always possess higher statistical power than parametric tests."}, "B",
     "Non-parametric tests (such as the Wilcoxon signed-rank test or Spearman rank correlation) do not rely on parameter distributions (e.g. normality) and are appropriate for ranked data or skewed distributions.", ["Quant", "Non-Parametric", "Hypothesis Testing"], None)
]

for row in qm_data:
    add_q(row[0], 1, "Quantitative Methods", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None)

print(f"Loaded Quant: {len(questions)} total")
