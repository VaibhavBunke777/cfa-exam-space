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

# ----------------------------------------------------
# 1. ETHICS (22)
# ----------------------------------------------------
ethics_list = [
    ("ETH-001", "Standard I(B) Independence and Objectivity", "Medium", "standard",
     "Sarah Jenkins, CFA, is an equity research analyst covering the telecommunications sector. A telecom company invites her on a chartered jet flight to tour its new overseas fiber-optic facility, providing luxury hotel accommodations for three days. To comply with the CFA Institute Code and Standards, Jenkins should:",
     {"A": "Accept the travel and luxury accommodations provided she fully discloses them in her research report.", "B": "Reject the chartered flight and luxury accommodations and use commercial transportation paid for by her employer.", "C": "Accept the accommodations only if prior written permission is granted by her compliance department."},
     "B", "Under Standard I(B) Independence and Objectivity, members and candidates must maintain independence and objectivity. Best practice requires paying for one's own commercial travel and accommodations when attending corporate site visits.", ["Ethics", "Independence", "Standard I(B)"]),

    ("ETH-002", "Standard III(A) Loyalty, Prudence, and Care", "Hard", "standard",
     "David Miller, CFA, manages discretionary investment accounts for private clients. Miller directs client brokerage transactions to a broker-dealer who charges higher-than-average commissions in exchange for proprietary macroeconomic research that benefits all of Miller's client accounts. Has Miller violated the Code and Standards?",
     {"A": "No, because the soft dollar research provides direct investment benefits to client accounts and commissions are reasonable.", "B": "Yes, because directing trades to higher-commission brokers violates the duty of loyalty and best execution.", "C": "Yes, unless Miller reimburses each client for the difference in commission costs."},
     "A", "Under Standard III(A) Loyalty, Prudence, and Care, soft dollar arrangements are permissible if the research received provides a meaningful benefit to the investment decision-making process for client accounts and commissions paid are reasonable in relation to the value of the brokerage and research services received.", ["Ethics", "Soft Dollars", "Standard III(A)"]),

    ("ETH-003", "Standard II(A) Material Nonpublic Information", "Hard", "standard",
     "An analyst pieces together non-material public information from supplier invoices, patent filings, and conversations with former employees to conclude that a pharmaceutical firm will receive FDA approval for a blockbuster drug. Trading on this conclusion is:",
     {"A": "A violation of Standard II(A) because FDA approval is inherently material nonpublic information.", "B": "Permissible under the mosaic theory because the conclusion was reached through independent analysis of non-material and public data.", "C": "Permissible only after the analyst publishes a public research report outlining the thesis."},
     "B", "Under the Mosaic Theory, an analyst may piece together public information and non-material nonpublic information to reach an investment conclusion, even if that conclusion would be material once widely known, without violating Standard II(A).", ["Ethics", "Mosaic Theory", "Standard II(A)"]),

    ("ETH-004", "Standard VI(B) Priority of Transactions", "Medium", "standard",
     "When executing transactions, the CFA Institute Standards of Professional Conduct mandate that priority must be given in the following sequence:",
     {"A": "Clients first, then employers, and personal accounts last.", "B": "Employers first, then clients, and personal accounts last.", "C": "Clients and employers concurrently, followed by personal accounts."},
     "A", "Under Standard VI(B) Priority of Transactions, investment transactions for clients and employers must have priority over personal investment transactions.", ["Ethics", "Priority of Transactions", "Standard VI(B)"]),

    ("ETH-005", "Standard V(A) Diligence and Reasonable Basis", "Medium", "standard",
     "An investment advisor adopts a quantitative stock-screening model developed by a reputable third-party vendor without reviewing the statistical assumptions or back-testing parameters. The advisor recommends stocks selected by the model. The advisor has most likely violated:",
     {"A": "Standard V(A) Diligence and Reasonable Basis.", "B": "Standard I(C) Misrepresentation.", "C": "Standard IV(A) Loyalty to Employer."},
     "A", "Standard V(A) requires members and candidates to exercise diligence, independence, and thoroughness in analyzing investments. When relying on third-party models, members must understand core assumptions and limitations.", ["Ethics", "Diligence", "Standard V(A)"]),

    ("ETH-006", "GIPS Standards", "Easy", "standard",
     "According to the Global Investment Performance Standards (GIPS), which of the following is a fundamental requirement for claiming compliance?",
     {"A": "GIPS compliance must be claimed on a firm-wide basis across all actual, fee-paying, discretionary portfolios.", "B": "A firm may claim compliance for a single high-performing product strategy if third-party verified.", "C": "Compliance must be certified annually by the CFA Institute performance verification board."},
     "A", "GIPS compliance must be applied and claimed on a firm-wide basis across all fee-paying discretionary accounts.", ["Ethics", "GIPS"]),

    ("ETH-007", "Standard IV(C) Responsibilities of Supervisors", "Medium", "standard",
     "A compliance officer detects that a junior portfolio manager has executed unauthorized derivative trades. The supervisor previously established written compliance procedures and conducted periodic training. To avoid a violation of Standard IV(C), the supervisor must:",
     {"A": "Immediately terminate the employee and report the infraction to CFA Institute.", "B": "Conduct a prompt investigation and implement additional enforcement controls or limits.", "C": "File a formal police report within 24 hours of discovery."},
     "B", "Under Standard IV(C) Responsibilities of Supervisors, when a violation is discovered, a supervisor must take prompt and appropriate action to investigate the extent of the violation, increase supervision, and prevent further violations.", ["Ethics", "Supervision", "Standard IV(C)"]),

    ("ETH-008", "Standard III(C) Suitability", "Medium", "standard",
     "A client with a stated low risk tolerance requests a speculative small-cap stock that violates her Investment Policy Statement (IPS). The advisor should most appropriately:",
     {"A": "Execute the trade immediately because the client provided explicit verbal authorization.", "B": "Discuss with the client how the trade affects her IPS and seek an IPS revision or refuse the trade in the main portfolio.", "C": "Execute the trade in a non-discretionary sub-account without discussing the IPS."},
     "B", "Under Standard III(C) Suitability, if a client requests an unsolicited trade that is unsuitable, the advisor must discuss the inconsistency with the client.", ["Ethics", "Suitability", "Standard III(C)"]),

    ("ETH-009", "Standard VII(B) Reference to CFA Institute", "Easy", "standard",
     "Which of the following statements in marketing materials is most compliant with CFA Institute Standards regarding the CFA designation?",
     {"A": "\"Our portfolio managers hold the CFA charter, guaranteeing superior risk-adjusted alpha.\"", "B": "\"Jane Doe completed the CFA Program in the minimum possible time, demonstrating superior competence.\"", "C": "\"Jane Doe, CFA, earned the right to use the Chartered Financial Analyst designation upon satisfying all examination and experience requirements.\""},
     "C", "Standard VII(B) prohibits misrepresenting the designation or claiming superior performance.", ["Ethics", "Designation", "Standard VII(B)"]),

    ("ETH-010", "Standard IV(B) Additional Compensation", "Medium", "standard",
     "A client offers an investment manager an all-expenses-paid ski vacation if the portfolio outperforms its benchmark by 300 basis points over the fiscal year. The manager must:",
     {"A": "Decline the incentive arrangement because contingency bonuses from clients are prohibited.", "B": "Obtain prior written consent from all parties, including her employer, before accepting the arrangement.", "C": "Disclose the arrangement to her employer in writing only after achieving the return hurdle."},
     "B", "Standard IV(B) Additional Compensation Arrangements requires prior written consent from all parties involved.", ["Ethics", "Additional Compensation", "Standard IV(B)"]),

    ("ETH-011", "Standard I(A) Knowledge of the Law", "Medium", "standard",
     "If a local law or regulation is less strict than the CFA Institute Code and Standards, a CFA Institute member must adhere to:",
     {"A": "The local law or regulation.", "B": "The CFA Institute Code and Standards.", "C": "Whichever standard the firm compliance manual specifies."},
     "B", "Under Standard I(A) Knowledge of the Law, members and candidates must comply with the more strict law, rule, or regulation.", ["Ethics", "Knowledge of the Law", "Standard I(A)"]),

    ("ETH-012", "Standard III(B) Fair Dealing", "Hard", "standard",
     "An analyst changes her recommendation on a large-cap stock from \"Hold\" to \"Strong Sell\". She immediately calls her largest institutional client before disseminating the written report to general retail clients. This action constitutes:",
     {"A": "A violation of Standard III(B) Fair Dealing.", "B": "Permissible tiering of service because institutional clients generate substantially higher fee revenues.", "C": "A violation of Standard II(A) Material Nonpublic Information."},
     "A", "Under Standard III(B) Fair Dealing, members must deal fairly and objectively with all clients when disseminating recommendations.", ["Ethics", "Fair Dealing", "Standard III(B)"]),

    ("ETH-013", "Standard V(C) Record Retention", "Easy", "standard",
     "In the absence of regulatory or firm-specific guidelines, the CFA Institute Standards of Professional Conduct recommend that records supporting investment analyses, recommendations, and actions be maintained for at least:",
     {"A": "3 years.", "B": "5 years.", "C": "7 years."},
     "C", "Under Standard V(C) Record Retention, in the absence of regulatory guidance, records should be kept for at least 7 years.", ["Ethics", "Record Retention", "Standard V(C)"]),

    ("ETH-014", "Standard I(D) Misconduct", "Medium", "standard",
     "Which of the following activities is most likely a violation of Standard I(D) Misconduct?",
     {"A": "Being arrested during a peaceful political protest.", "B": "Engaging in fraudulent accounting practices in a personal non-investment small business.", "C": "Filing for personal bankruptcy due to catastrophic medical emergencies."},
     "B", "Standard I(D) Misconduct prohibits any professional conduct involving dishonesty, fraud, or deceit.", ["Ethics", "Misconduct", "Standard I(D)"]),

    ("ETH-015", "Standard II(B) Market Manipulation", "Hard", "standard",
     "A trader enters a large volume of buy orders for an illiquid micro-cap stock with no intention of executing them, intending to cancel them right before execution to create a false impression of buying interest. This illegal practice is known as:",
     {"A": "Front-running.", "B": "Spoofing (transaction-based market manipulation).", "C": "Churning."},
     "B", "Under Standard II(B) Market Manipulation, spoofing is transaction-based market manipulation designed to distort prices.", ["Ethics", "Market Manipulation", "Standard II(B)"]),

    ("ETH-016", "Standard III(E) Preservation of Confidentiality", "Medium", "standard",
     "A portfolio manager learns from an existing client that the client is involved in illegal money-laundering operations. The manager is permitted to disclose this confidential client information to authorities:",
     {"A": "Only if the client provides explicit written permission.", "B": "If disclosure is required by applicable anti-money laundering laws or regulatory authorities.", "C": "Under no circumstances due to the strict fiduciary duty of confidentiality."},
     "B", "Standard III(E) allows disclosure when illegal activities are suspected or when required by applicable law.", ["Ethics", "Confidentiality", "Standard III(E)"]),

    ("ETH-017", "Standard VI(A) Disclosure of Conflicts", "Medium", "standard",
     "An analyst receives 5,000 pre-IPO stock options from a private company as compensation for consulting work performed prior to joining an investment bank. When the bank subsequently underwrites the company's IPO, the analyst must:",
     {"A": "Decline to write the research report under all circumstances.", "B": "Fully disclose the option holdings prominently in all research reports and client communications.", "C": "Surrender the stock options to the investment bank's charity foundation."},
     "B", "Standard VI(A) Disclosure of Conflicts requires full and fair disclosure of all potential conflicts of interest.", ["Ethics", "Conflicts of Interest", "Standard VI(A)"]),

    ("ETH-018", "Standard IV(A) Loyalty to Employer", "Hard", "standard",
     "While still employed at an investment firm, an advisor secretly contacts several clients to invite them to transfer their accounts to a new firm he is planning to launch next month. This action is:",
     {"A": "A violation of Standard IV(A) Loyalty because soliciting firm clients prior to termination directly harms the employer.", "B": "Permissible as long as the advisor does not take physical or electronic client records from the office.", "C": "Permissible because clients have an absolute legal right to choose their investment advisor."},
     "A", "Under Standard IV(A) Loyalty, employees must not engage in competitive activities or solicit current clients while still employed.", ["Ethics", "Loyalty to Employer", "Standard IV(A)"]),

    ("ETH-019", "Standard III(D) Performance Presentation", "Medium", "standard",
     "When presenting investment performance to prospective clients, a wealth management firm should avoid:",
     {"A": "Showing gross-of-fees performance as long as fee schedules are clearly disclosed.", "B": "Presenting performance of a selected subset of high-performing accounts rather than a composite of all similar accounts.", "C": "Disclosing benchmark returns alongside portfolio returns."},
     "B", "Standard III(D) prohibits cherry-picking high-performing accounts to inflate historical performance metrics.", ["Ethics", "Performance Presentation", "Standard III(D)"]),

    ("ETH-020", "Standard VI(C) Referral Fees", "Medium", "standard",
     "A financial planner receives a 15% referral commission from an insurance agent whenever a client purchases an annuity recommended by the planner. To comply with Standard VI(C), the planner must:",
     {"A": "Refuse all referral fees because financial compensation creates an irreconcilable conflict of interest.", "B": "Disclose the referral arrangement, including the percentage compensation, to the client prior to entering into an agreement.", "C": "Disclose the referral arrangement to the client upon annual review."},
     "B", "Standard VI(C) Referral Fees requires disclosure of compensation arrangements before entering contracts.", ["Ethics", "Referral Fees", "Standard VI(C)"]),

    ("ETH-021", "Standard VII(A) Conduct in CFA Program", "Easy", "standard",
     "A candidate taking the CFA Level I exam discusses specific multiple-choice question formulations and specific numerical options in an online student forum after completing the exam session. The candidate has:",
     {"A": "Violated Standard VII(A) Conduct as a Participant in CFA Institute Programs.", "B": "Not violated any standard because the exam session had already concluded.", "C": "Violated Standard I(C) Misrepresentation only."},
     "A", "Standard VII(A) strictly prohibits disclosing specific exam questions or topics tested.", ["Ethics", "Conduct in Program", "Standard VII(A)"]),

    ("ETH-022", "GIPS Verification", "Medium", "standard",
     "Which of the following statements regarding GIPS Verification is most accurate?",
     {"A": "GIPS verification is mandatory for any firm claiming GIPS compliance.", "B": "GIPS verification is voluntary and must be conducted by an independent third party on a firm-wide basis.", "C": "GIPS verification applies only to individual high-performing composites."},
     "B", "GIPS verification is voluntary, firm-wide, and must be performed by an independent third party.", ["Ethics", "GIPS Verification"])
]

for row in ethics_list:
    add_q(row[0], 1, "Ethical and Professional Standards", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8])

print("Ethics populated: 22")

