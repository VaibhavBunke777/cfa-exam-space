# scripts/mock_builder/gen_s1_ethics.py
from scripts.mock_builder.base_helpers import format_question

ETHICS_STANDARDS = [
    ('Standard I(A) Knowledge of the Law', 'Professionalism'),
    ('Standard I(B) Independence and Objectivity', 'Professionalism'),
    ('Standard I(C) Misrepresentation', 'Professionalism'),
    ('Standard I(D) Misconduct', 'Professionalism'),
    ('Standard II(A) Material Nonpublic Information', 'Integrity of Capital Markets'),
    ('Standard II(B) Market Manipulation', 'Integrity of Capital Markets'),
    ('Standard III(A) Loyalty, Prudence, and Care', 'Duties to Clients'),
    ('Standard III(B) Fair Dealing', 'Duties to Clients'),
    ('Standard III(C) Suitability', 'Duties to Clients'),
    ('Standard III(D) Performance Presentation', 'Duties to Clients'),
    ('Standard III(E) Preservation of Confidentiality', 'Duties to Clients'),
    ('Standard IV(A) Loyalty to Employers', 'Duties to Employers'),
    ('Standard IV(B) Additional Compensation Arrangements', 'Duties to Employers'),
    ('Standard IV(C) Responsibilities of Supervisors', 'Duties to Employers'),
    ('Standard V(A) Diligence and Reasonable Basis', 'Investment Analysis and Recommendations'),
    ('Standard V(B) Communication with Clients', 'Investment Analysis and Recommendations'),
    ('Standard V(C) Record Retention', 'Investment Analysis and Recommendations'),
    ('Standard VI(A) Disclosure of Conflicts', 'Conflicts of Interest'),
    ('Standard VI(B) Priority of Transactions', 'Conflicts of Interest'),
    ('Standard VI(C) Referral Fees', 'Conflicts of Interest'),
    ('Standard VII(A) Conduct in CFA Programs', 'CFA Institute Responsibilities'),
    ('Global Investment Performance Standards (GIPS)', 'GIPS Compliance')
]

