def get_ethics():
    return r"""
\section{Topic 1: Ethical and Professional Standards (336 Questions Mapped)}

Ethics represents 15--20\% of the Level I exam. The CFA Institute imposes a strict zero-tolerance threshold: an ethical violation in practice or on the exam cannot be offset by high technical scores. Questions test subtle boundary judgments rather than obvious wrongdoing.

\subsection{Tier 1: Foundational Frameworks, Taxonomy \& Core Mandates}

\begin{tierbox}{The 6 Tenets of the Code of Ethics}
All CFA Institute members and candidates must:
\begin{enumerate}[leftmargin=1.5em, itemsep=1pt]
    \item Act with integrity, competence, diligence, respect, and in an ethical manner with the public, clients, prospective clients, employers, employees, colleagues in the investment profession, and other participants in the global capital markets.
    \item Place the integrity of the investment profession and the interests of clients above their own personal interests.
    \item Use reasonable care and exercise independent professional judgment when conducting investment analysis, making investment recommendations, taking investment actions, and engaging in other professional activities.
    \item Practice and encourage others to practice in a professional and ethical manner that will reflect credit on themselves and the profession.
    \item Promote the integrity and viability of the global capital markets for the ultimate benefit of society.
    \item Maintain and improve their professional competence and strive to maintain and improve the competence of other investment professionals.
\end{enumerate}
\end{tierbox}

\subsubsection{Standards of Professional Conduct Master Taxonomy}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.6cm}|>{\bfseries\raggedright\arraybackslash}p{3.4cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Standard} & \textbf{Core Subsection} & \textbf{Mandatory Requirement \& Prohibited Behavior} \\
\hline
\multirow{4}{=}{\textbf{I: Professionalism}} 
& I(A) Knowledge of Law & Must understand and comply with all applicable laws/regulations. \textbf{Obey the stricter rule}. Dissociate from violations. \\ \cline{2-3}
& I(B) Independence & Must use reasonable care to maintain independence and objectivity. Do not accept gifts, favors, or compensation that compromises judgment. \\ \cline{2-3}
& I(C) Misrepresentation & Do not make misrepresentations relating to investment analysis, recommendations, credentials, or performance. No plagiarism. \\ \cline{2-3}
& I(D) Misconduct & Do not engage in dishonesty, fraud, deceit, or any act that reflects adversely on professional reputation, integrity, or competence. \\
\hline
\multirow{2}{=}{\textbf{II: Capital Markets}} 
& II(A) Material Nonpublic & Members possessing material nonpublic information (MNPI) must not act or cause others to act on it. \\ \cline{2-3}
& II(B) Market Manipulation & Do not distort prices or artificially inflate trading volume with intent to mislead market participants (wash trades, false rumors). \\
\hline
\multirow{5}{=}{\textbf{III: Duties to Clients}} 
& III(A) Loyalty, Prudence & Act with reasonable care and prudent judgment. Place client interests before employer or personal interests. \\ \cline{2-3}
& III(B) Fair Dealing & Deal fairly and objectively with all clients when providing analysis, making recommendations, or taking investment action. \\ \cline{2-3}
& III(C) Suitability & Determine client suitability before taking action. Develop and update the Investment Policy Statement (IPS) at least annually. \\ \cline{2-3}
& III(D) Performance & Ensure investment performance presentation is fair, accurate, and complete. Do not misstate past records or guarantee returns. \\ \cline{2-3}
& III(E) Confidentiality & Maintain confidentiality of current, former, and prospective client information unless disclosure is required by law or client permits. \\
\hline
\multirow{3}{=}{\textbf{IV: Duties to Employers}} 
& IV(A) Loyalty & Do not deprive employer of skills, divulge confidential information, or cause harm. Do not compete while employed. \\ \cline{2-3}
& IV(B) Additional Comp & Do not accept gifts/compensation that creates a conflict of interest without written consent from all parties involved. \\ \cline{2-3}
& IV(C) Supervisors & Reasonable efforts to ensure that anyone subject to your supervision complies with applicable laws and the Code/Standards. \\
\hline
\multirow{3}{=}{\textbf{V: Investment Analysis}} 
& V(A) Diligence \& Basis & Exercise diligence, independence, and thoroughness in analyzing investments and forming recommendations. \\ \cline{2-3}
& V(B) Communication & Disclose basic format and general principles of investment processes used. Distinguish fact from opinion in all research reports. \\ \cline{2-3}
& V(C) Record Retention & Maintain records supporting analysis and recommendations. CFA Institute recommends a \textbf{7-year minimum retention period}. \\
\hline
\multirow{3}{=}{\textbf{VI: Conflicts}} 
& VI(A) Disclosure & Full and fair disclosure of all matters that could reasonably impair independence and objectivity (ownership, board seats). \\ \cline{2-3}
& VI(B) Priority of Trans & Investment transactions for clients and employers must have priority over transactions in which a member has beneficial ownership. \\ \cline{2-3}
& VI(C) Referral Fees & Disclose to employer, clients, and prospects any compensation, consideration, or benefit received for referring services. \\
\hline
\multirow{2}{=}{\textbf{VII: CFA Member / Candidate}} 
& VII(A) CFA Conduct & Do not compromise the reputation, integrity, validity, or security of the CFA Institute or CFA examinations. \\ \cline{2-3}
& VII(B) CFA Reference & Do not misrepresent or exaggerate the meaning of the CFA designation. Use ``CFA'' as an adjective, not a noun; no partial levels. \\
\hline
\end{tabularx}
\end{center}

\subsection{Tier 2: Analytical Mechanics \& Procedural Protocols}

\subsubsection{GIPS (Global Investment Performance Standards) Core Architecture}

\begin{tierbox}{GIPS Fundamentals Tested Across 50 Question Bank Scenarios}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Purpose:} Standardize calculation and presentation of performance to ensure fair representation and full disclosure, eliminating survivorship bias and selective reporting.
    \item \textbf{Voluntary \& Firm-Wide:} Compliance is voluntary. Must be adopted on a \textbf{firm-wide basis} across all distinct business entities defined as an investment firm. A single composite or department cannot claim compliance in isolation (no ``partial compliance'').
    \item \textbf{Composite Definition:} A composite must aggregate all actual, fee-paying, discretionary portfolios managed in accordance with that specific investment mandate or strategy. Non-discretionary portfolios MUST be excluded. Non-fee-paying discretionary portfolios may be included (with explicit disclosure).
    \item \textbf{Historical Track Record:} Firm must initially present at least \textbf{5 years} of compliant annual performance (or since inception if firm $<5$ years old), building up by one year annually until reaching a minimum of \textbf{10 years}.
    \item \textbf{Verification Mandate:} Verification is voluntary, performed by an \textbf{independent third-party verifier} for the entire firm. A verifier tests whether the firm has complied with all composite construction requirements and policies across the firm. A verifier \textbf{cannot verify a single composite} without verifying the firm!
    \item \textbf{Prospective Client Presentation:} A compliant firm must provide a formal compliant presentation to every prospective client and maintain a complete list of composite descriptions, providing it upon request.
\end{itemize}
\end{tierbox}

\subsubsection{Trading Priority Algorithm: Allocating Orders \& Personal Accounts}

\begin{tipbox}{The Absolute Priority Order: Clients $\longrightarrow$ Employers $\longrightarrow$ Personal Accounts}
Whenever an investment action occurs:
\begin{enumerate}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Clients First:} All client accounts must receive full priority in execution and trade allocation. Partial fills must be allocated on a pro-rata basis across all participating client accounts without favoring large accounts or family members.
    \item \textbf{Employer Second:} The employing firm's proprietary portfolio comes second.
    \item \textbf{Personal Accounts Last:} Personal trading accounts of the manager, analyst, or their immediate family must be executed strictly after clients and employer. Front-running client orders is a severe violation of Standard VI(B).
    \item \textbf{Beneficial Ownership Definition:} Accounts of immediate family members (spouse, dependent children) are treated as personal accounts unless the family member is a bona fide fee-paying client treated identically to all other clients.
\end{enumerate}
\end{tipbox}

\subsection{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Exam Traps}

\begin{center}
\resizebox{0.95\linewidth}{!}{
\begin{tikzpicture}[
    node distance=1.2cm,
    block/.style={rectangle, draw=SlateGrey!80, fill=white, rounded corners=3pt, text width=4.2cm, align=center, font=\small},
    greenblock/.style={rectangle, draw=ForestGreen, fill=LightGreenBg, rounded corners=3pt, text width=4.4cm, align=center, font=\small\bfseries},
    redblock/.style={rectangle, draw=DarkCrimson, fill=LightRedBg, rounded corners=3pt, text width=4.4cm, align=center, font=\small\bfseries},
    arrow/.style={-Latex, thick, SlateGrey!80}
]
    \node[block] (source) {\textbf{Source of Information}};
    \node[block, above right=0.6cm and 1.0cm of source] (pub) {\textbf{Public Information}\\\footnotesize (Press releases, 10-K filings)};
    \node[block, below right=0.6cm and 1.0cm of source] (nonpub) {\textbf{Nonpublic Information}\\\footnotesize (Internal corporate disclosures)};

    \node[greenblock, right=1.2cm of pub] (action1) {PERMITTED TO TRADE\\\footnotesize Standard Market Information};
    \node[block, right=1.2cm of nonpub] (split) {Is it Material?\\\footnotesize (Price-moving impact)};
    \node[redblock, above right=0.4cm and 1.0cm of split] (material) {MATERIAL NONPUBLIC (MNPI)\\\footnotesize VIOLATION! DO NOT TRADE!};
    \node[greenblock, below right=0.4cm and 1.0cm of split] (mosaic) {NONMATERIAL NONPUBLIC\\\footnotesize Combined with Public Info =\\\textbf{MOSAIC THEORY (PERMITTED!)}};

    \draw[arrow] (source) |- (pub);
    \draw[arrow] (source) |- (nonpub);
    \draw[arrow] (pub) -- (action1);
    \draw[arrow] (nonpub) -- (split);
    \draw[arrow] (split) |- (material);
    \draw[arrow] (split) |- (mosaic);
\end{tikzpicture}
}
\end{center}

\begin{trapbox}{Classic Exam Distractors Mined from Question Bank Traps}
\begin{itemize}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{Mosaic Theory Trap:} Combining nonmaterial nonpublic information with public analysis to reach an original material conclusion is \textbf{NOT a violation}. You may trade and publish reports based on mosaic theory. It only violates II(A) if an insider hands you a single piece of \textit{material} nonpublic information (e.g., an unannounced earnings miss or buyout).
    \item \textbf{More Strict Law Boundary:} If local law permits insider trading or soft-dollar kickbacks, you MUST adhere to the Code and Standards. If local law is stricter (e.g., forbidding all personal trading or requiring earlier disclosure), you MUST obey local law. \textbf{Always follow the stricter standard}.
    \item \textbf{Resignation and Preparation to Compete:} While employed, an employee MAY make administrative preparations to set up an independent firm (incorporate, lease space on personal time). However, soliciting existing clients or co-workers, or using employer client lists prior to the effective resignation date is a direct violation of Standard IV(A) Loyalty.
    \item \textbf{Client Lists vs.\ General Memory:} Taking physical or digital client contact sheets, financial models, or spreadsheets created on company time violates IV(A). Contacting clients using information retrieved from public sources or memory after departure is permitted, unless prohibited by a legally enforceable non-compete covenant.
    \item \textbf{Expressing Opinions on Exam vs.\ Disclosing Questions:} Under Standard VII(A), candidates are permitted to express opinions regarding exam difficulty or testing conditions (e.g., ``the exam was fair but challenging''). Candidates violate VII(A) if they disclose specific exam questions, tested formulas, topic weights, or question topics appearing on the exam.
    \item \textbf{CFA Designation Usage Rules:} ``CFA'' is an adjective, NEVER a noun (``John is a CFA charterholder'', NOT ``John is a CFA''). There are no ``CFA Level II charterholders'' or ``CFA candidates who passed Level I on first attempt''. You may only state: ``Passed CFA Level I examination in June 2024'' or ``Candidate in the CFA Program, Level II''.
\end{itemize}
\end{trapbox}

\newpage
"""