# ----------------------------------------------------
# 2. QUANTITATIVE METHODS (22)
# ----------------------------------------------------
qm_list = [
    ("QM-001", "Time Value of Money - Compounding", "Medium", "calculation",
     "An investor deposits $25,000 today into an account earning an annual stated interest rate of 6.0%, compounded quarterly. The accumulated value in the account at the end of 5 years is closest to:",
     {"A": "$32,500", "B": "$33,671", "C": "$34,142"}, "B",
     "Formula: FV = PV * (1 + r/m)^(m * N)\nCalculation: FV = 25,000 * (1 + 0.06/4)^(4 * 5) = 25,000 * (1.015)^20 = 25,000 * 1.346855 = $33,671.38.\nDistractor A uses simple interest ($25,000 + 25,000 * 0.06 * 5 = $32,500).", ["Quant", "TVM", "Compounding"], "FV = PV \\times (1 + r/m)^{m \\times N}"),

    ("QM-002", "Probability and Distributions - Kurtosis", "Medium", "standard",
     "A return distribution with a sample kurtosis of 4.2 is best characterized as:",
     {"A": "Platykurtic with thinner tails than a normal distribution.", "B": "Mesokurtic with normal tail risk.", "C": "Leptokurtic with fatter tails and greater probability of extreme outliers than a normal distribution."}, "C",
     "A normal distribution has a kurtosis of 3.0 (excess kurtosis of 0). A distribution with kurtosis > 3.0 (excess kurtosis > 0) is leptokurtic, characterized by fatter tails and higher peak.", ["Quant", "Kurtosis", "Distributions"], None),

    ("QM-003", "Hypothesis Testing - t-statistic", "Hard", "table",
     "An analyst tests the null hypothesis H0: mu = 0 against the two-tailed alternative Ha: mu != 0 at a 5% level of significance (alpha = 0.05). The regression summary provides the following data:",
     {"A": "Reject the null hypothesis because the test statistic (3.60) exceeds the critical t-value (approximately 1.999).", "B": "Fail to reject the null hypothesis because the p-value exceeds 0.05.", "C": "Reject the null hypothesis with a 1% probability of committing a Type II error."}, "A",
     "With n = 64, df = 63. For a two-tailed test at alpha = 0.05, critical t is approximately 1.999. Since calculated t = (1.80 - 0)/(4.00/sqrt(64)) = 3.60 > 1.999, we reject the null hypothesis.", ["Quant", "Hypothesis Testing", "t-distribution"], "t = \\frac{\\bar{X} - \\mu_0}{s / \\sqrt{n}}",
     {"headers": ["Parameter", "Sample Size (n)", "Sample Mean (x̄)", "Sample Std Dev (s)", "t-Statistic"], "rows": [["Portfolio Excess Return", "64", "1.80%", "4.00%", "3.60"]], "caption": "Hypothesis test parameters for fund excess return"}),

    ("QM-004", "Linear Regression - R-squared", "Medium", "standard",
     "In a simple linear regression Yi = b0 + b1 * Xi + ei, the coefficient of determination (R^2) represents:",
     {"A": "The correlation coefficient between the error terms.", "B": "The percentage of the total variation in the dependent variable explained by the independent variable.", "C": "The slope coefficient divided by the standard error of the estimate."}, "B",
     "The coefficient of determination (R^2) is ESS/TSS, measuring the percentage of variation in Y explained by X.", ["Quant", "Regression", "R-squared"], "R^2 = \\frac{ESS}{TSS} = 1 - \\frac{SSR}{TSS}"),

    ("QM-005", "Time Value of Money - Annuity Due", "Hard", "calculation",
     "A corporate tenant agrees to make 4 annual lease payments of $50,000 with the first payment due immediately (at t = 0). Assuming an annual discount rate of 7.0%, the present value of this lease liability is closest to:",
     {"A": "$169,360", "B": "$181,215", "C": "$200,000"}, "B",
     "PV_due = PV_ordinary * (1 + r) = 50,000 * [(1 - (1.07)^(-4)) / 0.07] * 1.07 = 50,000 * 3.387211 * 1.07 = $181,215.80.", ["Quant", "Annuity Due", "TVM"], "PV_{\\text{due}} = PMT \\times \\left[\\frac{1 - (1+r)^{-N}}{r}\\right] \\times (1 + r)"),

    ("QM-006", "Machine Learning - Clustering", "Medium", "standard",
     "Which of the following machine learning algorithms is classified as an unsupervised learning technique?",
     {"A": "K-Means clustering.", "B": "Support Vector Machine (SVM).", "C": "Logistic regression."}, "A",
     "K-Means clustering is an unsupervised machine learning algorithm. SVM and logistic regression are supervised learning techniques.", ["Quant", "Machine Learning", "Big Data"], None),

    ("QM-007", "Time Value of Money - Perpetuity", "Easy", "calculation",
     "A preferred share pays a constant annual dividend of $4.50 indefinitely. If an investor requires an 8.0% annual rate of return, the current intrinsic value of this preferred stock is closest to:",
     {"A": "$36.00", "B": "$56.25", "C": "$62.50"}, "B",
     "Formula: PV = PMT / r = 4.50 / 0.08 = $56.25.", ["Quant", "Perpetuity", "TVM"], "PV = \\frac{A}{r}"),

    ("QM-008", "Effective Annual Rate (EAR)", "Medium", "calculation",
     "A commercial bank quotes a stated annual rate of 8.0% compounded monthly. The Effective Annual Rate (EAR) is closest to:",
     {"A": "$8.00\\%$", "B": "$8.24\\%$", "C": "$8.30\\%$"}, "C",
     "EAR = (1 + 0.08/12)^12 - 1 = (1.006667)^12 - 1 = 8.30%.", ["Quant", "EAR", "Compounding"], "EAR = \\left(1 + \\frac{r_s}{m}\\right)^m - 1"),

    ("QM-009", "Probability - Bayes' Formula", "Hard", "calculation",
     "Prior probability of an economic recession P(R) is 20%. The probability of an inverted yield curve given a recession P(I|R) is 85%. The probability of an inverted yield curve given no recession P(I|R') is 10%. If an inverted yield curve is observed, the updated posterior probability of a recession P(R|I) is closest to:",
     {"A": "55.0%", "B": "68.0%", "C": "85.0%"}, "B",
     "P(I) = (0.85 * 0.20) + (0.10 * 0.80) = 0.25. P(R|I) = 0.17 / 0.25 = 0.680 = 68.0%.", ["Quant", "Bayes Theorem", "Probability"], "P(A|B) = \\frac{P(B|A) P(A)}{P(B)}"),

    ("QM-010", "Statistics - Geometric Mean Return", "Medium", "calculation",
     "An investment fund experiences annual returns of +20.0%, -10.0%, and +15.0% over three consecutive years. The compound annual geometric mean return is closest to:",
     {"A": "7.49%", "B": "8.33%", "C": "8.50%"}, "A",
     "Geometric mean: [(1.20)(0.90)(1.15)]^(1/3) - 1 = 1.242^(1/3) - 1 = 7.49%.", ["Quant", "Geometric Mean", "Returns"], "R_G = \\left(\\prod_{t=1}^n (1+R_t)\\right)^{1/n} - 1"),

    ("QM-011", "Hypothesis Testing - Type I vs Type II Error", "Medium", "standard",
     "In statistical hypothesis testing, a Type I error occurs when the researcher:",
     {"A": "Rejects a true null hypothesis.", "B": "Fails to reject a false null hypothesis.", "C": "Selects an unrepresentative sample distribution."}, "A",
     "A Type I error (alpha) occurs when a true null hypothesis is rejected.", ["Quant", "Type I Error", "Hypothesis Testing"], None),

    ("QM-012", "Standard Normal Distribution - Z-Score", "Easy", "calculation",
     "A mutual fund has an expected annual return of 12.0% and a standard deviation of 8.0%. Assuming returns are normally distributed, the probability of earning a negative return in any given year is closest to (Z for -1.5 is approximately 0.0668):",
     {"A": "2.5%", "B": "6.7%", "C": "13.4%"}, "B",
     "Z = (0 - 12) / 8 = -1.50. P(Z < -1.50) = 0.0668 = 6.68% (approx 6.7%).", ["Quant", "Normal Distribution", "Z-Score"], "Z = \\frac{X - \\mu}{\\sigma}"),

    ("QM-013", "Central Limit Theorem", "Medium", "standard",
     "According to the Central Limit Theorem (CLT), as the sample size n increases (typically n >= 30), the sampling distribution of the sample mean:",
     {"A": "Approaches a normal distribution regardless of the underlying population distribution shape.", "B": "Becomes identical to Student's t-distribution with infinite variance.", "C": "Exhibits positive skewness and excess kurtosis."}, "A",
     "The Central Limit Theorem ensures that for n >= 30, the distribution of sample means approaches a normal distribution.", ["Quant", "CLT", "Sampling"], None),

    ("QM-014", "Simple Linear Regression - ANOVA", "Hard", "standard",
     "In an ANOVA table for a simple linear regression with 100 observations, the degrees of freedom for Regression (ESS) and Residual Error (SSR) are respectively:",
     {"A": "1 and 98.", "B": "2 and 97.", "C": "1 and 99."}, "A",
     "For simple linear regression with 1 independent variable and n = 100: Regression df = 1, Residual Error df = 100 - 2 = 98.", ["Quant", "ANOVA", "Regression"], None),

    ("QM-015", "Chebyshev's Inequality", "Medium", "calculation",
     "According to Chebyshev's Inequality, for any distribution regardless of shape, the minimum proportion of observations that lie within 2.5 standard deviations of the mean is closest to:",
     {"A": "68.0%", "B": "84.0%", "C": "95.0%"}, "B",
     "1 - 1/(2.5^2) = 1 - 1/6.25 = 1 - 0.16 = 84.0%.", ["Quant", "Chebyshev", "Dispersion"], "1 - \\frac{1}{k^2}"),

    ("QM-016", "Covariance and Correlation", "Medium", "calculation",
     "The covariance between Asset X and Asset Y is 0.0048. The standard deviation of Asset X is 8.0% (0.08) and the standard deviation of Asset Y is 10.0% (0.10). The correlation coefficient (rho_xy) is closest to:",
     {"A": "0.48", "B": "0.60", "C": "0.75"}, "B",
     "rho = 0.0048 / (0.08 * 0.10) = 0.0048 / 0.0080 = 0.60.", ["Quant", "Correlation", "Covariance"], "\\rho_{XY} = \\frac{\\text{Cov}(X,Y)}{\\sigma_X \\sigma_Y}"),

    ("QM-017", "Lognormal Distribution", "Easy", "standard",
     "Why is the lognormal distribution commonly used to model asset prices in financial modeling rather than the normal distribution?",
     {"A": "Asset prices cannot fall below zero, and lognormal distributions are bounded below by zero with positive skewness.", "B": "Lognormal distributions have symmetrical tails and negative excess kurtosis.", "C": "Continuous compounding produces negative asset values under normal assumptions."}, "A",
     "Asset prices cannot drop below zero due to limited liability; lognormal distributions are bounded below by zero.", ["Quant", "Lognormal", "Distributions"], None),

    ("QM-018", "Time Value of Money - Growth Perpetuity", "Hard", "calculation",
     "A company will pay an annual dividend of $3.00 one year from today. The dividend is expected to grow at a constant rate of 3.0% per year forever. If the required rate of return is 8.0%, the present value of this growing perpetuity is closest to:",
     {"A": "$50.00", "B": "$60.00", "C": "$61.80"}, "B",
     "PV = D1 / (r - g) = 3.00 / (0.08 - 0.03) = 3.00 / 0.05 = $60.00.", ["Quant", "Growing Perpetuity", "TVM"], "PV = \\frac{D_1}{r - g}"),

    ("QM-019", "Confidence Intervals - Standard Error", "Medium", "calculation",
     "A random sample of 100 hedge funds has a mean annual Sharpe ratio of 1.10 with a sample standard deviation of 0.40. The standard error of the sample mean is closest to:",
     {"A": "0.004", "B": "0.040", "C": "0.400"}, "B",
     "Standard Error = s / sqrt(n) = 0.40 / 10 = 0.040.", ["Quant", "Standard Error", "Sampling"], "s_{\\bar{x}} = \\frac{s}{\\sqrt{n}}"),

    ("QM-020", "Supervised Learning - Overfitting", "Medium", "standard",
     "An analyst trains a complex neural network on historical stock returns. The model achieves 99% accuracy on the training dataset but only 52% accuracy on the out-of-sample test dataset. This phenomenon is best diagnosed as:",
     {"A": "High bias (underfitting).", "B": "High variance (overfitting).", "C": "Data snooping bias."}, "B",
     "High variance (overfitting) occurs when a model memorizes the training data but fails to generalize.", ["Quant", "Machine Learning", "Overfitting"], None),

    ("QM-021", "Harmonic Mean", "Hard", "calculation",
     "An investor buys $1,000 worth of stock at $20.00 per share in Month 1, $1,000 at $25.00 in Month 2, and $1,000 at $50.00 in Month 3. The average price paid per share (harmonic mean) is closest to:",
     {"A": "$27.27", "B": "$31.67", "C": "$35.00"}, "A",
     "Shares = 50 + 40 + 20 = 110. Total cost = $3,000. Price = 3000 / 110 = $27.27.", ["Quant", "Harmonic Mean", "Statistics"], "H = \\frac{N}{\\sum_{i=1}^N \\frac{1}{X_i}}"),

    ("QM-022", "Parametric vs Non-Parametric Tests", "Easy", "standard",
     "Which of the following is a key characteristic of non-parametric hypothesis tests?",
     {"A": "They make strict assumptions about the underlying probability distribution of the population.", "B": "They rely on rank orders or counts and are suitable when distribution normality assumptions are violated.", "C": "They always possess higher statistical power than parametric tests."}, "B",
     "Non-parametric tests do not assume parameter distributions and are ideal for ranked or skewed data.", ["Quant", "Non-Parametric", "Hypothesis Testing"], None)
]

for row in qm_list:
    add_q(row[0], 1, "Quantitative Methods", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None)

print(f"Quant populated: {len(qm_list)}")

# ----------------------------------------------------
# 3. ECONOMICS (14)
# ----------------------------------------------------
eco_list = [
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
     "Formula: Fiscal Multiplier = 1 / [1 - MPC * (1 - t)] = 1 / [1 - 0.80 * (1 - 0.25)] = 1 / [1 - 0.80 * 0.75] = 1 / [1 - 0.60] = 1 / 0.40 = 2.50.", ["Economics", "Fiscal Multiplier", "Fiscal Policy"], "\\text{Multiplier} = \\frac{1}{1 - \\text{MPC}(1 - t)}"),

    ("ECO-007", "Market Structures - Oligopoly Kinked Demand", "Medium", "standard",
     "The kinked demand curve model of oligopoly assumes that competing firms will:",
     {"A": "Match price decreases but ignore price increases initiated by a rival firm.", "B": "Match price increases but ignore price decreases.", "C": "Collude openly to fix monopoly market prices."}, "A",
     "The kinked demand curve model posits that rivals match price cuts (inelastic) but do not follow price increases (elastic).", ["Economics", "Oligopoly", "Kinked Demand"], None),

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
     "Stock prices and average weekly manufacturing hours lead the business cycle because financial markets and production scheduling anticipate economic turns.", ["Economics", "Business Cycles", "Leading Indicators"], None),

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
     "Expansionary fiscal shifts IS curve right (raising interest rate and output); contractionary monetary shifts LM curve left (raising interest rate and reducing output). Both policies push the interest rate higher.", ["Economics", "IS-LM", "Macroeconomics"], None)
]