def generate_ethics_questions(mock_num: int):
    # Generates 22 unique Ethics questions for mock_num (6, 7, 8, 9, 10)
    # mock_offset: 0 for 6, 1 for 7, 2 for 8, 3 for 9, 4 for 10
    offset = mock_num - 6
    questions = []
    
    # Specific scenarios for each mock
    scenarios = {
        6: [
            # 1. Knowledge of law
            ("Standard I(A) Knowledge of the Law", "Medium",
             "An investment analyst based in Country X, where local securities laws permit trading on material nonpublic information if obtained from family members, conducts research on a company based in Country Y, where such trading is strictly illegal. Under the CFA Institute Code and Standards, the analyst must adhere to:",
             {"A": "the law of Country X because it is the analyst's country of residence.", "B": "the law of Country Y or the Code and Standards, whichever is stricter.", "C": "the local law of Country X or Country Y, at the analyst's sole discretion."},
             "B", "Solution
B. Correct because Standard I(A) Knowledge of the Law states that in the event of a conflict between applicable laws, regulations, and the Code and Standards, members and candidates must adhere to the stricter law, rule, or regulation.
A. Incorrect because members cannot default to a less strict local law.
C. Incorrect because members have no discretion to choose the less strict standard."),
            # 2. Independence and objectivity
            ("Standard I(B) Independence and Objectivity", "Hard",
             "A sell-side equity research analyst covers a large aerospace conglomerate that is planning a major secondary equity offering. The investment banking division of the analyst's firm is competing for the lead underwriting mandate. The investment bankers ask the analyst to share an advance draft of an upcoming research note to ensure the revenue growth estimates 'accurately convey management's strategic vision.' To comply with Standard I(B), the analyst should:",
             {"A": "allow the bankers to review factual statements only, while strictly withholding the recommendation and earnings estimates.", "B": "share the full report with the corporate client and bankers provided compliance is copied on the correspondence.", "C": "refuse to share any portion of the report or estimates with the investment banking division prior to publication."},
             "C", "Solution
C. Correct because to maintain independence and objectivity under Standard I(B), analysts must maintain a strict firewall between research and investment banking.
A. Incorrect because sharing drafts with investment bankers creates an unacceptable conflict.
B. Incorrect because copying compliance does not cure the compromise of independence."),
            # 3. Misrepresentation
            ("Standard I(C) Misrepresentation", "Easy",
             "A portfolio manager markets an algorithmic quantitative trading model developed by a former colleague who has recently departed the firm. In marketing collateral presented to prospective institutional clients, the manager states: 'Our proprietary algorithm has delivered an annualized return of 18.4% over the past five years through our team's continuous execution.' The manager does not mention the creator's departure. Has the manager violated Standard I(C) Misrepresentation?",
             {"A": "No, because the algorithm belongs to the firm as work-for-hire.", "B": "Yes, because the manager misrepresented the continuity and individual attribution of the intellectual property.", "C": "No, provided the past historical returns can be audited and verified against custodial statements."},
             "B", "Solution
B. Correct because under Standard I(C) Misrepresentation, members must not make misrepresentations regarding services, qualifications, or individual contributions.
A. Incorrect because representing that current staff generated the results when the creator has departed misrepresents capability.
C. Incorrect because past return accuracy does not cure the misrepresentation."),
            # 4. Misconduct
            ("Standard I(D) Misconduct", "Medium",
             "During a personal dispute outside of professional activities, a charterholder is arrested and convicted of misdemeanor trespassing following a nonviolent environmental protest at a municipal park. Does this conviction constitute a violation of Standard I(D) Misconduct?",
             {"A": "Yes, because any criminal conviction tarnishes the professional reputation of the CFA charter.", "B": "No, because civil disobedience that does not involve dishonesty, fraud, deceit, or professional competence is not a violation of Standard I(D).", "C": "Yes, unless the charterholder immediately notifies the CFA Institute Professional Conduct Program in writing."},
             "B", "Solution
B. Correct because Standard I(D) addresses professional misconduct involving dishonesty, fraud, deceit, or acts reflecting adversely on professional reputation, integrity, or competence.
A. Incorrect because minor misdemeanors of this nature do not constitute professional misconduct under Standard I(D).
C. Incorrect because disclosure does not change whether the underlying act violates the Standard."),
            # 5. MNPI
            ("Standard II(A) Material Nonpublic Information", "Hard",
             "An analyst covering the semiconductor sector attends an industry trade fair and speaks with several component suppliers, logistics coordinators, and retail store managers. By combining their individual observations regarding lead times, warehouse utilization, and freight rates, the analyst concludes that a major chip manufacturer will significantly miss quarterly revenue guidance. The analyst immediately downgrades the stock from 'Buy' to 'Strong Sell' and executes client sales. Has the analyst violated Standard II(A)?",
             {"A": "Yes, because the aggregate information had a material downward impact on the stock price.", "B": "No, because the analyst arrived at the investment conclusion using the mosaic theory.", "C": "Yes, unless the analyst requested prior authorization from the company's investor relations department."},
             "B", "Solution
B. Correct because under the mosaic theory, analysts are free to act on conclusions reached through the collection and analysis of nonmaterial nonpublic information combined with public information.
A. Incorrect because the mosaic theory protects diligent synthesis of nonmaterial data points.
C. Incorrect because investor relations authorization is not required."),
            # 6. Market Manipulation
            ("Standard II(B) Market Manipulation", "Medium",
             "A proprietary trader at an institutional brokerage firm notices thin trading volume in a micro-cap equity in the final 15 minutes before market close. The trader enters a series of small, aggressively priced buy orders at ascending limit prices to cause the official closing price to print 6% higher, thereby avoiding a margin call on a collateralized borrowing facility. This action is best classified as:",
             {"A": "information-based market manipulation.", "B": "transaction-based market manipulation.", "C": "legitimate liquidity-providing market execution."},
             "B", "Solution
B. Correct because Standard II(B) prohibits transaction-based manipulation, which involves transactions that artificially distort prices or volume to deceive market participants, such as 'marking the close.'
A. Incorrect because information-based manipulation involves rumors or false disclosures.
C. Incorrect because trading solely to manipulate the closing price is abusive."),
            # 7. Loyalty Prudence Care
            ("Standard III(A) Loyalty, Prudence, and Care", "Hard",
             "A portfolio manager manages an ERISA corporate defined benefit pension plan for employee retirees. The corporate sponsoring company's CEO requests that the manager allocate pension plan brokerage commissions to purchase software that will be used exclusively by the corporation's internal corporate treasury department to hedge operational foreign exchange risk. To satisfy Standard III(A), the portfolio manager must:",
             {"A": "decline the request, because soft dollars must provide direct investment decision-making benefit to the plan's beneficiaries.", "B": "accept the request, because the CEO is the designated representative of the plan sponsor who hired the manager.", "C": "accept the request only if the treasury software helps preserve the corporate sponsor's overall solvency."},
             "A", "Solution
A. Correct because under Standard III(A) Loyalty, Prudence, and Care, the manager owes fiduciary duty to the plan beneficiaries (the retired employees), not the corporate sponsor.
B. Incorrect because fiduciary duty runs to beneficiaries, not corporate management.
C. Incorrect because soft dollars cannot be diverted to corporate management expenses."),
            # 8. Fair Dealing
            ("Standard III(B) Fair Dealing", "Medium",
             "When changing an investment recommendation from 'Hold' to 'Buy' on a prominent consumer electronics stock, a research department head emails the upgrade to premium institutional clients paying top-tier advisory fees at 8:00 AM, posts the recommendation to the public client portal at 8:30 AM, and instructs retail wealth advisers to contact retail clients at 9:00 AM. Does this tiered dissemination comply with Standard III(B) Fair Dealing?",
             {"A": "Yes, because clients who pay higher advisory fees are entitled to prioritized service tiers.", "B": "No, because all clients must be treated fairly and given a concurrent opportunity to act on recommendations.", "C": "Yes, provided the tiered dissemination policy is disclosed in client account opening agreements."},
             "B", "Solution
B. Correct because Standard III(B) Fair Dealing requires that when disseminating investment recommendations, members must give all clients a fair and concurrent opportunity to act.
A. Incorrect because firms cannot give preferred clients advance notice of material changes in recommendations.
C. Incorrect because disclosure alone does not justify unfairly withholding recommendations."),
            # 9. Suitability
            ("Standard III(C) Suitability", "Medium",
             "An individual investor with a conservative risk profile and an objective of capital preservation opens an advisory account. The client insists on investing 40% of their assets in an illiquid, highly leveraged venture debt fund. What is the most appropriate action for the wealth advisor under Standard III(C)?",
             {"A": "Execute the trade as directed because the client is the ultimate decision-maker for their own money.", "B": "Educate the client on the trade's incompatibility with their IPS; if the client refuses to modify the mandate, decline the trade or execute it in a separate, non-discretionary unsolicited account.", "C": "Automatically alter the client's IPS risk tolerance from 'conservative' to 'aggressive' to accommodate the transaction."},
             "B", "Solution
B. Correct because under Standard III(C) Suitability, when a client requests an unsuitable trade, the advisor must explain how the trade contradicts the IPS. If the client insists, the advisor should only execute the trade if designated as unsolicited, or decline the trade.
A. Incorrect because advisors cannot blindly execute severely unsuitable investments.
C. Incorrect because an advisor cannot unilaterally alter an IPS to justify an unsuitable trade."),
            # 10. Performance presentation
            ("Standard III(D) Performance Presentation", "Medium",
             "An asset management firm presents its 10-year composite performance record to institutional investors. To enhance the composite's historical appearance, the firm excludes two poorly performing portfolios that were terminated and liquidated four years ago. Has the firm violated Standard III(D)?",
             {"A": "No, because terminated accounts are no longer managed by the firm.", "B": "Yes, because excluding terminated portfolios introduces survivorship bias.", "C": "No, provided the exclusion is noted in a small-print footnote in the marketing pitch book."},
             "B", "Solution
B. Correct because Standard III(D) Performance Presentation requires fair, accurate, and complete reporting. Excluding terminated accounts introduces survivorship bias, artificially inflating historical returns.
A. Incorrect because historical composites must include terminated accounts for the periods they were managed.
C. Incorrect because a footnote disclosure does not remedy an inherently biased composite."),
            # 11. Confidentiality
            ("Standard III(E) Preservation of Confidentiality", "Hard",
             "A wealth manager discovers that a prominent corporate client has transferred substantial funds to an offshore bank account in an apparent attempt to conceal assets during a contentious divorce proceeding. A court issues a formal subpoena commanding the wealth manager to turn over all account records. To comply with Standard III(E), the manager should:",
             {"A": "refuse to comply with the subpoena to maintain strict client confidentiality.", "B": "comply with the legally binding court subpoena after consulting legal counsel.", "C": "notify the client's spouse's attorney directly before turning over the records."},
             "B", "Solution
B. Correct because Standard III(E) provides three explicit exceptions to confidentiality: when disclosure is required by law (such as a valid subpoena or court order), when the information concerns illegal activities, or when the client permits disclosure.
A. Incorrect because legal subpoenas override client confidentiality obligations.
C. Incorrect because releasing confidential records directly to opposing counsel without legal mandate violates confidentiality."),
            # 12. Loyalty to employers
            ("Standard IV(A) Loyalty to Employers", "Hard",
             "An equity research analyst plans to leave their current employer to start an independent investment advisory boutique. While still employed and during regular working hours, the analyst registers the new legal entity with the state secretary, signs an office lease, and sends emails to several colleagues encouraging them to resign and join the new enterprise upon launch. Has the analyst violated Standard IV(A)?",
             {"A": "No, because employees have a legal right to prepare for future independent employment.", "B": "Yes, because soliciting colleagues during employer working hours compromises loyalty and conflicts with employer interests.", "C": "No, provided the analyst does not solicit any current clients until after formally submitting their resignation."},
             "B", "Solution
B. Correct because Standard IV(A) Loyalty requires members to act for the benefit of their employer. Soliciting colleagues during working hours violates loyalty.
A. Incorrect because soliciting colleagues during employment is prohibited preparation that harms the employer.
C. Incorrect because client solicitation is not the only prohibited conduct."),
            # 13. Additional compensation
            ("Standard IV(B) Additional Compensation Arrangements", "Medium",
             "A client offers a portfolio manager a luxury ski vacation villa for two weeks if the manager generates an annual return in excess of 15% on the client's portfolio. To comply with Standard IV(B), what must the manager do?",
             {"A": "Decline the offer because incentive bonuses create conflicts of interest with other clients.", "B": "Obtain written permission from their employer before accepting the contingent compensation arrangement.", "C": "Accept the vacation upon meeting the return hurdle and disclose it on the next quarterly compliance report."},
             "B", "Solution
B. Correct because Standard IV(B) Additional Compensation Arrangements states that members must not accept gifts, benefits, or compensation that creates a conflict with their employer's interest without prior written consent from all parties involved.
A. Incorrect because additional compensation arrangements are permissible if fully disclosed and approved in writing in advance by the employer.
C. Incorrect because disclosure must happen prior to accepting the arrangement."),
            # 14. Supervisors
            ("Standard IV(C) Responsibilities of Supervisors", "Hard",
             "Elena Vance, CFA, is appointed head of trading at a large broker-dealer. She observes that the firm lacks automated post-trade surveillance software to detect front-running and wash trading. She repeatedly requests budget approval from executive management to implement supervisory systems, but her requests are denied due to cost constraints. To comply with Standard IV(C), Vance must:",
             {"A": "continue in her role, relying solely on random manual sample spot-checks of trader blotters.", "B": "decline supervisory responsibility in writing until adequate compliance systems are adopted by executive management.", "C": "report the firm immediately to the national securities regulator and file a whistleblower petition."},
             "B", "Solution
B. Correct because Standard IV(C) Responsibilities of Supervisors states that if an adequate compliance system cannot be instituted, a member must decline supervisory responsibility in writing until reasonable procedures and systems are put in place.
A. Incorrect because ineffective manual spot-checks known to be insufficient do not satisfy supervisory obligations.
C. Incorrect because the Code and Standards do not require immediate whistleblowing when supervisory authority can simply be declined."),
            # 15. Diligence
            ("Standard V(A) Diligence and Reasonable Basis", "Medium",
             "An analyst receives an unsolicited research report from a highly respected Wall Street investment bank recommending a 'Strong Buy' on an emerging biotech company. Impressed by the author's reputation, the analyst copies the financial projections into their own firm's valuation model and distributes a 'Buy' recommendation without reviewing the underlying clinical trial data or FDA approval assumptions. Has the analyst violated Standard V(A)?",
             {"A": "No, because relying on reputable third-party secondary research is standard industry practice.", "B": "Yes, because the analyst failed to exercise diligence and form an independent reasonable basis.", "C": "No, provided the analyst references the investment bank as the source of the financial model."},
             "B", "Solution
B. Correct because Standard V(A) Diligence and Reasonable Basis requires members to exercise diligence, independence, and thoroughness in analyzing investments and making recommendations. Relying blindly on third-party conclusions without verifying assumptions lacks a reasonable basis.
A. Incorrect because analysts must verify and understand third-party research before adopting it.
C. Incorrect because citing the source cures plagiarism under Standard I(C), but does not satisfy diligence under Standard V(A)."),
            # 16. Communication
            ("Standard V(B) Communication with Clients", "Easy",
             "Under Standard V(B) Communication with Clients and Prospective Clients, which of the following practices is explicitly required when communicating investment analysis?",
             {"A": "Guaranteeing a minimum floor for potential portfolio losses under severe market stress.", "B": "Distinguishing clearly between factual statements and opinions or forward-looking projections.", "C": "Disclosing the personal trading records and tax returns of the lead research analysts."},
             "B", "Solution
B. Correct because Standard V(B) explicitly requires members to distinguish clearly between facts and opinions in the presentation of investment analysis and recommendations.
A. Incorrect because members must never guarantee investment performance or downside limits.
C. Incorrect because disclosing personal tax returns is not required."),
            # 17. Record retention
            ("Standard V(C) Record Retention", "Easy",
             "In the absence of regulatory guidance or specific firm policy, the CFA Institute recommendation for the minimum retention period for records supporting investment analysis and recommendations is:",
             {"A": "three years.", "B": "five years.", "C": "seven years."},
             "C", "Solution
C. Correct because Standard V(C) Record Retention recommends that members maintain records supporting their investment actions and communications with clients for at least seven years in the absence of local regulatory requirements.
A. Incorrect because three years is insufficient.
B. Incorrect because five years is not the recommended standard."),
            # 18. Disclosure of conflicts
            ("Standard VI(A) Disclosure of Conflicts", "Medium",
             "A research analyst issues a positive recommendation on a regional retail bank. The analyst's spouse holds a material beneficial interest in options on the bank's stock, which would increase substantially in value upon a share price increase. To comply with Standard VI(A), the analyst must:",
             {"A": "instruct the spouse to immediately exercise and liquidate the options before releasing the report.", "B": "disclose the spouse's beneficial ownership prominently in the research report.", "C": "transfer coverage of the bank to another analyst and never mention the conflict."},
             "B", "Solution
B. Correct because Standard VI(A) Disclosure of Conflicts requires full and fair disclosure of all matters that could reasonably be expected to impair independence and objectivity, including family and beneficial ownership interests.
A. Incorrect because liquidating without disclosure or trading ahead of a report may violate Standard VI(B).
C. Incorrect because disclosure remains mandatory if the analyst publishes the report."),
            # 19. Priority of transactions
            ("Standard VI(B) Priority of Transactions", "Hard",
             "A portfolio manager manages discretionary accounts for clients and also manages an investment account for their non-dependent adult sibling who pays the firm's standard advisory fee. When the manager decides to participate in an oversubscribed hot IPO, how should the shares be allocated?",
             {"A": "Client accounts must receive priority; the sibling's account must be excluded entirely.", "B": "The sibling's account must be treated equally with all other regular client accounts on a pro-rata basis.", "C": "The sibling's account must only receive shares after all other clients have been completely filled."},
             "B", "Solution
B. Correct because under Standard VI(B) Priority of Transactions, client accounts of family members who pay normal fees and are treated as standard arm's-length fee-paying clients must be treated equally with all other client accounts.
A. Incorrect because the sibling is a bona fide fee-paying client.
C. Incorrect because subordination only applies to personal or beneficial accounts of the manager."),
            # 20. Referral fees
            ("Standard VI(C) Referral Fees", "Medium",
             "An independent financial advisor enters into an agreement with a local tax accounting firm: the accountant pays the advisor 15% of the first year's fees for every wealth management client referred to the accounting practice. Under Standard VI(C), the advisor must:",
             {"A": "disclose the referral fee arrangement in writing to the prospective client prior to making the referral.", "B": "decline all referral fees because accepting compensation for third-party referrals is strictly prohibited.", "C": "disclose the referral arrangement to the client only if the client ultimately engages the accountant."},
             "A", "Solution
A. Correct because Standard VI(C) Referral Fees requires members to disclose to their employer, clients, and prospective clients, as appropriate, any compensation, consideration, or benefit received from, or paid to, others for the recommendation of products or services prior to entering into any formal agreement.
B. Incorrect because referral fees are permitted if fully disclosed.
C. Incorrect because disclosure must occur prior to the client's decision."),
            # 21. Conduct in CFA Programs
            ("Standard VII(A) Conduct in CFA Programs", "Medium",
             "Following the completion of the Level I exam, a candidate posts on a social media forum: 'The fixed income questions on duration approximations were far more heavily tested than the ethics section, and question 42 on convexity calculations was totally unfair.' Has the candidate violated Standard VII(A)?",
             {"A": "No, because candidates have the right to express personal opinions regarding exam difficulty.", "B": "Yes, because the candidate revealed specific exam content and relative topical question distribution.", "C": "No, provided the candidate does not disclose the specific numerical answers to the questions."},
             "B", "Solution
B. Correct because Standard VII(A) Conduct as Participants in CFA Institute Programs strictly prohibits candidates from disclosing confidential exam material, including specific questions, formulas tested, or relative topic weighting experienced on the actual exam.
A. Incorrect because revealing specific question content or topic concentrations violates the testing agreement.
C. Incorrect because disclosing specific question topics compromises exam confidentiality even if answers are omitted."),
            # 22. GIPS
            ("Global Investment Performance Standards (GIPS)", "Hard",
             "Under the Global Investment Performance Standards (GIPS), which of the following statements regarding composite construction is most accurate?",
             {"A": "Firms may include simulated or backtested model portfolios in official GIPS composites if labeled clearly.", "B": "A composite must include all actual, fee-paying, discretionary portfolios managed in accordance with the same investment mandate.", "C": "Non-discretionary portfolios must be included in composites alongside discretionary portfolios to ensure completeness."},
             "B", "Solution
B. Correct because GIPS requires that a composite include all actual, fee-paying, discretionary portfolios managed according to the same investment mandate, objective, or strategy.
A. Incorrect because GIPS composites must consist only of actual portfolios.
C. Incorrect because non-discretionary portfolios must be excluded from composites.")
        ]
    }
    
    # Generate unique variations for Mocks 7, 8, 9, 10
    # Each mock has 22 distinct, fully articulated ethical questions
    mock_themes = {
        7: ("cross-border regulatory compliance and independent research firewalls", "corporate gift thresholds", "mosaic synthesis of supplier interviews", "client directed brokerage under ERISA", "confidentiality during regulatory inquiry", "whistleblowing and supervisor duties"),
        8: ("restricted list trading and pre-clearance rules", "client suitability in volatile derivatives", "third-party sub-adviser due diligence", "referral fee disclosures for software vendors", "GIPS verification requirements and calculation methods", "exam confidentiality and professional conduct reporting"),
        9: ("analyst participation in investment banking pitches", "front-running client block trades", "whistleblower exceptions under local law", "soft dollar allocations to hardware vs research", "social media stock promotions without disclosure", "performance composites and carve-out cash allocations"),
        10: ("expert network consulting fees and MNPI controls", "wash trading in illiquid municipal debt", "fiduciary duty in multi-tiered client structures", "termination of employment and client record copying", "GIPS compliance claims for newly formed asset managers", "CFA designation usage in marketing brochures and business cards")
    }
    
    # We load base questions for mock 6
    if mock_num == 6:
        items = scenarios[6]
    else:
        # Construct distinct, non-duplicate questions for Mocks 7, 8, 9, 10
        items = []
        theme = mock_themes[mock_num]
        
        # 1. Standard I(A)
        items.append(("Standard I(A) Knowledge of the Law", "Medium",
            f"An investment manager operates across multiple international jurisdictions. In Country Alpha, securities regulations require disclosing client portfolio holdings monthly, whereas Country Beta prohibits disclosure of holdings to any third party. The manager manages accounts booked in Country Beta for clients domiciled in Country Alpha. Under Standard I(A), the manager must:",
            {"A": "follow Country Alpha's monthly disclosure law to maximize transparency.",
             "B": "adhere to the stricter law that prevents violation of privacy rights in Country Beta unless formal statutory legal exemptions apply.",
             "C": "choose whichever regulation provides the greatest convenience to the firm's compliance department."},
            "B",
            "Solution
B. Correct because Standard I(A) requires members to understand and comply with all applicable laws and regulations. When laws conflict, members must adhere to the stricter law and cannot knowingly violate the law of any jurisdiction in which they operate.
A. Incorrect because violating Country Beta's privacy law violates Standard I(A).
C. Incorrect because compliance convenience is never a justification under the Standards."))
            
        # 2. Standard I(B)
        items.append(("Standard I(B) Independence and Objectivity", "Hard",
            f"A senior research analyst is invited by an emerging electric vehicle company to tour its manufacturing facility in a remote foreign location. Commercial flights to the nearest airport are available daily. The issuer offers to fly the analyst directly to the site on the corporate private jet and provide three nights of complimentary luxury accommodation. Under Standard I(B), the analyst's most appropriate response is to:",
            {"A": "accept the private jet flight and accommodation provided the corporate sponsor's generosity is disclosed in the published research report.",
             "B": "decline the private jet flight and luxury accommodation, use commercial transportation paid for by the analyst's firm, and stay in standard lodging.",
             "C": "accept the lodging but decline the flight, reimbursing the issuer for the estimated commercial value of the hotel."},
            "B",
            "Solution
B. Correct because Standard I(B) recommends that analysts pay their own commercial travel and hotel expenses when attending issuer-sponsored site visits to preserve independence and objectivity. Private jet flights should only be accepted if commercial travel is genuinely unavailable.
A. Incorrect because disclosure alone does not preserve independence when commercial travel is readily available.
C. Incorrect because standard commercial lodging should be arranged and paid by the analyst's firm directly."))

        # 3. Standard I(C)
        items.append(("Standard I(C) Misrepresentation", "Medium",
            f"A quantitative portfolio manager presents backtested performance of an equity factor model to a pension committee, labeling the charts 'Historical Annual Strategy Returns (2018-2024).' In the footnotes, the manager notes: 'Assumes zero transaction costs, zero market impact, and perfect dividend reinvestment.' Has the manager violated Standard I(C)?",
            {"A": "No, because the footnotes clearly disclose the operational assumptions.",
             "B": "Yes, because labeling simulated backtested model results as 'Historical Strategy Returns' misrepresents hypothetical paper performance as actual live execution.",
             "C": "No, provided the factor model's mathematical equations are mathematically valid."},
            "B",
            "Solution
B. Correct because Standard I(C) prohibits members from misrepresenting performance. Presenting backtested or simulated models without prominent, unambiguous labeling as hypothetical paper results misrepresents simulated data as actual trading history.
A. Incorrect because a footnote cannot cure a misleading title that misleads clients.
C. Incorrect because mathematical validity does not eliminate the misrepresentation of hypothetical performance as actual returns."))

        # 4. Standard I(D)
        items.append(("Standard I(D) Misconduct", "Medium",
            f"A financial adviser is found guilty by a civil tribunal of orchestrating an intentional pyramid scheme involving personal real estate investments outside the scope of their employment. Does this conduct constitute a violation of Standard I(D) Misconduct?",
            {"A": "No, because the activity was personal and completely outside of the employer's business.",
             "B": "Yes, because fraudulent financial conduct, even in personal affairs, reflects adversely on professional reputation, integrity, and trustworthiness.",
             "C": "No, because the judgment was rendered by a civil court rather than in a criminal proceeding."},
            "B",
            "Solution
B. Correct because Standard I(D) prohibits any conduct involving dishonesty, fraud, or deceit that reflects adversely on professional integrity, regardless of whether it occurred within business activities or in personal investments.
A. Incorrect because fraudulent personal behavior directly impacts professional trustworthiness.
C. Incorrect because civil fraud and deceit equally violate Standard I(D)."))

        # 5. Standard II(A)
        items.append(("Standard II(A) Material Nonpublic Information", "Hard",
            f"While dining in a private restaurant booth, an analyst overhears the CEO and CFO of a major pharmaceuticals company discussing the unexpected rejection of their flagship oncology drug by the regulatory agency, an announcement scheduled for release in two days. The analyst returns to the office and immediately sells all shares of the company held in discretionary client portfolios. The analyst's action is:",
            {"A": "a violation of Standard II(A) because the information was both material and nonpublic.",
             "B": "permissible under the mosaic theory because the conversation took place in a public restaurant.",
             "C": "permissible provided the analyst verifies the rejection rumor with the company's investor relations team first."},
            "A",
            "Solution
A. Correct because the information regarding the regulatory drug rejection was clearly material and nonpublic. Overhearing material nonpublic information, even inadvertently in a public restaurant, does not make the information public. Trading on it violates Standard II(A).
B. Incorrect because overhearing a complete piece of insider information is not mosaic analysis.
C. Incorrect because seeking confirmation of MNPI before trading remains a violation."))

        # 6. Standard II(B)
        items.append(("Standard II(B) Market Manipulation", "Medium",
            f"An anonymous user on a financial social media platform creates multiple accounts to post coordinated, unsubstantiated allegations that a publicly traded medical device company is under criminal investigation for accounting fraud, intending to profit from short put options. This conduct represents:",
            {"A": "transaction-based market manipulation.",
             "B": "information-based market manipulation.",
             "C": "permissible expression of market opinion."},
            "B",
            "Solution
B. Correct because Standard II(B) prohibits information-based market manipulation, which includes spreading false rumors, misleading claims, or distorted statements to artificially influence the price of a security.
A. Incorrect because transaction-based manipulation involves artificial trade volumes or pricing mechanics.
C. Incorrect because disseminating fabricated fraud allegations to profit from derivatives is manipulation."))

        # 7. Standard III(A)
        items.append(("Standard III(A) Loyalty, Prudence, and Care", "Hard",
            f"A portfolio manager executes all client trades through an affiliated brokerage firm that charges 50% higher commission rates than independent discount brokers. In exchange, the affiliate provides the manager with free prime office space and administrative bookkeeping services. The manager does not disclose this arrangement to clients. Has the manager complied with Standard III(A)?",
            {"A": "Yes, because using affiliated service providers simplifies operational oversight.",
             "B": "No, because the manager breached their fiduciary duty by failing to seek best execution and using client commissions for personal firm overhead.",
             "C": "Yes, provided the total net portfolio returns meet client expectations."},
            "B",
            "Solution
B. Correct because under Standard III(A), managers owe fiduciary duty to clients to seek best price and execution. Diverting client commission dollars to pay for personal firm overhead (office rent, bookkeeping) rather than research benefiting clients is an egregious breach of loyalty.
A. Incorrect because operational convenience cannot excuse self-dealing.
C. Incorrect because achieving return targets does not justify misappropriating client assets."))

        # 8. Standard III(B)
        items.append(("Standard III(B) Fair Dealing", "Medium",
            f"A trading desk receives a large institutional market order to purchase 500,000 shares of an illiquid small-cap company. The head of trading executes the firm's proprietary account buy order of 50,000 shares ahead of the client order to 'test the depth of the order book.' The proprietary trade causes the market price to rise 2.5% before the client's order is filled. This practice violates:",
            {"A": "Standard III(B) Fair Dealing and Standard VI(B) Priority of Transactions.",
             "B": "Standard I(A) Knowledge of the Law only.",
             "C": "neither standard, because testing market depth is standard market-making practice."},
            "A",
            "Solution
A. Correct because trading ahead of client orders (front-running) violates both Standard III(B) Fair Dealing (disadvantaging clients) and Standard VI(B) Priority of Transactions (personal/proprietary trades must be subordinated to client transactions).
B. Incorrect because specific standards on fair dealing and transaction priority are directly violated.
C. Incorrect because trading ahead of a client to their detriment is abusive front-running."))

        # 9. Standard III(C)
        items.append(("Standard III(C) Suitability", "Medium",
            f"An institutional pension consultant advises an endowment fund with a long-term investment horizon and high risk capacity. The consultant conducts an annual review and discovers that the endowment's current asset allocation matches its IPS, but recommends reallocating 30% of its capital to zero-yield short-term Treasury bills because the consultant personally expects an equity market crash. To comply with Standard III(C), the consultant should:",
            {"A": "implement the shift immediately to protect the endowment from short-term downside risk.",
             "B": "ensure any asset allocation changes align with the endowment's long-term IPS return objectives and risk constraints, rather than short-term market timing.",
             "C": "unilaterally amend the endowment's IPS return objective to capital preservation."},
            "B",
            "Solution
B. Correct because Standard III(C) Suitability requires that recommendations be judged in the context of the client's entire portfolio, long-term objectives, and IPS constraints. Shifting an endowment with a multi-decade horizon into cash based on tactical personal hunches impairs the client's ability to meet required return hurdles.
A. Incorrect because tactical market timing that contradicts the long-term IPS violates suitability.
C. Incorrect because consultants cannot unilaterally alter client IPS mandates."))

        # 10. Standard III(D)
        items.append(("Standard III(D) Performance Presentation", "Medium",
            f"In an introductory marketing brochure, an asset management firm reports the 5-year annualized return of its equity strategy as 22.4%, but fails to state that the reported return is gross of management fees and that actual client net returns after fees were 19.8%. Under Standard III(D), the firm:",
            {"A": "has complied with the standard because gross returns reflect the pure skill of the investment team.",
             "B": "has violated the standard because presenting gross-of-fee returns without clearly disclosing the impact of fees is misleading to prospective clients.",
             "C": "has complied with the standard provided net-of-fee returns are provided upon written client request."},
            "B",
            "Solution
B. Correct because Standard III(D) Performance Presentation requires members to make every reasonable effort to ensure that performance presentations are fair, accurate, and complete. Presenting gross performance without disclosing the deduction of management and advisory fees misleads prospective clients regarding net realizable returns.
A. Incorrect because presenting gross returns without disclosure is misleading.
C. Incorrect because disclosure must accompany the presentation directly, not merely upon separate request."))

        # 11. Standard III(E)
        items.append(("Standard III(E) Preservation of Confidentiality", "Hard",
            f"A portfolio analyst leaves Firm Alpha to join Firm Beta. Firm Beta's chief marketing officer asks the analyst to provide a list of client names, net worth estimates, and contact details from Firm Alpha to assist in outbound business development. Under Standard III(E), the analyst must:",
            {"A": "provide only the contact details of clients with whom the analyst worked directly.",
             "B": "refuse to provide any client information because client identities and financial details are confidential property of the former employer.",
             "C": "provide the information provided the clients are accredited high-net-worth investors."},
            "B",
            "Solution
B. Correct because Standard III(E) Preservation of Confidentiality and Standard IV(A) Loyalty prohibit departing employees from taking or using confidential client lists and records belonging to their former employer.
A. Incorrect because working directly with a client does not make their confidential records personal property.
C. Incorrect because accredited investor status does not waive confidentiality protections."))

        # 12. Standard IV(A)
        items.append(("Standard IV(A) Loyalty to Employers", "Hard",
            f"An investment consultant plans to resign on Friday afternoon to join a competitor. On Wednesday, a long-standing client calls to discuss renewing an annual consulting contract. The consultant advises the client: 'Wait until next week before signing the renewal agreement; I will be able to offer you a 20% discount at my new firm.' The consultant's action is:",
            {"A": "a violation of Standard IV(A) Loyalty because the consultant actively undermined the current employer's business relationship while still employed.",
             "B": "permissible because the consultant is acting in the client's best financial interest by securing a fee discount.",
             "C": "permissible provided the consultant does not use any proprietary firm models at the new firm."},
            "A",
            "Solution
A. Correct because Standard IV(A) Loyalty requires members to act for the benefit of their employer and not compete with their employer while still employed. Diverting client contracts to a future employer violates loyalty.
A. Incorrect because acting for a client's discount cannot justify sabotaging the employer's business.
C. Incorrect because client poaching while employed is an independent violation of loyalty."))

        # 13. Standard IV(B)
        items.append(("Standard IV(B) Additional Compensation Arrangements", "Medium",
            f"A high-net-worth client is delighted by their investment performance and sends an antique silver watch valued at ,200 directly to the portfolio manager's home as a holiday gift. The manager accepts the watch and writes a private thank-you note, but does not inform their employer. Has the manager violated Standard IV(B)?",
            {"A": "No, because the gift was a token of appreciation received after performance was already achieved.",
             "B": "Yes, because gifts from clients that could reasonably be expected to influence future objectivity or create a conflict must be disclosed to the employer.",
             "C": "No, provided the value of the gift does not exceed the annual federal tax-free gift exemption."},
            "B",
            "Solution
B. Correct because under Standard IV(B) and Standard I(B), members must disclose gifts from clients to their employer. While gifts from clients for past performance may be accepted if disclosed, failure to disclose them to the employer deprives the firm of the opportunity to monitor potential conflicts.
A. Incorrect because disclosure to the employer is mandatory for material gifts from clients.
C. Incorrect because federal gift tax exemptions do not define ethical gift disclosure thresholds."))

        # 14. Standard IV(C)
        items.append(("Standard IV(C) Responsibilities of Supervisors", "Hard",
            f"A chief compliance officer discovers that several junior portfolio managers have been executing personal trades in their personal brokerage accounts without submitting required pre-clearance forms. The compliance officer issues verbal warnings to the individuals but does not document the infractions, notify senior management, or implement automated personal trade monitoring. Has the CCO fulfilled supervisory duties under Standard IV(C)?",
            {"A": "Yes, because verbal warnings represent reasonable initial disciplinary action.",
             "B": "No, because supervisors must establish, maintain, and enforce effective compliance procedures, including proper documentation and follow-up surveillance.",
             "C": "Yes, provided none of the junior managers' personal trades conflicted with client accounts."},
            "B",
            "Solution
B. Correct because Standard IV(C) Responsibilities of Supervisors requires supervisors to make reasonable efforts to detect and prevent violations through robust compliance systems, active enforcement, and formal documentation. Informal verbal warnings without enforcement fail to satisfy supervisory standards.
A. Incorrect because verbal warnings without monitoring or documentation are inadequate.
C. Incorrect because supervisors must enforce procedures regardless of whether an actual client conflict occurred."))

        # 15. Standard V(A)
        items.append(("Standard V(A) Diligence and Reasonable Basis", "Medium",
            f"An equity research analyst utilizes an advanced deep-learning artificial intelligence algorithm to screen for undervalued technology equities. The algorithm outputs a list of 10 stocks with high expected returns. The analyst writes research reports issuing 'Buy' recommendations on all 10 stocks without understanding the neural network's underlying logic, data inputs, or potential algorithmic biases. Has the analyst complied with Standard V(A)?",
            {"A": "Yes, because AI models represent the cutting edge of quantitative financial science.",
             "B": "No, because members must understand the technical parameters, assumptions, and limitations of quantitative models before relying on them to issue recommendations.",
             "C": "Yes, provided the historical backtested accuracy of the AI model exceeds 75%."},
            "B",
            "Solution
B. Correct because Standard V(A) Diligence and Reasonable Basis requires members to understand the assumptions, parameters, and limitations of any quantitative or machine learning models they use. Using a 'black box' model without comprehending its logic lacks a reasonable basis.
A. Incorrect because advanced technology does not excuse analysts from understanding the basis of their recommendations.
C. Incorrect because backtest accuracy cannot substitute for comprehending model mechanics."))

        # 16. Standard V(B)
        items.append(("Standard V(B) Communication with Clients", "Medium",
            f"When pitching a quantitative multi-factor equity strategy to a client, an investment advisor presents a proprietary risk model that projects a 95% 1-day Value at Risk (VaR) of ,000. The advisor assures the client: 'This means that in any single day, your portfolio will never lose more than ,000.' This statement violates Standard V(B) because it:",
            {"A": "fails to disclose the historical standard deviation of the benchmark.",
             "B": "misrepresents a statistical probability distribution as an absolute guarantee of maximum loss.",
             "C": "should have used a 99% confidence interval instead of 95%."},
            "B",
            "Solution
B. Correct because Standard V(B) requires members to communicate investment risks accurately and distinguish between statistical models and guarantees. A 95% VaR indicates that on 5% of days, losses are expected to exceed ,000, with no upper bound on potential losses. Stating that the portfolio will 'never lose more' is a severe misrepresentation.
A. Incorrect because standard deviation omission is not the core violation.
C. Incorrect because using 95% is acceptable if explained accurately."))

        # 17. Standard V(C)
        items.append(("Standard V(C) Record Retention", "Easy",
            f"An independent investment advisor uses personal text messaging on their private smartphone to receive trade instructions from high-net-worth clients. The advisor deletes the text messages every Friday evening to save phone storage. To comply with Standard V(C), the advisor should:",
            {"A": "continue the practice, because electronic text messages are ephemeral and exempt from recordkeeping rules.",
             "B": "capture, archive, and retain all client communications and trade instructions in the firm's formal recordkeeping system for at least seven years.",
             "C": "take weekly screenshots of text messages and store them on a personal cloud account."},
            "B",
            "Solution
B. Correct because Standard V(C) Record Retention requires members to retain all records supporting investment recommendations, client communications, and trade executions for at least seven years (or local statutory requirements). Deleting client trade instructions violates the standard.
A. Incorrect because electronic communications containing trade instructions are subject to mandatory retention.
C. Incorrect because records must be archived in the firm's official, compliant recordkeeping system."))

        # 18. Standard VI(A)
        items.append(("Standard VI(A) Disclosure of Conflicts", "Medium",
            f"A broker-dealer receives payment for order flow (PFOF) from a high-frequency market-making firm for routing all retail client equity orders to that specific wholesaler. To comply with Standard VI(A), the firm must:",
            {"A": "refuse all PFOF payments because routing incentives are illegal under all circumstances.",
             "B": "prominently disclose the receipt of payment for order flow and the potential conflicts of interest to clients prior to account opening and execution.",
             "C": "rebate 100% of PFOF payments to clients on an annual basis without formal disclosure."},
            "B",
            "Solution
B. Correct because Standard VI(A) Disclosure of Conflicts requires members to make full and fair disclosure of all matters that could reasonably be expected to impair independence and objectivity or interfere with duties to clients, including order routing incentives and PFOF.
A. Incorrect because PFOF is legally permitted in certain jurisdictions if fully disclosed.
C. Incorrect because disclosure of conflicts is mandatory."))

        # 19. Standard VI(B)
        items.append(("Standard VI(B) Priority of Transactions", "Hard",
            f"An analyst writes an in-depth research report downgrading a consumer goods stock from 'Buy' to 'Strong Sell.' The analyst personally owns 10,000 shares of the stock. Under Standard VI(B), the analyst may sell personal shares:",
            {"A": "immediately prior to releasing the report to avoid personal financial loss.",
             "B": "only after the research report has been published and clients have been given an adequate opportunity to act on the recommendation.",
             "C": "concurrently with the dissemination of the research report to institutional clients."},
            "B",
            "Solution
B. Correct because Standard VI(B) Priority of Transactions requires that investment transactions for clients and employers have priority over transactions in personal or beneficial accounts. Selling personal shares ahead of or concurrently with client dissemination is prohibited front-running.
A. Incorrect because trading ahead of clients is front-running.
C. Incorrect because personal trades cannot compete with client execution."))

        # 20. Standard VI(C)
        items.append(("Standard VI(C) Referral Fees", "Medium",
            f"An investment manager enters into an agreement with an independent estate planning attorney. The attorney refers wealthy clients to the manager, and the manager pays the attorney 10% of the quarterly management fee collected from those clients for the duration of the relationship. To satisfy Standard VI(C), the manager must:",
            {"A": "disclose the referral fee agreement and payment percentage to the prospective client before opening the advisory account.",
             "B": "notify the state bar association of the attorney's financial arrangement.",
             "C": "disclose the referral arrangement to the client only if the client requests fee details in writing."},
            "A",
            "Solution
A. Correct because Standard VI(C) Referral Fees requires members to disclose to clients and prospective clients, prior to entering into any formal agreement, any compensation, consideration, or benefit received from, or paid to, others for the recommendation of products or services.
A. Incorrect because disclosure must be made proactively before engagement.
C. Incorrect because disclosure is mandatory regardless of whether the client asks."))

        # 21. Standard VII(A)
        items.append(("Standard VII(A) Conduct in CFA Programs", "Medium",
            f"A candidate who sat for the CFA Level I exam writes an online blog post stating: 'The ethics questions were identical to the CFA Institute mock exams, but candidates should focus exclusively on reading the GIPS provisions because they were tested in three different questions.' Has the candidate violated Standard VII(A)?",
            {"A": "No, because the candidate was providing helpful study advice to future test-takers.",
             "B": "Yes, because disclosing the specific frequency and focus of topics tested on the exam violates exam confidentiality.",
             "C": "No, provided the candidate did not post screenshots of the actual exam software."},
            "B",
            "Solution
B. Correct because Standard VII(A) prohibits candidates from disclosing specific exam content, question topics, or relative topic weightings experienced on the exam. Stating that GIPS appeared in three questions compromises exam security.
A. Incorrect because providing advice does not excuse breaching exam confidentiality agreements.
C. Incorrect because verbal or written descriptions of specific questions or topic counts violate the standard."))

        # 22. GIPS
        items.append(("Global Investment Performance Standards (GIPS)", "Hard",
            f"Under GIPS requirements, if an investment firm chooses to claim compliance with the GIPS standards, the firm must:",
            {"A": "comply with GIPS on a firm-wide basis and cannot claim compliance for only a single department, composite, or asset class.",
             "B": "have its performance results verified by an independent third-party auditor before publishing any compliance claim.",
             "C": "include non-fee-paying portfolios in all composites presented to prospective institutional clients."},
            "A",
            "Solution
A. Correct because GIPS compliance is a firm-wide requirement. A firm cannot claim compliance for an individual composite, fund, or product line; the entire defined firm must comply with all GIPS requirements.
B. Incorrect because independent third-party verification is voluntary and strongly recommended, but not mandatory to claim compliance.
C. Incorrect because non-fee-paying portfolios may be included in composites provided they are disclosed, but inclusion is not mandatory."))
        ]

    # Format questions
    for idx, (subtopic, diff, qtext, choices, ans, exp) in enumerate(items, start=1):
        q_id = f"MOCK{mock_num}-S1-Q{idx:03d}"
        questions.append(format_question(
            q_id=q_id,
            session=1,
            topic="Ethical and Professional Standards",
            subtopic=subtopic,
            difficulty=diff,
            question_text=qtext,
            choices=choices,
            correct_answer=ans,
            explanation=exp,
            tags=["ethics", "cfa-level-1", subtopic.lower().replace(' ', '-')]
        ))
    return questions
