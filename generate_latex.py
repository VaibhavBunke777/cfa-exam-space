# -*- coding: utf-8 -*-
"""
Script to generate the publication-grade CFA Level 1 High-Yield Master Revision Guide & Formula Sheet.
Enhanced with comprehensive text points, decision rules, and a beautifully formatted curriculum matrix.
"""

latex_content = r"""\documentclass[10pt,a4paper,oneside]{article}
\usepackage[margin=1.4cm,top=1.8cm,bottom=1.8cm,footskip=0.9cm]{geometry}
\usepackage{amsmath,amssymb,amsfonts,mathtools}
\usepackage{booktabs,tabularx,array,colortbl,multirow}
\usepackage[dvipsnames,table]{xcolor}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage{multicol}
\usepackage{microtype}
\usepackage[colorlinks=true,linkcolor=MidnightBlue,urlcolor=NavyBlue,citecolor=MidnightBlue]{hyperref}

% Page styling
\pagestyle{fancy}
\fancyhf{}
\rhead{\footnotesize\textcolor{darkgray}{\textbf{CFA Level I Master Guide} $\bullet$ Secret Sauce \& Question Bank Synthesis}}
\lhead{\footnotesize\textcolor{darkgray}{2,810 Exam Questions Analyzed $\bullet$ Official 2025/2026 Standards}}
\cfoot{\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}

% Section styling
\titleformat{\section}{\Large\bfseries\color{MidnightBlue}}{{\thesection}}{1em}{}[\titlerule]
\titleformat{\subsection}{\large\bfseries\color{NavyBlue}}{{\thesubsection}}{0.8em}{}
\titleformat{\subsubsection}{\normalsize\bfseries\color{RoyalBlue}}{{\thesubsubsection}}{0.6em}{}
\titlespacing*{\section}{0pt}{12pt}{6pt}
\titlespacing*{\subsection}{0pt}{9pt}{4pt}
\titlespacing*{\subsubsection}{0pt}{6pt}{2pt}

% Color definitions
\definecolor{slate}{RGB}{241, 245, 249}
\definecolor{NavyBlue}{RGB}{10, 45, 110}
\definecolor{MidnightBlue}{RGB}{20, 60, 140}
\definecolor{RoyalBlue}{RGB}{41, 105, 176}
\definecolor{BoxBg}{RGB}{248, 250, 252}
\definecolor{BoxBorder}{RGB}{203, 213, 225}
\definecolor{FormulaBg}{RGB}{240, 246, 255}
\definecolor{FormulaBorder}{RGB}{147, 197, 253}
\definecolor{TrapBg}{RGB}{254, 242, 242}
\definecolor{TrapBorder}{RGB}{252, 165, 165}
\definecolor{TipBg}{RGB}{240, 253, 244}
\definecolor{TipBorder}{RGB}{134, 239, 172}
\definecolor{HeaderBg}{RGB}{224, 231, 255}

% Custom boxes
\newtcolorbox{formulabox}[1][]{
    enhanced,
    breakable,
    colback=FormulaBg,
    colframe=FormulaBorder,
    boxrule=0.8pt,
    arc=3pt,
    left=7pt, right=7pt, top=5pt, bottom=5pt,
    title=\textbf{\color{NavyBlue}{#1}},
    coltitle=NavyBlue,
    attach boxed title to top left={yshift=-2mm, xshift=3mm},
    boxed title style={colback=FormulaBg, colframe=FormulaBorder, boxrule=0.6pt, arc=2pt}
}

\newtcolorbox{trapbox}[1][]{
    enhanced,
    breakable,
    colback=TrapBg,
    colframe=TrapBorder,
    boxrule=0.8pt,
    arc=3pt,
    left=7pt, right=7pt, top=5pt, bottom=5pt,
    title=\textbf{\color{BrickRed}{#1}},
    coltitle=BrickRed,
    attach boxed title to top left={yshift=-2mm, xshift=3mm},
    boxed title style={colback=TrapBg, colframe=TrapBorder, boxrule=0.6pt, arc=2pt}
}

\newtcolorbox{tipbox}[1][]{
    enhanced,
    breakable,
    colback=TipBg,
    colframe=TipBorder,
    boxrule=0.8pt,
    arc=3pt,
    left=7pt, right=7pt, top=5pt, bottom=5pt,
    title=\textbf{\color{ForestGreen}{#1}},
    coltitle=ForestGreen,
    attach boxed title to top left={yshift=-2mm, xshift=3mm},
    boxed title style={colback=TipBg, colframe=TipBorder, boxrule=0.6pt, arc=2pt}
}

\newtcolorbox{rulebox}[1][]{
    enhanced,
    breakable,
    colback=slate!40,
    colframe=MidnightBlue!50,
    boxrule=0.8pt,
    arc=3pt,
    left=7pt, right=7pt, top=5pt, bottom=5pt,
    title=\textbf{\color{MidnightBlue}{#1}},
    coltitle=MidnightBlue,
    attach boxed title to top left={yshift=-2mm, xshift=3mm},
    boxed title style={colback=slate, colframe=MidnightBlue!50, boxrule=0.6pt, arc=2pt}
}

\setlist[itemize]{noitemsep, topsep=2pt, leftmargin=1.2em}
\setlist[enumerate]{noitemsep, topsep=2pt, leftmargin=1.2em}

\begin{document}

% Title Banner
\begin{center}
    {\huge\textbf{\color{NavyBlue}{CFA LEVEL I: MASTER REVISION GUIDE}}}\\[3pt]
    {\Large\textbf{\color{MidnightBlue}{High-Yield Formulas, Core Decision Rules \& Topic-Wise Cross-References}}}\\[5pt]
    {\normalsize\textbf{Directly Cross-Referenced with Schweser Secret Sauce 2025 \& Synthesized from 2,810 Exam Questions}}\\[2pt]
    {\footnotesize\textcolor{gray}{Integrated with CFA Exam Space Simulator $\bullet$ Verified against 2025/2026 CFA Institute Curriculum Standards}}
\end{center}

\vspace{-4pt}
\hrule height 1.2pt
\vspace{6pt}

% Executive Dashboard Table
\section*{Curriculum Structure \& Question Bank Empirical Matrix}
\addcontentsline{toc}{section}{Curriculum Structure \& Question Bank Matrix}

The matrix below benchmarks all 10 curriculum topics against Schweser Secret Sauce page allocations, official 2025/2026 exam weights, session splits, question bank occurrence, and their primary high-yield core tested focus areas.

\vspace{4pt}

% Session 1 Table
\noindent\textbf{\large\color{NavyBlue}{Session 1 Topics (135 Minutes $\bullet$ 90 Questions)}}
\vspace{2pt}

\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.25}
\begin{tabularx}{\textwidth}{>{\bfseries}p{4.2cm} c c c >{\raggedright\arraybackslash}X}
\toprule
\rowcolor{HeaderBg}
\textbf{Topic Name} & \textbf{Exam Weight} & \textbf{Secret Sauce} & \textbf{Bank Qs} & \textbf{High-Yield Core Tested Focus Areas} \\
\midrule
\rowcolor{slate!40}
Ethical \& Professional Standards & 10--15\% (22 Qs) & pp. 200--208 & 336 Qs & Code of Ethics (6 tenets), Standards I--VII violations, Mosaic Theory vs MNPI, 7-year record retention, GIPS firm-wide compliance \& composite rules. \\
Quantitative Methods & 11--14\% (22 Qs) & pp. 5--22 & 287 Qs & TVM, EAR / continuous compounding, BDY / MMY / EAY yield hierarchy, Bayes' formula, CLT, Type I/II errors, $t$-tests, simple linear regression slope $t$-stat. \\
\rowcolor{slate!40}
Economics & 6--9\% (11 Qs) & pp. 23--38 & 194 Qs & Own-price elasticity \& TR, short-run shutdown ($P < AVC$), 4 market structures comparative matrix, neutral policy rate, fiscal multiplier, FX cross-rates, CIRP. \\
Financial Statement Analysis & 11--14\% (22 Qs) & pp. 53--87 & 442 Qs & Diluted EPS \& treasury stock method, IFRS vs US GAAP cash flows, FIFO/LIFO reserve \& liquidation, asset impairment, leases (IFRS 16 / ASC 842), DTL/DTA, 5-stage DuPont. \\
\bottomrule
\end{tabularx}
\end{table}

\vspace{2pt}

% Session 2 Table
\noindent\textbf{\large\color{NavyBlue}{Session 2 Topics (135 Minutes $\bullet$ 90 Questions)}}
\vspace{2pt}

\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.25}
\begin{tabularx}{\textwidth}{>{\bfseries}p{4.2cm} c c c >{\raggedright\arraybackslash}X}
\toprule
\rowcolor{HeaderBg}
\textbf{Topic Name} & \textbf{Exam Weight} & \textbf{Secret Sauce} & \textbf{Bank Qs} & \textbf{High-Yield Core Tested Focus Areas} \\
\midrule
\rowcolor{slate!40}
Corporate Issuers & 6--9\% (13 Qs) & pp. 39--52 & 112 Qs & Cash Conversion Cycle (CCC), cost of trade credit, NPV vs IRR conflicts, WACC with flotation costs as $t=0$ outflow, DOL/DFL/DTL, MM Props I \& II with taxes. \\
Equity Investments & 9--12\% (19 Qs) & pp. 88--115 & 420 Qs & Margin call price (long \& short), price- vs cap-weighted indices, EMH forms \& anomalies, Gordon Growth ($D_0$ vs $D_1$), multi-stage DDM, justified P/E multiples. \\
\rowcolor{slate!40}
Fixed Income & 11--14\% (22 Qs) & pp. 116--147 & 368 Qs & Clean vs dirty price \& accrued interest, Z-spread vs OAS, ModDur \& ApproxDur, total price change with convexity, duration gap, credit expected loss, MBS prepayment risk. \\
Derivatives & 5--8\% (11 Qs) & pp. 148--161 & 146 Qs & Forward pricing \& mark-to-market value, put-call parity ($C + X/(1+r)^T = S + P$), all 4 synthetic positions, 1-period binomial model ($\pi$, delta hedging). \\
\rowcolor{slate!40}
Alternative Investments & 6--9\% (11 Qs) & pp. 162--176 & 153 Qs & Hedge fund 2/20 fee structures (gross vs net of mgmt fee), soft vs hard hurdle, high-water mark, LBO vs VC, Real Estate cap rates ($V = NOI / Cap$), contango/backwardation. \\
Portfolio Management & 8--11\% (15 Qs) & pp. 177--199 & 352 Qs & 2-asset portfolio variance, CAL/CML vs SML (CAPM), Sharpe vs Treynor vs Jensen's Alpha, cognitive vs emotional biases, IPS RRTTLLU constraints. \\
\bottomrule
\end{tabularx}
\end{table}

\tableofcontents
\newpage

% =========================================================================
% TOPIC 1: ETHICAL AND PROFESSIONAL STANDARDS
% =========================================================================
\section{Ethical and Professional Standards}
\textbf{Session 1} $\bullet$ \textbf{Exam Weight:} 10--15\% (22 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 200--208 $\bullet$ \textbf{Bank Qs:} 336

\subsection{Code of Ethics (Secret Sauce p. 202)}
Six core ethical tenets: (1) Act with integrity, competence, diligence, respect, and in an ethical manner; (2) Place integrity of profession and client interests above personal interests; (3) Use reasonable care and independent professional judgment; (4) Practice and encourage others to practice professionally and ethically; (5) Promote integrity and viability of global capital markets; (6) Maintain and improve professional competence.

\subsection{Comprehensive Breakdown of Standards of Professional Conduct I--VII}

\begin{rulebox}[Standard I: Professionalism (Secret Sauce pp. 203--204)]
\begin{itemize}
    \item \textbf{I(A) Knowledge of the Law:} Must understand and comply with all applicable laws, rules, and regulations of any government, regulatory organization, or professional association governing professional activities. In the event of conflict, comply with the \textbf{stricter law, rule, or regulation}.
    \begin{itemize}
        \item \textit{Procedure for Violations:} Must dissociate immediately from any ongoing illegal or unethical activity (e.g., ask to be removed from an assignment, resign if necessary). Reporting to regulatory authorities is not required by Standards unless mandated by local law. Notifying CFA Institute is encouraged but not strictly required.
    \end{itemize}
    \item \textbf{I(B) Independence and Objectivity:} Must use reasonable care and judgment to maintain independence and objectivity in professional activities. Do not offer, solicit, or accept gifts, benefits, compensation, or consideration that could compromise independence.
    \begin{itemize}
        \item \textit{Gifts from Clients:} Modest gifts or customary business entertainment are acceptable. Lavish gifts from clients must be disclosed to employers \textit{prior to acceptance} if practical, or immediately after. Gifts for past performance are less likely to impair objectivity than gifts linked to future performance (the latter requires written employer permission).
        \item \textit{Gifts from Non-Clients (e.g., brokers, issuers):} Strictly prohibited if intended to influence recommendations.
        \item \textit{Issuer-Paid Research:} If paid by an issuer to write research, accept only a flat cash fee (never stock or performance-contingent compensation) and prominently disclose the nature of the arrangement.
        \item \textit{Travel Funding:} Commercial transportation should always be used. Modest accommodation paid by issuer is acceptable only when commercial alternatives are unavailable.
    \end{itemize}
    \item \textbf{I(C) Misrepresentation:} Must not make false statements, omit material facts, guarantee returns on risky assets, or commit plagiarism.
    \begin{itemize}
        \item \textit{Plagiarism Rules:} Must acknowledge the source of material used. Factual statistical data published by government entities (e.g., Federal Reserve, BLS) does not require quotation, but third-party quantitative models, algorithms, and analyses \textbf{always require direct attribution}.
    \end{itemize}
    \item \textbf{I(D) Misconduct:} Must not engage in any professional conduct involving dishonesty, fraud, deceit, or commit any act that reflects adversely on professional reputation, integrity, or competence. Personal bankruptcy is not a per se violation unless fraudulent activity was involved.
\end{itemize}
\end{rulebox}

\begin{rulebox}[Standard II: Integrity of Capital Markets (Secret Sauce p. 204)]
\begin{itemize}
    \item \textbf{II(A) Material Nonpublic Information (MNPI):} Members and candidates who possess MNPI that could affect the value of an investment must not act or cause others to act on the information.
    \begin{itemize}
        \item \textit{Material Definition:} Information whose disclosure would have a substantial impact on price, or that a reasonable investor would want before making a decision (e.g., earnings releases, mergers, tenders, management changes).
        \item \textit{Nonpublic Definition:} Has not been widely disseminated to the marketplace.
        \item \textbf{Mosaic Theory Exception:} A member \textbf{MAY} trade and issue recommendations based on a synthesis of \textbf{public information} combined with \textbf{nonmaterial nonpublic information}. This is celebrated as thorough, diligent analytical work and is NOT a violation.
        \item \textit{Information Barriers:} Firms should establish Information Barriers (Firewalls) separating investment banking/corporate finance from equity research and asset management.
    \end{itemize}
    \item \textbf{II(B) Market Manipulation:} Must not engage in practices that distort prices or artificially inflate trading volume with the intent to mislead market participants (e.g., spreading false rumors, wash trades, spoofing).
\end{itemize}
\end{rulebox}

\begin{rulebox}[Standard III: Duties to Clients (Secret Sauce pp. 204--205)]
\begin{itemize}
    \item \textbf{III(A) Loyalty, Prudence, and Care:} Fiduciary duty to act for the benefit of clients and place clients' interests before their employer's or their own.
    \begin{itemize}
        \item \textit{Soft Dollar Arrangements:} Brokerage commissions generated by client trades belong to the \textbf{client}, not the investment manager. Soft dollars may ONLY be used to purchase research and services that provide direct, tangible assistance in the investment decision-making process for the client. Administrative travel, computer hardware for back-office use, and office furniture are \textbf{prohibited uses}.
        \item \textit{Proxy Voting:} Must vote proxies in an informed and responsible manner. A cost-benefit analysis is permitted; routine foreign proxies with excessive costs need not be voted if the economic impact on the client is negligible.
    \end{itemize}
    \item \textbf{III(B) Fair Dealing:} Must deal fairly and objectively with all clients when disseminating recommendations, making changes, or taking investment actions.
    \begin{itemize}
        \item \textit{Dissemination:} Give all clients a fair opportunity to act on recommendations. Never give preferential execution to favored or large institutional clients over smaller retail clients.
        \item \textit{Block Trades \& IPOs:} Execute pro-rata across accounts based on order size and cash availability. If an order is partially filled, allocate pro-rata at an average price.
        \item \textit{Family Accounts:} Family member accounts that are bona fide client accounts paying regular fees must be treated \textbf{identically to all other client accounts} (neither favored nor disadvantaged).
    \end{itemize}
    \item \textbf{III(C) Suitability:}
    \begin{itemize}
        \item In an advisory relationship: Must draft and update an \textbf{Investment Policy Statement (IPS)} at least annually. Ensure each investment is suitable within the context of the \textbf{total portfolio}.
        \item \textit{Unsolicited Trades:} If a client requests an unsuitable trade: discuss why it conflicts with the IPS. If the trade has an immaterial effect, execute with client acknowledgment. If material, seek to amend the IPS or require the client to open a separate, unmanaged execution-only brokerage account; otherwise, decline the order.
    \end{itemize}
    \item \textbf{III(D) Performance Presentation:} Ensure presentations are fair, accurate, and complete. Do not misstate performance or imply certainty of future returns. Compliance with GIPS is recommended but voluntary.
    \item \textbf{III(E) Preservation of Confidentiality:} Maintain confidentiality of current, former, and prospective clients unless: (1) information concerns illegal activities; (2) disclosure is required by law; or (3) client explicitly permits disclosure.
\end{itemize}
\end{rulebox}

\begin{rulebox}[Standards IV--VII: Employers, Investment Actions, Conflicts \& CFA Name (Secret Sauce pp. 205--206)]
\begin{itemize}
    \item \textbf{IV(A) Loyalty to Employer:} Must not deprive employer of skills, divulge confidential information, or cause harm.
    \begin{itemize}
        \item \textit{Independent Practice:} Undertaking independent consulting or practice in competition with an employer requires \textbf{prior written consent from both the employer and the outside client}.
        \item \textit{Leaving a Firm:} Can make preliminary preparations to launch a new firm on personal time, but CANNOT solicit current clients, misappropriate client lists, or copy financial models before departure. Once employment ends, general skills and experience can be used, but proprietary client records cannot.
    \end{itemize}
    \item \textbf{IV(B) Additional Compensation:} Must obtain written permission from employer \textit{before} accepting compensation from third parties that could create a conflict of interest.
    \item \textbf{IV(C) Responsibilities of Supervisors:} Must make reasonable efforts to detect and prevent violations. Must establish and enforce a clear, effective compliance system. If compliance procedures are inadequate, supervisor must \textbf{decline supervisory responsibility in writing} until adequate systems are implemented.
    \item \textbf{V(A) Diligence and Reasonable Basis:} Exercise diligence and thoroughness in analyzing investments. Keep records supporting investment recommendations.
    \item \textbf{V(B) Communication with Clients:} Disclose investment process, limitations, and risks. Distinguish fact from opinion.
    \item \textbf{V(C) Record Retention:} Maintain records supporting analyses and recommendations. \textbf{CFA Institute recommends a minimum retention period of 7 years} unless local regulations dictate otherwise.
    \item \textbf{VI(A) Disclosure of Conflicts:} Prominently disclose all potential conflicts of interest to clients, prospects, and employer.
    \item \textbf{VI(B) Priority of Transactions:} \textbf{Strict Order of Execution: Clients > Employer > Personal Accounts}. Blackout periods and pre-clearance procedures should be enforced.
    \item \textbf{VI(C) Referral Fees:} Disclose to employer, clients, and prospects any compensation received for or paid to recommend products/services \textit{prior to entering into an agreement}.
    \item \textbf{VII(A) Conduct in CFA Program:} Do not cheat, compromise exam confidentiality, or disclose specific exam questions. Expressing opinions about exam difficulty or CFA Institute policies is NOT a violation.
    \item \textbf{VII(B) Reference to CFA Institute / Designation:} Use ``CFA'' as an adjective, not a noun (``John Doe, CFA charterholder'', never ``John Doe is a CFA''). No bolded or oversized font. No claims of superior performance. There is NO ``CFA candidate Level IV'' or ``passed Level I in top 1\%''.
\end{itemize}
\end{rulebox}

\subsection{Global Investment Performance Standards (GIPS®) (Secret Sauce pp. 206--207)}
\begin{itemize}
    \item \textbf{Scope \& Compliance:} Compliance is on a \textbf{firm-wide basis only}. There is no such thing as partial compliance or compliance for a single composite. A firm must state: ``[Firm name] claims compliance with the Global Investment Performance Standards (GIPS®)...''
    \item \textbf{Composites:} A composite must include \textbf{all actual, fee-paying, discretionary portfolios} managed to the same strategy or mandate. Non-discretionary accounts must NOT be included. Non-fee-paying accounts may be included if disclosed.
    \item \textbf{Carve-Outs:} A carve-out of a larger portfolio can only be included in a composite if it is managed separately with its own dedicated cash balance.
    \item \textbf{History Requirement:} A minimum of 5 years of compliant history (or since inception if the firm has been in existence $<5$ years), adding one year annually until at least 10 years of compliant data is presented.
    \item \textbf{Valuation \& Returns:} Must use \textbf{total return} (capital appreciation plus income). Returns must be calculated using trade-date accounting and monthly (or large cash flow) valuations.
    \item \textbf{Verification:} Verification is performed by an independent third party on the \textbf{entire firm's processes}, not on individual composites. A single composite cannot claim to be ``verified.''
\end{itemize}

\newpage
% =========================================================================
% TOPIC 2: QUANTITATIVE METHODS
% =========================================================================
\section{Quantitative Methods}
\textbf{Session 1} $\bullet$ \textbf{Exam Weight:} 11--14\% (22 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 5--22 $\bullet$ \textbf{Bank Qs:} 287

\subsection{Time Value of Money, Compounding \& Money Market Yields (Secret Sauce pp. 5--8)}

\begin{formulabox}[Core TVM, Compounding \& Annuity Formulations]
\begin{align*}
FV_N &= PV (1 + r/m)^{m \cdot N} \quad \xrightarrow{\text{Continuous}} \quad FV_N = PV \cdot e^{r \cdot N}, \qquad PV = FV_N \cdot e^{-r \cdot N} \\
EAR &= \left(1 + \frac{r_{nom}}{m}\right)^m - 1 \quad \xrightarrow{\text{Continuous}} \quad EAR = e^{r_{nom}} - 1 \\
PV_{\text{Perpetuity}} &= \frac{A}{r}, \qquad PV_{\text{Growing Perpetuity}} = \frac{A_1}{r - g} \quad (r > g) \\
PV_{\text{Annuity Due}} &= PV_{\text{Ordinary Annuity}} \times (1 + r), \qquad FV_{\text{Annuity Due}} = FV_{\text{Ordinary Annuity}} \times (1 + r)
\end{align*}
\textbf{Money Market Yield Hierarchy \& Formulas:}
\begin{align*}
\text{Bank Discount Yield (BDY):} \quad r_{BD} &= \frac{D}{F} \times \frac{360}{t} = \frac{F - P}{F} \times \frac{360}{t} \\
\text{Holding Period Return (HPR):} \quad HPR &= \frac{P_1 - P_0 + D_1}{P_0} = \frac{\text{Ending Value} - \text{Beginning Value} + \text{Cash Flow}}{\text{Beginning Value}} \\
\text{Money Market Yield (MMY / CD Yield):} \quad r_{MM} &= HPR \times \frac{360}{t} = \frac{360 \times r_{BD}}{360 - (t \times r_{BD})} \\
\text{Effective Annual Yield (EAY):} \quad EAY &= (1 + HPR)^{365/t} - 1 = \left(1 + \frac{r_{MM}}{360/t}\right)^{365/t} - 1
\end{align*}
\textbf{Yield Magnitude Ranking (for discount instruments):} $EAY > r_{MM} > r_{BD}$.
\end{formulabox}

\subsection{Statistical Measures of Returns, Dispersion \& Probability (Secret Sauce pp. 9--14)}
\begin{formulabox}[Means, Skewness, Kurtosis, Chebyshev \& Bayes' Theorem]
\begin{align*}
\text{Geometric Mean:} \quad R_G &= \left[\prod_{i=1}^n (1 + R_i)\right]^{1/n} - 1, \qquad \text{Harmonic Mean:} \quad \bar{X}_H = \frac{n}{\sum_{i=1}^n \frac{1}{X_i}} \\
\text{Mathematical Order:} \quad &\text{Arithmetic Mean} \ge \text{Geometric Mean} \ge \text{Harmonic Mean} \quad (\text{equal only if all } X_i \text{ identical}) \\
\text{Sample Variance:} \quad s^2 &= \frac{\sum_{i=1}^n (X_i - \bar{X})^2}{n - 1}, \qquad \text{Sample Covariance:} \quad s_{XY} = \frac{\sum_{i=1}^n (X_i - \bar{X})(Y_i - \bar{Y})}{n - 1} \\
\text{Correlation:} \quad r_{XY} &= \frac{s_{XY}}{s_X s_Y}, \quad -1 \le r_{XY} \le +1 \\
\text{Chebyshev's Inequality:} \quad &P(|X - \mu| < k\sigma) \ge 1 - \frac{1}{k^2} \quad \text{for any distribution } (k > 1). \quad [k=2 \implies 75\%, \; k=3 \implies 88.9\%] \\
\text{Bayes' Formula:} \quad P(A|B) &= \frac{P(B|A) \cdot P(A)}{P(B)} = \frac{P(B|A) \cdot P(A)}{P(B|A)P(A) + P(B|A^c)P(A^c)} \\
\text{Combinations:} \quad \binom{n}{r} &= \frac{n!}{r!(n-r)!}, \qquad \text{Permutations:} \quad {}_n P_r = \frac{n!}{(n-r)!}
\end{align*}
\begin{itemize}
    \item \textbf{Skewness:} Positive skew $\implies$ long right tail $\implies \text{Mean} > \text{Median} > \text{Mode}$. Negative skew $\implies$ long left tail $\implies \text{Mode} > \text{Median} > \text{Mean}$.
    \item \textbf{Kurtosis:} Normal distribution kurtosis $= 3$. Excess Kurtosis $= \text{Kurtosis} - 3$. Leptokurtic (fat tails, peaked, excess $>0$); Platykurtic (thin tails, flat, excess $<0$).
\end{itemize}
\end{formulabox}

\subsection{Sampling, Hypothesis Testing \& Simple Linear Regression (Secret Sauce pp. 14--22)}
\begin{formulabox}[Inference, Error Types \& Simple Regression]
\begin{itemize}
    \item \textbf{Normal Critical Values (Two-Tailed):} $90\% \implies Z = 1.645$, \quad $95\% \implies Z = 1.960$, \quad $99\% \implies Z = 2.576$.
    \item \textbf{Central Limit Theorem:} For sample size $n \ge 30$, sample mean $\bar{X}$ is approximately normal with standard error $\sigma_{\bar{X}} = \frac{s}{\sqrt{n}}$ regardless of the underlying population's shape.
    \item \textbf{Type I vs Type II Error:}
    \begin{itemize}
        \item Type I Error ($\alpha$): Rejecting a true null hypothesis $H_0$. Significance level $= \alpha$.
        \item Type II Error ($\beta$): Failing to reject a false null hypothesis $H_0$. \textbf{Power of the test} $= 1 - \beta$.
    \end{itemize}
    \item \textbf{Decision Rule:} If $|t_{\text{stat}}| > |t_{\text{crit}}|$ or if $p\text{-value} < \alpha \implies$ \textbf{Reject $H_0$}.
    \item \textbf{Choice of Test Statistic:}
    \begin{itemize}
        \item Mean test (normal with known $\sigma$): $z = \frac{\bar{X} - \mu_0}{\sigma / \sqrt{n}}$.
        \item Mean test (unknown $\sigma$ or small sample): $t = \frac{\bar{X} - \mu_0}{s / \sqrt{n}}$ with $df = n - 1$.
        \item Single variance test: Chi-square test $\chi^2 = \frac{(n-1)s^2}{\sigma_0^2}$ with $df = n - 1$.
        \item Comparing two variances: $F = \frac{s_1^2}{s_2^2}$ with $df_1 = n_1 - 1, df_2 = n_2 - 1$ (larger variance in numerator).
    \end{itemize}
    \item \textbf{Simple Linear Regression Model:} $Y_i = b_0 + b_1 X_i + \epsilon_i$.
    \begin{align*}
    b_1 &= \frac{\text{Cov}(X,Y)}{\text{Var}(X)} = r_{XY} \frac{s_Y}{s_X}, \qquad b_0 = \bar{Y} - b_1 \bar{X} \\
    TSS &= RSS + SSE, \qquad R^2 = \frac{RSS}{TSS} = (r_{XY})^2 = 1 - \frac{SSE}{TSS} \\
    s_e &= \sqrt{\frac{SSE}{n - 2}} \quad (\text{Standard Error of Estimate}), \qquad t_{b_1} = \frac{b_1 - B_1}{s_{b_1}} \quad (df = n - 2)
    \end{align*}
    \item \textbf{ANOVA \& F-Test:} $F = \frac{MSR}{MSE} = \frac{RSS / 1}{SSE / (n - 2)}$. In simple linear regression, $F = (t_{b_1})^2$.
\end{itemize}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 3: ECONOMICS
% =========================================================================
\section{Economics}
\textbf{Session 1} $\bullet$ \textbf{Exam Weight:} 6--9\% (11 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 23--38 $\bullet$ \textbf{Bank Qs:} 194

\subsection{Demand, Supply \& Market Structures (Secret Sauce pp. 23--27)}
\begin{formulabox}[Elasticity, Breakeven \& Shutdown Decisions]
\begin{align*}
\text{Own-Price Elasticity of Demand:} \quad \epsilon_p &= \frac{\% \Delta Q}{\% \Delta P} = \frac{\Delta Q}{\Delta P} \times \frac{P}{Q} \\
\text{Cross-Price Elasticity:} \quad \epsilon_{c} &= \frac{\% \Delta Q_A}{\% \Delta P_B} \quad (>0 \implies \text{Substitutes}; \quad <0 \implies \text{Complements}) \\
\text{Income Elasticity:} \quad \epsilon_{I} &= \frac{\% \Delta Q}{\% \Delta I} \quad (>0 \implies \text{Normal Good}; \quad <0 \implies \text{Inferior Good}; \quad >1 \implies \text{Luxury}) \\
\text{Total Revenue Maximization:} \quad &|\epsilon_p| = 1. \quad \text{If } |\epsilon_p| > 1 \implies \text{Price cut increases TR}; \quad \text{If } |\epsilon_p| < 1 \implies \text{Price cut decreases TR}.
\end{align*}
\textbf{Firm Profit Maximization \& Breakeven Decisions:}
\begin{itemize}
    \item Profit Maximization Condition for ALL firms: $MR = MC$.
    \item \textbf{Short-Run Shutdown Decision:} If $P < AVC \implies$ Shut down operations immediately. If $AVC \le P < ATC \implies$ Continue operating in short run (covers variable costs and part of fixed costs).
    \item \textbf{Long-Run Breakeven Decision:} If $P < ATC \implies$ Exit the industry. Breakeven point: $P = ATC$.
\end{itemize}
\end{formulabox}

\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{lccccX}
\toprule
\rowcolor{HeaderBg}
\textbf{Structure} & \textbf{Sellers} & \textbf{Product} & \textbf{Barriers} & \textbf{Pricing Power} & \textbf{Long-Run Economic Profit} \\
\midrule
\rowcolor{slate!40}
\textbf{Perfect Competition} & Many & Homogeneous & Very Low & Price Taker ($P=MR=MC$) & Zero ($P = ATC$) \\
\textbf{Monopolistic Comp.} & Many & Differentiated & Low & Some ($P > MR = MC$) & Zero ($P = ATC$, excess capacity) \\
\rowcolor{slate!40}
\textbf{Oligopoly} & Few & Identical/Diff. & High & Interdependent (Nash) & Positive possible (collusion / barriers) \\
\textbf{Monopoly} & Single & Unique (no subs) & Very High & Price Searcher ($P > MR$) & Positive ($P > ATC$, deadweight loss) \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Macroeconomics, Fiscal \& Monetary Policy (Secret Sauce pp. 27--32)}
\begin{formulabox}[GDP, Multipliers \& Policies]
\begin{align*}
\text{GDP Expenditure Approach:} \quad GDP &= C + I + G + (X - M) \\
\text{Macroeconomic Savings Identity:} \quad (S - I) &= (G - T) + (X - M) \implies \text{Trade Deficit } (M - X) = (G - T) + (I - S) \\
\text{GDP Deflator:} \quad \text{GDP Deflator} &= \frac{\text{Nominal GDP}}{\text{Real GDP}} \times 100 \\
\text{Money Multiplier:} \quad M_m &= \frac{1}{\text{Reserve Requirement}}, \qquad M \times V = P \times Y \quad (\text{Quantity Theory}) \\
\text{Fiscal Multiplier:} \quad \text{Multiplier} &= \frac{1}{1 - MPC(1 - t)} \\
\text{Neutral Policy Rate:} \quad \text{Neutral Rate} &= \text{Trend Real GDP Growth Rate} + \text{Target Inflation Rate}
\end{align*}
\begin{itemize}
    \item \textbf{Monetary Policy Stance:} If Policy Rate $>$ Neutral Rate $\implies$ Contractionary; If Policy Rate $<$ Neutral Rate $\implies$ Expansionary.
    \item \textbf{Ricardian Equivalence:} Deficit-financed tax cuts do not stimulate aggregate demand because rational consumers save the tax cut to pay anticipated future tax liabilities.
\end{itemize}
\end{formulabox}

\subsection{Exchange Rates \& International Trade (Secret Sauce pp. 33--38)}
\begin{formulabox}[FX Quotes, Cross-Rates \& Parity]
\begin{align*}
\text{Base / Price Convention:} \quad &P/B \implies \text{Number of units of Price currency per 1 unit of Base currency.} \\
\text{Cross-Rate:} \quad \left(\frac{A}{C}\right) &= \left(\frac{A}{B}\right) \times \left(\frac{B}{C}\right) \\
\text{Covered Interest Rate Parity (CIRP):} \quad \frac{F_{P/B}}{S_{P/B}} &= \frac{1 + r_P}{1 + r_B} \implies \frac{F - S}{S} \approx r_P - r_B \\
\text{Real Exchange Rate:} \quad \text{Real}_{P/B} &= S_{P/B} \times \frac{P_{\text{Base}}}{P_{\text{Price}}}
\end{align*}
\textbf{Dealer Spread Rule:} To buy Base currency, pay the Ask ($S_{\text{Ask}}$). To sell Base currency, receive the Bid ($S_{\text{Bid}}$).
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 4: FINANCIAL STATEMENT ANALYSIS (FSA)
% =========================================================================
\section{Financial Statement Analysis (FSA)}
\textbf{Session 1} $\bullet$ \textbf{Exam Weight:} 11--14\% (22 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 53--87 $\bullet$ \textbf{Bank Qs:} 442 (\textbf{\#1 Heaviest Topic})

\subsection{EPS, Dilution \& Treasury Stock Method (Secret Sauce pp. 56--60)}
\begin{formulabox}[Basic \& Diluted EPS Formulations]
\begin{align*}
\text{Basic EPS} &= \frac{\text{Net Income} - \text{Preferred Dividends}}{\text{Weighted Average Number of Common Shares (WANOS)}} \\
\text{Diluted EPS} &= \frac{(\text{Net Income} - \text{Pref Div}) + \text{Conv. Pref Div} + \text{Conv. Debt Interest}(1 - t)}{\text{WANOS} + \text{Conv. Pref Shares} + \text{Conv. Debt Shares} + \text{Incremental Shares from Options}}
\end{align*}
\textbf{Treasury Stock Method for Options / Warrants:}
$$\text{Incremental Shares} = N \times \left(1 - \frac{\text{Exercise Price } X}{\text{Average Market Price } \bar{P}}\right) \quad (\text{Dilutive only if } \bar{P} > X)$$
\textbf{Anti-Dilution Rule:} If converted EPS $>$ Basic EPS, the security is \textit{anti-dilutive} and must be EXCLUDED from Diluted EPS.
\end{formulabox}

\subsection{Cash Flow Classification: IFRS vs. US GAAP (Secret Sauce pp. 64--67)}
\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{lXX}
\toprule
\rowcolor{HeaderBg}
\textbf{Cash Flow Item} & \textbf{US GAAP} & \textbf{IFRS} \\
\midrule
\rowcolor{slate!40}
\textbf{Interest Received} & Operating (CFO) & Operating (CFO) or Investing (CFI) \\
\textbf{Interest Paid} & Operating (CFO) & Operating (CFO) or Financing (CFF) \\
\rowcolor{slate!40}
\textbf{Dividends Received} & Operating (CFO) & Operating (CFO) or Investing (CFI) \\
\textbf{Dividends Paid} & Financing (CFF) & Operating (CFO) or Financing (CFF) \\
\rowcolor{slate!40}
\textbf{Taxes Paid} & Operating (CFO) & Operating (CFO), unless directly linked to CFI/CFF \\
\bottomrule
\end{tabularx}
\end{table}

\begin{formulabox}[CFO Derivations \& Free Cash Flows]
\begin{align*}
CFO_{\text{Indirect}} &= \text{Net Income} + \text{Non-Cash Charges (Depr/Amort)} - \text{Gains} + \text{Losses} - \Delta \text{WC Assets} + \Delta \text{WC Liab} \\
FCFF &= CFO + \text{Int}(1 - t) - FCInv = NI + NCC + \text{Int}(1 - t) - FCInv - WCInv \\
FCFE &= CFO - FCInv + \text{Net Borrowing}
\end{align*}
\end{formulabox}

\subsection{Inventory Analysis: FIFO vs. LIFO (Secret Sauce pp. 68--70)}
\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{lXXX}
\toprule
\rowcolor{HeaderBg}
\textbf{Metric (in Rising Prices / Inflation)} & \textbf{FIFO} & \textbf{LIFO} & \textbf{LIFO to FIFO Adjustment Formula} \\
\midrule
\rowcolor{slate!40}
\textbf{Ending Inventory} & Higher & Lower & $\text{Inv}_{\text{FIFO}} = \text{Inv}_{\text{LIFO}} + \text{LIFO Reserve}$ \\
\textbf{COGS} & Lower & Higher & $\text{COGS}_{\text{FIFO}} = \text{COGS}_{\text{LIFO}} - \Delta \text{LIFO Reserve}$ \\
\rowcolor{slate!40}
\textbf{Net Income / Taxes} & Higher & Lower & $\text{NI}_{\text{FIFO}} = \text{NI}_{\text{LIFO}} + \Delta \text{LIFO Reserve} \times (1 - t)$ \\
\textbf{Cash Flow from Operations (CFO)} & Lower (higher tax) & Higher (tax savings) & Tax Savings $= \text{LIFO Reserve} \times t$ \\
\rowcolor{slate!40}
\textbf{Retained Earnings} & Higher & Lower & $\text{RE}_{\text{FIFO}} = \text{RE}_{\text{LIFO}} + \text{LIFO Reserve} \times (1 - t)$ \\
\bottomrule
\end{tabularx}
\end{table}
\begin{itemize}
    \item \textbf{LIFO Liquidation:} When unit sales $>$ unit purchases, older, low-cost inventory enters COGS $\implies$ COGS falls, gross profit artificially increases, and tax liability spikes.
    \item \textbf{Lower of Cost or NRV vs Market:}
    \begin{itemize}
        \item \textbf{IFRS:} Lower of Cost or Net Realizable Value ($NRV = \text{Selling Price} - \text{Completion/Selling Costs}$). Reversals permitted up to original write-down.
        \item \textbf{US GAAP:} Lower of Cost or NRV (for FIFO/Weighted Avg). Lower of Cost or Market for LIFO (where Market is replacement cost bounded by Ceiling = NRV and Floor = NRV minus normal profit margin). \textbf{NO write-down reversals allowed under US GAAP}.
    \end{itemize}
\end{itemize}

\subsection{Long-Term Assets, Leases \& Deferred Taxes (Secret Sauce pp. 70--76)}
\begin{formulabox}[Impairment, Leases \& DTL/DTA]
\begin{itemize}
    \item \textbf{Capitalizing vs Expensing:} Capitalizing increases initial assets, increases CFO (outflow recorded in CFI), smoothes reported net income, but reduces future ROE/ROA.
    \item \textbf{Depreciation Methods:} Straight-Line vs Double Declining Balance: $DDB = \frac{2}{\text{Useful Life}} \times \text{Beginning Book Value}$ (ignore salvage value in rate, stop when $BV = \text{Salvage}$).
    \item \textbf{Impairment of Long-Lived Assets:}
    \begin{itemize}
        \item \textbf{IFRS (1-Step):} Carrying Value vs Recoverable Amount (higher of $NRV$ and Value in Use). Reversals allowed (except for Goodwill).
        \item \textbf{US GAAP (2-Step):} 1) Recoverability test: if Carrying Value $>$ Undiscounted future cash flows $\implies$ impaired; 2) Loss = Carrying Value $-$ Fair Value (discounted CFs). \textbf{No reversals allowed}.
    \end{itemize}
    \item \textbf{Leases (IFRS 16 \& ASC 842):} Lessee records Right-of-Use (ROU) Asset and Lease Liability on Balance Sheet.
    \begin{itemize}
        \item \textbf{IFRS:} All leases treated as finance leases $\implies$ Interest expense (CFO/CFF) + Depreciation (non-cash) $\implies$ front-loaded expense profile.
        \item \textbf{US GAAP Operating Lease:} Single straight-line lease expense recognized on income statement; total payment reported as operating cash outflow (CFO).
    \end{itemize}
    \item \textbf{Deferred Taxes:}
    \begin{align*}
    \text{DTL (Future Tax Payable):} \quad &\text{Carrying Value} > \text{Tax Base (Assets)} \quad \text{or} \quad \text{Carrying Value} < \text{Tax Base (Liabilities)} \\
    \text{DTA (Future Tax Benefit):} \quad &\text{Carrying Value} < \text{Tax Base (Assets)} \quad \text{or} \quad \text{Carrying Value} > \text{Tax Base (Liabilities)}
    \end{align*}
    Valuation allowance (contra-asset) used under US GAAP if $>50\%$ probability DTA won't be realized.
\end{itemize}
\end{formulabox}

\subsection{Financial Ratios \& DuPont Decomposition (Secret Sauce pp. 82--86)}
\begin{formulabox}[3-Stage \& 5-Stage DuPont Equations]
\begin{align*}
\textbf{3-Stage DuPont:} \quad ROE &= \left(\frac{\text{Net Income}}{\text{Revenue}}\right) \times \left(\frac{\text{Revenue}}{\text{Assets}}\right) \times \left(\frac{\text{Assets}}{\text{Equity}}\right) \\
&= \text{Net Profit Margin} \times \text{Total Asset Turnover} \times \text{Financial Leverage} \\
\textbf{5-Stage DuPont:} \quad ROE &= \left(\frac{\text{Net Income}}{\text{EBT}}\right) \times \left(\frac{\text{EBT}}{\text{EBIT}}\right) \times \left(\frac{\text{EBIT}}{\text{Revenue}}\right) \times \left(\frac{\text{Revenue}}{\text{Assets}}\right) \times \left(\frac{\text{Assets}}{\text{Equity}}\right) \\
&= \text{Tax Burden} \times \text{Interest Burden} \times \text{EBIT Margin} \times \text{Asset Turnover} \times \text{Financial Leverage}
\end{align*}
\textbf{Key Solvency \& Liquidity Ratios:}
$$\text{Current Ratio} = \frac{\text{Current Assets}}{\text{Current Liabilities}}, \qquad \text{Quick Ratio} = \frac{\text{Cash} + \text{Mkt Securities} + \text{Receivables}}{\text{Current Liabilities}}$$
$$\text{Cash Conversion Cycle (CCC)} = \text{Days Inventory (DIO)} + \text{Days Sales Outstanding (DSO)} - \text{Days Payable (DPO)}$$
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 5: CORPORATE ISSUERS
% =========================================================================
\section{Corporate Issuers (Corporate Finance)}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 6--9\% (13 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 39--52 $\bullet$ \textbf{Bank Qs:} 112

\subsection{Working Capital \& Cost of Trade Credit (Secret Sauce pp. 44--45)}
\begin{formulabox}[Working Capital \& Trade Credit Cost]
\begin{align*}
\text{Operating Cycle} &= \text{Days of Inventory (DIO)} + \text{Days of Receivables (DSO)} \\
\text{Cash Conversion Cycle (CCC)} &= \text{Operating Cycle} - \text{Days of Payables (DPO)} = \text{DIO} + \text{DSO} - \text{DPO} \\
\text{Cost of Trade Credit:} \quad \text{EAR} &= \left(1 + \frac{\% \text{ Discount}}{100 - \% \text{ Discount}}\right)^{\frac{365}{\text{Days Past Discount Period}}} - 1
\end{align*}
\begin{itemize}
    \item \textbf{Drags on Liquidity (Inflow delays):} Uncollected receivables, obsolete inventory, tight credit.
    \item \textbf{Pulls on Liquidity (Outflow accelerations):} Early supplier payments, reduced credit lines.
\end{itemize}
\end{formulabox}

\subsection{Capital Investments \& Allocation (Secret Sauce pp. 45--47)}
\begin{formulabox}[NPV, IRR \& Decision Rules]
\begin{align*}
NPV &= \sum_{t=1}^n \frac{CF_t}{(1 + r)^t} - \text{Initial Outlay}, \qquad \sum_{t=1}^n \frac{CF_t}{(1 + IRR)^t} - \text{Initial Outlay} = 0 \\
\text{Profitability Index (PI)} &= \frac{PV \text{ of Future Cash Flows}}{\text{Initial Outlay}} = 1 + \frac{NPV}{\text{Initial Outlay}}
\end{align*}
\textbf{Conflicting Projects Rule:} When mutually exclusive projects conflict due to scale or cash-flow timing differences, \textbf{ALWAYS choose the project with the higher positive NPV}.
\end{formulabox}

\subsection{WACC \& Capital Structure Theories (Secret Sauce pp. 48--52)}
\begin{formulabox}[Cost of Capital \& Leverage Metrics]
\begin{align*}
WACC &= w_d r_d (1 - t) + w_p r_p + w_e r_e \\
r_e (\text{CAPM}) &= R_f + \beta_e [E(R_m) - R_f], \qquad r_e (\text{DDM}) = \frac{D_1}{P_0} + g, \qquad r_p = \frac{D_p}{P_p} \\
DOL &= \frac{\% \Delta EBIT}{\% \Delta \text{Sales}} = \frac{Q(P - V)}{Q(P - V) - F}, \qquad DFL = \frac{\% \Delta EPS}{\% \Delta EBIT} = \frac{EBIT}{EBIT - I} \\
DTL &= DOL \times DFL = \frac{\% \Delta EPS}{\% \Delta \text{Sales}} = \frac{Q(P - V)}{Q(P - V) - F - I} \\
Q_{\text{Breakeven}} &= \frac{F + I}{P - V}, \qquad Q_{\text{Operating Breakeven}} = \frac{F}{P - V}
\end{align*}
\textbf{Capital Structure Propositions:}
\begin{itemize}
    \item \textbf{MM Proposition I (No Taxes):} Capital structure is irrelevant; $V_L = V_U$.
    \item \textbf{MM Proposition II (No Taxes):} $r_e = r_0 + (r_0 - r_d)\frac{D}{E}$. Cost of equity rises with debt; WACC is constant.
    \item \textbf{MM Proposition I (With Taxes):} Debt adds value through tax shield; $V_L = V_U + t \cdot D$.
    \item \textbf{MM Proposition II (With Taxes):} $r_e = r_0 + (r_0 - r_d)(1 - t)\frac{D}{E}$. WACC decreases as leverage increases.
    \item \textbf{Pecking Order Theory:} Internal Cash $\to$ Debt Financing $\to$ New Equity (equity is last due to negative signaling).
    \item \textbf{Flotation Costs:} Treat as an initial cash outflow at $t=0$; do NOT adjust WACC upwards.
\end{itemize}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 6: EQUITY INVESTMENTS
% =========================================================================
\section{Equity Investments}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 9--12\% (19 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 88--115 $\bullet$ \textbf{Bank Qs:} 420

\subsection{Market Structure, Margin \& Indices (Secret Sauce pp. 88--95)}
\begin{formulabox}[Margin Calculations \& Index Construction]
\begin{align*}
\text{Leverage Ratio} &= \frac{1}{\text{Initial Margin \%}} \\
\text{Margin Call Price (Long):} \quad P_{\text{Call}} &= P_0 \times \left(\frac{1 - \text{Initial Margin}}{1 - \text{Maintenance Margin}}\right) \\
\text{Margin Call Price (Short):} \quad P_{\text{Call}} &= P_0 \times \left(\frac{1 + \text{Initial Margin}}{1 + \text{Maintenance Margin}}\right)
\end{align*}
\textbf{Index Weighting Methodologies:}
\begin{itemize}
    \item \textbf{Price-Weighted (DJIA, Nikkei 225):} $\text{Index} = \frac{\sum P_i}{D}$. Biased toward high-priced stocks. Stock splits require divisor ($D$) adjustment.
    \item \textbf{Value-Weighted / Market-Cap (S\&P 500):} $\text{Index} = \frac{\sum P_{i,t} Q_{i,t}}{\sum P_{i,0} Q_{i,0}} \times \text{Base}$. Dominated by large-cap firms. Float-adjusted reflects investable shares.
    \item \textbf{Equal-Weighted:} Places equal dollar weight ($1/N$) in each stock. Requires frequent rebalancing; has small-cap value tilt.
\end{itemize}
\end{formulabox}

\subsection{Market Efficiency (EMH) \& Industry Analysis (Secret Sauce pp. 96--105)}
\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{lXX}
\toprule
\rowcolor{HeaderBg}
\textbf{Form of EMH} & \textbf{Information Reflected in Prices} & \textbf{Investment Implication} \\
\midrule
\rowcolor{slate!40}
\textbf{Weak-Form} & All past market trading data (prices, volume) & Technical analysis cannot generate abnormal returns. \\
\textbf{Semi-Strong Form} & All publicly known and available information & Fundamental analysis cannot generate abnormal returns. \\
\rowcolor{slate!40}
\textbf{Strong-Form} & All public AND private (inside) information & Even corporate insiders cannot achieve abnormal returns. \\
\bottomrule
\end{tabularx}
\end{table}
\begin{itemize}
    \item \textbf{Porter's Five Forces:} (1) Threat of new entrants, (2) Bargaining power of buyers, (3) Bargaining power of suppliers, (4) Threat of substitutes, (5) Rivalry among existing competitors.
    \item \textbf{Industry Life Cycle:} Embryonic (slow growth, high prices) $\to$ Growth (rapid growth, falling costs) $\to$ Shakeout (slowing growth, intense price wars) $\to$ Mature (stable growth, consolidation) $\to$ Decline (negative growth, price battles).
\end{itemize}

\subsection{Equity Valuation: DDM \& Multipliers (Secret Sauce pp. 108--115)}
\begin{formulabox}[Gordon Growth, Multi-Stage DDM \& Justified Multipliers]
\begin{align*}
\text{Gordon Growth Model:} \quad P_0 &= \frac{D_1}{r - g} = \frac{D_0 (1 + g)}{r - g} \\
\text{Sustainable Growth Rate:} \quad g &= b \times ROE = (1 - \text{Dividend Payout Ratio}) \times ROE \\
\text{Justified Forward P/E:} \quad \frac{P_0}{E_1} &= \frac{1 - b}{r - g} = \frac{\text{Payout Ratio}}{r - g} \\
\text{Justified Trailing P/E:} \quad \frac{P_0}{E_0} &= \frac{(1 - b)(1 + g)}{r - g} \\
\text{Enterprise Value (EV):} \quad EV &= \text{Market Value of Equity} + \text{Market Value of Debt} + \text{Preferred Stock} - \text{Cash}
\end{align*}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 7: FIXED INCOME
% =========================================================================
\section{Fixed Income}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 11--14\% (22 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 116--147 $\bullet$ \textbf{Bank Qs:} 368

\subsection{Bond Pricing, Spot Rates \& Matrix Pricing (Secret Sauce pp. 116--129)}
\begin{formulabox}[Pricing, Accrued Interest \& Spot/Forward Relations]
\begin{align*}
PV &= \sum_{t=1}^{n \cdot m} \frac{PMT / m}{(1 + y/m)^t} + \frac{FV}{(1 + y/m)^{n \cdot m}} \\
\text{Full (Dirty) Price} &= \text{Flat (Clean) Price} + \text{Accrued Interest (AI)}, \qquad AI = \left(\frac{t}{T}\right) \times PMT \\
\text{Spot-Forward Parity:} \quad (1 + S_n)^n &= (1 + S_m)^m (1 + f_{m, n-m})^{n-m} \implies (1 + S_2)^2 = (1 + S_1)(1 + 1f1)
\end{align*}
\textbf{Spread Measures:}
\begin{itemize}
    \item \textbf{G-Spread:} Spread over an actual benchmark government bond yield.
    \item \textbf{I-Spread:} Spread over the standard swap rate curve.
    \item \textbf{Z-Spread (Zero-Volatility):} Constant spread added to each spot rate on the benchmark Treasury curve to equate the bond's cash flows to its market price.
    \item \textbf{Option-Adjusted Spread (OAS):} $OAS = Z\text{-spread} - \text{Option Cost (in bps)}$.
    \begin{itemize}
        \item For \textbf{Callable Bonds}: Investor short call option $\implies \text{Option Value} > 0 \implies OAS < Z\text{-spread}$.
        \item For \textbf{Putable Bonds}: Investor long put option $\implies \text{Option Value} < 0 \implies OAS > Z\text{-spread}$.
    \end{itemize}
\end{itemize}
\end{formulabox}

\subsection{Duration, Convexity \& Price Sensitivities (Secret Sauce pp. 131--134)}
\begin{formulabox}[Duration, Convexity \& Total Price Change]
\begin{align*}
\text{Modified Duration:} \quad ModDur &= \frac{MacDur}{1 + y/k} \\
\text{Approximate Duration:} \quad ApproxDur &= \frac{PV_- - PV_+}{2 \times \Delta y \times PV_0} \\
\text{Effective Duration (Embedded Options):} \quad EffDur &= \frac{PV_- - PV_+}{2 \times \Delta \text{Curve} \times PV_0} \\
\text{Money Duration:} \quad MoneyDur &= ModDur \times PV_{\text{Full}} \\
\text{Price Value of a Basis Point (PVBP / DV01):} \quad PVBP &= MoneyDur \times 0.0001 = \frac{PV_- - PV_+}{2} \\
\text{Approximate Convexity:} \quad ApproxConv &= \frac{PV_- + PV_+ - 2 PV_0}{(\Delta y)^2 PV_0} \\
\textbf{Total \% Price Change Formula:} \quad \% \Delta PV_{\text{Full}} &\approx - \left(AnnModDur \times \Delta y\right) + \left[\frac{1}{2} AnnConvexity \times (\Delta y)^2\right] \\
\textbf{Total Dollar Price Change Formula:} \quad \Delta PV_{\text{Full}} &\approx - \left(MoneyDur \times \Delta y\right) + \left[\frac{1}{2} MoneyConvexity \times (\Delta y)^2\right]
\end{align*}
\end{formulabox}

\subsection{Credit Risk \& Securitization (Secret Sauce pp. 134--147)}
\begin{formulabox}[Expected Loss \& Prepayment Risks]
$$\text{Expected Loss} = \text{Probability of Default (PD)} \times \text{Loss Given Default (LGD)}, \qquad LGD = 1 - \text{Recovery Rate}$$
\textbf{Prepayment Risks in Mortgage-Backed Securities (MBS):}
\begin{itemize}
    \item \textbf{Contraction Risk:} When interest rates fall, homeowners refinance faster $\implies$ cash flows occur sooner than expected $\implies$ bond life shortens and investor must reinvest at lower rates.
    \item \textbf{Extension Risk:} When interest rates rise, prepayments slow down $\implies$ bond life lengthens and investor is locked into low yields.
    \item \textbf{PAC Tranches:} Planned Amortization Class tranches protect against both contraction and extension risk through support (companion) tranches.
\end{itemize}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 8: DERIVATIVES
% =========================================================================
\section{Derivatives and Risk Management}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 5--8\% (11 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 148--161 $\bullet$ \textbf{Bank Qs:} 146

\subsection{Forward Pricing \& Valuation (Secret Sauce pp. 154--156)}
\begin{formulabox}[Forward Commitments Pricing \& Mark-to-Market Value]
\begin{align*}
\text{Forward Price at Inception } (t=0): \quad F_0(T) &= S_0 (1 + r)^T = [S_0 - PV(I) + PV(C)](1 + r)^T \\
\text{Value of Forward Contract at Time } t: \quad V_t(T) &= S_t - PV_{t,T}(I) + PV_{t,T}(C) - \frac{F_0(T)}{(1 + r)^{T - t}} \\
\text{At Inception } (t=0): \quad V_0(T) &= 0; \qquad \text{At Expiration } (t=T): \quad V_T(T) = S_T - F_0(T)
\end{align*}
\textbf{Futures vs Forwards:} Futures are exchange-traded, standardized, settled daily via marking-to-market, have virtually zero counterparty risk due to the clearinghouse, and require initial and maintenance margin.
\end{formulabox}

\subsection{Put-Call Parity, Synthetics \& Payoffs (Secret Sauce pp. 157--160)}
\begin{formulabox}[Put-Call Parity \& Synthetic Formulations]
\begin{align*}
\textbf{Put-Call Parity Master Formula:} \quad &C + \frac{X}{(1 + r)^T} = S + P \\
&\text{\textbf{Fiduciary Call}} = \text{\textbf{Protective Put}} \\
\text{Put-Call Forward Parity:} \quad &C + \frac{X}{(1 + r)^T} = \frac{F_0(T)}{(1 + r)^T} + P
\end{align*}
\textbf{Synthetic Asset Formulations:}
\begin{itemize}
    \item Synthetic Call: $C = S + P - \frac{X}{(1+r)^T}$ \qquad Synthetic Put: $P = C + \frac{X}{(1+r)^T} - S$
    \item Synthetic Stock: $S = C + \frac{X}{(1+r)^T} - P$ \qquad Synthetic Bond: $\frac{X}{(1+r)^T} = S + P - C$
\end{itemize}
\textbf{Option Payoffs \& Profits at Expiration:}
\begin{align*}
\text{Call Payoff} &= \max(0, S_T - X), \qquad \text{Call Profit} = \max(0, S_T - X) - C_0 \\
\text{Put Payoff} &= \max(0, X - S_T), \qquad \text{Put Profit} = \max(0, X - S_T) - P_0
\end{align*}
\end{formulabox}

\subsection{One-Period Binomial Valuation Model (Secret Sauce pp. 160--161)}
\begin{formulabox}[Binomial Option Pricing \& Delta Hedging]
\begin{align*}
\text{Up Factor } u &= \frac{S_u}{S_0}, \qquad \text{Down Factor } d = \frac{S_d}{S_0} = \frac{1}{u} \\
\text{Risk-Neutral Probability of Up-Move:} \quad \pi &= \frac{(1 + r) - d}{u - d}, \qquad 1 - \pi = \frac{u - (1 + r)}{u - d} \\
\text{Binomial Call Value:} \quad C_0 &= \frac{\pi C_u + (1 - \pi) C_d}{1 + r} \\
\text{Hedge Ratio (Option Delta):} \quad h &= \Delta = \frac{C_u - C_d}{S_u - S_d} \quad (0 \le \Delta_{\text{Call}} \le 1, \; -1 \le \Delta_{\text{Put}} \le 0)
\end{align*}
To create a risk-free hedged portfolio: Long $\Delta$ shares of stock and Short 1 call option.
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 9: ALTERNATIVE INVESTMENTS
% =========================================================================
\section{Alternative Investments}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 6--9\% (11 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 162--176 $\bullet$ \textbf{Bank Qs:} 153

\subsection{Hedge Fund Fee Calculations: 2 and 20 (Secret Sauce pp. 164--167)}
\begin{formulabox}[Hedge Fund Fee Mechanics \& Conventions]
\begin{itemize}
    \item \textbf{Management Fee:} Typically 1--2\% of Assets Under Management (AUM). Check whether computed on \textit{beginning AUM} or \textit{ending AUM}.
    \item \textbf{Incentive / Performance Fee:} Typically 20\% of profits.
    \begin{itemize}
        \item \textbf{Independent Fee Basis:} Incentive fee calculated before deducting management fee.
        \item \textbf{Net of Management Fee Basis:} Incentive fee calculated after deducting management fee from returns.
        \item \textbf{Hurdle Rate:}
        \begin{itemize}
            \item \textbf{Soft Hurdle:} Incentive fee paid on \textit{entire return} once return exceeds the hurdle rate.
            \item \textbf{Hard Hurdle:} Incentive fee paid \textit{only on return in excess} of the hurdle rate.
        \end{itemize}
        \item \textbf{High-Water Mark (HWM):} Incentive fees are only earned if current fund value exceeds the highest historical portfolio value (prevents manager getting paid twice for recovering past losses).
    \end{itemize}
\end{itemize}
\end{formulabox}

\subsection{Private Capital, Real Estate \& Commodities (Secret Sauce pp. 167--172)}
\begin{formulabox}[Private Equity, Cap Rates \& Commodity Returns]
\begin{itemize}
    \item \textbf{Private Equity Strategies:}
    \begin{itemize}
        \item \textbf{Leveraged Buyout (LBO):} Mature firms with predictable cash flows; uses high financial leverage (60--80\% debt).
        \item \textbf{Venture Capital (VC):} Early-stage startup firms; high uncertainty, funded via convertible equity; J-curve return profile.
    \end{itemize}
    \item \textbf{Real Estate Valuation Formulas:}
    \begin{align*}
    \text{Capitalization Rate (Cap Rate)} &= \frac{\text{Net Operating Income (NOI)}}{\text{Property Value}} \\
    \text{Property Value} &= \frac{\text{NOI}}{\text{Cap Rate}}
    \end{align*}
    \item \textbf{Commodity Futures Returns:}
    $$\text{Total Commodity Return} = \text{Collateral Yield} + \text{Roll Yield} + \text{Spot Price Return}$$
    \begin{itemize}
        \item \textbf{Contango:} Futures Price $>$ Spot Price ($F > S$) $\implies$ Negative roll yield when rolling expiring contracts.
        \item \textbf{Backwardation:} Futures Price $<$ Spot Price ($F < S$) $\implies$ Positive roll yield (occurs when convenience yield is high).
    \end{itemize}
\end{itemize}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 10: PORTFOLIO MANAGEMENT
% =========================================================================
\section{Portfolio Management}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 8--11\% (15 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 177--199 $\bullet$ \textbf{Bank Qs:} 352

\subsection{Portfolio Mathematics, CAL, CML \& SML (Secret Sauce pp. 178--188)}
\begin{formulabox}[Risk, Return, Beta \& CAPM]
\begin{align*}
\text{Portfolio Expected Return:} \quad E(R_p) &= w_1 E(R_1) + w_2 E(R_2) \\
\text{Two-Asset Portfolio Variance:} \quad \sigma_p^2 &= w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \text{Cov}(1,2) = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \rho_{1,2} \sigma_1 \sigma_2 \\
\text{Capital Allocation Line (CAL):} \quad E(R_p) &= R_f + \left(\frac{E(R_i) - R_f}{\sigma_i}\right) \sigma_p \quad (\text{Slope} = \text{Sharpe Ratio}) \\
\text{Capital Market Line (CML):} \quad E(R_p) &= R_f + \left(\frac{E(R_M) - R_f}{\sigma_M}\right) \sigma_p \quad (\text{Total Risk } \sigma_p) \\
\text{Systematic Risk Beta:} \quad \beta_i &= \frac{\text{Cov}(i, M)}{\sigma_M^2} = \rho_{i,M} \frac{\sigma_i}{\sigma_M} \\
\textbf{Capital Asset Pricing Model (CAPM / SML):} \quad E(R_i) &= R_f + \beta_i [E(R_M) - R_f]
\end{align*}
\begin{itemize}
    \item \textbf{CML vs. SML Distinction:} CML measures total risk ($\sigma$) and applies \textit{only to efficient portfolios}. SML measures systematic risk ($\beta$) and applies to \textit{any asset or portfolio} (efficient or inefficient).
    \item \textbf{Undervalued vs. Overvalued Assets:}
    \begin{itemize}
        \item If Estimated Return $>$ Required Return (from CAPM) $\implies$ Plot is \textbf{above SML} $\implies$ \textbf{Undervalued} (Attractive Buy).
        \item If Estimated Return $<$ Required Return (from CAPM) $\implies$ Plot is \textbf{below SML} $\implies$ \textbf{Overvalued} (Sell).
    \end{itemize}
\end{itemize}
\end{formulabox}

\subsection{Performance Attribution Measures (Secret Sauce pp. 188--189)}
\begin{formulabox}[Risk-Adjusted Return Metrics]
\begin{align*}
\text{Sharpe Ratio} &= \frac{R_p - R_f}{\sigma_p} \quad (\text{Evaluates Total Risk; best for non-diversified portfolios}) \\
\text{Treynor Ratio} &= \frac{R_p - R_f}{\beta_p} \quad (\text{Evaluates Systematic Risk; best for well-diversified portfolios}) \\
M^2 \text{ (M-Squared)} &= (R_p - R_f)\frac{\sigma_M}{\sigma_p} - (R_M - R_f) \quad (\text{Measures percentage return differential vs market}) \\
\text{Jensen's Alpha } (\alpha) &= R_p - [R_f + \beta_p (R_M - R_f)] \quad (\text{Excess return generated above CAPM benchmark})
\end{align*}
\end{formulabox}

\subsection{Behavioral Biases \& IPS Construction (Secret Sauce pp. 192--196)}
\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{lXX}
\toprule
\rowcolor{HeaderBg}
\textbf{Bias Classification} & \textbf{Specific Biases} & \textbf{Core Definition / Action} \\
\midrule
\rowcolor{slate!40}
\textbf{Cognitive Errors} & Conservatism & Holding onto initial beliefs; failing to incorporate new data adequately. \\
(Information Processing & Confirmation & Seeking only info that confirms prior views; ignoring contrary evidence. \\
\rowcolor{slate!40}
or Belief Perseverance; & Representativeness & Overweighting recent small samples; classifying by surface similarities. \\
can be moderated & Anchoring \& Adjustment & Fixating on initial target numbers (e.g., purchase price) when revising. \\
\rowcolor{slate!40}
through education) & Mental Accounting & Treating different dollar pools separately rather than total portfolio. \\
 & Availability & Overestimating probability of easily recalled or vivid events. \\
\midrule
\rowcolor{slate!40}
\textbf{Emotional Biases} & Loss Aversion & Feeling pain of losses $\approx 2\times$ more than pleasure of equal gains (leads to selling winners and holding losers). \\
(Rooted in spontaneous & Overconfidence & Overestimating knowledge/accuracy; excessive trading, under-diversification. \\
\rowcolor{slate!40}
feelings; must be adapted & Self-Control & Favoring short-term consumption over long-term savings goals. \\
to rather than corrected) & Status Quo & Doing nothing due to inertia; sticking to default investment options. \\
\rowcolor{slate!40}
 & Endowment & Valuing an asset higher simply because one owns it. \\
 & Regret Aversion & Avoiding taking action for fear of making an error (herding behavior). \\
\bottomrule
\end{tabularx}
\end{table}

\begin{formulabox}[IPS Components: RRTTLLU Constraints]
\begin{itemize}
    \item \textbf{Risk Objective:} Willingness (psychological attitude) vs. Ability (financial capacity, time horizon, wealth). If willingness and ability conflict, \textbf{ability takes precedence}.
    \item \textbf{Return Objective:} Capital preservation, capital appreciation, current income, or total return.
    \item \textbf{Five Constraints (TTLLU):}
    \begin{itemize}
        \item \textbf{Time Horizon:} Multi-stage or single stage; longer horizons allow higher risk capacity.
        \item \textbf{Taxes:} Tax-exempt, tax-deferred, or taxable accounts.
        \item \textbf{Liquidity Needs:} Anticipated cash outlays, emergency reserves, distributions.
        \item \textbf{Legal \& Regulatory:} Trust laws, ERISA, insider trading restrictions.
        \item \textbf{Unique Circumstances:} ESG mandates, faith-based restrictions, concentrated employer stock holdings.
    \end{itemize}
\end{itemize}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 11: TI BA II PLUS CALCULATOR SHORTCUTS & EXAM STRATEGY
% =========================================================================
\section{TI BA II Plus Keystrokes \& Exam Day Speed Shortcuts}
\textbf{Reference:} Essential Exam Strategies (Schweser Secret Sauce pp. 209--220)

\subsection{Essential Calculator Configuration Settings}
\begin{tipbox}[Initial Setup Before the Exam]
\begin{itemize}
    \item \textbf{Set 9 Decimal Places:} \texttt{[2nd] [FORMAT] 9 [ENTER]} (displays full floating point precision).
    \item \textbf{Set AOS (Algebraic Operating System):} \texttt{[2nd] [FORMAT] [$\downarrow$] [$\downarrow$] [$\downarrow$] [$\downarrow$]} (until ``Chn'' appears) $\to$ \texttt{[2nd] [SET] [ENTER]} (changes from Chain logic to algebraic operator precedence).
    \item \textbf{Ensure P/Y = 1:} \texttt{[2nd] [P/Y] 1 [ENTER] [2nd] [QUIT]} (prevents monthly payment miscalculations).
\end{itemize}
\end{tipbox}

\subsection{Master Keystroke Sequences}
\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{lXX}
\toprule
\rowcolor{HeaderBg}
\textbf{Operation} & \textbf{Key Sequence} & \textbf{Notes \& Pitfalls} \\
\midrule
\rowcolor{slate!40}
\textbf{Clear TVM Register} & \texttt{[2nd] [CLR TVM]} & Always clear TVM register before starting any new TVM problem! \\
\textbf{Bond Pricing} & \texttt{N = periods}, \texttt{I/Y = yield/period}, \texttt{PMT = cpn}, \texttt{FV = par}, \texttt{[CPT] [PV]} & PV will display negative (cash outflow); change sign for clean price. \\
\rowcolor{slate!40}
\textbf{Uneven Cash Flows (NPV)} & \texttt{[CF] [2nd] [CLR WORK]}, enter \texttt{CF0}, \texttt{C01}, \texttt{F01}, etc. $\to$ \texttt{[NPV]} enter \texttt{I} $\to$ \texttt{[$\downarrow$]} \texttt{[CPT]} & \texttt{CF0} must be negative for initial outlay. \\
\textbf{Internal Rate of Return} & From \texttt{[CF]} menu $\to$ \texttt{[IRR]} $\to$ \texttt{[CPT]} & Calculator iterates to find discount rate where NPV $= 0$. \\
\rowcolor{slate!40}
\textbf{EAR from Nominal Rate} & \texttt{[2nd] [ICONV]}, \texttt{NOM = rate} \texttt{[ENTER]} $\to$ \texttt{[$\uparrow$]} \texttt{C/Y = periods} \texttt{[ENTER]} $\to$ \texttt{[$\uparrow$]} \texttt{[CPT]} & Converts annual nominal rate with $m$ compounding into EAR. \\
\textbf{Sample Mean \& Std Dev} & \texttt{[2nd] [DATA] [2nd] [CLR WORK]}, enter $X_1, X_2 \dots \to$ \texttt{[2nd] [STAT]} $\to$ read $\bar{x}, s_x, \sigma_x$ & Read $s_x$ for sample standard deviation (denominator $n-1$). \\
\rowcolor{slate!40}
\textbf{Depreciation Schedule} & \texttt{[2nd] [DEPR]}, select SL, DB $\to$ enter \texttt{LIF}, \texttt{CST}, \texttt{SAL} $\to$ compute year-by-year & Displays annual depreciation expense and ending book value. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Exam-Day Time Management Rules}
\begin{itemize}
    \item \textbf{Pacing Standard:} 90 questions in 135 minutes $= 1.5$ minutes (90 seconds) per question.
    \item \textbf{First Pass (1--60 min):} Answer all high-confidence questions immediately. If a calculation takes longer than 60 seconds to set up, choose a logical estimate, mark the question for review, and move forward immediately.
    \item \textbf{Second Pass (61--115 min):} Return to marked questions and complete more complex multi-step computations (e.g., diluted EPS, multi-stage DDM, cash flow reconciliations).
    \item \textbf{Final Review (116--135 min):} Verify that every single question has an answer recorded (there is \textbf{no penalty for guessing} on the CFA exam; never leave any question blank).
\end{itemize}

\end{document}
"""

with open("CFA_Level_1_Secret_Sauce_HighYield_Formula_Sheet.tex", "w", encoding="utf-8") as f:
    f.write(latex_content)

print("Generated enhanced CFA_Level_1_Secret_Sauce_HighYield_Formula_Sheet.tex successfully!")