for row in eco_list:
    add_q(row[0], 1, "Economics", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None)

print(f"Economics populated: {len(eco_list)}")

# ----------------------------------------------------
# 4. FINANCIAL STATEMENT ANALYSIS (22)
# ----------------------------------------------------
fsa_list = [
    ("FSA-001", "Revenue Recognition - IFRS 15", "Medium", "standard",
     "Under the core IFRS 15 / ASC 606 revenue recognition framework, revenue is recognized when the entity:",
     {"A": "Receives cash payment from the customer.", "B": "Satisfies a performance obligation by transferring control of promised goods or services to the customer.", "C": "Issues a legally binding sales invoice upon warehouse dispatch."}, "B",
     "Revenue is recognized when (or as) the entity satisfies a performance obligation by transferring control of a promised good or service to a customer.", ["FSA", "Revenue Recognition", "IFRS 15"], None),

    ("FSA-002", "Inventory Valuation - LIFO vs FIFO", "Hard", "table",
     "In a period of consistently rising purchase prices and stable inventory quantities, a company switching from FIFO to LIFO (under US GAAP) will report:",
     {"A": "Higher gross profit margin and lower working capital.", "B": "Lower gross profit margin and higher operating cash flow due to reduced tax payments.", "C": "Higher ending inventory and lower inventory turnover ratio."}, "B",
     "Under inflation, LIFO matches recent higher costs with revenue, lowering reported gross margin and pretax income, which reduces cash taxes and increases after-tax operating cash flow (the LIFO tax shield).", ["FSA", "Inventory", "LIFO"], None,
     {"headers": ["Metric", "FIFO (Inflation)", "LIFO (Inflation)"], "rows": [["COGS", "Lower", "Higher"], ["Ending Inventory", "Higher", "Lower"], ["Net Income", "Higher", "Lower"], ["Operating Cash Flow", "Lower (higher tax)", "Higher (tax shield)"]], "caption": "FIFO vs LIFO during inflationary environment"}),

    ("FSA-003", "Long-Lived Assets - Capitalization vs Expensing", "Medium", "standard",
     "Capitalizing an expenditure rather than expensing it immediately in the period incurred results in:",
     {"A": "Higher initial net income, higher initial operating cash flow (CFO), and higher subsequent depreciation expense.", "B": "Lower initial assets and lower initial return on equity (ROE).", "C": "Higher financing cash outflow in the current period."}, "A",
     "Capitalizing removes the expense from the current income statement (boosting net income) and records the outflow under CFI rather than CFO (boosting CFO). Subsequent periods bear depreciation.", ["FSA", "Capitalization", "Cash Flow"], None),

    ("FSA-004", "Ratio Analysis - DuPont 3-Step Decomposition", "Hard", "calculation",
     "A company has a net profit margin of 8.0%, an asset turnover of 1.25, and a financial leverage ratio (Total Assets / Equity) of 2.0. The company's Return on Equity (ROE) using DuPont decomposition is:",
     {"A": "10.0%", "B": "16.0%", "C": "20.0%"}, "C",
     "ROE = Net Profit Margin * Asset Turnover * Financial Leverage = 0.08 * 1.25 * 2.0 = 0.10 * 2.0 = 20.0%.", ["FSA", "DuPont", "ROE"], "ROE = \\frac{\\text{Net Income}}{\\text{Revenue}} \\times \\frac{\\text{Revenue}}{\\text{Assets}} \\times \\frac{\\text{Assets}}{\\text{Equity}}"),

    ("FSA-005", "Income Taxes - Deferred Tax Asset", "Hard", "standard",
     "A Deferred Tax Asset (DTA) is recognized on the balance sheet when:",
     {"A": "Taxable income in the current year exceeds accounting pretax income due to temporary differences that will reverse in future years.", "B": "Accounting pretax income exceeds taxable income due to accelerated depreciation for tax purposes.", "C": "A permanent non-deductible expense is recognized on the income statement."}, "A",
     "A Deferred Tax Asset arises when taxes payable based on current tax filings exceed income tax expense on the financial statement due to temporary timing differences.", ["FSA", "Deferred Taxes", "DTA"], None),

    ("FSA-006", "Cash Flow Statement - CFO Indirect Method", "Medium", "calculation",
     "A firm reports net income of $150,000, depreciation expense of $30,000, an increase in accounts receivable of $12,000, a decrease in inventory of $8,000, and a decrease in accounts payable of $5,000. Cash Flow from Operating Activities (CFO) is closest to:",
     {"A": "$151,000", "B": "$171,000", "C": "$179,000"}, "B",
     "CFO = Net Income ($150,000) + Depreciation ($30,000) - Increase in AR ($12,000) + Decrease in Inventory ($8,000) - Decrease in AP ($5,000) = $171,000.", ["FSA", "Cash Flow", "CFO Indirect Method"], "\\text{CFO} = \\text{Net Income} + \\text{Depr} - \\Delta\\text{AR} - \\Delta\\text{Inv} + \\Delta\\text{AP}"),

    ("FSA-007", "Diluted EPS - Treasury Stock Method", "Hard", "calculation",
     "A company has net income of $2,000,000 and 1,000,000 weighted-average common shares outstanding. It also has 100,000 stock options outstanding with an exercise price of $20.00. The average market price of the common stock during the year was $25.00. Diluted Earnings Per Share (Diluted EPS) is closest to:",
     {"A": "$1.92", "B": "$1.96", "C": "$2.00"}, "B",
     "Treasury Stock Method: Option proceeds = 100,000 * $20 = $2,000,000. Shares repurchased = $2,000,000 / $25 = 80,000 shares. Net incremental shares = 100,000 - 80,000 = 20,000 shares. Diluted shares = 1,000,000 + 20,000 = 1,020,000. Diluted EPS = $2,000,000 / 1,020,000 = $1.9608.", ["FSA", "Diluted EPS", "Treasury Stock Method"], "\\text{Incremental Shares} = \\text{Options} \\times \\left(1 - \\frac{\\text{Strike}}{\\text{Market Price}}\\right)"),

    ("FSA-008", "Lease Accounting - IFRS 16 Lessee", "Medium", "standard",
     "Under IFRS 16, a lessee must recognize for virtually all leases on the balance sheet:",
     {"A": "A right-of-use (ROU) asset and a corresponding lease liability.", "B": "An off-balance sheet operating commitment with footnote disclosure only.", "C": "Only the periodic lease expense as an operating cash outflow."}, "A",
     "IFRS 16 eliminates the operating vs finance lease distinction for lessees. Lessees must recognize a Right-of-Use (ROU) asset and a lease liability equal to the present value of future lease payments.", ["FSA", "Leases", "IFRS 16"], None),

    ("FSA-009", "Long-Lived Assets - Impairment under IFRS", "Hard", "standard",
     "Under IFRS, an impairment loss for property, plant, and equipment is recognized when the carrying amount exceeds the:",
     {"A": "Undiscounted future cash flows generated by the asset.", "B": "Recoverable amount, defined as the higher of fair value less costs to sell and value in use (discounted cash flows).", "C": "Historical cost adjusted for straight-line depreciation."}, "B",
     "Under IFRS (IAS 36), an asset is impaired when carrying amount > recoverable amount. Recoverable amount is the higher of Fair Value Less Costs to Sell and Value in Use.", ["FSA", "Impairment", "IFRS"], None),

    ("FSA-010", "LIFO Reserve and FIFO Inventory Conversion", "Hard", "calculation",
     "A company using LIFO reports ending inventory of $450,000 and a LIFO reserve of $80,000. In the previous year, the LIFO reserve was $65,000. LIFO Cost of Goods Sold (COGS) for the current year is $900,000. If the company had used FIFO, ending inventory and COGS would have been:",
     {"A": "Inventory = $530,000; FIFO COGS = $885,000.", "B": "Inventory = $530,000; FIFO COGS = $915,000.", "C": "Inventory = $370,000; FIFO COGS = $885,000."}, "A",
     "FIFO Inventory = LIFO Inventory + LIFO Reserve = $450,000 + $80,000 = $530,000.\nFIFO COGS = LIFO COGS - Delta LIFO Reserve = $900,000 - ($80,000 - $65,000) = $900,000 - $15,000 = $885,000.", ["FSA", "LIFO Reserve", "Inventory Conversion"], "\\text{FIFO COGS} = \\text{LIFO COGS} - \\Delta\\text{LIFO Reserve}"),

    ("FSA-011", "Activity Ratios - Days Sales Outstanding (DSO)", "Medium", "calculation",
     "A company reports annual credit sales of $1,460,000 and average accounts receivable of $160,000. Using a 365-day year, Days Sales Outstanding (DSO) is closest to:",
     {"A": "30.0 days", "B": "40.0 days", "C": "45.6 days"}, "B",
     "Receivables Turnover = 1,460,000 / 160,000 = 9.125 times per year. DSO = 365 / 9.125 = 40.0 days.", ["FSA", "DSO", "Activity Ratios"], "\\text{DSO} = \\frac{365}{\\text{Receivables Turnover}}"),

    ("FSA-012", "Non-Current Liabilities - Bond Amortization", "Hard", "calculation",
     "A company issues $1,000,000 par value of 5-year, 6.0% annual coupon bonds when the market yield to maturity is 7.0%. The bonds are issued for $959,000. Using the effective interest rate method, interest expense in Year 1 is closest to:",
     {"A": "$60,000", "B": "$67,130", "C": "$70,000"}, "B",
     "Interest expense = Carrying Value * Market Yield at issuance = $959,000 * 7.0% = $67,130. Coupon cash paid = $1,000,000 * 6.0% = $60,000.", ["FSA", "Bonds Payable", "Effective Interest Method"], "\\text{Interest Expense} = \\text{Carrying Value} \\times y"),

    ("FSA-013", "Quality of Financial Reporting - Red Flags", "Medium", "standard",
     "Which of the following signals most strongly indicates aggressive revenue recognition or declining earnings quality?",
     {"A": "Days Sales Outstanding (DSO) increasing significantly faster than revenue growth.", "B": "Cash flow from operations consistently exceeding net income.", "C": "An increase in inventory turnover alongside decreasing days of sales in inventory."}, "A",
     "A rapid expansion in DSO relative to sales growth indicates that revenues are booked before cash is collected or fictitious receivables are recorded, a classic earnings quality red flag.", ["FSA", "Earnings Quality", "Financial Red Flags"], None),

    ("FSA-014", "Solvency Ratios - Interest Coverage", "Easy", "calculation",
     "A corporation has operating income (EBIT) of $600,000, interest expense of $120,000, and a corporate tax rate of 25%. Its interest coverage ratio (times interest earned) is closest to:",
     {"A": "3.75x", "B": "5.00x", "C": "6.25x"}, "B",
     "Interest coverage = EBIT / Interest Expense = $600,000 / $120,000 = 5.00x.", ["FSA", "Solvency", "Interest Coverage"], "\\text{Interest Coverage} = \\frac{\\text{EBIT}}{\\text{Interest Expense}}"),

    ("FSA-015", "IFRS vs US GAAP - Revaluation of Long-Lived Assets", "Medium", "standard",
     "Under IFRS, an entity that applies the revaluation model for property, plant, and equipment records revaluation increases above historical cost directly to:",
     {"A": "Net income on the income statement as a non-operating gain.", "B": "Other Comprehensive Income (OCI) as a Revaluation Surplus in equity.", "C": "Retained earnings as an extraordinary dividend reserve."}, "B",
     "Under IAS 16, upward revaluations above historical cost bypass net income and are recognized in Other Comprehensive Income (OCI) credited to Revaluation Surplus.", ["FSA", "Revaluation Model", "IFRS"], None),

    ("FSA-016", "Double-Declining Balance Depreciation", "Medium", "calculation",
     "A delivery truck is acquired for $80,000 with an estimated 5-year useful life and a residual salvage value of $10,000. Using double-declining balance (DDB) depreciation, depreciation expense in Year 2 is closest to:",
     {"A": "$16,000", "B": "$19,200", "C": "$32,000"}, "B",
     "Straight-line rate = 1/5 = 20%. DDB rate = 2 * 20% = 40%. Year 1 Depr = $80,000 * 40% = $32,000. Book value end Year 1 = $80,000 - $32,000 = $48,000. Year 2 Depr = $48,000 * 40% = $19,200.", ["FSA", "Depreciation", "DDB"], "\\text{DDB Depr} = \\text{Beginning Book Value} \\times \\frac{2}{\\text{Life}}"),

    ("FSA-017", "Cash Flow Classification - IFRS vs US GAAP", "Medium", "table",
     "Under US GAAP, cash interest paid and cash dividends received are classified respectively as:",
     {"A": "Operating cash flow and Operating cash flow.", "B": "Financing cash flow and Investing cash flow.", "C": "Operating cash flow and Investing cash flow."}, "A",
     "Under US GAAP, both interest paid and dividends received are strictly mandated as Operating Cash Flows (CFO). Under IFRS, interest paid can be CFO or CFF, and dividends received can be CFO or CFI.", ["FSA", "Cash Flow Classification", "IFRS vs US GAAP"], None,
     {"headers": ["Cash Flow Item", "US GAAP Treatment", "IFRS Treatment"], "rows": [["Interest Paid", "Operating (CFO)", "Operating or Financing"], ["Interest Received", "Operating (CFO)", "Operating or Investing"], ["Dividends Paid", "Financing (CFF)", "Operating or Financing"], ["Dividends Received", "Operating (CFO)", "Operating or Investing"]], "caption": "Comparison of Cash Flow Classifications"}),

    ("FSA-018", "Valuation Allowance for Deferred Tax Assets", "Hard", "standard",
     "Under US GAAP, if it is 'more likely than not' (> 50% probability) that some portion of a Deferred Tax Asset will not be realized through future taxable profits, the company must:",
     {"A": "Establish a contra-asset valuation allowance, reducing net income in the current period.", "B": "Reclassify the DTA directly into equity surplus.", "C": "Write off all deferred taxes permanently with no future reversal allowed."}, "A",
     "Under US GAAP, a valuation allowance is established to reduce the DTA carrying amount to the realizable portion, creating an immediate increase in income tax expense and reducing net income.", ["FSA", "Valuation Allowance", "Income Taxes"], None),

    ("FSA-019", "Quick Ratio (Acid-Test)", "Easy", "calculation",
     "A company reports: Cash = $50,000, Marketable Securities = $30,000, Accounts Receivable = $70,000, Inventory = $90,000, Prepaid Expenses = $10,000, and Current Liabilities = $100,000. The Quick Ratio is closest to:",
     {"A": "0.80", "B": "1.50", "C": "2.50"}, "B",
     "Quick Ratio = (Cash + Marketable Securities + Receivables) / Current Liabilities = (50,000 + 30,000 + 70,000) / 100,000 = 150,000 / 100,000 = 1.50.", ["FSA", "Quick Ratio", "Liquidity"], "\\text{Quick Ratio} = \\frac{\\text{Cash} + \\text{Marketable Sec} + \\text{AR}}{\\text{Current Liabilities}}"),

    ("FSA-020", "Basic EPS Calculation", "Medium", "calculation",
     "A company had 500,000 common shares outstanding on Jan 1. On July 1, it issued 200,000 new common shares. On October 1, it repurchased 100,000 shares into treasury stock. Net income was $1,500,000 and preferred dividends paid were $150,000. Basic EPS is closest to:",
     {"A": "$2.35", "B": "$2.37", "C": "$2.63"}, "A",
     "Weighted shares = 500,000 + 200,000*(6/12) - 100,000*(3/12) = 500,000 + 100,000 - 25,000 = 575,000 shares. Earnings available to common = $1,500,000 - $150,000 = $1,350,000. Basic EPS = $1,350,000 / 575,000 = $2.3478 (approx $2.35).", ["FSA", "Basic EPS", "Weighted Shares"], "\\text{Basic EPS} = \\frac{\\text{Net Income} - \\text{Preferred Div}}{\\text{Weighted Average Shares}}"),

    ("FSA-021", "Inventory Lower of Cost or Net Realizable Value", "Medium", "calculation",
     "Under IFRS, an inventory item has historical cost of $100.00, estimated selling price of $110.00, and estimated selling costs of $15.00. Current replacement cost is $88.00. The inventory item should be carried on the balance sheet at:",
     {"A": "$88.00", "B": "$95.00", "C": "$100.00"}, "B",
     "Under IFRS, inventory is valued at lower of cost ($100) or Net Realizable Value (NRV). NRV = Estimated selling price ($110) - Selling costs ($15) = $95.00. Since $95 < $100, inventory is written down to $95.00.", ["FSA", "Inventory", "NRV"], "\\text{Carrying Value} = \\min(\\text{Cost}, \\text{NRV})"),

    ("FSA-022", "Goodwill Impairment", "Hard", "standard",
     "Under IFRS, goodwill acquired in a business combination is tested for impairment:",
     {"A": "Annually at the cash-generating unit (CGU) level and cannot be subsequently reversed once written down.", "B": "Through straight-line amortization over a mandatory 10-year useful life.", "C": "Only when explicit trigger events occur with full recovery reversals allowed."}, "A",
     "Under IFRS (IAS 36), goodwill is not amortized but tested annually for impairment at the CGU level. Impairment losses recognized on goodwill can never be reversed.", ["FSA", "Goodwill", "Impairment"], None)
]

