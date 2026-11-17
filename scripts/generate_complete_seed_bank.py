import json

# Complete 180 questions data structure
all_questions = []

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
    all_questions.append(q)

# 1. ETHICS (22)
ethics_raw = [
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
     "A", "Under Standard VI(B) Priority of Transactions, investment transactions for clients and employers must have priority over investment transactions in which a Member or Candidate is the beneficial owner. Specifically, client trades precede employer trades, and personal trades are last.", ["Ethics", "Priority of Transactions", "Standard VI(B)"]),

    ("ETH-005", "Standard V(A) Diligence and Reasonable Basis", "Medium", "standard",
     "An investment advisor adopts a quantitative stock-screening model developed by a reputable third-party vendor without reviewing the statistical assumptions or back-testing parameters. The advisor recommends stocks selected by the model. The advisor has most likely violated:",
     {"A": "Standard V(A) Diligence and Reasonable Basis.", "B": "Standard I(C) Misrepresentation.", "C": "Standard IV(A) Loyalty to Employer."},
     "A", "Standard V(A) requires members and candidates to exercise diligence, independence, and thoroughness in analyzing investments. When relying on third-party models or research, members must understand the core assumptions, data inputs, and limitations before utilizing recommendations.", ["Ethics", "Diligence", "Standard V(A)"]),

    ("ETH-006", "GIPS Standards", "Easy", "standard",
     "According to the Global Investment Performance Standards (GIPS), which of the following is a fundamental requirement for claiming compliance?",
     {"A": "GIPS compliance must be claimed on a firm-wide basis across all actual, fee-paying, discretionary portfolios.", "B": "A firm may claim compliance for a single high-performing product strategy if third-party verified.", "C": "Compliance must be certified annually by the CFA Institute performance verification board."},
     "A", "GIPS compliance must be applied and claimed on a firm-wide basis. A firm cannot claim compliance for a single composite or selected portfolios. Furthermore, CFA Institute does not verify firms; independent third-party verifiers conduct verifications.", ["Ethics", "GIPS"]),

    ("ETH-007", "Standard IV(C) Responsibilities of Supervisors", "Medium", "standard",
     "A compliance officer detects that a junior portfolio manager has executed unauthorized derivative trades. The supervisor previously established written compliance procedures and conducted periodic training. To avoid a violation of Standard IV(C), the supervisor must:",
     {"A": "Immediately terminate the employee and report the infraction to CFA Institute.", "B": "Conduct a prompt investigation and implement additional enforcement controls or limits.", "C": "File a formal police report within 24 hours of discovery."},
     "B", "Under Standard IV(C) Responsibilities of Supervisors, when a violation is discovered, a supervisor must take prompt and appropriate action to investigate the extent of the violation, increase supervision, and prevent further violations.", ["Ethics", "Supervision", "Standard IV(C)"]),

    ("ETH-008", "Standard III(C) Suitability", "Medium", "standard",
     "A client with a stated low risk tolerance requests a speculative small-cap stock that violates her Investment Policy Statement (IPS). The advisor should most appropriately:",
     {"A": "Execute the trade immediately because the client provided explicit verbal authorization.", "B": "Discuss with the client how the trade affects her IPS and seek an IPS revision or refuse the trade in the main portfolio.", "C": "Execute the trade in a non-discretionary sub-account without discussing the IPS."},
     "B", "Under Standard III(C) Suitability, if a client requests an unsolicited trade that is unsuitable, the advisor must discuss the inconsistency with the client. If the trade would have a material impact, the advisor should update the IPS or execute it only in a designated speculative carved-out account.", ["Ethics", "Suitability", "Standard III(C)"]),

    ("ETH-009", "Standard VII(B) Reference to CFA Institute", "Easy", "standard",
     "Which of the following statements in marketing materials is most compliant with CFA Institute Standards regarding the CFA designation?",
     {"A": "\"Our portfolio managers hold the CFA charter, guaranteeing superior risk-adjusted alpha.\"", "B": "\"Jane Doe completed the CFA Program in the minimum possible time, demonstrating superior competence.\"", "C": "\"Jane Doe, CFA, earned the right to use the Chartered Financial Analyst designation upon satisfying all examination and experience requirements.\""},
     "C", "Standard VII(B) and Standard I(C) prohibit misrepresenting the meaning of the designation or making claims of guaranteed performance. Candidates/charterholders must state facts accurately without exaggerated claims of superior returns or personal genius.", ["Ethics", "Designation", "Standard VII(B)"]),

    ("ETH-010", "Standard IV(B) Additional Compensation", "Medium", "standard",
     "A client offers an investment manager an all-expenses-paid ski vacation if the portfolio outperforms its benchmark by 300 basis points over the fiscal year. The manager must:",
     {"A": "Decline the incentive arrangement because contingency bonuses from clients are prohibited.", "B": "Obtain prior written consent from all parties, including her employer, before accepting the arrangement.", "C": "Disclose the arrangement to her employer in writing only after achieving the return hurdle."},
     "B", "Standard IV(B) Additional Compensation Arrangements states that members and candidates must not accept compensation or consideration that competes with or creates a conflict of interest with their employer without prior written consent from all parties involved.", ["Ethics", "Additional Compensation", "Standard IV(B)"]),

    ("ETH-011", "Standard I(A) Knowledge of the Law", "Medium", "standard",
     "If a local law or regulation is less strict than the CFA Institute Code and Standards, a CFA Institute member must adhere to:",
     {"A": "The local law or regulation.", "B": "The CFA Institute Code and Standards.", "C": "Whichever standard the firm compliance manual specifies."},
     "B", "Under Standard I(A) Knowledge of the Law, members and candidates must comply with the more strict law, rule, or regulation. When local law is less strict than the Code and Standards, members must adhere to the Code and Standards.", ["Ethics", "Knowledge of the Law", "Standard I(A)"]),

    ("ETH-012", "Standard III(B) Fair Dealing", "Hard", "standard",
     "An analyst changes her recommendation on a large-cap stock from \"Hold\" to \"Strong Sell\". She immediately calls her largest institutional client before disseminating the written report to general retail clients. This action constitutes:",
     {"A": "A violation of Standard III(B) Fair Dealing.", "B": "Permissible tiering of service because institutional clients generate substantially higher fee revenues.", "C": "A violation of Standard II(A) Material Nonpublic Information."},
     "A", "Under Standard III(B) Fair Dealing, members must deal fairly and objectively with all clients when disseminating investment recommendations. Preferential dissemination to select high-value clients violates fair dealing.", ["Ethics", "Fair Dealing", "Standard III(B)"]),

    ("ETH-013", "Standard V(C) Record Retention", "Easy", "standard",
     "In the absence of regulatory or firm-specific guidelines, the CFA Institute Standards of Professional Conduct recommend that records supporting investment analyses, recommendations, and actions be maintained for at least:",
     {"A": "3 years.", "B": "5 years.", "C": "7 years."},
     "C", "Under Standard V(C) Record Retention, in the absence of regulatory guidance or firm policies, CFA Institute recommends maintaining records for at least seven years.", ["Ethics", "Record Retention", "Standard V(C)"]),

    ("ETH-014", "Standard I(D) Misconduct", "Medium", "standard",
     "Which of the following activities is most likely a violation of Standard I(D) Misconduct?",
     {"A": "Being arrested during a peaceful political protest.", "B": "Engaging in fraudulent accounting practices in a personal non-investment small business.", "C": "Filing for personal bankruptcy due to catastrophic medical emergencies."},
     "B", "Standard I(D) Misconduct prohibits any professional conduct involving dishonesty, fraud, or deceit, or committing any act that reflects adversely on professional reputation, integrity, or competence. Personal bankruptcy or civil disobedience is not necessarily a violation unless dishonesty/fraud is involved.", ["Ethics", "Misconduct", "Standard I(D)"]),

    ("ETH-015", "Standard II(B) Market Manipulation", "Hard", "standard",
     "A trader enters a large volume of buy orders for an illiquid micro-cap stock with no intention of executing them, intending to cancel them right before execution to create a false impression of buying interest. This illegal practice is known as:",
     {"A": "Front-running.", "B": "Spoofing (transaction-based market manipulation).", "C": "Churning."},
     "B", "Under Standard II(B) Market Manipulation, entering non-bona fide orders that are cancelled prior to execution to mislead market participants regarding liquidity or price direction is known as spoofing and constitutes transaction-based market manipulation.", ["Ethics", "Market Manipulation", "Standard II(B)"]),

    ("ETH-016", "Standard III(E) Preservation of Confidentiality", "Medium", "standard",
     "A portfolio manager learns from an existing client that the client is involved in illegal money-laundering operations. The manager is permitted to disclose this confidential client information to authorities:",
     {"A": "Only if the client provides explicit written permission.", "B": "If disclosure is required by applicable anti-money laundering laws or regulatory authorities.", "C": "Under no circumstances due to the strict fiduciary duty of confidentiality."},
     "B", "Under Standard III(E) Preservation of Confidentiality, client information must be kept confidential unless: (1) the information concerns illegal activities, (2) disclosure is required by law, or (3) the client permits disclosure.", ["Ethics", "Confidentiality", "Standard III(E)"]),

    ("ETH-017", "Standard VI(A) Disclosure of Conflicts", "Medium", "standard",
     "An analyst receives 5,000 pre-IPO stock options from a private company as compensation for consulting work performed prior to joining an investment bank. When the bank subsequently underwrites the company's IPO, the analyst must:",
     {"A": "Decline to write the research report under all circumstances.", "B": "Fully disclose the option holdings prominently in all research reports and client communications.", "C": "Surrender the stock options to the investment bank's charity foundation."},
     "B", "Standard VI(A) Disclosure of Conflicts requires prominent, full, and fair disclosure of all matters that could reasonably be expected to impair the analyst's independence or objectivity.", ["Ethics", "Conflicts of Interest", "Standard VI(A)"]),

    ("ETH-018", "Standard IV(A) Loyalty to Employer", "Hard", "standard",
     "While still employed at an investment firm, an advisor secretly contacts several clients to invite them to transfer their accounts to a new firm he is planning to launch next month. This action is:",
     {"A": "A violation of Standard IV(A) Loyalty because soliciting firm clients prior to termination directly harms the employer.", "B": "Permissible as long as the advisor does not take physical or electronic client records from the office.", "C": "Permissible because clients have an absolute legal right to choose their investment advisor."},
     "A", "Under Standard IV(A) Loyalty, employees must not engage in competitive activities or solicit current clients while still employed by their current firm.", ["Ethics", "Loyalty to Employer", "Standard IV(A)"]),

    ("ETH-019", "Standard III(D) Performance Presentation", "Medium", "standard",
     "When presenting investment performance to prospective clients, a wealth management firm should avoid:",
     {"A": "Showing gross-of-fees performance as long as fee schedules are clearly disclosed.", "B": "Presenting performance of a selected subset of high-performing accounts rather than a composite of all similar accounts.", "C": "Disclosing benchmark returns alongside portfolio returns."},
     "B", "Under Standard III(D) Performance Presentation, cherry-picking high-performing accounts (survivorship or selection bias) is misleading and violates fair and complete performance presentation standards.", ["Ethics", "Performance Presentation", "Standard III(D)"]),

    ("ETH-020", "Standard VI(C) Referral Fees", "Medium", "standard",
     "A financial planner receives a 15% referral commission from an insurance agent whenever a client purchases an annuity recommended by the planner. To comply with Standard VI(C), the planner must:",
     {"A": "Refuse all referral fees because financial compensation creates an irreconcilable conflict of interest.", "B": "Disclose the referral arrangement, including the percentage compensation, to the client prior to entering into an agreement.", "C": "Disclose the referral arrangement to the client upon annual review."},
     "B", "Standard VI(C) Referral Fees requires members and candidates to disclose to their employer, clients, and prospective clients any compensation, consideration, or benefit received from or paid to others for the recommendation of products or services prior to entering into any contract.", ["Ethics", "Referral Fees", "Standard VI(C)"]),

    ("ETH-021", "Standard VII(A) Conduct in CFA Program", "Easy", "standard",
     "A candidate taking the CFA Level I exam discusses specific multiple-choice question formulations and specific numerical options in an online student forum after completing the exam session. The candidate has:",
     {"A": "Violated Standard VII(A) Conduct as a Participant in CFA Institute Programs.", "B": "Not violated any standard because the exam session had already concluded.", "C": "Violated Standard I(C) Misrepresentation only."},
     "A", "Standard VII(A) prohibits candidates from compromising the integrity, security, or reputation of CFA Institute examinations by disclosing specific exam questions or topics tested.", ["Ethics", "Conduct in Program", "Standard VII(A)"]),

    ("ETH-022", "GIPS Verification", "Medium", "standard",
     "Which of the following statements regarding GIPS Verification is most accurate?",
     {"A": "GIPS verification is mandatory for any firm claiming GIPS compliance.", "B": "GIPS verification is voluntary and must be conducted by an independent third party on a firm-wide basis.", "C": "GIPS verification applies only to individual high-performing composites."},
     "B", "GIPS verification is voluntary, cannot be performed on a single composite, and must be performed by an independent third party to confirm that the firm has complied with all composite construction and calculation policies firm-wide.", ["Ethics", "GIPS Verification"])
]

for row in ethics_raw:
    add_q(row[0], 1, "Ethical and Professional Standards", row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8])

print(f"Loaded Ethics: {len(all_questions)}")
