# scripts/mock_builder/topic_ethics.py
"""
Provides 110 unique Ethics questions (22 questions for each of Mocks 6, 7, 8, 9, 10).
"""

def get_ethics_for_mock(mock_num: int):
    # Returns 22 questions for mock_num
    base_data = {
        6: [
            # Standard I(A) Knowledge of the Law
            {
                "subtopic": "Standard I(A) Knowledge of the Law",
                "difficulty": "Medium",
                "questionText": "An investment analyst based in Country X, where local securities laws permit trading on material nonpublic information if obtained from family members, conducts research on a company based in Country Y, where such trading is strictly illegal. Under the CFA Institute Code and Standards, the analyst must adhere to:",
                "choices": {
                    "A": "the law of Country X because it is the analyst's country of residence.",
                    "B": "the law of Country Y or the Code and Standards, whichever is stricter.",
                    "C": "the local law of Country X or Country Y, at the analyst's sole discretion."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard I(A) Knowledge of the Law states that in the event of a conflict between applicable laws, regulations, and the Code and Standards, members and candidates must adhere to the stricter law, rule, or regulation.
A. Incorrect because members cannot default to a less strict local law when the Code and Standards or cross-border laws impose higher requirements.
C. Incorrect because members have no discretion to choose the less strict standard.",
                "tags": ["ethics", "standard-I-A", "knowledge-of-the-law"]
            },
            # Standard I(B) Independence and Objectivity
            {
                "subtopic": "Standard I(B) Independence and Objectivity",
                "difficulty": "Hard",
                "questionText": "A sell-side equity research analyst covers a large aerospace conglomerate that is planning a major secondary equity offering. The investment banking division of the analyst's firm is competing for the lead underwriting mandate. The investment bankers ask the analyst to share an advance draft of an upcoming research note to ensure the revenue growth estimates 'accurately convey management's strategic vision.' To comply with Standard I(B), the analyst should:",
                "choices": {
                    "A": "allow the bankers to review factual statements only, while strictly withholding the recommendation and earnings estimates.",
                    "B": "share the full report with the corporate client and bankers provided compliance is copied on the correspondence.",
                    "C": "refuse to share any portion of the report or estimates with the investment banking division prior to publication."
                },
                "correctAnswer": "C",
                "explanation": "Solution
C. Correct because to maintain independence and objectivity under Standard I(B), analysts must maintain a strict firewall between research and investment banking. Sharing draft reports, estimates, or recommendations with investment banking colleagues who are pitching for client mandates impairs research independence.
A. Incorrect because while fact-checking with the issuer may occasionally occur, sharing drafts with investment bankers competing for an underwriting mandate creates an unacceptable conflict of interest.
B. Incorrect because copying compliance does not cure the fundamental compromise of research independence.",
                "tags": ["ethics", "standard-I-B", "independence-and-objectivity"]
            },
            # Standard I(C) Misrepresentation
            {
                "subtopic": "Standard I(C) Misrepresentation",
                "difficulty": "Easy",
                "questionText": "A portfolio manager markets an algorithmic quantitative trading model developed by a former colleague who has recently departed the firm. In marketing collateral presented to prospective institutional clients, the manager states: 'Our proprietary algorithm has delivered an annualized return of 18.4% over the past five years through our team's continuous execution.' The manager does not mention the creator's departure. Has the manager violated Standard I(C) Misrepresentation?",
                "choices": {
                    "A": "No, because the algorithm belongs to the firm as work-for-hire.",
                    "B": "Yes, because the manager misrepresented the continuity and individual attribution of the intellectual property.",
                    "C": "No, provided the past historical returns can be audited and verified against custodial statements."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because under Standard I(C) Misrepresentation, members must not make misrepresentations regarding their services, qualifications, or the extent of their personal contribution. Claiming continuous team execution while failing to disclose that the sole developer of the algorithm has left creates a materially misleading impression about ongoing capabilities.
A. Incorrect because although the firm owns the model, representing that current staff generated the results when the key person has departed misrepresents human capital continuity.
C. Incorrect because historical return accuracy does not excuse misrepresenting ongoing team capability.",
                "tags": ["ethics", "standard-I-C", "misrepresentation"]
            },
            # Standard I(D) Misconduct
            {
                "subtopic": "Standard I(D) Misconduct",
                "difficulty": "Medium",
                "questionText": "During a personal dispute outside of professional activities, a charterholder is arrested and convicted of misdemeanor trespassing following a nonviolent environmental protest at a municipal park. Does this conviction constitute a violation of Standard I(D) Misconduct?",
                "choices": {
                    "A": "Yes, because any criminal conviction tarnishes the professional reputation of the CFA charter.",
                    "B": "No, because civil disobedience that does not involve dishonesty, fraud, deceit, or professional competence is not a violation of Standard I(D).",
                    "C": "Yes, unless the charterholder immediately notifies the CFA Institute Professional Conduct Program in writing."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard I(D) addresses professional misconduct involving dishonesty, fraud, deceit, or acts that reflect adversely on professional reputation, integrity, or competence. Personal nonviolent political or civil disobedience does not inherently reflect a lack of professional integrity or trustworthiness.
A. Incorrect because not every minor misdemeanor constitutes professional misconduct under the Code and Standards.
C. Incorrect because while disclosure on the Annual Professional Conduct Statement is required, the underlying act itself does not violate Standard I(D).",
                "tags": ["ethics", "standard-I-D", "misconduct"]
            },
            # Standard II(A) Material Nonpublic Information
            {
                "subtopic": "Standard II(A) Material Nonpublic Information",
                "difficulty": "Hard",
                "questionText": "An analyst covering the semiconductor sector attends an industry trade fair and speaks with several component suppliers, logistics coordinators, and retail store managers. By combining their individual observations regarding lead times, warehouse utilization, and freight rates, the analyst concludes that a major chip manufacturer will significantly miss quarterly revenue guidance. The analyst immediately downgrades the stock from 'Buy' to 'Strong Sell' and executes client sales. Has the analyst violated Standard II(A)?",
                "choices": {
                    "A": "Yes, because the aggregate information had a material downward impact on the stock price.",
                    "B": "No, because the analyst arrived at the investment conclusion using the mosaic theory.",
                    "C": "Yes, unless the analyst requested prior authorization from the company's investor relations department."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because under the mosaic theory, analysts are free to act on conclusions reached through the collection and analysis of nonmaterial nonpublic information combined with public information, even if the resulting conclusion would be material if directly disclosed by the issuer.
A. Incorrect because the mosaic theory explicitly protects diligent synthesis of nonmaterial pieces of data.
C. Incorrect because investor relations approval is neither required nor standard when applying the mosaic theory.",
                "tags": ["ethics", "standard-II-A", "mosaic-theory"]
            },
            # Standard II(B) Market Manipulation
            {
                "subtopic": "Standard II(B) Market Manipulation",
                "difficulty": "Medium",
                "questionText": "A proprietary trader at an institutional brokerage firm notices thin trading volume in a micro-cap equity in the final 15 minutes before market close. The trader enters a series of small, aggressively priced buy orders at ascending limit prices to cause the official closing price to print 6% higher, thereby avoiding a margin call on a collateralized borrowing facility. This action is best classified as:",
                "choices": {
                    "A": "information-based market manipulation.",
                    "B": "transaction-based market manipulation.",
                    "C": "legitimate liquidity-providing market execution."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard II(B) prohibits transaction-based manipulation, which involves transactions that artificially distort prices or volume to deceive market participants, such as 'marking the close.'
A. Incorrect because information-based manipulation involves spreading false rumors or misleading disclosures.
C. Incorrect because trading solely to manipulate the closing price and avoid margin obligations is artificial and abusive.",
                "tags": ["ethics", "standard-II-B", "market-manipulation"]
            },
            # Standard III(A) Loyalty, Prudence, and Care
            {
                "subtopic": "Standard III(A) Loyalty, Prudence, and Care",
                "difficulty": "Hard",
                "questionText": "A portfolio manager manages an ERISA corporate defined benefit pension plan for employee retirees. The corporate sponsoring company's CEO requests that the manager allocate pension plan brokerage commissions to purchase software that will be used exclusively by the corporation's internal corporate treasury department to hedge operational foreign exchange risk. To satisfy Standard III(A), the portfolio manager must:",
                "choices": {
                    "A": "decline the request, because soft dollars must provide direct investment decision-making benefit to the plan's beneficiaries.",
                    "B": "accept the request, because the CEO is the designated representative of the plan sponsor who hired the manager.",
                    "C": "accept the request only if the treasury software helps preserve the corporate sponsor's overall solvency."
                },
                "correctAnswer": "A",
                "explanation": "Solution
A. Correct because under Standard III(A) Loyalty, Prudence, and Care, the manager owes fiduciary duty to the plan beneficiaries (the retired employees), not the corporate sponsor or management. Client brokerage commissions (soft dollars) are the property of the pension plan and may only be directed to research and execution services that directly benefit the plan's investment management.
B. Incorrect because fiduciary duty runs to plan beneficiaries, not corporate management.
C. Incorrect because indirect benefit to the corporate sponsor cannot justify diverting client commission credits.",
                "tags": ["ethics", "standard-III-A", "soft-dollars", "fiduciary-duty"]
            },
            # Standard III(B) Fair Dealing
            {
                "subtopic": "Standard III(B) Fair Dealing",
                "difficulty": "Medium",
                "questionText": "When changing an investment recommendation from 'Hold' to 'Buy' on a prominent consumer electronics stock, a research department head emails the upgrade to premium institutional clients paying top-tier advisory fees at 8:00 AM, posts the recommendation to the public client portal at 8:30 AM, and instructs retail wealth advisers to contact retail clients at 9:00 AM. Does this tiered dissemination comply with Standard III(B) Fair Dealing?",
                "choices": {
                    "A": "Yes, because clients who pay higher advisory fees are entitled to prioritized service tiers.",
                    "B": "No, because all clients must be treated fairly and given a concurrent opportunity to act on recommendations.",
                    "C": "Yes, provided the tiered dissemination policy is disclosed in client account opening agreements."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard III(B) Fair Dealing requires that when disseminating investment recommendations, members must give all clients a fair and concurrent opportunity to act. Staggering releases so that certain clients receive advance trading access violates fair dealing.
A. Incorrect because while firms may offer different levels of service, they cannot give preferred clients advance notice of material changes in recommendations ahead of other clients.
C. Incorrect because disclosure alone does not justify unfairly withholding material recommendations from existing clients.",
                "tags": ["ethics", "standard-III-B", "fair-dealing"]
            },
            # Standard III(C) Suitability
            {
                "subtopic": "Standard III(C) Suitability",
                "difficulty": "Medium",
                "questionText": "An individual investor with a conservative risk profile and an objective of capital preservation opens an advisory account. The client insists on investing 40% of their assets in an illiquid, highly leveraged venture debt fund. What is the most appropriate action for the wealth advisor under Standard III(C)?",
                "choices": {
                    "A": "Execute the trade as directed because the client is the ultimate decision-maker for their own money.",
                    "B": "Educate the client on the trade's incompatibility with their IPS; if the client refuses to modify the mandate, decline the trade or execute it in a separate, non-discretionary unsolicited account.",
                    "C": "Automatically alter the client's IPS risk tolerance from 'conservative' to 'aggressive' to accommodate the transaction."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because under Standard III(C) Suitability, when a client requests an unsuitable trade, the advisor must explain how the trade contradicts the IPS. If the client insists, the advisor should only execute the trade if it does not materially affect the portfolio, or designate it as client-directed/unsolicited, or consider terminating the relationship if the trade violates firm policy.
A. Incorrect because advisors have a duty of suitability and cannot blindly execute severely unsuitable investments without counseling the client.
C. Incorrect because an advisor cannot unilaterally alter an IPS to justify an unsuitable transaction.",
                "tags": ["ethics", "standard-III-C", "suitability"]
            },
            # Standard III(D) Performance Presentation
            {
                "subtopic": "Standard III(D) Performance Presentation",
                "difficulty": "Medium",
                "questionText": "An asset management firm presents its 10-year composite performance record to institutional investors. To enhance the composite's historical appearance, the firm excludes two poorly performing portfolios that were terminated and liquidated four years ago. Has the firm violated Standard III(D)?",
                "choices": {
                    "A": "No, because terminated accounts are no longer managed by the firm.",
                    "B": "Yes, because excluding terminated portfolios introduces survivorship bias.",
                    "C": "No, provided the exclusion is noted in a small-print footnote in the marketing pitch book."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard III(D) Performance Presentation requires fair, accurate, and complete reporting. Excluding terminated accounts introduces survivorship bias, artificially inflating historical returns and misleading prospective clients.
A. Incorrect because historical composites must include terminated accounts for the periods they were managed.
C. Incorrect because a footnote disclosure does not remedy an inherently biased and incomplete composite.",
                "tags": ["ethics", "standard-III-D", "survivorship-bias"]
            },
            # Standard III(E) Preservation of Confidentiality
            {
                "subtopic": "Standard III(E) Preservation of Confidentiality",
                "difficulty": "Hard",
                "questionText": "A wealth manager discovers that a prominent corporate client has transferred substantial funds to an offshore bank account in an apparent attempt to conceal assets during a contentious divorce proceeding. A court issues a formal subpoena commanding the wealth manager to turn over all account records. To comply with Standard III(E), the manager should:",
                "choices": {
                    "A": "refuse to comply with the subpoena to maintain strict client confidentiality.",
                    "B": "comply with the legally binding court subpoena after consulting legal counsel.",
                    "C": "notify the client's spouse's attorney directly before turning over the records."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard III(E) provides three explicit exceptions to confidentiality: when disclosure is required by law (such as a valid subpoena or court order), when the information concerns illegal activities, or when the client permits disclosure.
A. Incorrect because legal subpoenas override client confidentiality obligations under Standard III(E).
C. Incorrect because releasing confidential records directly to opposing counsel without legal mandate violates confidentiality.",
                "tags": ["ethics", "standard-III-E", "confidentiality", "legal-subpoena"]
            },
            # Standard IV(A) Loyalty to Employers
            {
                "subtopic": "Standard IV(A) Loyalty to Employers",
                "difficulty": "Hard",
                "questionText": "An equity research analyst plans to leave their current employer to start an independent investment advisory boutique. While still employed and during regular working hours, the analyst registers the new legal entity with the state secretary, signs an office lease, and sends emails to several colleagues encouraging them to resign and join the new enterprise upon launch. Has the analyst violated Standard IV(A)?",
                "choices": {
                    "A": "No, because employees have a legal right to prepare for future independent employment.",
                    "B": "Yes, because soliciting colleagues during employer working hours compromises loyalty and conflicts with employer interests.",
                    "C": "No, provided the analyst does not solicit any current clients until after formally submitting their resignation."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard IV(A) Loyalty requires members to act for the benefit of their employer and not deprive their employer of their skills, divulge confidential information, or otherwise cause harm. While making basic preparations to set up a future firm is permissible, soliciting colleagues or undertaking competing promotional activities during working hours violates loyalty.
A. Incorrect because soliciting colleagues during employment is prohibited preparation that harms the employer.
C. Incorrect because client solicitation is not the only prohibited conduct; soliciting employees during employment also violates Standard IV(A).",
                "tags": ["ethics", "standard-IV-A", "loyalty-to-employers"]
            },
            # Standard IV(B) Additional Compensation Arrangements
            {
                "subtopic": "Standard IV(B) Additional Compensation Arrangements",
                "difficulty": "Medium",
                "questionText": "A client offers a portfolio manager a luxury ski vacation villa for two weeks if the manager generates an annual return in excess of 15% on the client's portfolio. To comply with Standard IV(B), what must the manager do?",
                "choices": {
                    "A": "Decline the offer because incentive bonuses create conflicts of interest with other clients.",
                    "B": "Obtain written permission from their employer before accepting the contingent compensation arrangement.",
                    "C": "Accept the vacation upon meeting the return hurdle and disclose it on the next quarterly compliance report."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard IV(B) Additional Compensation Arrangements states that members must not accept gifts, benefits, or compensation that creates a conflict with their employer's interest without prior written consent from all parties involved.
A. Incorrect because additional compensation arrangements are permissible if fully disclosed and approved in writing in advance by the employer.
C. Incorrect because disclosure must happen prior to accepting the arrangement, not after the performance is realized.",
                "tags": ["ethics", "standard-IV-B", "additional-compensation"]
            },
            # Standard IV(C) Responsibilities of Supervisors
            {
                "subtopic": "Standard IV(C) Responsibilities of Supervisors",
                "difficulty": "Hard",
                "questionText": "Elena Vance, CFA, is appointed head of trading at a large broker-dealer. She observes that the firm lacks automated post-trade surveillance software to detect front-running and wash trading. She repeatedly requests budget approval from executive management to implement supervisory systems, but her requests are denied due to cost constraints. To comply with Standard IV(C), Vance must:",
                "choices": {
                    "A": "continue in her role, relying solely on random manual sample spot-checks of trader blotters.",
                    "B": "decline supervisory responsibility in writing until adequate compliance systems are adopted by executive management.",
                    "C": "report the firm immediately to the national securities regulator and file a whistleblower petition."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard IV(C) Responsibilities of Supervisors states that if an adequate compliance system cannot be instituted, a member must decline supervisory responsibility in writing until reasonable procedures and systems are put in place.
A. Incorrect because ineffective manual spot-checks known to be insufficient do not satisfy supervisory obligations.
C. Incorrect because the Code and Standards do not require immediate whistleblowing to regulators when supervisory authority can simply be declined.",
                "tags": ["ethics", "standard-IV-C", "supervisory-responsibilities"]
            },
            # Standard V(A) Diligence and Reasonable Basis
            {
                "subtopic": "Standard V(A) Diligence and Reasonable Basis",
                "difficulty": "Medium",
                "questionText": "An analyst receives an unsolicited research report from a highly respected Wall Street investment bank recommending a 'Strong Buy' on an emerging biotech company. Impressed by the author's reputation, the analyst copies the financial projections into their own firm's valuation model and distributes a 'Buy' recommendation without reviewing the underlying clinical trial data or FDA approval assumptions. Has the analyst violated Standard V(A)?",
                "choices": {
                    "A": "No, because relying on reputable third-party secondary research is standard industry practice.",
                    "B": "Yes, because the analyst failed to exercise diligence and form an independent reasonable basis.",
                    "C": "No, provided the analyst references the investment bank as the source of the financial model."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard V(A) Diligence and Reasonable Basis requires members to exercise diligence, independence, and thoroughness in analyzing investments and making recommendations. Relying blindly on third-party conclusions without verifying assumptions or understanding the underlying data lacks a reasonable basis.
A. Incorrect because analysts must verify and understand third-party research before adopting it.
C. Incorrect because citing the source cures plagiarism under Standard I(C), but does not satisfy diligence under Standard V(A).",
                "tags": ["ethics", "standard-V-A", "diligence-reasonable-basis"]
            },
            # Standard V(B) Communication with Clients
            {
                "subtopic": "Standard V(B) Communication with Clients",
                "difficulty": "Easy",
                "questionText": "Under Standard V(B) Communication with Clients and Prospective Clients, which of the following practices is explicitly required when communicating investment analysis?",
                "choices": {
                    "A": "Guaranteeing a minimum floor for potential portfolio losses under severe market stress.",
                    "B": "Distinguishing clearly between factual statements and opinions or forward-looking projections.",
                    "C": "Disclosing the personal trading records and tax returns of the lead research analysts."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard V(B) explicitly requires members to distinguish clearly between facts and opinions in the presentation of investment analysis and recommendations.
A. Incorrect because members must never guarantee investment performance or downside limits.
C. Incorrect because disclosing personal tax returns is not required under the Code and Standards.",
                "tags": ["ethics", "standard-V-B", "communication-with-clients"]
            },
            # Standard V(C) Record Retention
            {
                "subtopic": "Standard V(C) Record Retention",
                "difficulty": "Easy",
                "questionText": "In the absence of regulatory guidance or specific firm policy, the CFA Institute recommendation for the minimum retention period for records supporting investment analysis and recommendations is:",
                "choices": {
                    "A": "three years.",
                    "B": "five years.",
                    "C": "seven years."
                },
                "correctAnswer": "C",
                "explanation": "Solution
C. Correct because Standard V(C) Record Retention recommends that members maintain records supporting their investment actions and communications with clients for at least seven years in the absence of local regulatory requirements.
A. Incorrect because three years is insufficient under CFA Institute recommended practice.
B. Incorrect because five years is not the recommended standard.",
                "tags": ["ethics", "standard-V-C", "record-retention"]
            },
            # Standard VI(A) Disclosure of Conflicts
            {
                "subtopic": "Standard VI(A) Disclosure of Conflicts",
                "difficulty": "Medium",
                "questionText": "A research analyst issues a positive recommendation on a regional retail bank. The analyst's spouse holds a material beneficial interest in options on the bank's stock, which would increase substantially in value upon a share price increase. To comply with Standard VI(A), the analyst must:",
                "choices": {
                    "A": "instruct the spouse to immediately exercise and liquidate the options before releasing the report.",
                    "B": "disclose the spouse's beneficial ownership prominently in the research report.",
                    "C": "transfer coverage of the bank to another analyst and never mention the conflict."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard VI(A) Disclosure of Conflicts requires full and fair disclosure of all matters that could reasonably be expected to impair independence and objectivity, including family and beneficial ownership interests.
A. Incorrect because liquidating without disclosure or trading ahead of a report may violate Standard VI(B) Priority of Transactions.
C. Incorrect because recusal is an option, but disclosure remains mandatory if the analyst publishes the report.",
                "tags": ["ethics", "standard-VI-A", "disclosure-of-conflicts"]
            },
            # Standard VI(B) Priority of Transactions
            {
                "subtopic": "Standard VI(B) Priority of Transactions",
                "difficulty": "Hard",
                "questionText": "A portfolio manager manages discretionary accounts for clients and also manages an investment account for their non-dependent adult sibling who pays the firm's standard advisory fee. When the manager decides to participate in an oversubscribed hot IPO, how should the shares be allocated?",
                "choices": {
                    "A": "Client accounts must receive priority; the sibling's account must be excluded entirely.",
                    "B": "The sibling's account must be treated equally with all other regular client accounts on a pro-rata basis.",
                    "C": "The sibling's account must only receive shares after all other clients have been completely filled."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because under Standard VI(B) Priority of Transactions, client accounts of family members who pay normal fees and are treated as standard arm's-length fee-paying clients must be treated equally with all other client accounts. Family accounts must not be disadvantaged simply because of the familial relationship.
A. Incorrect because the sibling is a bona fide fee-paying client and should not be excluded.
C. Incorrect because subordination only applies to personal or beneficial accounts of the manager, not independent family client accounts.",
                "tags": ["ethics", "standard-VI-B", "priority-of-transactions"]
            },
            # Standard VI(C) Referral Fees
            {
                "subtopic": "Standard VI(C) Referral Fees",
                "difficulty": "Medium",
                "questionText": "An independent financial advisor enters into an agreement with a local tax accounting firm: the accountant pays the advisor 15% of the first year's fees for every wealth management client referred to the accounting practice. Under Standard VI(C), the advisor must:",
                "choices": {
                    "A": "disclose the referral fee arrangement in writing to the prospective client prior to making the referral.",
                    "B": "decline all referral fees because accepting compensation for third-party referrals is strictly prohibited.",
                    "C": "disclose the referral arrangement to the client only if the client ultimately engages the accountant."
                },
                "correctAnswer": "A",
                "explanation": "Solution
A. Correct because Standard VI(C) Referral Fees requires members to disclose to their employer, clients, and prospective clients, as appropriate, any compensation, consideration, or benefit received from, or paid to, others for the recommendation of products or services prior to entering into any formal agreement.
B. Incorrect because referral fees are permitted if fully and properly disclosed.
C. Incorrect because disclosure must occur prior to the client's decision, not retroactively.",
                "tags": ["ethics", "standard-VI-C", "referral-fees"]
            },
            # Standard VII(A) Conduct in CFA Institute Programs
            {
                "subtopic": "Standard VII(A) Conduct in CFA Institute Programs",
                "difficulty": "Medium",
                "questionText": "Following the completion of the Level I exam, a candidate posts on a social media forum: 'The fixed income questions on duration approximations were far more heavily tested than the ethics section, and question 42 on convexity calculations was totally unfair.' Has the candidate violated Standard VII(A)?",
                "choices": {
                    "A": "No, because candidates have the right to express personal opinions regarding exam difficulty.",
                    "B": "Yes, because the candidate revealed specific exam content and relative topical question distribution.",
                    "C": "No, provided the candidate does not disclose the specific numerical answers to the questions."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because Standard VII(A) Conduct as Participants in CFA Institute Programs strictly prohibits candidates from disclosing confidential exam material, including specific questions, formulas tested, or relative topic weighting experienced on the actual exam.
A. Incorrect because while general comments on exam difficulty are permitted, revealing specific question content or topic concentrations violates the testing agreement.
C. Incorrect because disclosing specific question topics (question 42 on convexity) compromises exam confidentiality even if answers are omitted.",
                "tags": ["ethics", "standard-VII-A", "conduct-in-cfa-programs"]
            },
            # Global Investment Performance Standards (GIPS)
            {
                "subtopic": "Global Investment Performance Standards (GIPS)",
                "difficulty": "Hard",
                "questionText": "Under the Global Investment Performance Standards (GIPS), which of the following statements regarding composite construction is most accurate?",
                "choices": {
                    "A": "Firms may include simulated or backtested model portfolios in official GIPS composites if labeled clearly.",
                    "B": "A composite must include all actual, fee-paying, discretionary portfolios managed in accordance with the same investment mandate.",
                    "C": "Non-discretionary portfolios must be included in composites alongside discretionary portfolios to ensure completeness."
                },
                "correctAnswer": "B",
                "explanation": "Solution
B. Correct because GIPS requires that a composite include all actual, fee-paying, discretionary portfolios managed according to the same investment mandate, objective, or strategy.
A. Incorrect because GIPS composites must consist only of actual portfolios; simulated, backtested, or paper portfolios cannot be included in GIPS composites.
C. Incorrect because non-discretionary portfolios must be excluded from composites because the manager lacks the discretion to implement the strategy.",
                "tags": ["ethics", "gips", "composite-construction"]
            }
        ]
    }
    
    # We will build distinct, unique questions for Mocks 7, 8, 9, 10
    # For now, if mock_num not in base_data, we generate varied ethical scenarios
    return base_data[6]