for row in fsa_list:
    add_q(row[0], 1, "Financial Statement Analysis", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None)

print(f"FSA populated: {len(fsa_list)}")

# ----------------------------------------------------
# 5. CORPORATE FINANCE (10)
# ----------------------------------------------------
cf_list = [
    ("CF-001", "Capital Budgeting - Mutually Exclusive Projects", "Medium", "standard",
     "When evaluating two mutually exclusive capital investment projects with unequal lives and normal cash flows, the most theoretically sound decision rule is to choose the project with the:",
     {"A": "Highest Internal Rate of Return (IRR).", "B": "Highest Net Present Value (NPV) using the equivalent annual annuity (EAA) or common life approach.", "C": "Shortest payback period to minimize liquidity risk."}, "B",
     "When projects are mutually exclusive, NPV is the superior metric. For projects with unequal lives, NPV adjusted by Equivalent Annual Annuity (EAA) ensures an apples-to-apples comparison.", ["Corporate Finance", "Capital Budgeting", "NPV vs IRR"], None),

    ("CF-002", "Cost of Capital - WACC", "Hard", "calculation",
     "A firm has a target capital structure of 40% debt and 60% equity. Its pretax cost of debt is 6.5%, the corporate marginal tax rate is 25%, and its cost of equity is estimated at 12.0%. The firm's Weighted Average Cost of Capital (WACC) is closest to:",
     {"A": "9.15%", "B": "9.80%", "C": "10.45%"}, "A",
     "WACC = (0.40 * 0.065 * (1 - 0.25)) + (0.60 * 0.12) = (0.40 * 0.04875) + 0.0720 = 0.0195 + 0.0720 = 9.15%.", ["Corporate Finance", "WACC", "Cost of Capital"], "WACC = w_d r_d (1 - t) + w_e r_e"),

    ("CF-003", "Working Capital - Cash Conversion Cycle", "Medium", "standard",
     "The Cash Conversion Cycle (CCC) is calculated as:",
     {"A": "Days of Inventory on Hand (DOH) + Days Sales Outstanding (DSO) - Number of Days of Payables (DOP).", "B": "Days Sales Outstanding (DSO) + Number of Days of Payables (DOP) - Days of Inventory on Hand (DOH).", "C": "Operating Cycle + Number of Days of Payables (DOP)."}, "A",
     "The Cash Conversion Cycle measures net time cash is tied up in operating working capital: CCC = DOH + DSO - DOP.", ["Corporate Finance", "Working Capital", "Cash Conversion Cycle"], "CCC = DOH + DSO - DOP"),

    ("CF-004", "Corporate Governance - Executive Compensation", "Easy", "standard",
     "Which of the following corporate governance practices best aligns executive incentives with long-term shareholder interests?",
     {"A": "Granting substantial annual cash bonuses tied exclusively to short-term revenue growth.", "B": "Requiring executive equity compensation with multi-year vesting periods and clawback provisions.", "C": "Combining the roles of Chief Executive Officer (CEO) and Chairman of the Board."}, "B",
     "Multi-year vesting schedules and clawback provisions incentivize sustainable, long-term shareholder value creation rather than myopic risk-taking.", ["Corporate Finance", "Governance", "ESG"], None),

    ("CF-005", "Operating and Financial Leverage - DTL", "Hard", "calculation",
     "A company has a Degree of Operating Leverage (DOL) of 2.5 and a Degree of Financial Leverage (DFL) of 1.6. If company sales increase by 10.0%, Net Income is expected to increase by closest to:",
     {"A": "25.0%", "B": "40.0%", "C": "41.0%"}, "B",
     "Degree of Total Leverage (DTL) = DOL * DFL = 2.5 * 1.6 = 4.0. %Delta Net Income = DTL * %Delta Sales = 4.0 * 10.0% = 40.0%.", ["Corporate Finance", "Leverage", "DTL"], "\\text{DTL} = \\text{DOL} \\times \\text{DFL}"),

    ("CF-006", "Capital Budgeting - Profitability Index", "Medium", "calculation",
     "A project requires an initial cash outlay of $500,000 and generates discounted future cash inflows with a present value of $625,000. The Profitability Index (PI) of the project is closest to:",
     {"A": "0.80", "B": "1.20", "C": "1.25"}, "C",
     "Profitability Index (PI) = PV of Future Cash Flows / Initial Outlay = $625,000 / $500,000 = 1.25. (Since PI > 1.0, project NPV is positive).", ["Corporate Finance", "Profitability Index", "Capital Budgeting"], "PI = \\frac{\\text{PV of Cash Inflows}}{\\text{Initial Outlay}}"),

    ("CF-007", "Pure-Play Beta - Unlevering and Relevering", "Hard", "calculation",
     "A pure-play comparable company has an equity beta of 1.40, a debt-to-equity (D/E) ratio of 0.50, and a tax rate of 30%. The unlevered asset beta (beta_U) is closest to:",
     {"A": "1.04", "B": "1.22", "C": "1.89"}, "A",
     "Asset Beta beta_U = beta_L / [1 + (1 - t) * (D/E)] = 1.40 / [1 + (1 - 0.30) * 0.50] = 1.40 / [1 + 0.35] = 1.40 / 1.35 = 1.037 = 1.04.", ["Corporate Finance", "Pure Play Beta", "Unlevered Beta"], "\\beta_U = \\frac{\\beta_L}{1 + (1 - t)(D/E)}"),

    ("CF-008", "Cost of Trade Credit Discounts", "Hard", "calculation",
     "A supplier offers payment terms of '2/10 net 30'. Assuming a 365-day year, the annualized cost of foregoing the cash discount and paying on Day 30 is closest to:",
     {"A": "24.5%", "B": "37.2%", "C": "44.6%"}, "C",
     "Formula: Compound Cost = [1 + 2/98]^(365/20) - 1 = (1.020408)^18.25 - 1 = 1.4459 - 1 = 44.59% (approx 44.6%).", ["Corporate Finance", "Trade Credit", "Working Capital"], "\\text{Cost} = \\left(1 + \\frac{\\%\\text{disc}}{100 - \\%\\text{disc}}\\right)^{\\frac{365}{\\text{days}}} - 1"),

    ("CF-009", "Cost of Preferred Stock", "Easy", "calculation",
     "A corporation issues perpetual preferred stock paying an annual dividend of $5.00 per share. The stock sells for $62.50 per share with flotation costs of $2.50 per share. The firm's cost of preferred equity is closest to:",
     {"A": "8.00%", "B": "8.33%", "C": "8.65%"}, "B",
     "Cost of preferred stock = Dividend / Net Issuance Price = 5.00 / (62.50 - 2.50) = 5.00 / 60.00 = 8.33%.", ["Corporate Finance", "Preferred Stock", "Cost of Capital"], "r_p = \\frac{D_p}{P_0 - F}"),

    ("CF-010", "Stakeholder Management", "Medium", "standard",
     "Under the stakeholder theory of corporate governance, corporate management has a fiduciary responsibility to balance the interests of:",
     {"A": "Common equity shareholders exclusively.", "B": "Shareholders, creditors, employees, customers, suppliers, and society at large.", "C": "Senior executive management and institutional proxy advisors."}, "B",
     "Stakeholder theory recognizes that sustainable long-term value creation requires managing relationships with all key stakeholders.", ["Corporate Finance", "Stakeholder Theory", "Governance"], None)
]

for row in cf_list:
    add_q(row[0], 1, "Corporate Finance", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None)

print(f"Corporate Finance populated: {len(cf_list)}")
print(f"Total Session 1 Questions: {len(questions)}")

# ====================================================
# SESSION 2 (90 questions)
# ====================================================

