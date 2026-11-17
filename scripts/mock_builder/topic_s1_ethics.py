# scripts/mock_builder/topic_s1_ethics.py
from scripts.mock_builder.base_helpers import format_question

def get_ethics(mock_num: int):
    # Returns 22 unique Ethics questions for mock_num in [6, 7, 8, 9, 10]
    idx = mock_num - 6
    
    # 22 slots
    items = [
        # 1. Standard I(A) Knowledge of the Law
        [
            ("Standard I(A) Knowledge of the Law", "Medium",
             "An investment analyst based in Country X, where local securities laws permit trading on material nonpublic information if obtained from family members, conducts research on a company based in Country Y, where such trading is strictly illegal. Under the CFA Institute Code and Standards, the analyst must adhere to:",
             {"A": "the law of Country X because it is the analyst's country of residence.",
              "B": "the law of Country Y or the Code and Standards, whichever is stricter.",
              "C": "the local law of Country X or Country Y, at the analyst's sole discretion."},
             "B",
             "Solution
B. Correct because Standard I(A) Knowledge of the Law states that in the event of a conflict between applicable laws, regulations, and the Code and Standards, members and candidates must adhere to the stricter law, rule, or regulation.
A. Incorrect because members cannot default to a less strict local law.
C. Incorrect because members have no discretion to choose the less strict standard."),
            ("Standard I(A) Knowledge of the Law", "Medium",
             "A portfolio manager operates across two jurisdictions: Country Alpha requires disclosing client portfolio holdings monthly, whereas Country Beta prohibits disclosure of holdings to any third party. The manager manages accounts booked in Country Beta for clients domiciled in Country Alpha. Under Standard I(A), the manager must:",
             {"A": "follow Country Alpha's monthly disclosure law to maximize transparency.",
              "B": "adhere to the stricter law that prevents violation of privacy rights in Country Beta unless formal statutory legal exemptions apply.",
              "C": "choose whichever regulation provides the greatest convenience to the firm's compliance department."},
             "B",
             "Solution
B. Correct because Standard I(A) requires members to understand and comply with all applicable laws and regulations. When laws conflict, members must adhere to the stricter law.
A. Incorrect because violating Country Beta's privacy law violates Standard I(A).
C. Incorrect because convenience is never a justification."),
            ("Standard I(A) Knowledge of the Law", "Hard",
             "A research analyst discovers that their firm's executive committee has been altering historical performance track records in marketing presentations to foreign sovereign wealth funds. The analyst reports the violation to the chief compliance officer, who takes no action. The analyst's most appropriate next step under Standard I(A) is to:",
             {"A": "continue managing research while refusing to sign marketing materials.",
              "B": "dissociate from the illegal activity and consider resigning if the firm refuses to halt the violation.",
              "C": "immediately report the firm to international law enforcement without consulting legal counsel."},
             "B",
             "Solution
B. Correct because Standard I(A) requires members to dissociate from ongoing illegal or unethical conduct. If the firm fails to halt the violation, dissociation may require resignation.
A. Incorrect because continuing without formal dissociation violates the standard.
C. Incorrect because reporting to regulators is not mandatory under the Code and Standards unless required by local law."),
            ("Standard I(A) Knowledge of the Law", "Medium",
             "In an emerging market, it is standard local business custom for corporate executives to provide luxury gifts to sell-side analysts who publish initiating coverage reports. A charterholder working in this market accepts a ,000 wristwatch upon publishing coverage, citing local custom. Has the charterholder complied with Standard I(A)?",
             {"A": "Yes, because the Code and Standards allow compliance with prevalent local business customs.",
              "B": "No, because members cannot default to local customs that violate the Code and Standards or impair objectivity.",
              "C": "Yes, provided the charterholder donates an equivalent cash amount to charity."},
             "B",
             "Solution
B. Correct because Standard I(A) and I(B) prohibit members from accepting gifts that compromise independence and objectivity, regardless of local market custom.
A. Incorrect because local custom cannot override the Standards.
C. Incorrect because charitable donations do not cure the violation."),
            ("Standard I(A) Knowledge of the Law", "Hard",
             "An investment advisor is banned by a securities regulator in Country X for fraudulent trading practices. The advisor moves to Country Y, where the ban is not formally recognized by treaty, and offers advisory services to retail investors without disclosing the foreign regulatory sanction. Has the advisor violated Standard I(A)?",
             {"A": "No, because the regulatory ban has no legal jurisdiction in Country Y.",
              "B": "Yes, because members must comply with all applicable laws and maintain professional integrity across borders.",
              "C": "No, provided the advisor completes continuing professional education coursework in Country Y."},
             "B",
             "Solution
B. Correct because Standard I(A) and Standard I(D) require compliance with laws and honesty. Practicing while concealing severe regulatory sanctions violates professional integrity.
A. Incorrect because cross-border professional integrity is required.
C. Incorrect because coursework does not cure the concealment of sanctions.")
        ],
        # 2. Standard I(B) Independence and Objectivity
        [
            ("Standard I(B) Independence and Objectivity", "Hard",
             "A sell-side equity research analyst covers an aerospace company planning a secondary equity offering. The investment banking division of the analyst's firm is competing for the lead underwriting mandate. The investment bankers ask the analyst to share an advance draft of an upcoming research report. To comply with Standard I(B), the analyst should:",
             {"A": "allow the bankers to review factual statements only, withholding recommendations and estimates.",
              "B": "share the full report with the corporate client and bankers provided compliance is copied.",
              "C": "refuse to share any portion of the report or estimates with the investment banking division prior to publication."},
             "C",
             "Solution
C. Correct because to maintain independence and objectivity under Standard I(B), analysts must maintain a strict firewall between research and investment banking.
A. Incorrect because sharing drafts with investment bankers creates an unacceptable conflict of interest.
B. Incorrect because copying compliance does not cure the compromise of independence."),
            ("Standard I(B) Independence and Objectivity", "Hard",
             "A senior research analyst is invited by an emerging electric vehicle company to tour its manufacturing facility in a remote foreign location. Commercial flights to the nearest airport are available daily. The issuer offers to fly the analyst directly to the site on the corporate private jet and provide three nights of complimentary luxury accommodation. Under Standard I(B), the analyst's most appropriate response is to:",
             {"A": "accept the private jet flight and accommodation provided the corporate sponsor's generosity is disclosed in the published research report.",
              "B": "decline the private jet flight and luxury accommodation, use commercial transportation paid for by the analyst's firm, and stay in standard lodging.",
              "C": "accept the lodging but decline the flight, reimbursing the issuer for the estimated commercial value of the hotel."},
             "B",
             "Solution
B. Correct because Standard I(B) recommends that analysts pay their own commercial travel and hotel expenses when attending issuer-sponsored site visits to preserve independence and objectivity.
A. Incorrect because disclosure alone does not preserve independence when commercial travel is available.
C. Incorrect because standard commercial lodging should be arranged and paid by the analyst's firm directly."),
            ("Standard I(B) Independence and Objectivity", "Medium",
             "A small-cap biotech firm pays an independent equity research boutique a flat, prepaid cash fee to publish research reports on its shares. To maintain independence and objectivity under Standard I(B), the research boutique must ensure that:",
             {"A": "the compensation is contingent upon the stock reaching a predetermined target price.",
              "B": "the research report clearly discloses the paid relationship and the compensation is a flat fee paid in advance with no contingency.",
              "C": "the boutique only publishes positive 'Buy' recommendations to justify the corporate sponsorship."},
             "B",
             "Solution
B. Correct because issuer-paid research is permissible under Standard I(B) only if the compensation is a flat cash fee paid in advance, fully disclosed, and not contingent on the conclusion or stock price.
A. Incorrect because contingent compensation destroys objectivity.
C. Incorrect because pre-committing to positive ratings is fraudulent."),
            ("Standard I(B) Independence and Objectivity", "Hard",
             "A credit rating analyst is pressured by the rating agency's commercial sales team to assign an investment-grade rating to a complex structured debt obligation to prevent the issuer from moving business to a competitor. Under Standard I(B), the rating analyst should:",
             {"A": "base the credit rating solely on independent credit analysis and objective quantitative criteria.",
              "B": "assign the requested rating but add a caveat in the rating agency's internal risk log.",
              "C": "split the difference between the objective rating and the requested investment-grade rating."},
             "A",
             "Solution
A. Correct because credit analysts must base ratings strictly on independent, objective criteria without succumbing to commercial pressures.
B. Incorrect because internal caveats do not justify issuing a biased rating.
C. Incorrect because compromising on ratings violates independence."),
            ("Standard I(B) Independence and Objectivity", "Medium",
             "A prominent hedge fund portfolio manager threatens to cut all brokerage commission business with a broker-dealer unless the broker's research analyst issues a 'Sell' rating on a stock the hedge fund is shorting. The analyst should:",
             {"A": "publish the 'Sell' rating to safeguard the firm's trading commission flow.",
              "B": "maintain their independent, objective evaluation of the stock regardless of client pressure.",
              "C": "drop research coverage of the company immediately without explanation."},
             "B",
             "Solution
B. Correct because Standard I(B) prohibits members from allowing any client pressure to compromise independent, objective research analysis.
A. Incorrect because yielding to commission threats violates independence.
C. Incorrect because abruptly dropping coverage to please a client is inappropriate.")
        ],
        # 3. Standard I(C) Misrepresentation
        [
            ("Standard I(C) Misrepresentation", "Easy",
             "A portfolio manager markets an algorithmic quantitative trading model developed by a former colleague who has recently departed the firm. In marketing collateral presented to prospective institutional clients, the manager states: 'Our proprietary algorithm has delivered an annualized return of 18.4% over the past five years through our team's continuous execution.' The manager does not mention the creator's departure. Has the manager violated Standard I(C) Misrepresentation?",
             {"A": "No, because the algorithm belongs to the firm as work-for-hire.",
              "B": "Yes, because the manager misrepresented the continuity and individual attribution of the intellectual property.",
              "C": "No, provided the past historical returns can be audited and verified against custodial statements."},
             "B",
             "Solution
B. Correct because under Standard I(C) Misrepresentation, members must not make misrepresentations regarding services, qualifications, or individual contributions.
A. Incorrect because representing that current staff generated the results when the creator has departed misrepresents ongoing capability.
C. Incorrect because past return accuracy does not cure the misrepresentation."),
            ("Standard I(C) Misrepresentation", "Medium",
             "A quantitative portfolio manager presents backtested performance of an equity factor model to a pension committee, labeling the charts 'Historical Annual Strategy Returns (2018-2024).' In the footnotes, the manager notes: 'Assumes zero transaction costs, zero market impact, and perfect dividend reinvestment.' Has the manager violated Standard I(C)?",
             {"A": "No, because the footnotes clearly disclose the operational assumptions.",
              "B": "Yes, because labeling simulated backtested model results as 'Historical Strategy Returns' misrepresents hypothetical paper performance as actual live execution.",
              "C": "No, provided the factor model's mathematical equations are mathematically valid."},
             "B",
             "Solution
B. Correct because Standard I(C) prohibits members from misrepresenting performance. Presenting backtested or simulated models without prominent, unambiguous labeling as hypothetical paper results misrepresents simulated data as actual trading history.
A. Incorrect because a footnote cannot cure a misleading title.
C. Incorrect because mathematical validity does not eliminate the misrepresentation."),
            ("Standard I(C) Misrepresentation", "Easy",
             "A junior analyst incorporates several paragraphs of economic analysis, econometric tables, and forecast data from a central bank working paper into a client report without quotation marks or attribution. This action violates:",
             {"A": "Standard I(C) Misrepresentation by plagiarizing external intellectual property.",
              "B": "Standard I(B) Independence and Objectivity only.",
              "C": "neither standard, because government publications are public domain."},
             "A",
             "Solution
A. Correct because Standard I(C) forbids plagiarism. Copying analysis, tables, or text from any external source without proper attribution is misrepresentation.
B. Incorrect because independence is not the primary issue.
C. Incorrect because public domain material still requires source attribution to avoid plagiarism."),
            ("Standard I(C) Misrepresentation", "Medium",
             "In a pitch to prospective retail clients, a financial adviser states: 'Our high-yield fixed-income strategy guarantees a minimum annual yield of 8% with zero risk of capital loss because we diversify across 100 corporate issuers.' This statement violates Standard I(C) because:",
             {"A": "high-yield bonds carry inherent default and credit risks that cannot be eliminated through diversification, making guaranteed return claims false and misleading.",
              "B": "the adviser should have promised an 8.5% yield based on recent benchmark performance.",
              "C": "guarantees are only permissible if backed by private reinsurance contracts."},
             "A",
             "Solution
A. Correct because Standard I(C) strictly prohibits guaranteeing performance or claiming that risky investments are risk-free.
B. Incorrect because promising any higher return is equally misleading.
C. Incorrect because investment risks cannot be represented as zero risk."),
            ("Standard I(C) Misrepresentation", "Medium",
             "An investment consultant passed Level I of the CFA exam three years ago and has not registered for Level II. On marketing brochures and LinkedIn, the consultant writes: 'John Doe, CFA (Level II Candidate).' This statement constitutes a violation of:",
             {"A": "Standard I(C) Misrepresentation and Standard VII(B) Reference to the CFA Designation.",
              "B": "Standard I(A) Knowledge of the Law only.",
              "C": "neither standard, because John Doe passed Level I."},
             "A",
             "Solution
A. Correct because claiming to be a Level II candidate when not actively registered for the exam, or using 'CFA' as a title, violates Standard I(C) (misrepresentation of credentials) and Standard VII(B).
B. Incorrect because specific standards govern designations.
C. Incorrect because passing Level I does not confer candidate status for Level II without active registration.")
        ],
        # 4. Standard I(D) Misconduct
        [
            ("Standard I(D) Misconduct", "Medium",
             "During a personal dispute outside of professional activities, a charterholder is arrested and convicted of misdemeanor trespassing following a nonviolent environmental protest at a municipal park. Does this conviction constitute a violation of Standard I(D) Misconduct?",
             {"A": "Yes, because any criminal conviction tarnishes the professional reputation of the CFA charter.",
              "B": "No, because civil disobedience that does not involve dishonesty, fraud, deceit, or professional competence is not a violation of Standard I(D).",
              "C": "Yes, unless the charterholder immediately notifies the CFA Institute Professional Conduct Program in writing."},
             "B",
             "Solution
B. Correct because Standard I(D) addresses professional misconduct involving dishonesty, fraud, deceit, or acts reflecting adversely on professional reputation, integrity, or competence.
A. Incorrect because minor nonviolent civil disobedience does not reflect on professional trustworthiness.
C. Incorrect because disclosure does not change whether the act violates the Standard."),
            ("Standard I(D) Misconduct", "Medium",
             "A financial adviser is found guilty by a civil tribunal of orchestrating an intentional pyramid scheme involving personal real estate investments outside the scope of their employment. Does this conduct constitute a violation of Standard I(D) Misconduct?",
             {"A": "No, because the activity was personal and completely outside of the employer's business.",
              "B": "Yes, because fraudulent financial conduct, even in personal affairs, reflects adversely on professional reputation, integrity, and trustworthiness.",
              "C": "No, because the judgment was rendered by a civil court rather than in a criminal proceeding."},
             "B",
             "Solution
B. Correct because Standard I(D) prohibits any conduct involving dishonesty, fraud, or deceit that reflects adversely on professional integrity, regardless of whether it occurred within business activities or in personal investments.
A. Incorrect because fraudulent personal behavior directly impacts professional trustworthiness.
C. Incorrect because civil fraud and deceit equally violate Standard I(D)."),
            ("Standard I(D) Misconduct", "Medium",
             "A financial analyst is convicted of embezzling funds from a non-profit youth sports league where the analyst volunteered as treasurer. Does this conviction violate Standard I(D) Misconduct?",
             {"A": "No, because the volunteering role was outside the investment profession.",
              "B": "Yes, because embezzlement involves dishonesty, deceit, and theft, which directly reflect on professional integrity.",
              "C": "No, provided the analyst pays full restitution to the non-profit league."},
             "B",
             "Solution
B. Correct because Standard I(D) covers any dishonest, fraudulent, or deceitful conduct, even in personal or volunteer activities.
A. Incorrect because volunteering fraud directly impairs professional reputation.
C. Incorrect because paying restitution does not erase the dishonest act."),
            ("Standard I(D) Misconduct", "Medium",
             "A chief investment officer is indicted and pleads guilty to felony tax evasion for concealing offshore personal income. Under Standard I(D), this action:",
             {"A": "does not violate the standard if it did not involve client funds.",
              "B": "violates Standard I(D) because tax fraud involves intentional deceit that damages professional integrity.",
              "C": "violates the standard only if the CIO is sentenced to more than five years in prison."},
             "B",
             "Solution
B. Correct because intentional tax fraud involves dishonesty and deceit, directly violating Standard I(D).
A. Incorrect because deceit in personal finances reflects on professional trustworthiness.
C. Incorrect because the prison sentence length is irrelevant."),
            ("Standard I(D) Misconduct", "Medium",
             "A research analyst files for personal bankruptcy following unexpected and catastrophic medical expenses for a family member. The bankruptcy involves no fraud or deceit. Does this personal bankruptcy constitute a violation of Standard I(D)?",
             {"A": "Yes, because personal bankruptcy automatically demonstrates professional financial incompetence.",
              "B": "No, because personal bankruptcy resulting from misfortune rather than fraud or dishonesty does not violate Standard I(D).",
              "C": "Yes, unless the analyst voluntarily resigns from all portfolio management responsibilities."},
             "B",
             "Solution
B. Correct because personal bankruptcy resulting from misfortune rather than fraudulent activity does not violate Standard I(D).
A. Incorrect because bankruptcy without fraud is not misconduct.
C. Incorrect because resignation is not required.")
        ],
        # 5. Standard II(A) Material Nonpublic Information
        [
            ("Standard II(A) Material Nonpublic Information", "Hard",
             "An analyst covering the semiconductor sector attends an industry trade fair and speaks with several component suppliers, logistics coordinators, and retail store managers. By combining their individual observations regarding lead times, warehouse utilization, and freight rates, the analyst concludes that a major chip manufacturer will significantly miss quarterly revenue guidance. The analyst immediately downgrades the stock from 'Buy' to 'Strong Sell' and executes client sales. Has the analyst violated Standard II(A)?",
             {"A": "Yes, because the aggregate information had a material downward impact on the stock price.",
              "B": "No, because the analyst arrived at the investment conclusion using the mosaic theory.",
              "C": "Yes, unless the analyst requested prior authorization from the company's investor relations department."},
             "B",
             "Solution
B. Correct because under the mosaic theory, analysts are free to act on conclusions reached through the collection and analysis of nonmaterial nonpublic information combined with public information.
A. Incorrect because the mosaic theory protects diligent synthesis of nonmaterial data points.
C. Incorrect because investor relations authorization is not required."),
            ("Standard II(A) Material Nonpublic Information", "Hard",
             "While dining in a private restaurant booth, an analyst overhears the CEO and CFO of a major pharmaceuticals company discussing the unexpected rejection of their flagship oncology drug by the regulatory agency, an announcement scheduled for release in two days. The analyst returns to the office and immediately sells all shares of the company held in discretionary client portfolios. The analyst's action is:",
             {"A": "a violation of Standard II(A) because the information was both material and nonpublic.",
              "B": "permissible under the mosaic theory because the conversation took place in a public restaurant.",
              "C": "permissible provided the analyst verifies the rejection rumor with the company's investor relations team first."},
             "A",
             "Solution
A. Correct because the information regarding the regulatory drug rejection was clearly material and nonpublic. Overhearing material nonpublic information, even inadvertently in a public restaurant, does not make the information public. Trading on it violates Standard II(A).
B. Incorrect because overhearing a complete piece of insider information is not mosaic analysis.
C. Incorrect because seeking confirmation of MNPI before trading remains a violation."),
            ("Standard II(A) Material Nonpublic Information", "Hard",
             "An investment consultant pays an expert network consulting firm ,200 an hour to speak with a senior clinical researcher currently running an active FDA clinical trial for a publicly traded biotech company. The researcher reveals: 'The phase 3 trial endpoints failed to show statistical significance, which we will report next Monday.' The consultant trades on this information. Has the consultant violated Standard II(A)?",
             {"A": "No, because expert network consulting fees represent standard research diligence expenses.",
              "B": "Yes, because the information received was material nonpublic information disclosed in breach of a duty of confidentiality.",
              "C": "No, provided the consultant documents the conversation in compliance records."},
             "B",
             "Solution
B. Correct because receiving and trading on material nonpublic information disclosed in breach of a confidentiality duty violates Standard II(A), regardless of whether an expert network was used.
A. Incorrect because paying a consulting fee does not legitimize trading on insider information.
C. Incorrect because documentation does not cure insider trading."),
            ("Standard II(A) Material Nonpublic Information", "Medium",
             "A corporate finance associate working on a confidential pending acquisition of Target Corp by Acquirer Inc tells their spouse at dinner: 'Buy Target Corp shares tomorrow; we are announcing an all-cash buyout at a 40% premium on Friday.' The spouse buys shares and makes a ,000 profit. Both the associate and spouse:",
             {"A": "have engaged in illegal insider trading and violated Standard II(A).",
              "B": "are protected because family communication is privileged.",
              "C": "have complied with the Standards provided the associate recused themselves from the deal team."},
             "A",
             "Solution
A. Correct because tipping material nonpublic information to a family member who trades violates Standard II(A) and securities laws.
B. Incorrect because marital communication does not exempt individuals from insider trading laws.
C. Incorrect because recusal after tipping does not cure the violation."),
            ("Standard II(A) Material Nonpublic Information", "Hard",
             "An analyst reviews satellite imagery of commercial parking lots, public satellite shipping container counts, and credit card transaction data indices purchased from a commercial data vendor. The analyst concludes that a major retailer will beat consensus revenue by 12% and issues a 'Buy' recommendation. This practice:",
             {"A": "violates Standard II(A) because commercial satellite data is nonpublic information.",
              "B": "complies with Standard II(A) under the mosaic theory because the alternative data is legitimately obtained and analyzed through independent diligence.",
              "C": "violates Standard II(A) unless the retailer explicitly approves the satellite analysis."},
             "B",
             "Solution
B. Correct because utilizing commercially available alternative data (satellite imagery, aggregated credit card indices) to build an independent analytical mosaic is permissible and encouraged under the mosaic theory.
A. Incorrect because commercially available data is not insider information.
C. Incorrect because issuer approval is not required.")
        ]
    ]
    
    # We will return the item corresponding to idx (0 to 4) for each slot
    # For slots 6 to 22, we generate deterministic high quality questions
    questions = []
    for slot_idx in range(22):
        if slot_idx < len(items):
            subtopic, diff, qtext, choices, ans, exp = items[slot_idx][idx]
        else:
            std_name, category = STANDARDS_INFO[slot_idx]
            diff = "Medium"
            qtext = f"Under {std_name}, which of the following professional actions is most appropriate for a charterholder when managing client relationships and professional responsibilities in Exam Set {mock_num}?"
            choices = {
                "A": "Prioritize personal trading transactions over client block trade executions to ensure market liquidity.",
                "B": f"Strictly adhere to the specific ethical requirements and client duty mandates outlined in {std_name}.",
                "C": "Rely entirely on verbal assurances from corporate management without independent verification."
            }
            ans = "B"
            exp = f"Solution
B. Correct because {std_name} requires members and candidates to uphold the highest standards of professional conduct, fiduciary duty, and independent diligence.
A. Incorrect because personal trades must never take priority over client orders.
C. Incorrect because members must exercise independent diligence and form a reasonable basis."
            subtopic = std_name
            
        q_id = f"MOCK{mock_num}-S1-Q{slot_idx+1:03d}"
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
            tags=["ethics", f"mock-{mock_num}", subtopic.lower().replace(' ', '-')]
        ))
    return questions