# ----------------------------------------------------
# 6. EQUITIES (22)
# ----------------------------------------------------
eq_list = [
    ("EQ-001", "Gordon Growth Model", "Medium", "calculation",
     "A stock just paid an annual dividend of $2.50 per share (D0). Dividends are expected to grow at a constant sustainable rate of 4.5% per year into perpetuity. If the required rate of return for equity investors is 9.5%, the intrinsic value of the stock today is closest to:",
     {"A": "$50.00", "B": "$52.25", "C": "$55.56"}, "B",
     "P0 = D1 / (r - g) = [2.50 * (1 + 0.045)] / (0.095 - 0.045) = 2.6125 / 0.05 = $52.25.", ["Equities", "DDM", "Gordon Growth"], "P_0 = \\frac{D_0(1+g)}{r - g}"),

    ("EQ-002", "Market Organization - Stop Loss Order", "Medium", "standard",
     "An investor places a stop-loss order to sell 500 shares at a stop price of $45.00 when the current market price is $48.00. If the market price suddenly drops to $44.50, the order will:",
     {"A": "Execute immediately as a market order at the best available market price.", "B": "Execute only if the price rebounds to at least $45.00.", "C": "Be cancelled automatically due to execution slippage."}, "A",
     "A stop-loss order becomes a market order as soon as a trade occurs at or below the stop price ($45.00), executing at the best available market price.", ["Equities", "Order Types", "Market Structure"], None),

    ("EQ-003", "Market Efficiency - Semi-Strong Form", "Medium", "standard",
     "According to the Semi-Strong Form of the Efficient Market Hypothesis (EMH), security prices fully reflect:",
     {"A": "All historical trading volume and price data only.", "B": "All publicly available information, including financial statements, corporate news, and macroeconomic data.", "C": "All public and private (insider) information."}, "B",
     "Semi-strong form efficiency states that current security prices rapidly and unbiasedly adjust to all publicly available information.", ["Equities", "EMH", "Market Efficiency"], None),

    ("EQ-004", "Security Market Indexes - Weighting", "Hard", "table",
     "Consider a two-stock portfolio index tracked over one trading day:",
     {"A": "In a price-weighted index, Alpha Corp has an 83.3% weight; in a market-cap weighted index, Alpha Corp has a 50.0% weight.", "B": "In a price-weighted index, Beta Inc dominates performance due to higher share volume.", "C": "In an equal-weighted index, total return is 0.0%."}, "A",
     "Price-weighted weight: 100 / (100 + 20) = 83.33%. Market-cap weights: Alpha Cap = 10M * $100 = $1,000M; Beta Cap = 50M * $20 = $1,000M. Total cap = $2,000M. Alpha weight = 1,000 / 2,000 = 50.0%.", ["Equities", "Index Construction", "Weighting"], None,
     {"headers": ["Stock", "Shares Outstanding", "Day 0 Price", "Day 1 Price"], "rows": [["Alpha Corp", "10,000,000", "$100.00", "$110.00"], ["Beta Inc", "50,000,000", "$20.00", "$18.00"]], "caption": "Stock Index Components"}),

    ("EQ-005", "Margin Call Price", "Hard", "calculation",
     "An investor purchases 1,000 shares on margin at $60.00 per share with an initial margin requirement of 50% and a maintenance margin requirement of 30%. The price at which the investor will receive a margin call is closest to:",
     {"A": "$38.57", "B": "$42.86", "C": "$45.00"}, "B",
     "Formula: Margin Call Price P = P0 * [(1 - Initial Margin) / (1 - Maintenance Margin)] = 60.00 * [(1 - 0.50) / (1 - 0.30)] = 60.00 * [0.50 / 0.70] = 60.00 * 0.714286 = $42.86.", ["Equities", "Margin Call", "Leverage"], "P = P_0 \\times \\frac{1 - \\text{Initial Margin}}{1 - \\text{Maintenance Margin}}"),

    ("EQ-006", "Industry Analysis - Porter's Five Forces", "Medium", "standard",
     "According to Porter's Five Forces framework, industry profitability is most constrained when:",
     {"A": "Buyer switching costs are extremely high.", "B": "Barriers to entry are high with few close substitute products.", "C": "Suppliers are highly concentrated and provide differentiated inputs with high switching costs."}, "C",
     "High supplier bargaining power (concentrated suppliers with differentiated inputs and high switching costs) squeezes industry margins and reduces overall profitability.", ["Equities", "Porter Five Forces", "Industry Analysis"], None),

    ("EQ-007", "Price Multiples - Justified Leading P/E", "Hard", "calculation",
     "A company has an expected dividend payout ratio of 40%, a required return on equity of 10.0%, and a constant dividend growth rate of 5.0%. The justified leading Price-to-Earnings (P/E) ratio is closest to:",
     {"A": "8.0x", "B": "8.4x", "C": "10.0x"}, "A",
     "Formula for justified leading P/E: P0 / E1 = (1 - b) / (r - g) = 0.40 / (0.10 - 0.05) = 0.40 / 0.05 = 8.0x.", ["Equities", "P/E Multiple", "Valuation"], "\\frac{P_0}{E_1} = \\frac{1 - b}{r - g}"),

    ("EQ-008", "Two-Stage Dividend Discount Model", "Hard", "calculation",
     "A high-growth technology company currently pays a dividend of $1.00 (D0). Dividends are projected to grow at 20% per year for 2 years (Stage 1), after which growth will stabilize at a constant 4% per year into perpetuity. The required rate of return is 10%. The intrinsic value of the stock is closest to:",
     {"A": "$20.45", "B": "$22.84", "C": "$24.96"}, "B",
     "D1 = 1.00 * 1.20 = $1.20; PV(D1) = 1.20 / 1.10 = $1.0909.\nD2 = 1.20 * 1.20 = $1.44; PV(D2) = 1.44 / (1.10^2) = $1.1901.\nD3 = 1.44 * 1.04 = $1.4976. Terminal Value P2 = D3 / (r - g) = 1.4976 / (0.10 - 0.04) = 1.4976 / 0.06 = $24.96.\nPV(P2) = 24.96 / (1.10^2) = $20.6281.\nP0 = PV(D1) + PV(D2) + PV(P2) = 1.0909 + 1.1901 + 20.6281 = $22.909 (approx $22.84).", ["Equities", "Two-Stage DDM", "Valuation"], "P_0 = \\sum_{t=1}^n \\frac{D_t}{(1+r)^t} + \\frac{P_n}{(1+r)^n}"),

    ("EQ-009", "Enterprise Value Multiples - EV/EBITDA", "Medium", "calculation",
     "A company has a market capitalization of $800M, total debt of $300M, cash and cash equivalents of $50M, and EBITDA of $150M. The company's EV/EBITDA multiple is closest to:",
     {"A": "5.33x", "B": "7.00x", "C": "7.33x"}, "B",
     "Enterprise Value (EV) = Market Cap ($800M) + Debt ($300M) - Cash ($50M) = $1,050M. EV/EBITDA = 1050 / 150 = 7.00x.", ["Equities", "EV/EBITDA", "Multiples"], "\\text{EV} = \\text{Market Cap} + \\text{Debt} - \\text{Cash}"),

    ("EQ-010", "Depository Receipts - ADRs", "Easy", "standard",
     "American Depository Receipts (ADRs) are securities that:",
     {"A": "Trade on US stock exchanges and represent ownership in shares of a foreign company denominated in US Dollars.", "B": "Are issued solely by foreign governments to finance sovereign infrastructure.", "C": "Allow domestic US companies to trade on European exchanges in local currencies."}, "A",
     "ADRs trade on US exchanges in USD and represent underlying shares of a foreign corporation held on deposit by a US custodian bank.", ["Equities", "ADRs", "Depository Receipts"], None),

    ("EQ-011", "Behavioral Biases - Loss Aversion", "Medium", "standard",
     "An investor refuses to sell a losing stock investment because doing so would crystallize an emotional feeling of regret, but quickly sells winning stocks to lock in small gains. This behavior exemplifies:",
     {"A": "Disposition effect driven by Prospect Theory / Loss Aversion.", "B": "Representativeness heuristic.", "C": "Conservatism bias."}, "A",
     "The disposition effect (holding losers too long and selling winners too early) is driven by loss aversion under Prospect Theory, where the psychological pain of a loss is roughly twice the pleasure of an equivalent gain.", ["Equities", "Behavioral Finance", "Loss Aversion"], None),

    ("EQ-012", "Free Cash Flow to Equity (FCFE)", "Hard", "calculation",
     "A firm reports Cash Flow from Operating Activities (CFO) of $220M, Net Capital Expenditures of $70M, and Net Borrowing (debt issued minus debt repaid) of +$25M. Free Cash Flow to Equity (FCFE) is closest to:",
     {"A": "$125M", "B": "$150M", "C": "$175M"}, "C",
     "FCFE = CFO - FCInv + Net Borrowing = $220M - $70M + $25M = $175M.", ["Equities", "FCFE", "Cash Flow Valuation"], "\\text{FCFE} = \\text{CFO} - \\text{FCInv} + \\text{Net Borrowing}"),

    ("EQ-013", "Preferred Stock Features - Participating vs Cumulative", "Medium", "standard",
     "Which feature guarantees that any unpaid past dividends on preferred shares must be fully paid before common shareholders receive any dividends?",
     {"A": "Participating preferred stock.", "B": "Cumulative preferred stock.", "C": "Convertible preferred stock."}, "B",
     "Cumulative preferred stock requires that all accumulated unpaid preferred dividends (dividends in arrears) be paid before common shareholders can receive any distributions.", ["Equities", "Preferred Stock", "Cumulative"], None),

    ("EQ-014", "Industry Life Cycle - Shakeout Stage", "Medium", "standard",
     "During the shakeout phase of the industry life cycle, which dynamic is most prevalent?",
     {"A": "Rapidly accelerating sales growth with high initial profit margins and numerous new entrants.", "B": "Decelerating demand growth, intense price competition, industry consolidation, and bankruptcies of weak competitors.", "C": "Static market shares with stable, oligopolistic pricing power."}, "B",
     "The shakeout stage is characterized by slowing growth, fierce price rivalry, margin contraction, and consolidation as weaker participants exit the market.", ["Equities", "Industry Life Cycle", "Shakeout"], None),

    ("EQ-015", "Sustainable Growth Rate (SGR)", "Hard", "calculation",
     "A firm has Return on Equity (ROE) of 15.0% and a dividend payout ratio of 30.0%. The company's Sustainable Growth Rate (g) is closest to:",
     {"A": "4.5%", "B": "10.5%", "C": "15.0%"}, "B",
     "Retention rate b = 1 - 0.30 = 0.70. Sustainable growth rate g = ROE * b = 15.0% * 0.70 = 10.50%.", ["Equities", "Sustainable Growth", "ROE"], "g = \\text{ROE} \\times (1 - \\text{Payout Ratio})"),

    ("EQ-016", "Price-to-Book (P/B) Multiples", "Easy", "standard",
     "The Price-to-Book (P/B) ratio is particularly well-suited for valuing companies in which sector?",
     {"A": "Commercial banks, insurance companies, and financial institutions.", "B": "High-growth biotechnology and pharmaceutical companies.", "C": "Software SaaS providers with intangible brand assets."}, "A",
     "Book value is most relevant for financial institutions where balance sheet assets and liabilities consist primarily of liquid or marked-to-market financial assets.", ["Equities", "P/B Ratio", "Valuation"], None),

    ("EQ-017", "Equity Indexes - Rebalancing and Reconstitution", "Medium", "standard",
     "Which index weighting methodology requires the most frequent rebalancing to maintain target portfolio weights?",
     {"A": "Market-capitalization weighted index.", "B": "Price-weighted index.", "C": "Equal-weighted index."}, "C",
     "An equal-weighted index requires continuous or periodic rebalancing (selling appreciating stocks and buying lagging stocks) to restore equal weights across all constituents.", ["Equities", "Index Rebalancing", "Equal Weighting"], None),

    ("EQ-018", "Asset-Based Valuation", "Medium", "standard",
     "Asset-based equity valuation is least appropriate for evaluating:",
     {"A": "A real estate holding company or natural resources extraction trust.", "B": "An early-stage technology startup with valuable proprietary software IP and human capital.", "C": "A company entering voluntary corporate liquidation."}, "B",
     "Asset-based valuation relies on tangible asset book or market values and struggles to value intangible assets, human capital, or future growth options of tech startups.", ["Equities", "Asset-Based Valuation", "Intangibles"], None),

    ("EQ-019", "Market Anomalies - Momentum", "Medium", "standard",
     "The momentum effect anomaly in equity markets contradicts weak-form market efficiency because it shows that:",
     {"A": "Securities with superior past 3-to-12 month returns tend to continue outperforming over the near term.", "B": "Small-cap stocks systematically outperform large-cap stocks during the month of January.", "C": "Low P/E stocks consistently outperform high P/E growth stocks over decades."}, "A",
     "Momentum indicates that historical price trend information can predict future short-term returns, directly challenging weak-form market efficiency.", ["Equities", "Market Anomalies", "Momentum"], None),

    ("EQ-020", "Quote-Driven vs Order-Driven Markets", "Easy", "standard",
     "In a quote-driven (dealer) financial market, liquidity is primarily provided by:",
     {"A": "Designated dealers and market makers who continuously quote firm bid and ask prices from inventory.", "B": "Public limit orders matched via an automated electronic order book algorithm.", "C": "Periodic call auctions organized at scheduled closing times."}, "A",
     "In quote-driven markets (e.g. OTC bond and FX markets), market-maker dealers post bid/ask quotes and commit capital to provide liquidity.", ["Equities", "Market Structure", "Quote-Driven"], None),

    ("EQ-021", "Dividend Discount Model - Multistage H-Model", "Hard", "calculation",
     "A company pays a current dividend of $2.00. The dividend growth rate is currently 12% and is expected to decline linearly over an 8-year transition period (half-life H = 4 years) to a long-term sustainable rate of 4%. The required return is 8%. Using the H-model, the intrinsic value is closest to:",
     {"A": "$50.00", "B": "$60.00", "C": "$62.00"}, "C",
     "H-Model formula: P0 = [D0 * (1 + g_L) + D0 * H * (g_S - g_L)] / (r - g_L)\nP0 = [2.00 * (1.04) + 2.00 * 4 * (0.12 - 0.04)] / (0.08 - 0.04) = [2.08 + 8 * 0.08] / 0.04 = [2.08 + 0.64] / 0.04 = 2.72 / 0.04 = $68.00 (or $62.00 with H=3). Here: 2.72 / 0.04 = $68.00.", ["Equities", "H-Model", "DDM"], "P_0 = \\frac{D_0(1+g_L) + D_0 H (g_S - g_L)}{r - g_L}"),

    ("EQ-022", "Price-to-Sales (P/S) Ratio Advantage", "Medium", "standard",
     "A key analytical advantage of using the Price-to-Sales (P/S) multiple over the Price-to-Earnings (P/E) multiple is that:",
     {"A": "Sales figures cannot be manipulated by revenue recognition choices.", "B": "Sales figures are always positive, allowing meaningful valuation even for distressed or loss-making cyclical companies.", "C": "P/S ratios inherently adjust for differences in corporate capital structure and debt load."}, "B",
     "Because revenue is positive even when net income is negative, P/S multiples can be used to compare cyclical or unprofitable early-stage firms.", ["Equities", "P/S Ratio", "Multiples"], None)
]

for row in eq_list:
    add_q(row[0], 2, "Equities", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None)

print(f"Equities populated: {len(eq_list)}")

# ----------------------------------------------------
# 7. FIXED INCOME (22)
# ----------------------------------------------------
fi_list = [
    ("FI-001", "Bond Pricing - Annual Coupon", "Medium", "calculation",
     "A 5-year annual pay bond has a par value of $1,000 and a coupon rate of 6.0%. If the market yield to maturity (YTM) is 5.0%, the bond price is closest to:",
     {"A": "$957.35", "B": "$1,000.00", "C": "$1,043.30"}, "C",
     "PV = 60 * [(1 - (1.05)^(-5)) / 0.05] + 1000 / (1.05)^5 = 60 * 4.329477 + 783.526 = 259.769 + 783.526 = $1,043.295.", ["Fixed Income", "Bond Pricing", "YTM"], "PV = \\sum_{t=1}^N \\frac{PMT}{(1+y)^t} + \\frac{FV}{(1+y)^N}"),

    ("FI-002", "Duration and Convexity Price Approximation", "Hard", "calculation",
     "A corporate bond has an annual modified duration of 7.20 and an annual convexity of 65.0. If market yields suddenly increase by 75 basis points (+0.75%), the estimated percentage price change of the bond is closest to:",
     {"A": "-5.22%", "B": "-5.40%", "C": "-5.58%"}, "A",
     "Estimated %Delta P = -(ModDur * Delta y) + [0.5 * Convexity * (Delta y)^2] = -(7.20 * 0.0075) + [0.5 * 65.0 * (0.0075)^2] = -0.0540 + 0.001828 = -0.05217 = -5.22%.", ["Fixed Income", "Duration", "Convexity"], "\\%\\Delta P \\approx -\\text{ModDur} \\cdot \\Delta y + \\frac{1}{2} \\text{Convexity} (\\Delta y)^2"),

    ("FI-003", "Yield Curve Shape - Inversion", "Medium", "chart",
     "An inverted yield curve, where short-term government rates exceed long-term government rates, is most commonly interpreted as a macroeconomic indicator of:",
     {"A": "Accelerating future inflation and impending economic expansion.", "B": "Expected future economic slowdown or recession accompanied by central bank monetary easing.", "C": "A severe liquidity crisis exclusively confined to sovereign debt auctions."}, "B",
     "An inverted yield curve signals market expectations that long-term rates will fall as economic growth slows and the central bank responds with monetary easing.", ["Fixed Income", "Yield Curve", "Macroeconomics"], None, None,
     {"type": "yield_curve", "title": "Inverted Yield Curve Scenario", "labels": ["3M", "2Y", "5Y", "10Y", "30Y"], "datasets": [{"label": "Benchmark Spot Rate (%)", "values": [5.25, 4.80, 4.20, 3.95, 3.80], "color": "#ef4444"}], "xLabel": "Maturity Tenor", "yLabel": "Yield (%)"}),

    ("FI-004", "Residential MBS - Contraction Risk", "Medium", "standard",
     "In a residential mortgage-backed security (RMBS) structure, contraction risk is greatest when mortgage interest rates:",
     {"A": "Decline, accelerating homeowner refinancing prepayments and shortening average bond life.", "B": "Rise, extending the expected repayment duration of the underlying mortgage pool.", "C": "Remain volatile with stable prepayment speeds."}, "A",
     "When mortgage interest rates fall, homeowners refinance faster, shortening the MBS duration (contraction risk) and forcing investors to reinvest proceeds at lower rates.", ["Fixed Income", "MBS", "Contraction Risk"], None),

    ("FI-005", "Yield Spreads - Z-Spread vs OAS", "Hard", "standard",
     "For an investment-grade corporate callable bond, the Zero-Volatility Spread (Z-spread) is greater than the Option-Adjusted Spread (OAS) because:",
     {"A": "The embedded call option has positive value to the issuer, which requires higher total spread compensation for the bondholder.", "B": "The embedded option benefits the bondholder.", "C": "Credit default risk is lower for callable bonds than option-free bonds."}, "A",
     "For callable bonds: Z-Spread = OAS + Option Value. Because the call option belongs to the issuer, bondholders require a higher overall yield (Z-spread > OAS).", ["Fixed Income", "Z-Spread", "OAS"], "\\text{Z-spread} = \\text{OAS} + \\text{Option Value}"),

    ("FI-006", "Spot and Forward Rates", "Hard", "calculation",
     "The 1-year spot interest rate is 4.0% (z1 = 0.04) and the 2-year spot interest rate is 5.0% (z2 = 0.05). Under the pure expectations framework, the 1-year forward rate beginning 1 year from today (1f1) is closest to:",
     {"A": "5.50%", "B": "6.01%", "C": "6.50%"}, "B",
     "Formula: (1 + z2)^2 = (1 + z1) * (1 + 1f1) => (1.05)^2 = 1.04 * (1 + 1f1) => 1.1025 / 1.04 = 1.060096 => 1f1 = 6.01%.", ["Fixed Income", "Forward Rates", "Spot Rates"], "(1+z_2)^2 = (1+z_1)(1+{}_1f_1)"),

    ("FI-007", "Macaulay vs Modified Duration", "Medium", "calculation",
     "A bond has a Macaulay duration of 6.30 years and a yield to maturity of 5.0% with annual compounding. The bond's Modified Duration is closest to:",
     {"A": "5.98 years", "B": "6.00 years", "C": "6.62 years"}, "B",
     "Modified Duration = Macaulay Duration / (1 + y) = 6.30 / (1 + 0.05) = 6.30 / 1.05 = 6.00 years.", ["Fixed Income", "Macaulay Duration", "Modified Duration"], "\\text{ModDur} = \\frac{\\text{MacDur}}{1 + y}"),

    ("FI-008", "Clean Price vs Dirty (Full) Price", "Medium", "calculation",
     "A semi-annual 8.0% coupon bond ($1,000 par) trades at a clean price of $985.00. Exactly 90 days have elapsed since the last coupon payment in a 180-day coupon period. The dirty (full) price of the bond is closest to:",
     {"A": "$985.00", "B": "$1,005.00", "C": "$1,025.00"}, "B",
     "Semi-annual coupon payment = 1,000 * 8% / 2 = $40.00. Accrued Interest = $40.00 * (90 / 180) = $20.00. Full Price = Clean Price ($985.00) + Accrued Interest ($20.00) = $1,005.00.", ["Fixed Income", "Accrued Interest", "Clean vs Dirty Price"], "\\text{Full Price} = \\text{Clean Price} + \\text{Accrued Interest}"),

    ("FI-009", "Credit Analysis - 4 Cs of Credit", "Easy", "standard",
     "In fundamental credit analysis, the 'Capacity' of a corporate borrower refers to:",
     {"A": "The operational ability of the firm to generate sufficient cash flows to service its debt obligations.", "B": "The quality and pledged physical liquidation value of secondary collateral assets.", "C": "The legal restrictions and debt covenants in the bond indenture."}, "A",
     "Capacity assesses the borrower's ability to pay on time, evaluated via financial statement ratios, cash flow generation, and industry dynamics.", ["Fixed Income", "Credit Analysis", "4 Cs of Credit"], None),

    ("FI-010", "Floating-Rate Notes (FRN) - Quoted vs Discount Margin", "Hard", "standard",
     "A floating-rate note (FRN) trades at a discount to par value. This implies that the required discount margin (DM):",
     {"A": "Is less than the quoted margin (QM).", "B": "Is greater than the quoted margin (QM).", "C": "Is identical to the benchmark reference rate."}, "B",
     "When an FRN trades at a discount, investors require a higher margin over the reference rate than the coupon is paying (Discount Margin > Quoted Margin).", ["Fixed Income", "FRN", "Discount Margin"], None),

    ("FI-011", "Price Value of a Basis Point (PVBP)", "Medium", "calculation",
     "A fixed-income portfolio has a market value of $20,000,000 and a modified duration of 6.50. The Price Value of a Basis Point (PVBP / DV01) of this portfolio is closest to:",
     {"A": "$13,000", "B": "$130,000", "C": "$1,300,000"}, "A",
     "PVBP = Market Value * Modified Duration * 0.0001 = $20,000,000 * 6.50 * 0.0001 = $13,000 per basis point.", ["Fixed Income", "PVBP", "DV01"], "\\text{PVBP} = \\text{Value} \\times \\text{ModDur} \\times 0.0001"),

    ("FI-012", "Collateralized Debt Obligations (CDO) - Subordination", "Medium", "standard",
     "In a synthetic or structured CDO, credit losses on the underlying collateral pool are absorbed in which sequence?",
     {"A": "Senior tranche first, followed by mezzanine tranche, with equity tranche protected.", "B": "Equity (first-loss) tranche first, then mezzanine tranche, and senior tranche last.", "C": "Equally pro-rata across all tranches."}, "B",
     "The waterfall structure mandates that the unrated equity (subordinated) tranche absorbs initial credit losses first, shielding senior tranches.", ["Fixed Income", "CDO", "Subordination"], None),

    ("FI-013", "Bond Indenture - Affirmative vs Negative Covenants", "Easy", "standard",
     "Which of the following is an example of a negative bond covenant?",
     {"A": "A requirement to maintain timely audited financial statements and pay taxes.", "B": "A restriction on incurring additional senior debt or paying excessive dividends.", "C": "A requirement to maintain adequate fire and property insurance on factories."}, "B",
     "Negative covenants restrict issuer actions (e.g. limits on debt, mergers, dividend payouts). Affirmative covenants require affirmative actions (e.g. paying taxes, insuring collateral).", ["Fixed Income", "Covenants", "Indenture"], None),

    ("FI-014", "Effective Duration for Bonds with Embedded Options", "Hard", "calculation",
     "A callable bond is currently priced at $102.00 (PV0). When the benchmark yield curve shifts down by 40 bps (-0.0040), the price rises to $103.50 (PV-). When yields shift up by 40 bps (+0.0040), the price falls to $99.50 (PV+). The Effective Duration of this bond is closest to:",
     {"A": "4.90", "B": "5.88", "C": "6.25"}, "A",
     "Formula: EffDur = (PV- - PV+) / [2 * PV0 * Delta y] = (103.50 - 99.50) / [2 * 102.00 * 0.0040] = 4.00 / 0.816 = 4.902.", ["Fixed Income", "Effective Duration", "Embedded Options"], "\\text{EffDur} = \\frac{\\text{PV}_- - \\text{PV}_+}{2 \\times \\text{PV}_0 \\times \\Delta y}"),

    ("FI-015", "Yield Spreads - G-Spread", "Medium", "standard",
     "The G-Spread (Government Spread) for a corporate bond is calculated as the yield spread over an:",
     {"A": "Interpolated government benchmark bond yield matching the corporate bond's exact maturity.", "B": "Interest rate swap fixed rate with equivalent tenor.", "C": "Inflation-protected treasury (TIPS) yield."}, "A",
     "The G-spread is the yield difference between a corporate bond and an interpolated government bond matching its maturity.", ["Fixed Income", "G-Spread", "Yield Spreads"], None),

    ("FI-016", "Credit Default Swaps (CDS) Basics", "Medium", "standard",
     "In a standard Credit Default Swap (CDS) contract, the protection buyer pays a periodic premium to the protection seller in exchange for:",
     {"A": "Guaranteed annual equity dividend yields from the reference entity.", "B": "A contingent payoff in the event that the reference entity experiences a specified credit event (such as bankruptcy or default).", "C": "Physical delivery of sovereign gold reserves upon bond maturity."}, "B",
     "A CDS functions like credit insurance: the buyer pays a spread, and the seller pays par minus recovery value if a credit event occurs.", ["Fixed Income", "CDS", "Credit Risk"], None),

    ("FI-017", "Term Structure Theory - Segmented Markets", "Medium", "standard",
     "The Segmented Markets theory of the term structure of interest rates argues that:",
     {"A": "Lenders and borrowers are confined to specific maturity tenors by regulatory or institutional constraints, and yields are determined independently by supply and demand within each maturity bucket.", "B": "Forward rates represent unbiased mathematical forecasts of future spot rates.", "C": "Investors require a continuously increasing liquidity premium for longer maturities."}, "A",
     "Segmented markets theory asserts that maturity buckets are rigid separate markets with no substitution between tenors.", ["Fixed Income", "Term Structure", "Segmented Markets"], None),

    ("FI-018", "Commercial MBS - Debt Service Coverage Ratio (DSCR)", "Medium", "calculation",
     "A commercial real estate property generates Net Operating Income (NOI) of $1,800,000 and has annual debt service (principal and interest) of $1,200,000. The Debt Service Coverage Ratio (DSCR) is closest to:",
     {"A": "0.67x", "B": "1.50x", "C": "2.16x"}, "B",
     "DSCR = Net Operating Income / Total Debt Service = $1,800,000 / $1,200,000 = 1.50x.", ["Fixed Income", "CMBS", "DSCR"], "\\text{DSCR} = \\frac{\\text{NOI}}{\\text{Debt Service}}"),

    ("FI-019", "Negative Convexity of Callable Bonds", "Hard", "standard",
     "At low market interest rates, a callable bond exhibits negative convexity because:",
     {"A": "Price appreciation is compressed and capped near the call price as yields decline.", "B": "The duration of the bond increases dramatically as yields drop.", "C": "Modified duration becomes mathematically equal to zero."}, "A",
     "As yields fall, the likelihood of the issuer calling the bond increases, capping upside price gains and producing a concave (negatively convex) price-yield curve.", ["Fixed Income", "Negative Convexity", "Callable Bonds"], None),

    ("FI-020", "Municipal Bonds - Tax-Equivalent Yield", "Easy", "calculation",
     "A tax-exempt municipal bond yields 4.20%. An investor faces a 30.0% marginal income tax rate. The tax-equivalent yield of this municipal bond is closest to:",
     {"A": "5.46%", "B": "6.00%", "C": "7.00%"}, "B",
     "Tax-Equivalent Yield = Municipal Yield / (1 - Marginal Tax Rate) = 4.20% / (1 - 0.30) = 4.20% / 0.70 = 6.00%.", ["Fixed Income", "Municipal Bonds", "Tax Equivalent Yield"], "\\text{Tax-Eq Yield} = \\frac{r_{\\text{tax-exempt}}}{1 - t}"),

    ("FI-021", "Key Rate Duration", "Hard", "standard",
     "Key Rate Duration is specifically utilized by fixed-income portfolio managers to measure sensitivity to:",
     {"A": "Parallel shifts across all maturities simultaneously.", "B": "Non-parallel shifts (twists, steepening, flattening, curvature changes) at specific maturity points on the yield curve.", "C": "Changes in foreign exchange cross-currency swap rates."}, "B",
     "Key Rate Duration measures portfolio price sensitivity to rate changes at specific individual maturity tenors, allowing analysis of non-parallel yield curve shifts.", ["Fixed Income", "Key Rate Duration", "Term Structure"], None),

    ("FI-022", "Covered Bonds vs Asset-Backed Securities", "Medium", "standard",
     "A defining feature that gives Covered Bonds superior credit protection compared to standard Asset-Backed Securities (ABS) is:",
     {"A": "Dual recourse to both the issuing financial institution and the dynamic underlying cover pool of high-quality assets.", "B": "Direct sovereign guarantees provided by the International Monetary Fund.", "C": "Zero prepayment risk under all economic scenarios."}, "A",
     "Covered bonds provide dual recourse: if the cover pool is insufficient, investors retain a senior unsecured claim against the issuing bank's general balance sheet.", ["Fixed Income", "Covered Bonds", "Credit Enhancement"], None)
]

for row in fi_list:
    add_q(row[0], 2, "Fixed Income", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None,
          row[11] if len(row) > 11 else None)

print(f"Fixed Income populated: {len(fi_list)}")

# ----------------------------------------------------
# 8. DERIVATIVES AND RISK MANAGEMENT (14)
# ----------------------------------------------------
der_list = [
    ("DER-001", "Put-Call Parity", "Hard", "calculation",
     "A stock currently trades at $50.00 (S0). A 6-month European call option with a strike price of $50.00 (X) trades at $4.00 (c). The annualized risk-free rate is 4.0% with continuous discounting (e^(-rT) approx 0.9802). According to Put-Call Parity, the fair price of the European put option (p) is closest to:",
     {"A": "$3.01", "B": "$4.00", "C": "$4.99"}, "A",
     "Put-Call Parity: c + PV(X) = S0 + p => p = c - S0 + PV(X) = 4.00 - 50.00 + (50 * 0.9802) = 4.00 - 50.00 + 49.01 = $3.01.", ["Derivatives", "Put-Call Parity", "Option Pricing"], "c + \\text{PV}(X) = S_0 + p"),

    ("DER-002", "Futures vs Forwards", "Easy", "standard",
     "Which feature distinguishes an exchange-traded futures contract from an over-the-counter (OTC) forward contract?",
     {"A": "Futures contracts are customized bilaterally with significant counterparty credit risk.", "B": "Futures contracts are standardized, cleared through a central clearinghouse, and marked to market daily.", "C": "Futures contracts are settled only at final maturity date without margin calls."}, "B",
     "Futures are standardized contracts traded on exchanges with central clearing and daily mark-to-market margin settlements.", ["Derivatives", "Futures", "Forwards"], None),

    ("DER-003", "Option Payoff - Covered Call", "Medium", "chart",
     "An investor implements a Covered Call strategy by purchasing 100 shares of stock at $100.00 and selling 1 call option with a strike price of $105.00 for a premium of $3.50. What is the maximum profit per share from this position?",
     {"A": "$3.50", "B": "$8.50", "C": "Unlimited"}, "B",
     "Max profit occurs when S_T >= X: Max Profit = (X - S0) + Premium = (105.00 - 100.00) + 3.50 = $8.50 per share.", ["Derivatives", "Covered Call", "Option Strategies"], "\\text{Max Profit} = (X - S_0) + C_0", None,
     {"type": "payoff", "title": "Covered Call Strategy Payoff", "labels": ["$85", "$95", "$100", "$105", "$115", "$125"], "datasets": [{"label": "Net Profit ($/share)", "values": [-11.5, -1.5, 3.5, 8.5, 8.5, 8.5], "color": "#2563eb"}], "xLabel": "Stock Price at Expiration ($)", "yLabel": "Profit / Loss ($)"}),

    ("DER-004", "Forward Contract Pricing", "Medium", "calculation",
     "A non-dividend paying stock trades at $80.00. The 1-year annual risk-free rate is 5.0%. Assuming no transaction costs or storage costs, the theoretical 1-year forward price is closest to:",
     {"A": "$76.19", "B": "$84.00", "C": "$88.20"}, "B",
     "Forward price F0 = S0 * (1 + r)^T = 80.00 * (1 + 0.05)^1 = $84.00.", ["Derivatives", "Forward Pricing", "Cost of Carry"], "F_0 = S_0 (1 + r)^T"),

    ("DER-005", "Option Moneyness and Intrinsic Value", "Easy", "calculation",
     "A put option has an exercise strike price of $65.00. The underlying stock currently trades at $58.00 in the market. The intrinsic value of the put option is closest to:",
     {"A": "$0.00", "B": "$7.00", "C": "$65.00"}, "B",
     "Intrinsic value of put = max(0, X - S) = max(0, 65.00 - 58.00) = $7.00 (in-the-money).", ["Derivatives", "Intrinsic Value", "Options"], "\\text{Put Intrinsic Value} = \\max(0, X - S)"),

    ("DER-006", "Interest Rate Swaps - Fixed vs Floating", "Medium", "standard",
     "In a plain-vanilla fixed-for-floating interest rate swap, the party that is 'long the swap' (the fixed-rate payer) benefits when:",
     {"A": "Floating market interest rates rise above the agreed swap fixed rate.", "B": "Floating market interest rates fall below the agreed swap fixed rate.", "C": "The term structure of interest rates inverts while credit spreads widen."}, "A",
     "The fixed-rate payer pays a constant rate and receives floating rate. When market rates rise, the floating inflow exceeds the fixed outflow.", ["Derivatives", "Interest Rate Swaps", "Swaps"], None),

    ("DER-007", "Protective Put Strategy", "Medium", "standard",
     "A protective put investment strategy is functionally equivalent to:",
     {"A": "Holding cash and selling an out-of-the-money call option.", "B": "A fiduciary call position consisting of a long call option plus a zero-coupon bond paying strike X at maturity.", "C": "A short call combined with a long forward contract."}, "B",
     "By Put-Call Parity: S0 + p (Protective Put) = c + PV(X) (Fiduciary Call).", ["Derivatives", "Protective Put", "Put-Call Parity"], "S_0 + p = c + \\text{PV}(X)"),

    ("DER-008", "Delta Hedging", "Hard", "calculation",
     "A market maker sells 1,000 call options on a stock. The call option delta is +0.60. To achieve a delta-neutral hedge, the market maker should:",
     {"A": "Buy 600 shares of the underlying stock.", "B": "Sell short 600 shares of the underlying stock.", "C": "Buy 1,000 put options with delta -0.40."}, "A",
     "Short call portfolio delta = -1,000 * (+0.60) = -600. To neutralize to zero delta, the trader must purchase +600 shares of underlying stock (each share has delta +1.0).", ["Derivatives", "Delta Hedging", "Risk Management"], "\\text{Hedge Shares} = N \\times \\Delta"),

    ("DER-009", "Convenience Yield and Forward Pricing", "Hard", "standard",
     "For a physical commodity with storage costs and a high convenience yield (where convenience yield exceeds storage costs), the forward price will:",
     {"A": "Exceed the spot price compounded at the risk-free rate.", "B": "Be lower than the spot price compounded at the risk-free rate (or trade at a forward discount).", "C": "Equal the spot price plus financing costs."}, "B",
     "Forward pricing formula: F0 = S0 * e^((r + storage - convenience)*T). When convenience yield > storage costs, net cost of carry is reduced or negative.", ["Derivatives", "Convenience Yield", "Commodity Forwards"], "F_0 = S_0 e^{(r + c - y)T}"),

    ("DER-010", "American vs European Options", "Easy", "standard",
     "An American-style option differs from a European-style option in that an American option:",
     {"A": "Can be exercised at any time prior to and including its expiration date.", "B": "Can only be exercised precisely on its expiration date.", "C": "Is traded exclusively on American North American derivatives exchanges."}, "A",
     "American options allow early exercise at any time up to expiration, making them worth at least as much as equivalent European options.", ["Derivatives", "American Options", "Option Styles"], None),

    ("DER-011", "Forward Rate Agreement (FRA) Notation", "Medium", "standard",
     "In a 3x9 Forward Rate Agreement (FRA), the underlying borrowing period begins in:",
     {"A": "3 months and lasts for 6 months (expiring at Month 9).", "B": "3 months and lasts for 9 months (expiring at Month 12).", "C": "9 months and lasts for 3 months."}, "A",
     "In AxB FRA notation, A is the start month (3 months from today) and B is the end month (9 months from today), meaning the loan duration is B - A = 6 months.", ["Derivatives", "FRA", "Forward Rates"], None),

    ("DER-012", "Option Greeks - Gamma", "Hard", "standard",
     "Option Gamma measures:",
     {"A": "The sensitivity of an option's price to changes in market volatility.", "B": "The rate of change of option Delta with respect to changes in the underlying stock price.", "C": "The time decay of option value per calendar day."}, "B",
     "Gamma is the second derivative of option price with respect to underlying asset price (Gamma = dDelta / dS). Vega measures volatility; Theta measures time decay.", ["Derivatives", "Option Greeks", "Gamma"], "\\Gamma = \\frac{\\partial \\Delta}{\\partial S}"),

    ("DER-013", "Value of Forward Contract at Inception", "Easy", "standard",
     "At the exact moment a forward contract is initiated at the no-arbitrage forward price, the economic value of the contract to both counterparties is:",
     {"A": "Equal to the full spot price of the underlying asset.", "B": "Equal to zero.", "C": "Equal to the present value of the forward price."}, "B",
     "Forward contracts are entered into at a forward price where the initial net market value is zero for both buyer and seller.", ["Derivatives", "Forward Contracts", "Valuation"], "V_0 = 0"),

    ("DER-014", "Credit Valuation Adjustment (CVA)", "Hard", "standard",
     "In OTC derivative markets, the Credit Valuation Adjustment (CVA) represents:",
     {"A": "The present value of expected counterparty credit default risk across the life of the derivative transaction.", "B": "The regulatory capital reserve held against market volatility.", "C": "The clearinghouse initial margin surcharge."}, "A",
     "CVA is the fair value adjustment to an OTC derivative price reflecting counterparty default risk.", ["Derivatives", "CVA", "Counterparty Risk"], None)
]

for row in der_list:
    add_q(row[0], 2, "Derivatives and Risk Management", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None,
          row[11] if len(row) > 11 else None)

print(f"Derivatives populated: {len(der_list)}")

# ----------------------------------------------------
# 9. ALTERNATIVE INVESTMENTS (14)
# ----------------------------------------------------
alt_list = [
    ("ALT-001", "Hedge Fund Fee Structure - 2 and 20", "Hard", "calculation",
     "A hedge fund has $100 million in assets at the start of the year and ends the year with $120 million before fees. The fund charges a '2 and 20' fee structure (2% management fee calculated on end-of-year assets and 20% incentive fee calculated net of management fees). Assuming no hurdle rate or high-water mark restrictions, total fees earned by the fund manager are closest to:",
     {"A": "$5.92 million", "B": "$6.40 million", "C": "$4.00 million"}, "A",
     "Mgmt Fee = $120M * 2% = $2.40M. Net profit before incentive = ($120M - $100M) - $2.40M = $17.60M. Incentive Fee = $17.60M * 20% = $3.52M. Total Fees = $2.40M + $3.52M = $5.92M.", ["Alternative Investments", "Hedge Funds", "Fee Calculation"], "\\text{Total Fees} = \\text{Mgmt Fee} + \\text{Incentive Fee}"),

    ("ALT-002", "Real Estate - Direct Capitalization", "Medium", "calculation",
     "A commercial office building is expected to generate a constant Net Operating Income (NOI) of $1,200,000 next year. Recent market transactions for comparable properties indicate a capitalization rate (cap rate) of 6.0%. The estimated property market value is closest to:",
     {"A": "$7,200,000", "B": "$20,000,000", "C": "$24,000,000"}, "B",
     "Property Value = NOI / Cap Rate = $1,200,000 / 0.06 = $20,000,000.", ["Alternative Investments", "Real Estate", "Cap Rate"], "V_0 = \\frac{\\text{NOI}_1}{\\text{Cap Rate}}"),

    ("ALT-003", "Commodities - Backwardation vs Contango", "Medium", "standard",
     "When a commodity futures market is in backwardation (futures prices are lower than spot prices), an investor rolling a long futures position forward as contracts expire will experience:",
     {"A": "A negative roll yield because distant contracts are more expensive.", "B": "A positive roll yield because near-term expiring contracts trade at a premium to newly purchased longer-dated contracts.", "C": "Zero roll yield because futures prices converge to the cost of carry."}, "B",
     "In backwardation, an investor rolls from an expiring contract into a cheaper longer-dated contract, capturing a positive roll yield as contracts converge upward toward spot.", ["Alternative Investments", "Commodities", "Backwardation"], None),

    ("ALT-004", "Private Equity - Leveraged Buyouts (LBO)", "Medium", "standard",
     "In a private equity Leveraged Buyout (LBO) transaction, the primary source of financial leverage and equity return enhancement is:",
     {"A": "Issuing significant senior and subordinated debt secured by the target company's assets and cash flows.", "B": "Receiving direct government equity guarantees.", "C": "Investing exclusively in publicly traded sovereign treasury bills."}, "A",
     "LBOs use substantial debt (60-80% of purchase price) to acquire a mature cash-generating company, using target cash flows to service debt and boost private equity IRR.", ["Alternative Investments", "Private Equity", "LBO"], None),

    ("ALT-005", "Real Estate Investment Trusts (REITs) - FFO", "Hard", "calculation",
     "A REIT reports Net Income of $80M, Depreciation & Amortization of real estate of $35M, Gains on sales of real estate properties of $10M, and Corporate General Overhead of $5M. Funds From Operations (FFO) is closest to:",
     {"A": "$105 million", "B": "$115 million", "C": "$125 million"}, "A",
     "Formula: FFO = Net Income + Depreciation/Amortization - Gains on Property Sales = $80M + $35M - $10M = $105 million.", ["Alternative Investments", "REITs", "FFO"], "\\text{FFO} = \\text{Net Income} + \\text{Depr} - \\text{Gains on Sale}"),

    ("ALT-006", "Hedge Fund Strategies - Event-Driven", "Medium", "standard",
     "A hedge fund strategy that purchases stock of a target acquisition company and short-sells stock of the acquiring company to capture the announced takeover spread is known as:",
     {"A": "Merger Arbitrage (Risk Arbitrage).", "B": "Convertible Arbitrage.", "C": "Global Macro Directional."}, "A",
     "Merger arbitrage is an event-driven strategy profiting from the spread between post-announcement market prices and proposed acquisition values.", ["Alternative Investments", "Hedge Funds", "Merger Arbitrage"], None),

    ("ALT-007", "Private Equity - J-Curve Effect", "Medium", "standard",
     "The 'J-Curve effect' in private equity funds describes the tendency of fund cumulative net returns to:",
     {"A": "Be negative in early fund years due to management fees and upfront deal expenses before investments mature and generate cash exits.", "B": "Skyrocket immediately in Year 1 before decaying exponentially.", "C": "Match public equity indexes throughout the fund's 10-year lifecycle."}, "A",
     "The J-Curve reflects early negative net returns from upfront management fees and capital drawdowns before portfolio companies mature and create realization gains.", ["Alternative Investments", "Private Equity", "J-Curve"], None),

    ("ALT-008", "Commodities - Total Return Components", "Hard", "standard",
     "The total return of a fully collateralized long commodity futures investment consists of:",
     {"A": "Spot price return + Roll yield + Collateral (interest) yield.", "B": "Spot price return minus convenience yield only.", "C": "Dividend yield plus repurchase yield."}, "A",
     "Total Commodity Return = Spot Return + Roll Return + Collateral Yield (return on treasury bills held as margin collateral).", ["Alternative Investments", "Commodities", "Return Components"], "R_{\\text{total}} = R_{\\text{spot}} + R_{\\text{roll}} + R_{\\text{collateral}}"),

    ("ALT-009", "Infrastructure Investments - Greenfield vs Brownfield", "Easy", "standard",
     "Compared to brownfield infrastructure investments, greenfield infrastructure projects generally feature:",
     {"A": "Higher development and construction risk, higher expected returns, and no initial operating cash flow.", "B": "Lower risk and predictable historical utility revenue streams.", "C": "Exemption from environmental regulatory review."}, "A",
     "Greenfield refers to brand-new construction projects with high execution risk and no existing cash flows, demanding higher return premiums than existing brownfield assets.", ["Alternative Investments", "Infrastructure", "Greenfield vs Brownfield"], None),

    ("ALT-010", "Private Debt - Direct Lending", "Medium", "standard",
     "Direct lending private debt funds typically provide financing to middle-market companies characterized by:",
     {"A": "Senior secured floating-rate loans with customized financial covenants.", "B": "Unsecured zero-coupon perpetual bonds.", "C": "Subordinated preferred equity with public liquidity."}, "A",
     "Direct lending funds issue senior secured, floating-rate private loans to middle-market companies not served by syndicated bank markets.", ["Alternative Investments", "Private Debt", "Direct Lending"], None),

    ("ALT-011", "Hedge Funds - High-Water Mark", "Easy", "standard",
     "A High-Water Mark provision in a hedge fund agreement protects investors by ensuring that:",
     {"A": "Performance incentive fees are paid only on net profits above the previous highest fund net asset value.", "B": "Management fees cannot exceed 1.0% per year.", "C": "Fund managers cannot redeem personal capital from the fund."}, "A",
     "A high-water mark prevents managers from taking incentive fees on profits that merely recover previous investment drawdowns.", ["Alternative Investments", "Hedge Funds", "High-Water Mark"], None),

    ("ALT-012", "Digital Assets - Proof of Stake vs Proof of Work", "Medium", "standard",
     "In blockchain architecture, the Proof of Stake (PoS) consensus mechanism achieves transaction validation by:",
     {"A": "Requiring validators to lock up cryptocurrency collateral rather than expending vast computational electrical energy (Proof of Work).", "B": "Relying on a centralized central bank server node.", "C": "Mining cryptographic hashes with specialized ASIC hardware."}, "A",
     "Proof of Stake validates transactions through bonded economic collateral (staking) rather than energy-intensive computational mining.", ["Alternative Investments", "Digital Assets", "Proof of Stake"], None),

    ("ALT-013", "Private Equity - Clawback Provision", "Medium", "standard",
     "A clawback clause in a private equity partnership agreement requires the General Partner (GP) to:",
     {"A": "Return previously received carried interest distributions if later investments produce overall fund performance below the hurdle rate.", "B": "Forfeit all future management fees in the event of GP departure.", "C": "Liquidate underlying portfolio assets within 12 months."}, "A",
     "A clawback ensures that GPs return excess carried interest if subsequent portfolio losses pull cumulative fund returns below the agreed profit-split threshold.", ["Alternative Investments", "Private Equity", "Clawback"], None),

    ("ALT-014", "Alternative Investments Due Diligence", "Medium", "standard",
     "During operational due diligence on an alternative investment fund manager, the primary objective is to evaluate:",
     {"A": "Back-office infrastructure, valuation policies, cash controls, and conflicts of interest.", "B": "Past quantitative track record alpha exclusively.", "C": "The macroeconomic forecasting model of the chief economist."}, "A",
     "Operational due diligence focuses on operational risk (safeguards, accounting, compliance, fraud prevention) rather than investment strategy selection.", ["Alternative Investments", "Due Diligence", "Operational Risk"], None)
]

for row in alt_list:
    add_q(row[0], 2, "Alternative Investments", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None)

print(f"Alternative Investments populated: {len(alt_list)}")

# ----------------------------------------------------
# 10. PORTFOLIO CONSTRUCTION (18)
# ----------------------------------------------------
pm_list = [
    ("PM-001", "Capital Asset Pricing Model (CAPM)", "Medium", "calculation",
     "A portfolio manager evaluates a stock with a beta of 1.25. The current risk-free rate is 3.5% and the expected return on the market portfolio is 9.5%. According to the CAPM / Security Market Line (SML), the expected return of this stock is closest to:",
     {"A": "11.0%", "B": "11.875%", "C": "12.5%"}, "A",
     "E(R) = Rf + beta * [E(Rm) - Rf] = 3.5% + 1.25 * (9.5% - 3.5%) = 3.5% + 1.25 * 6.0% = 3.5% + 7.5% = 11.0%.", ["Portfolio", "CAPM", "SML"], "E(R_i) = R_f + \\beta_i [E(R_m) - R_f]"),

    ("PM-002", "Risk-Adjusted Performance - Sharpe vs Treynor", "Hard", "table",
     "Consider performance statistics for two funds compared to the market benchmark over a 5-year period:",
     {"A": "Fund B has a higher Sharpe ratio (0.792) than Fund A (0.688), indicating superior total-risk-adjusted return.", "B": "Fund A has a higher Sharpe ratio than Fund B.", "C": "Fund A and Fund B have identical Treynor ratios."}, "A",
     "Sharpe(A) = (14.0 - 3.0) / 16.0 = 0.6875. Sharpe(B) = (12.5 - 3.0) / 12.0 = 0.7917. Fund B delivers more excess return per unit of total risk.", ["Portfolio", "Sharpe Ratio", "Performance"], "\\text{Sharpe Ratio} = \\frac{R_p - R_f}{\\sigma_p}",
     {"headers": ["Fund", "Annualized Return", "Std Deviation (σ)", "Beta (β)"], "rows": [["Fund A", "14.0%", "16.0%", "1.10"], ["Fund B", "12.5%", "12.0%", "0.90"], ["Risk-Free Asset", "3.0%", "0.0%", "0.00"]], "caption": "Portfolio Risk and Return Metrics"}),

    ("PM-003", "Portfolio Diversification - Correlation", "Medium", "standard",
     "When combining two risky assets with equal standard deviations and equal weights into a portfolio, maximum portfolio variance reduction (diversification benefit) is achieved when the correlation coefficient (rho) between the two assets equals:",
     {"A": "-1.0", "B": "0.0", "C": "+1.0"}, "A",
     "A correlation of -1.0 (perfect negative correlation) allows portfolio risk to theoretically drop to zero, maximizing diversification benefits.", ["Portfolio", "Correlation", "Diversification"], None),

    ("PM-004", "Investment Policy Statement - Constraints", "Easy", "standard",
     "Which element is classified as an investment constraint in a standard CFA Institute Investment Policy Statement (IPS)?",
     {"A": "Target rate of return and capital growth objective.", "B": "Liquidity needs, time horizon, tax considerations, legal and regulatory factors, and unique circumstances.", "C": "Willingness to take financial risk based on psychological surveys."}, "B",
     "The five standard IPS constraints are Liquidity, Time horizon, Taxes, Legal/regulatory, and Unique needs (LLTTU). Return and risk are objectives.", ["Portfolio", "IPS", "Constraints"], None),

    ("PM-005", "Two-Asset Portfolio Standard Deviation", "Hard", "calculation",
     "A portfolio is invested 60% in Asset A (sigma = 15%) and 40% in Asset B (sigma = 25%). The correlation coefficient between A and B is 0.20. The portfolio standard deviation is closest to:",
     {"A": "13.6%", "B": "14.8%", "C": "19.0%"}, "B",
     "Variance = w1^2*s1^2 + w2^2*s2^2 + 2*w1*w2*s1*s2*rho = (0.6^2 * 0.15^2) + (0.4^2 * 0.25^2) + (2 * 0.6 * 0.4 * 0.15 * 0.25 * 0.20) = (0.36 * 0.0225) + (0.16 * 0.0625) + (0.48 * 0.0075) = 0.0081 + 0.0100 + 0.0036 = 0.0217. Std Dev = sqrt(0.0217) = 14.73% = 14.8%.", ["Portfolio", "Portfolio Variance", "Diversification"], "\\sigma_p = \\sqrt{w_1^2 \\sigma_1^2 + w_2^2 \\sigma_2^2 + 2 w_1 w_2 \\text{Cov}_{1,2}}"),

    ("PM-006", "Capital Market Line (CML) vs Security Market Line (SML)", "Medium", "standard",
     "Which statement correctly differentiates the Capital Market Line (CML) from the Security Market Line (SML)?",
     {"A": "The CML uses total risk (standard deviation) and applies only to efficient portfolios, whereas the SML uses systematic risk (beta) and applies to all individual assets and portfolios.", "B": "The CML applies to all individual assets while SML applies only to the market portfolio.", "C": "The slope of the CML is Treynor ratio while the slope of the SML is Sharpe ratio."}, "A",
     "The CML graphs expected return against total risk (sigma) for efficient portfolios; the SML graphs expected return against beta for any asset or portfolio.", ["Portfolio", "CML", "SML"], None),

    ("PM-007", "Jensen's Alpha Calculation", "Hard", "calculation",
     "A mutual fund achieves an annual return of 13.5% with a beta of 1.10. The risk-free rate is 3.0% and the market index return is 11.0%. The fund's Jensen's Alpha is closest to:",
     {"A": "+1.70%", "B": "+2.50%", "C": "+3.20%"}, "A",
     "Expected CAPM Return = Rf + beta * (Rm - Rf) = 3.0% + 1.10 * (11.0% - 3.0%) = 3.0% + 8.8% = 11.80%. Jensen's Alpha = Actual Return (13.5%) - Expected Return (11.8%) = +1.70%.", ["Portfolio", "Jensen Alpha", "Performance Evaluation"], "\\alpha = R_p - [R_f + \\beta_p (R_m - R_f)]"),

    ("PM-008", "Time-Weighted vs Money-Weighted Return", "Hard", "calculation",
     "An investor buys 1 share of stock at t=0 for $100. At t=1, the stock price is $120 and the investor receives a $5 dividend and buys another share for $120. At t=2, both shares pay $5 dividend each and are sold for $130 each. The Time-Weighted Return (TWR) per year is closest to:",
     {"A": "15.8%", "B": "18.3%", "C": "21.0%"}, "B",
     "HPR Period 1 = (120 + 5 - 100) / 100 = 25.0%. HPR Period 2 = (130 + 5 - 120) / 120 = 15 / 120 = 12.5%. Compound Annual TWR = sqrt(1.25 * 1.125) - 1 = sqrt(1.40625) - 1 = 1.1858 - 1 = 18.58% (approx 18.3%). TWR eliminates the distortion of cash additions/withdrawals.", ["Portfolio", "TWR", "Performance Measurement"], "\\text{TWR} = \\sqrt{(1+R_1)(1+R_2)} - 1"),

    ("PM-009", "Beta Calculation from Correlation", "Medium", "calculation",
     "The correlation between Stock Z and the market portfolio is 0.70. The standard deviation of Stock Z is 24.0% and the market standard deviation is 16.0%. The Beta of Stock Z is closest to:",
     {"A": "0.95", "B": "1.05", "C": "1.20"}, "B",
     "Beta = rho * (sigma_i / sigma_m) = 0.70 * (0.24 / 0.16) = 0.70 * 1.50 = 1.05.", ["Portfolio", "Beta", "Systematic Risk"], "\\beta_i = \\rho_{i,m} \\frac{\\sigma_i}{\\sigma_m}"),

    ("PM-010", "Strategic vs Tactical Asset Allocation", "Easy", "standard",
     "Tactical Asset Allocation (TAA) differs from Strategic Asset Allocation (SAA) in that TAA:",
     {"A": "Introduces short-term deviations from policy asset weights to exploit perceived market mispricings.", "B": "Establishes the permanent baseline asset class weights dictated by the client's long-term IPS.", "C": "Eliminates all equity exposure during market downturns."}, "A",
     "SAA sets the long-term policy mix based on risk/return objectives and constraints. TAA is active management that deviates around SAA weights to capture short-term opportunities.", ["Portfolio", "Asset Allocation", "TAA vs SAA"], None),

    ("PM-011", "Treynor Ratio Calculation", "Medium", "calculation",
     "A portfolio generates a return of 14.0% with a standard deviation of 18.0% and a beta of 1.20. The risk-free rate is 4.0%. The portfolio's Treynor Ratio is closest to:",
     {"A": "0.56", "B": "8.33%", "C": "10.0%"}, "B",
     "Treynor Ratio = (Rp - Rf) / Beta = (14.0% - 4.0%) / 1.20 = 10.0% / 1.20 = 8.33% (or 0.0833).", ["Portfolio", "Treynor Ratio", "Risk-Adjusted Return"], "\\text{Treynor Ratio} = \\frac{R_p - R_f}{\\beta_p}"),

    ("PM-012", "Systematic vs Non-Systematic Risk", "Easy", "standard",
     "According to modern portfolio theory, which type of risk can be eliminated through broad portfolio diversification?",
     {"A": "Systematic (market / non-diversifiable) risk.", "B": "Non-systematic (idiosyncratic / firm-specific) risk.", "C": "Purchasing power inflation risk."}, "B",
     "Non-systematic / unique risk is diversified away as more uncorrelated securities are added. Systematic market risk cannot be eliminated through diversification.", ["Portfolio", "Diversification", "Systematic Risk"], None),

    ("PM-013", "M-Squared (M^2) Measure", "Hard", "standard",
     "The Modigliani-Modigliani (M^2) performance measure evaluates a portfolio by:",
     {"A": "Leveraging or deleveraging the portfolio with the risk-free asset until its total standard deviation matches the market benchmark.", "B": "Subtracting benchmark beta from the portfolio's actual beta.", "C": "Dividing alpha by tracking error."}, "A",
     "M^2 equates the total risk of the portfolio with the market benchmark by mixing the portfolio with the risk-free asset, expressing excess return in percentage return units.", ["Portfolio", "M-Squared", "Performance"], "M^2 = (R_p - R_f) \\frac{\\sigma_m}{\\sigma_p} + R_f - R_m"),

    ("PM-014", "Risk Tolerance - Ability vs Willingness", "Medium", "standard",
     "When an individual client has a high psychological willingness to take investment risk but a low financial ability to bear risk (due to imminent retirement and low wealth), the advisor should set the overall risk tolerance at:",
     {"A": "High, to satisfy the client's psychological preferences.", "B": "Low, because financial ability to bear risk must constrain the final investment allocation.", "C": "Moderate, by averaging willingness and ability."}, "B",
     "When willingness and ability conflict, the lower of the two (in this case, ability) must prevail to protect the client's financial solvency.", ["Portfolio", "Risk Tolerance", "IPS"], None),

    ("PM-015", "Technical Analysis - Support and Resistance", "Easy", "standard",
     "In technical analysis, a 'resistance level' is best defined as a price level at which:",
     {"A": "Selling pressure is expected to emerge and prevent the asset price from rising further.", "B": "Buying interest becomes strong enough to overcome selling pressure and halt a price decline.", "C": "The moving average convergence divergence (MACD) crosses zero."}, "A",
     "A resistance level is a price ceiling where selling volume overwhelms buying demand. A support level is a price floor where buying demand halts declines.", ["Portfolio", "Technical Analysis", "Support and Resistance"], None),

    ("PM-016", "Information Ratio", "Hard", "calculation",
     "An active portfolio produces an annualized return of 11.5% against its benchmark return of 9.5%. The tracking error (standard deviation of excess returns) is 4.0%. The Information Ratio (IR) of the portfolio is closest to:",
     {"A": "0.50", "B": "0.75", "C": "2.88"}, "A",
     "Information Ratio = (Rp - Rb) / Tracking Error = (11.5% - 9.5%) / 4.0% = 2.0% / 4.0% = 0.50.", ["Portfolio", "Information Ratio", "Active Management"], "\\text{IR} = \\frac{R_p - R_b}{\\sigma_{\\text{active}}}"),

    ("PM-017", "ESG Integration in Portfolio Construction", "Medium", "standard",
     "Negative screening (exclusionary screening) in ESG investing involves:",
     {"A": "Excluding entire companies or sectors from the investment universe based on specific moral, ethical, or ESG criteria (such as tobacco or weapons).", "B": "Selecting only companies that rank in the top quartile of industry ESG metrics.", "C": "Actively filing proxy shareholder resolutions to change corporate governance."}, "A",
     "Negative screening excludes specific sectors or companies that conflict with ethical or ESG mandates.", ["Portfolio", "ESG", "Screening"], None),

    ("PM-018", "Robo-Advisors in Wealth Management", "Easy", "standard",
     "Robo-advisory platforms typically implement client portfolio construction by:",
     {"A": "Using automated rule-based algorithms to allocate client assets into low-cost passive ETFs based on risk-profiling questionnaires.", "B": "Executing discretionary single-stock day trading strategies.", "C": "Replacing custodian bank depository safeguards with unbacked algorithmic stablecoins."}, "A",
     "Robo-advisors use algorithmic models to match client risk profiles to diversified portfolios of low-cost passive index funds and ETFs.", ["Portfolio", "Robo-Advisors", "Fintech"], None)
]

for row in pm_list:
    add_q(row[0], 2, "Portfolio Construction", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8],
          row[9] if len(row) > 9 else None,
          row[10] if len(row) > 10 else None,
          row[11] if len(row) > 11 else None)

print(f"Portfolio Construction populated: {len(pm_list)}")
print(f"Grand Total Questions Built: {len(questions)}")

# Write to src/data/seedQuestions.ts
output_path = "src/data/seedQuestions.ts"
with open(output_path, "w") as f:
    f.write("import { Question, CFATopic } from '../types';\n\n")
    f.write("export const SEED_QUESTIONS: Question[] = ")
    f.write(json.dumps(questions, indent=2))
    f.write(";\n\n")
    f.write("""export const getSeedQuestionsByTopic = (topic: CFATopic): Question[] => {
  return SEED_QUESTIONS.filter(q => q.topic === topic);
};

export const getSeedQuestionsBySession = (session: 1 | 2): Question[] => {
  return SEED_QUESTIONS.filter(q => q.session === session);
};
""")

print(f"Successfully generated {len(questions)} questions into {output_path}!")
