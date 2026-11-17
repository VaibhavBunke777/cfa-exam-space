# -*- coding: utf-8 -*-
"""
Generates the publication-grade CFA Level 1 Comprehensive Master Revision Sheet.
Exhaustively includes TikZ graphs, comprehensive comparative tables, decision flowcharts,
and numerical question-solving algorithms across all 10 topics.
"""

import sys

latex_content = r"""\documentclass[10pt,a4paper,oneside]{article}
\usepackage[margin=1.3cm,top=1.8cm,bottom=1.8cm,footskip=0.9cm]{geometry}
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
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning,shapes.geometric,calc,decorations.pathreplacing}
\usepackage[colorlinks=true,linkcolor=MidnightBlue,urlcolor=NavyBlue,citecolor=MidnightBlue]{hyperref}

% Page styling
\pagestyle{fancy}
\fancyhf{}
\rhead{\footnotesize\textcolor{darkgray}{\textbf{CFA Level I Comprehensive Master Revision Sheet} $\bullet$ Graphs, Tables \& Formulas}}
\lhead{\footnotesize\textcolor{darkgray}{Based on 2,810 Exam Questions \& Schweser Secret Sauce}}
\cfoot{\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}

% Section styling
\titleformat{\section}{\Large\bfseries\color{MidnightBlue}}{{\thesection}}{1em}{}[\titlerule]
\titleformat{\subsection}{\large\bfseries\color{NavyBlue}}{{\thesubsection}}{0.8em}{}
\titleformat{\subsubsection}{\normalsize\bfseries\color{RoyalBlue}}{{\thesubsubsection}}{0.6em}{}
\titlespacing*{\section}{0pt}{14pt}{7pt}
\titlespacing*{\subsection}{0pt}{10pt}{5pt}
\titlespacing*{\subsubsection}{0pt}{7pt}{3pt}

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
\definecolor{GraphBg}{RGB}{250, 252, 255}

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

\newtcolorbox{graphbox}[1][]{
    enhanced,
    breakable,
    colback=GraphBg,
    colframe=RoyalBlue!60,
    boxrule=0.8pt,
    arc=3pt,
    left=6pt, right=6pt, top=5pt, bottom=5pt,
    title=\textbf{\color{NavyBlue}{Key Visual / Graph: #1}},
    coltitle=NavyBlue,
    attach boxed title to top left={yshift=-2mm, xshift=3mm},
    boxed title style={colback=GraphBg, colframe=RoyalBlue!60, boxrule=0.6pt, arc=2pt}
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

\newtcolorbox{stepbox}[1][]{
    enhanced,
    breakable,
    colback=TipBg,
    colframe=TipBorder,
    boxrule=0.8pt,
    arc=3pt,
    left=7pt, right=7pt, top=5pt, bottom=5pt,
    title=\textbf{\color{ForestGreen}{Step-by-Step Solving Algorithm: #1}},
    coltitle=ForestGreen,
    attach boxed title to top left={yshift=-2mm, xshift=3mm},
    boxed title style={colback=TipBg, colframe=TipBorder, boxrule=0.6pt, arc=2pt}
}

\setlist[itemize]{noitemsep, topsep=2pt, leftmargin=1.2em}
\setlist[enumerate]{noitemsep, topsep=2pt, leftmargin=1.2em}

\begin{document}

% Title Banner
\begin{center}
    {\huge\textbf{\color{NavyBlue}{CFA LEVEL I: COMPREHENSIVE MASTER REVISION COMPENDIUM}}}\\[4pt]
    {\Large\textbf{\color{MidnightBlue}{Exhaustive Theory, TikZ Graphs, Master Comparative Tables \& Solving Algorithms}}}\\[5pt]
    {\normalsize\textbf{Directly Cross-Referenced with Schweser Secret Sauce 2025 \& Synthesized from 2,810 Exam Space Questions}}\\[3pt]
    {\footnotesize\textcolor{gray}{Integrated with CFA Exam Space Simulator $\bullet$ Verified against 2025/2026 CFA Institute Curriculum Standards}}
\end{center}

\vspace{-4pt}
\hrule height 1.2pt
\vspace{6pt}

% Executive Dashboard Table
\section*{Curriculum Structure \& Question Bank Empirical Matrix}
\addcontentsline{toc}{section}{Curriculum Structure \& Question Bank Matrix}

The matrix below benchmarks all 10 curriculum topics against Schweser Secret Sauce page allocations, official 2025/2026 exam weights, session splits, question bank occurrence, and their primary high-yield core tested focus areas.

\vspace{3pt}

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

\subsection{Code of Ethics \& Decision-Making Framework (Secret Sauce p. 202)}
Six core ethical tenets: (1) Act with integrity, competence, diligence, respect, and in an ethical manner; (2) Place integrity of profession and client interests above personal interests; (3) Use reasonable care and independent professional judgment; (4) Practice and encourage others to practice professionally and ethically; (5) Promote integrity and viability of global capital markets; (6) Maintain and improve professional competence.

\begin{graphbox}[Ethical Decision-Making Framework]
\centering
\begin{tikzpicture}[
    node distance=1.4cm,
    box/.style={rectangle, draw=NavyBlue, fill=FormulaBg, rounded corners=3pt, text width=3.8cm, align=center, font=\small\bfseries, minimum height=0.9cm},
    arr/.style={-Latex, thick, NavyBlue}
]
    \node[box] (id) {1. Identify:\\Facts, Stakeholders, Ethical Principles, Conflicts};
    \node[box, right=1.2cm of id] (con) {2. Consider:\\Alternative Actions, Situational Influences, Guidance};
    \node[box, below=1.0cm of con] (act) {3. Decide \& Act:\\Select Best Ethical Alternative \& Implement};
    \node[box, below=1.0cm of id] (ref) {4. Reflect:\\Evaluate Outcome, Learn from Unintended Consequences};

    \draw[arr] (id) -- (con);
    \draw[arr] (con) -- (act);
    \draw[arr] (act) -- (ref);
    \draw[arr] (ref) -- (id);
\end{tikzpicture}
\end{graphbox}

\subsection{Mosaic Theory vs. Illegal Insider Trading (Secret Sauce p. 204)}

\begin{graphbox}[Mosaic Theory Decision Matrix Diagram]
\centering
\begin{tikzpicture}[
    node distance=1.2cm,
    block/.style={rectangle, draw=slate!80, fill=white, rounded corners=3pt, text width=4.5cm, align=center, font=\small},
    greenblock/.style={rectangle, draw=ForestGreen, fill=TipBg, rounded corners=3pt, text width=4.8cm, align=center, font=\small\bfseries},
    redblock/.style={rectangle, draw=BrickRed, fill=TrapBg, rounded corners=3pt, text width=4.8cm, align=center, font=\small\bfseries},
    arrow/.style={-Latex, thick, slate!70}
]
    \node[block] (source) {\textbf{Source Information}};
    \node[block, above right=0.5cm and 1.2cm of source] (pub) {\textbf{Public Information}\\(SEC filings, media, press releases)};
    \node[block, below right=0.5cm and 1.2cm of source] (nonpub) {\textbf{Nonpublic Information}\\(Not widely disseminated)};

    \node[greenblock, right=1.2cm of pub] (action1) {\textbf{PERMITTED TO TRADE}\\Standard Public Trading};
    \node[block, right=1.2cm of nonpub] (split) {Is it Material?};
    \node[redblock, above right=0.3cm and 1.2cm of split] (material) {\textbf{MATERIAL NONPUBLIC (MNPI)}\\VIOLATION! DO NOT TRADE!};
    \node[greenblock, below right=0.3cm and 1.2cm of split] (mosaic) {\textbf{NONMATERIAL NONPUBLIC}\\Combined with Public Info =\\MOSAIC THEORY (PERMITTED!)};

    \draw[arrow] (source) |- (pub);
    \draw[arrow] (source) |- (nonpub);
    \draw[arrow] (pub) -- (action1);
    \draw[arrow] (nonpub) -- (split);
    \draw[arrow] (split) |- (material);
    \draw[arrow] (split) |- (mosaic);
\end{tikzpicture}
\end{graphbox}

\subsection{Complete Standards I--VII Master Action Matrix}

\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{p{3.2cm} X X}
\toprule
\rowcolor{HeaderBg}
\textbf{Standard} & \textbf{Common Trigger Situation} & \textbf{Permitted Action vs. Violation / Action Required} \\
\midrule
\rowcolor{slate!40}
\textbf{I(A) Knowledge of Law} & Local law conflicts with CFA Institute Standards. Client engages in illegal activities. & Comply with the \textbf{stricter law or rule}. Dissociate immediately from ongoing violations; report to supervisor in writing. \\
\textbf{I(B) Independence} & Issuer offers lavish trip/charter flight. Client offers gift for outstanding past return. & Commercial travel required; modest client gift acceptable if disclosed to employer. Client gift for future return requires \textbf{prior written consent}. \\
\rowcolor{slate!40}
\textbf{I(C) Misrepresentation} & Analyst uses third-party quantitative models without attribution, or guarantees returns. & Attribution strictly required for proprietary models/charts. Factual public stats (Fed/BLS) do not require quotes. Never guarantee returns. \\
\textbf{I(D) Misconduct} & Personal bankruptcy vs dishonesty/fraud. & Personal bankruptcy is NOT a violation unless fraud is involved. Acts of fraud or theft violate I(D). \\
\rowcolor{slate!40}
\textbf{II(A) Material Nonpublic Information} & Analyst learns of unannounced merger; or analyst reconstructs earnings from suppliers. & Trading on tender offer/earnings leak is illegal (MNPI). Trading on pieced-together nonmaterial bits is \textbf{Mosaic Theory} (Allowed!). \\
\textbf{II(B) Market Manipulation} & Trading to secure artificial volume (wash trades) or disseminating false rumors. & Strictly prohibited. Trading algorithms designed solely to distort prices or liquidity violate II(B). \\
\rowcolor{slate!40}
\textbf{III(A) Loyalty, Prudence} & Broker offers soft dollars (commissions) for office furniture or administrative trips. & Soft dollars belong to \textbf{client}; can ONLY purchase research directly aiding client investment decisions. \\
\textbf{III(B) Fair Dealing} & New hot IPO allocation; family member accounts that are regular fee-paying clients. & Allocate pro-rata to all suitable clients. Family accounts paying regular fees must be treated \textbf{identically} to other clients. \\
\rowcolor{slate!40}
\textbf{III(C) Suitability} & Client requests unsolicited trade that violates current IPS. & Immaterial: execute with client warning. Material: update IPS, require execution-only account, or decline trade. \\
\textbf{III(D) Performance} & Firm presents only top 3 performing portfolios. & Cherry-picking violates III(D). Must present fair, complete, and balanced track record (GIPS recommended). \\
\rowcolor{slate!40}
\textbf{III(E) Confidentiality} & Regulator requests records vs prospective client requests portfolio data. & Disclosure allowed if required by law/regulator. Prospective clients cannot see other clients' confidential data. \\
\textbf{IV(A) Loyalty to Employer} & Analyst planning to leave prepares business plan on weekend. & Preliminary planning on personal time is permitted. Cannot solicit clients or copy models before formal departure. \\
\rowcolor{slate!40}
\textbf{IV(B) Additional Comp.} & Client offers bonus for beating benchmark next year. & Requires \textbf{prior written permission} from all parties (employer and client) before accepting. \\
\textbf{IV(C) Supervisors} & Subordinate commits violation; supervisor has inadequate compliance system. & Supervisor liable unless reasonable preventive steps taken. If systems inadequate, decline supervisory role in writing. \\
\rowcolor{slate!40}
\textbf{V(A) Diligence \& Basis} & Analyst issues buy rating based solely on CEO interview without independent financial review. & Violates V(A). Thorough, diligent, and independent analysis with documented support is required. \\
\textbf{V(C) Record Retention} & Regulatory requirement silent on record keeping. & CFA Institute recommends maintaining records for at least \textbf{7 years}. \\
\rowcolor{slate!40}
\textbf{VI(B) Priority of Trans.} & Personal account trades ahead of client orders. & \textbf{Order of Priority: Clients > Employer > Personal Accounts}. Front-running client trades is strictly banned. \\
\textbf{VII(B) Reference to CFA} & Resume states: ``John Doe is a CFA'' or ``Passed Level I in the top 1\%''. & Violations! Use CFA as an adjective: ``CFA charterholder''. No mention of pass percentiles or partial credentials. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{GIPS® Compliance \& Composite Rules (Secret Sauce pp. 206--207)}
\begin{itemize}
    \item \textbf{Firm-Wide Scope:} Compliance is claimed on a \textbf{firm-wide basis only}. No partial compliance, and no composite-level compliance statement allowed.
    \item \textbf{Composite Definition:} Must include \textbf{all actual, discretionary, fee-paying portfolios} managed to the same mandate.
    \item \textbf{Carve-Outs:} Can only be included in a composite if managed separately with its own dedicated cash balance.
    \item \textbf{Historical Period:} Minimum 5 years (or since inception if firm $<5$ years old), building annually to 10 years.
    \item \textbf{Verification:} Conducted by an independent 3rd party on the \textit{entire firm}, confirming compliance policies and procedures.
\end{itemize}

\newpage
% =========================================================================
% TOPIC 2: QUANTITATIVE METHODS
% =========================================================================
\section{Quantitative Methods}
\textbf{Session 1} $\bullet$ \textbf{Exam Weight:} 11--14\% (22 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 5--22 $\bullet$ \textbf{Bank Qs:} 287

\subsection{Distributions, Confidence Intervals \& Hypothesis Testing}

\begin{graphbox}[Standard Normal Distribution \& Confidence Intervals]
\centering
\begin{tikzpicture}[scale=0.95]
    % Axes
    \draw[thick,->] (-4.5,0) -- (4.5,0) node[right] {$Z$};
    \draw[thick,->] (0,0) -- (0,3.2) node[above] {$f(Z)$};

    % Bell curve
    \draw[very thick, NavyBlue, domain=-4:4, samples=100] plot (\x, {3.0*exp(-\x*\x/2)});

    % Fill 95% region (-1.96 to 1.96)
    \fill[NavyBlue!15, domain=-1.96:1.96, samples=60] (-1.96,0) -- plot (\x, {3.0*exp(-\x*\x/2)}) -- (1.96,0) -- cycle;

    % Critical value lines
    \draw[dashed, BrickRed, thick] (-1.96,0) -- (-1.96,0.44);
    \draw[dashed, BrickRed, thick] (1.96,0) -- (1.96,0.44);
    \draw[dashed, RoyalBlue] (-1.645,0) -- (-1.645,0.77);
    \draw[dashed, RoyalBlue] (1.645,0) -- (1.645,0.77);

    % Labels
    \node[below] at (0,0) {$0$ ($\mu$)};
    \node[below, text=RoyalBlue] at (1.645,-0.1) {\scriptsize $1.645$};
    \node[below, text=RoyalBlue] at (-1.645,-0.1) {\scriptsize $-1.645$};
    \node[below, text=BrickRed] at (2.2,-0.4) {\textbf{\scriptsize $+1.96$ ($95\%$)}};
    \node[below, text=BrickRed] at (-2.2,-0.4) {\textbf{\scriptsize $-1.96$ ($95\%$)}};

    \node at (0,1.2) {\textbf{\color{NavyBlue}{95\% Confidence Interval}}};
    \node[text=BrickRed] at (3.0,0.4) {\scriptsize Rejection ($2.5\%$)};
    \node[text=BrickRed] at (-3.0,0.4) {\scriptsize Rejection ($2.5\%$)};
\end{tikzpicture}
\end{graphbox}

\begin{graphbox}[Two-Tailed vs. One-Tailed Hypothesis Testing Rejection Regions]
\centering
\begin{tikzpicture}[scale=0.85]
    % Left: Two-tailed
    \begin{scope}[shift={(-4.5,0)}]
        \draw[thick,->] (-3,0) -- (3,0) node[right] {$t$};
        \draw[thick, NavyBlue, domain=-2.8:2.8, samples=50] plot (\x, {2.2*exp(-\x*\x/2)});
        \fill[BrickRed!30, domain=1.65:2.8, samples=20] (1.65,0) -- plot (\x, {2.2*exp(-\x*\x/2)}) -- (2.8,0) -- cycle;
        \fill[BrickRed!30, domain=-2.8:-1.65, samples=20] (-2.8,0) -- plot (\x, {2.2*exp(-\x*\x/2)}) -- (-1.65,0) -- cycle;
        \draw[thick, BrickRed] (1.65,0) -- (1.65,0.56);
        \draw[thick, BrickRed] (-1.65,0) -- (-1.65,0.56);
        \node[below] at (0,0) {$0$};
        \node[below, BrickRed] at (1.65,0) {\scriptsize $+t_{\text{crit}}$};
        \node[below, BrickRed] at (-1.65,0) {\scriptsize $-t_{\text{crit}}$};
        \node at (0,2.5) {\textbf{\small Two-Tailed ($H_a: \mu \neq \mu_0$)}};
        \node at (0,1.0) {\scriptsize Fail to Reject $H_0$};
        \node[BrickRed] at (2.3,0.3) {\tiny $\alpha/2$};
        \node[BrickRed] at (-2.3,0.3) {\tiny $\alpha/2$};
    \end{scope}

    % Right: One-tailed Upper
    \begin{scope}[shift={(4.5,0)}]
        \draw[thick,->] (-3,0) -- (3,0) node[right] {$t$};
        \draw[thick, NavyBlue, domain=-2.8:2.8, samples=50] plot (\x, {2.2*exp(-\x*\x/2)});
        \fill[BrickRed!30, domain=1.35:2.8, samples=20] (1.35,0) -- plot (\x, {2.2*exp(-\x*\x/2)}) -- (2.8,0) -- cycle;
        \draw[thick, BrickRed] (1.35,0) -- (1.35,0.88);
        \node[below] at (0,0) {$0$};
        \node[below, BrickRed] at (1.35,0) {\scriptsize $+t_{\text{crit}}$};
        \node at (0,2.5) {\textbf{\small One-Tailed Upper ($H_a: \mu > \mu_0$)}};
        \node at (-0.5,1.0) {\scriptsize Fail to Reject $H_0$};
        \node[BrickRed] at (2.0,0.3) {\tiny Rejection ($\alpha$)};
    \end{scope}
\end{tikzpicture}
\end{graphbox}

\subsection{Master Hypothesis Testing Decision Matrix}

\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{p{3.5cm} c p{3.2cm} p{2.8cm} X}
\toprule
\rowcolor{HeaderBg}
\textbf{Hypothesis Test} & \textbf{Sample Size / Distribution} & \textbf{Test Statistic Formula} & \textbf{Degrees of Freedom} & \textbf{Decision Rule} \\
\midrule
\rowcolor{slate!40}
\textbf{Mean with Known $\sigma$} & Normal or $n \ge 30$ & $z = \frac{\bar{X} - \mu_0}{\sigma / \sqrt{n}}$ & N/A ($z$-distribution) & Reject $H_0$ if $|z| > z_{\text{crit}}$ or $p < \alpha$. \\
\textbf{Mean with Unknown $\sigma$} & Normal or $n \ge 30$ & $t = \frac{\bar{X} - \mu_0}{s / \sqrt{n}}$ & $df = n - 1$ & Reject $H_0$ if $|t| > t_{\text{crit}}$ or $p < \alpha$. \\
\rowcolor{slate!40}
\textbf{Difference Between Two Means (Independent)} & Normal populations with equal variances & $t = \frac{(\bar{X}_1 - \bar{X}_2) - (\mu_1 - \mu_2)}{s_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}$ & $df = n_1 + n_2 - 2$ & Reject $H_0$ if $|t| > t_{\text{crit}}$. ($s_p^2$ is pooled variance). \\
\textbf{Mean of Differences (Paired Observations)} & Normal or $n \ge 30$ dependent pairs & $t = \frac{\bar{d} - \mu_{d0}}{s_d / \sqrt{n}}$ & $df = n - 1$ & Tests before-and-after effects on same sample. \\
\rowcolor{slate!40}
\textbf{Single Variance ($\sigma^2$)} & Normal population required & $\chi^2 = \frac{(n - 1)s^2}{\sigma_0^2}$ & $df = n - 1$ & Asymmetric; bounded at $0$. Reject if $\chi^2 > \chi^2_{\text{upper}}$ or $< \chi^2_{\text{lower}}$. \\
\textbf{Equality of Two Variances ($\sigma_1^2 = \sigma_2^2$)} & Independent normal populations & $F = \frac{s_1^2}{s_2^2}$ \quad ($s_1^2 \ge s_2^2$) & $df_1 = n_1 - 1$, \newline $df_2 = n_2 - 1$ & Put larger variance in numerator! Reject if $F > F_{\text{crit}}$. \\
\rowcolor{slate!40}
\textbf{Regression Slope ($b_1$)} & Classical regression assumptions & $t = \frac{b_1 - B_1}{s_{b1}}$ & $df = n - 2$ & Tests if $X$ has statistically significant linear impact on $Y$. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Simple Linear Regression: Model, Residuals \& ANOVA}

\begin{graphbox}[Simple Linear Regression Line with Residual Errors]
\centering
\begin{tikzpicture}[scale=0.9]
    \draw[thick,->] (0,0) -- (6.5,0) node[right] {$X$ (Independent Variable)};
    \draw[thick,->] (0,0) -- (0,4.5) node[above] {$Y$ (Dependent Variable)};

    % Fitted line: Y = 0.8 + 0.5 X
    \draw[very thick, NavyBlue] (0,0.8) -- (6,3.8) node[right] {$\hat{Y} = b_0 + b_1 X$};

    % Intercept
    \node[left, NavyBlue] at (0,0.8) {$b_0$};

    % Scatter points and residuals
    \coordinate (P1) at (1.5, 2.2);
    \coordinate (L1) at (1.5, 1.55);
    \filldraw[RoyalBlue] (P1) circle (2.5pt) node[above right] {$Y_1$};
    \draw[dashed, BrickRed, thick] (P1) -- (L1);
    \node[right, BrickRed] at (1.5,1.9) {\tiny $\epsilon_1 = Y_1 - \hat{Y}_1$};

    \coordinate (P2) at (3.5, 2.0);
    \coordinate (L2) at (3.5, 2.55);
    \filldraw[RoyalBlue] (P2) circle (2.5pt) node[below] {$Y_2$};
    \draw[dashed, BrickRed, thick] (P2) -- (L2);
    \node[left, BrickRed] at (3.5,2.2) {\tiny $\epsilon_2 = Y_2 - \hat{Y}_2$};

    \coordinate (P3) at (5.0, 3.8);
    \coordinate (L3) at (5.0, 3.3);
    \filldraw[RoyalBlue] (P3) circle (2.5pt) node[above] {$Y_3$};
    \draw[dashed, BrickRed, thick] (P3) -- (L3);
    \node[right, BrickRed] at (5.0,3.5) {\tiny $\epsilon_3$};

    \node at (3.5,4.2) {\textbf{\color{NavyBlue}{$TSS = RSS + SSE \implies R^2 = \frac{RSS}{TSS} = (r_{XY})^2$}}};
\end{tikzpicture}
\end{graphbox}

\begin{formulabox}[Core Regression Formulas \& ANOVA Relationships]
\begin{align*}
b_1 &= \frac{\text{Cov}(X,Y)}{\text{Var}(X)} = r_{XY} \frac{s_Y}{s_X}, \qquad b_0 = \bar{Y} - b_1 \bar{X} \\
\text{Total Sum of Squares (TSS):} \quad TSS &= \sum (Y_i - \bar{Y})^2 \quad (df = n - 1) \\
\text{Regression Sum of Squares (RSS):} \quad RSS &= \sum (\hat{Y}_i - \bar{Y})^2 \quad (df = 1 \text{ in simple regression}) \\
\text{Sum of Squared Errors (SSE):} \quad SSE &= \sum (Y_i - \hat{Y}_i)^2 \quad (df = n - 2) \\
R^2 &= \frac{RSS}{TSS} = 1 - \frac{SSE}{TSS}, \qquad s_e = \sqrt{\frac{SSE}{n - 2}} \quad (\text{Standard Error of Estimate}) \\
F\text{-statistic:} \quad F &= \frac{MSR}{MSE} = \frac{RSS / 1}{SSE / (n - 2)} = (t_{b1})^2 \quad \text{for simple linear regression!}
\end{align*}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 3: ECONOMICS
% =========================================================================
\section{Economics}
\textbf{Session 1} $\bullet$ \textbf{Exam Weight:} 6--9\% (11 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 23--38 $\bullet$ \textbf{Bank Qs:} 194

\subsection{Firm Cost Curves, Breakeven \& Shutdown Decisions (Secret Sauce pp. 23--25)}

\begin{graphbox}[Cost Curves: Marginal Cost, ATC, AVC, Breakeven and Shutdown Points]
\centering
\begin{tikzpicture}[scale=0.9]
    % Axes
    \draw[thick,->] (0,0) -- (7.5,0) node[right] {$Q$ (Output)};
    \draw[thick,->] (0,0) -- (0,5.0) node[above] {Price / Cost (\$)};

    % Curves
    % MC: parabola opening upwards
    \draw[very thick, BrickRed] (1.0,1.2) .. controls (2.0,0.5) and (3.5,0.8) .. (6.5,4.8) node[right] {\textbf{MC}};

    % ATC: U-shape
    \draw[very thick, NavyBlue] (1.2,4.5) .. controls (2.5,2.2) and (4.5,2.2) .. (6.5,3.6) node[right] {\textbf{ATC}};

    % AVC: U-shape below ATC
    \draw[very thick, ForestGreen] (1.2,3.0) .. controls (2.2,1.3) and (4.0,1.4) .. (6.5,2.7) node[right] {\textbf{AVC}};

    % Minimum points
    % Min ATC at (4.0, 2.25)
    \coordinate (BE) at (4.0, 2.25);
    \draw[dashed, NavyBlue] (0,2.25) node[left] {$P_{\text{BE}}$} -- (BE) -- (4.0,0) node[below] {$Q_{\text{BE}}$};
    \filldraw[NavyBlue] (BE) circle (2.5pt) node[above right] {\textbf{Breakeven ($P = ATC$)}};

    % Min AVC at (3.0, 1.35)
    \coordinate (SD) at (3.0, 1.35);
    \draw[dashed, ForestGreen] (0,1.35) node[left] {$P_{\text{SD}}$} -- (SD) -- (3.0,0) node[below] {$Q_{\text{SD}}$};
    \filldraw[ForestGreen] (SD) circle (2.5pt) node[below right] {\textbf{Shutdown ($P = AVC$)}};

    % Annotations
    \node[text=NavyBlue] at (5.5,1.8) {\scriptsize Economic Profit $>0$ if $P > ATC$};
    \node[text=ForestGreen] at (5.5,1.0) {\scriptsize Operate in SR if $AVC \le P < ATC$};
    \node[text=BrickRed] at (5.5,0.4) {\scriptsize \textbf{SHUT DOWN} immediately if $P < AVC$};
\end{tikzpicture}
\end{graphbox}

\begin{graphbox}[Linear Demand Curve Elasticity vs. Total Revenue Curve]
\centering
\begin{tikzpicture}[scale=0.85]
    % Upper Graph: Demand Curve
    \begin{scope}[shift={(0,3.2)}]
        \draw[thick,->] (0,0) -- (6.5,0) node[right] {$Q$};
        \draw[thick,->] (0,0) -- (0,3.5) node[above] {$P$};
        \draw[very thick, NavyBlue] (0,3.0) -- (6.0,0) node[right] {$D$};

        \coordinate (Mid) at (3.0, 1.5);
        \filldraw[RoyalBlue] (Mid) circle (2pt) node[above right] {$|\epsilon_p| = 1$ (Unit Elastic)};
        \node[text=NavyBlue] at (1.5, 2.5) {\textbf{Elastic ($|\epsilon_p| > 1$)}};
        \node[text=NavyBlue] at (4.5, 0.8) {\textbf{Inelastic ($|\epsilon_p| < 1$)}};
    \end{scope}

    % Lower Graph: Total Revenue Curve
    \begin{scope}[shift={(0,0)}]
        \draw[thick,->] (0,0) -- (6.5,0) node[right] {$Q$};
        \draw[thick,->] (0,0) -- (0,2.6) node[above] {$TR$};
        \draw[very thick, ForestGreen, domain=0:6, samples=50] plot (\x, {2.4 - 0.266*(\x - 3.0)*(\x - 3.0)});

        \draw[dashed, RoyalBlue] (3.0,0) -- (3.0,2.4) -- (0,2.4) node[left] {$TR_{\max}$};
        \filldraw[ForestGreen] (3.0,2.4) circle (2pt) node[above] {Max TR at $|\epsilon_p|=1$};
        \node[below] at (3.0,0) {$Q^*$};
    \end{scope}
\end{tikzpicture}
\end{graphbox}

\subsection{Master 4 Market Structures Comparative Matrix}

\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{lcccc}
\toprule
\rowcolor{HeaderBg}
\textbf{Economic Dimension} & \textbf{Perfect Competition} & \textbf{Monopolistic Comp.} & \textbf{Oligopoly} & \textbf{Monopoly} \\
\midrule
\rowcolor{slate!40}
\textbf{Number of Sellers} & Infinite / Very Many & Many & Few & Single Seller \\
\textbf{Product Type} & Homogeneous / Identical & Differentiated & Identical or Differentiated & Unique (No close subs) \\
\rowcolor{slate!40}
\textbf{Barriers to Entry} & Very Low / None & Low & High & Very High to Blocked \\
\textbf{Pricing Power} & None (Price Taker, $P=MR$) & Some (Price Searcher, $P>MR$) & Significant (Interdependent) & Substantial (Price Maker) \\
\rowcolor{slate!40}
\textbf{Demand Curve Faced} & Perfectly Elastic (Horizontal) & Downward Sloping (Elastic) & Downward Sloping (Kinked) & Downward Sloping (Market) \\
\textbf{Profit Maximization} & $MR = MC = P$ & $MR = MC$ & $MR = MC$ & $MR = MC$ \\
\rowcolor{slate!40}
\textbf{Short-Run Profit} & Positive, Zero, or Loss & Positive, Zero, or Loss & Positive, Zero, or Loss & Positive, Zero, or Loss \\
\textbf{Long-Run Profit} & \textbf{Zero} (Normal Profit, $P=ATC$) & \textbf{Zero} ($P=ATC$, excess capacity) & \textbf{Positive Possible} & \textbf{Positive} ($P > ATC$) \\
\rowcolor{slate!40}
\textbf{Efficiency} & Allocative \& Productive & Inefficient (Excess capacity) & Inefficient (Deadweight loss) & Inefficient (Deadweight loss) \\
\textbf{Key Models / Traps} & $P = MC$ in long run & Brand advertising expenditure & Kinked Demand / Cournot / Nash & Price discrimination (1st/2nd/3rd) \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Aggregate Demand \& Aggregate Supply (AD-AS) Equilibrium}

\begin{graphbox}[AD-AS Model: Recessionary Gap vs. Stagflation]
\centering
\begin{tikzpicture}[scale=0.9]
    % Axes
    \draw[thick,->] (0,0) -- (6.5,0) node[right] {Real GDP ($Y$)};
    \draw[thick,->] (0,0) -- (0,4.5) node[above] {Price Level ($P$)};

    % LRAS vertical at potential GDP
    \draw[very thick, NavyBlue] (3.5,0) node[below] {$Y_{\text{potential}}$} -- (3.5,4.2) node[above] {\textbf{LRAS}};

    % AD curve
    \draw[very thick, RoyalBlue] (1.0,4.0) -- (5.5,0.6) node[right] {\textbf{AD}};

    % SRAS normal
    \draw[very thick, ForestGreen] (1.0,0.8) -- (5.5,3.8) node[right] {\textbf{SRAS}$_0$};

    % Equilibrium point
    \coordinate (EQ) at (3.5, 2.3);
    \filldraw[black] (EQ) circle (2.5pt) node[above right] {$E_0$};

    % SRAS shift left (Stagflation)
    \draw[dashed, thick, BrickRed] (0.5,1.5) -- (5.0,4.5) node[above] {\textbf{SRAS}$_1$ (Supply Shock)};
    \coordinate (Stag) at (2.6, 2.9);
    \filldraw[BrickRed] (Stag) circle (2.5pt) node[left] {Stagflation ($P \uparrow, Y \downarrow$)};
\end{tikzpicture}
\end{graphbox}

\newpage
% =========================================================================
% TOPIC 4: FINANCIAL STATEMENT ANALYSIS (FSA)
% =========================================================================
\section{Financial Statement Analysis (FSA)}
\textbf{Session 1} $\bullet$ \textbf{Exam Weight:} 11--14\% (22 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 53--87 $\bullet$ \textbf{Bank Qs:} 442

\subsection{IFRS vs. US GAAP Master Comparison Matrix}

\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{p{3.8cm} X X}
\toprule
\rowcolor{HeaderBg}
\textbf{Accounting Topic} & \textbf{IFRS} & \textbf{US GAAP} \\
\midrule
\rowcolor{slate!40}
\textbf{Inventory Cost Flow} & FIFO and Weighted Average permitted. \textbf{LIFO is strictly prohibited!} & FIFO, Weighted Average, and \textbf{LIFO permitted}. \\
\textbf{Inventory Valuation} & Lower of Cost or Net Realizable Value (NRV). \textbf{Reversals allowed} up to original cost. & Lower of Cost or NRV (FIFO/Avg). Lower of Cost or Market (LIFO). \textbf{Reversals prohibited!} \\
\rowcolor{slate!40}
\textbf{Interest Received / Paid} & Interest Received: CFO or CFI. \newline Interest Paid: CFO or CFF. & Interest Received: \textbf{Operating (CFO)}. \newline Interest Paid: \textbf{Operating (CFO)}. \\
\textbf{Dividends Received / Paid} & Dividends Received: CFO or CFI. \newline Dividends Paid: CFO or CFF. & Dividends Received: \textbf{Operating (CFO)}. \newline Dividends Paid: \textbf{Financing (CFF)}. \\
\rowcolor{slate!40}
\textbf{Taxes Paid} & Operating (CFO) unless specifically identified with CFI or CFF. & Always \textbf{Operating (CFO)}. \\
\textbf{Long-Lived Asset Impairment} & \textbf{One-Step Test:} Carrying Value vs Recoverable Amount ($\max[\text{NRV}, \text{Value in Use}]$). Reversals allowed (not goodwill). & \textbf{Two-Step Test:} 1) Recoverability test (undiscounted CFs); 2) Impairment loss = Carrying value $-$ Fair value. \textbf{Reversals prohibited!} \\
\rowcolor{slate!40}
\textbf{Revaluation Model (PP\&E)} & Permitted (revalue to fair value; gain to OCI/Surplus, loss to I/S). & \textbf{Prohibited} (historical cost model only). \\
\textbf{R\&D Costs} & Research is expensed; \textbf{Development is capitalized} once technical feasibility is proven. & \textbf{Both Research and Development are expensed} as incurred (except software for sale). \\
\rowcolor{slate!40}
\textbf{Lessee Lease Accounting (IFRS 16 / ASC 842)} & \textbf{Single Model:} All leases capitalized as Finance Leases $\implies$ front-loaded expense (Depreciation + Interest). & \textbf{Dual Model:} Finance Leases (front-loaded) OR Operating Leases (single straight-line lease expense in CFO). \\
\textbf{DTA Valuation Allowance} & DTA recognized only if probable future tax benefit exists (no valuation allowance account). & Separate contra-asset \textbf{Valuation Allowance} used if $>50\%$ chance benefit not realized. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Step-by-Step Diluted EPS Algorithm with Anti-Dilution Checks}

\begin{stepbox}[Computing Basic \& Diluted EPS]
\begin{enumerate}
    \item \textbf{Calculate Basic EPS:}
    $$\text{Basic EPS} = \frac{\text{Net Income} - \text{Preferred Dividends (Declared or Cumulative)}}{\text{Weighted Average Number of Common Shares (WANOS)}}$$
    \item \textbf{Check Stock Options \& Warrants (Treasury Stock Method):}
    \begin{itemize}
        \item Dilutive \textit{only} if Average Market Price $\bar{P} > \text{Exercise Price } X$.
        \item Incremental Shares $= N \times \left(1 - \frac{X}{\bar{P}}\right)$. Add directly to denominator; no change to numerator.
    \end{itemize}
    \item \textbf{Check Convertible Preferred Stock:}
    \begin{itemize}
        \item Per-share impact $= \frac{\text{Preferred Dividend}}{\text{New Common Shares from Conversion}}$.
        \item If per-share impact $<$ Basic EPS $\implies$ \textbf{Dilutive} (Add dividend to numerator, add shares to denominator).
        \item If per-share impact $>$ Basic EPS $\implies$ \textbf{Anti-dilutive} (EXCLUDE!).
    \end{itemize}
    \item \textbf{Check Convertible Debt / Bonds (If-Converted Method):}
    \begin{itemize}
        \item Per-share impact $= \frac{\text{After-Tax Interest Saved}}{\text{New Common Shares from Conversion}} = \frac{\text{Pre-Tax Interest} \times (1 - t)}{\text{Shares Added}}$.
        \item If per-share impact $<$ Basic EPS $\implies$ \textbf{Dilutive} (Add after-tax interest to numerator, add shares to denominator).
        \item If per-share impact $>$ Basic EPS $\implies$ \textbf{Anti-dilutive} (EXCLUDE!).
    \end{itemize}
    \item \textbf{Final Check:} Diluted EPS must be $\le$ Basic EPS.
\end{enumerate}
\end{stepbox}

\subsection{LIFO to FIFO Conversion Algorithms \& Adjustments}

\begin{stepbox}[LIFO to FIFO Conversion Adjustments]
\begin{enumerate}
    \item $\text{Ending Inventory}_{\text{FIFO}} = \text{Ending Inventory}_{\text{LIFO}} + \text{LIFO Reserve}$
    \item $\text{COGS}_{\text{FIFO}} = \text{COGS}_{\text{LIFO}} - \Delta \text{LIFO Reserve} \quad (\Delta \text{Reserve} = \text{Reserve}_{\text{Ending}} - \text{Reserve}_{\text{Beginning}})$
    \item $\text{Net Income}_{\text{FIFO}} = \text{Net Income}_{\text{LIFO}} + \left[\Delta \text{LIFO Reserve} \times (1 - t)\right]$
    \item $\text{Retained Earnings}_{\text{FIFO}} = \text{Retained Earnings}_{\text{LIFO}} + \left[\text{LIFO Reserve} \times (1 - t)\right]$
    \item $\text{Cash Flow Effect:} \quad \text{Cumulative Tax Savings under LIFO} = \text{LIFO Reserve} \times t$.
\end{enumerate}
\end{stepbox}

\newpage
% =========================================================================
% TOPIC 5: CORPORATE ISSUERS
% =========================================================================
\section{Corporate Issuers (Corporate Finance)}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 6--9\% (13 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 39--52 $\bullet$ \textbf{Bank Qs:} 112

\subsection{Cash Conversion Cycle \& Capital Allocation Visuals}

\begin{graphbox}[Cash Conversion Cycle (CCC) Timeline]
\centering
\begin{tikzpicture}[scale=0.9]
    % Timeline base
    \draw[thick,->] (0,0) -- (10.5,0) node[right] {Days};

    % Events
    \coordinate (InvIn) at (1.0, 0);
    \coordinate (Pay) at (3.5, 0);
    \coordinate (Sale) at (6.5, 0);
    \coordinate (CashIn) at (9.5, 0);

    \filldraw (InvIn) circle (2.5pt) node[below] {\small Inventory In};
    \filldraw (Pay) circle (2.5pt) node[below] {\small Pay Cash (DPO)};
    \filldraw (Sale) circle (2.5pt) node[below] {\small Sell Goods};
    \filldraw (CashIn) circle (2.5pt) node[below] {\small Cash Collected};

    % Bars
    % Operating Cycle: from InvIn to CashIn (1.0 to 9.5)
    \draw[decorate, decoration={brace, amplitude=6pt, raise=4pt}, thick, NavyBlue] (InvIn) -- (CashIn) node[midway, above=12pt] {\textbf{Operating Cycle = DIO + DSO}};

    % DPO: from InvIn to Pay (1.0 to 3.5)
    \draw[decorate, decoration={brace, amplitude=5pt, raise=4pt}, thick, slate!80] (Pay) -- (InvIn) node[midway, below=10pt] {\textbf{DPO}};

    % CCC: from Pay to CashIn (3.5 to 9.5)
    \draw[decorate, decoration={brace, amplitude=6pt, raise=4pt}, thick, ForestGreen] (CashIn) -- (Pay) node[midway, below=12pt] {\textbf{\color{ForestGreen}{CCC = Operating Cycle - DPO = DIO + DSO - DPO}}};
\end{tikzpicture}
\end{graphbox}

\begin{graphbox}[NPV Profile Comparison: Project A vs. Project B with Crossover Rate]
\centering
\begin{tikzpicture}[scale=0.85]
    % Axes
    \draw[thick,->] (0,0) -- (7.0,0) node[right] {Discount Rate ($r$)};
    \draw[thick,->] (0,-1.0) -- (0,4.2) node[above] {NPV (\$)};

    % Project A (High initial CF, steep curve): (0, 3.8) to (5.5, 0)
    \draw[very thick, NavyBlue] (0,3.8) .. controls (2.0,2.0) and (3.5,0.8) .. (5.5,0) node[right] {IRR$_A$};
    \node[left, NavyBlue] at (0,3.8) {NPV$_A$};

    % Project B (Later CF, flatter curve): (0, 2.5) to (6.5, 0)
    \draw[very thick, ForestGreen] (0,2.5) .. controls (2.5,1.7) and (4.5,0.8) .. (6.5,0) node[right] {IRR$_B$};
    \node[left, ForestGreen] at (0,2.5) {NPV$_B$};

    % Crossover point at (2.6, 1.45)
    \coordinate (Cross) at (2.6, 1.45);
    \filldraw[BrickRed] (Cross) circle (2.5pt);
    \draw[dashed, BrickRed] (2.6,0) node[below] {$r_{\text{cross}}$} -- (Cross) -- (0,1.45) node[left] {NPV$_{\text{cross}}$};

    % Conflict annotation
    \node[text=BrickRed] at (3.8,3.2) {\scriptsize If $r < r_{\text{cross}} \implies \text{NPV}_A > \text{NPV}_B$ but $\text{IRR}_B > \text{IRR}_A$};
    \node[text=NavyBlue] at (3.8,2.7) {\textbf{\scriptsize ALWAYS CHOOSE HIGHER NPV!}};
\end{tikzpicture}
\end{graphbox}

\subsection{Capital Structure Theories \& WACC Mechanics (Secret Sauce pp. 48--52)}

\begin{formulabox}[WACC, Pure-Play Unlevering/Relevering \& Leverage Formulas]
\begin{align*}
WACC &= w_d r_d (1 - t) + w_p r_p + w_e r_e \\
\text{Unlevering Asset Beta (Pure-Play):} \quad \beta_{\text{Asset}} &= \beta_{\text{Equity, peer}} \times \left[\frac{1}{1 + (1 - t_{\text{peer}})\frac{D_{\text{peer}}}{E_{\text{peer}}}}\right] \\
\text{Relevering Project Beta:} \quad \beta_{\text{Project}} &= \beta_{\text{Asset}} \times \left[1 + (1 - t_{\text{project}})\frac{D_{\text{project}}}{E_{\text{project}}}\right] \\
DOL &= \frac{\% \Delta EBIT}{\% \Delta \text{Sales}} = \frac{Q(P - V)}{Q(P - V) - F}, \qquad DFL = \frac{\% \Delta EPS}{\% \Delta EBIT} = \frac{EBIT}{EBIT - I} \\
DTL &= DOL \times DFL = \frac{\% \Delta EPS}{\% \Delta \text{Sales}} = \frac{Q(P - V)}{Q(P - V) - F - I}
\end{align*}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 6: EQUITY INVESTMENTS
% =========================================================================
\section{Equity Investments}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 9--12\% (19 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 88--115 $\bullet$ \textbf{Bank Qs:} 420

\subsection{Industry Life Cycle S-Curve \& Porter's Five Forces}

\begin{graphbox}[Industry Life Cycle S-Curve (5 Stages)]
\centering
\begin{tikzpicture}[scale=0.9]
    % Axes
    \draw[thick,->] (0,0) -- (9.5,0) node[right] {Time};
    \draw[thick,->] (0,0) -- (0,4.2) node[above] {Industry Sales};

    % S-Curve
    \draw[very thick, NavyBlue] (0.5,0.2) .. controls (2.0,0.4) and (3.0,1.5) .. (4.5,2.8) .. controls (6.0,3.8) and (7.5,3.9) .. (8.5,3.4);

    % Stage dividers
    \draw[dashed, slate!80] (2.0,0) node[below] {\scriptsize Embryonic} -- (2.0,3.8);
    \draw[dashed, slate!80] (4.0,0) node[below] {\scriptsize Growth} -- (4.0,3.8);
    \draw[dashed, slate!80] (5.8,0) node[below] {\scriptsize Shakeout} -- (5.8,3.8);
    \draw[dashed, slate!80] (7.5,0) node[below] {\scriptsize Mature} -- (7.5,3.8);
    \node[below] at (8.5,0) {\scriptsize Decline};

    % Feature labels
    \node[NavyBlue] at (1.0,1.5) {\tiny Low growth,};
    \node[NavyBlue] at (1.0,1.2) {\tiny high prices};

    \node[ForestGreen] at (3.0,2.3) {\tiny Rapid growth,};
    \node[ForestGreen] at (3.0,2.0) {\tiny falling costs};

    \node[BrickRed] at (4.9,3.3) {\tiny Slowing,};
    \node[BrickRed] at (4.9,3.0) {\tiny price wars};

    \node[NavyBlue] at (6.6,3.9) {\tiny Stable, cash cow,};
    \node[NavyBlue] at (6.6,3.6) {\tiny consolidation};

    \node[slate!90] at (8.5,2.6) {\tiny Negative growth,};
    \node[slate!90] at (8.5,2.3) {\tiny excess capacity};
\end{tikzpicture}
\end{graphbox}

\begin{graphbox}[Porter's Five Forces Framework]
\centering
\begin{tikzpicture}[
    box/.style={rectangle, draw=NavyBlue, fill=FormulaBg, rounded corners=3pt, text width=2.8cm, align=center, font=\small\bfseries, minimum height=0.9cm},
    centerbox/.style={rectangle, draw=BrickRed, fill=TrapBg, rounded corners=3pt, text width=3.4cm, align=center, font=\small\bfseries, minimum height=1.1cm},
    arr/.style={-Latex, thick, NavyBlue}
]
    \node[centerbox] (center) {Rivalry Among Existing Competitors};
    \node[box, above=1.0cm of center] (ent) {Threat of New Entrants};
    \node[box, below=1.0cm of center] (sub) {Threat of Substitutes};
    \node[box, left=1.2cm of center] (sup) {Bargaining Power of Suppliers};
    \node[box, right=1.2cm of center] (buy) {Bargaining Power of Buyers};

    \draw[arr] (ent) -- (center);
    \draw[arr] (sub) -- (center);
    \draw[arr] (sup) -- (center);
    \draw[arr] (buy) -- (center);
\end{tikzpicture}
\end{graphbox}

\subsection{Margin Trading Formulas \& Index Weighting Comparison}

\begin{formulabox}[Margin Call Prices \& Index Weighting Formulas]
\begin{align*}
\text{Margin Call Price (Long):} \quad P_{\text{Call}} &= P_0 \times \left(\frac{1 - \text{Initial Margin}}{1 - \text{Maintenance Margin}}\right) \\
\text{Margin Call Price (Short):} \quad P_{\text{Call}} &= P_0 \times \left(\frac{1 + \text{Initial Margin}}{1 + \text{Maintenance Margin}}\right) \\
\text{Price-Weighted Index:} \quad \text{Index} &= \frac{\sum P_i}{D} \quad (\text{Stock split requires new divisor } D) \\
\text{Market-Cap Weighted Index:} \quad \text{Index} &= \frac{\sum P_{i,t} Q_{i,t}}{\sum P_{i,0} Q_{i,0}} \times \text{Base} \quad (\text{Float-adjusted eliminates locked insider shares}) \\
\text{Equal-Weighted Index:} \quad w_i &= \frac{1}{N} \quad (\text{Requires continuous rebalancing; small-cap value tilt})
\end{align*}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 7: FIXED INCOME
% =========================================================================
\section{Fixed Income}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 11--14\% (22 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 116--147 $\bullet$ \textbf{Bank Qs:} 368

\subsection{Bond Price-Yield Curve, Convexity \& Duration Tangent}

\begin{graphbox}[Bond Price-Yield Curve: Positive Convexity vs. Tangent Duration Approximation]
\centering
\begin{tikzpicture}[scale=0.9]
    % Axes
    \draw[thick,->] (0,0) -- (7.5,0) node[right] {Yield to Maturity ($y$)};
    \draw[thick,->] (0,0) -- (0,5.0) node[above] {Bond Price ($PV$)};

    % True Price Curve (Convex)
    \draw[very thick, NavyBlue] (1.0,4.5) .. controls (2.5,2.5) and (4.5,1.5) .. (6.5,1.0) node[right] {\textbf{Actual Bond Price}};

    % Benchmark point (y0, PV0) at (3.5, 2.1)
    \coordinate (P0) at (3.5, 2.1);
    \draw[dashed, slate!80] (0,2.1) node[left] {$PV_0$} -- (P0) -- (3.5,0) node[below] {$y_0$};
    \filldraw[NavyBlue] (P0) circle (2.5pt);

    % Tangent line representing duration approximation: tangent slope at (3.5, 2.1)
    \draw[thick, ForestGreen] (1.5,3.6) -- (5.5,0.6) node[right] {\textbf{Duration Tangent ($\Delta PV_{\text{dur}}$)}};

    % Arrows showing convexity error
    \draw[<->, BrickRed, thick] (2.0,3.3) -- (2.0,3.7) node[midway, left] {\tiny Convexity Adj.};
    \draw[<->, BrickRed, thick] (5.0,1.0) -- (5.0,1.3) node[midway, right] {\tiny Convexity Adj.};

    \node[NavyBlue] at (4.5,4.2) {\textbf{\small $\% \Delta PV \approx - \text{ModDur} \cdot \Delta y + \frac{1}{2} \text{Conv} \cdot (\Delta y)^2$}};
\end{tikzpicture}
\end{graphbox}

\begin{graphbox}[Callable Bond Negative Convexity at Low Yields]
\centering
\begin{tikzpicture}[scale=0.85]
    % Axes
    \draw[thick,->] (0,0) -- (7.0,0) node[right] {Yield ($y$)};
    \draw[thick,->] (0,0) -- (0,4.5) node[above] {Price (\$)};

    % Call price ceiling
    \draw[dashed, BrickRed, thick] (0,3.5) node[left] {\textbf{Call Price}} -- (6.5,3.5);

    % Straight bond curve
    \draw[thick, slate!70] (1.0,4.2) .. controls (2.5,2.5) and (4.5,1.5) .. (6.5,1.0) node[right] {Straight Bond};

    % Callable bond curve (compresses at call price)
    \draw[very thick, BrickRed] (1.0,3.5) .. controls (2.2,3.5) and (3.2,3.2) .. (4.5,1.8) .. controls (5.2,1.3) .. (6.5,1.0) node[below right] {\textbf{Callable Bond}};

    \node[BrickRed] at (2.2,2.5) {\textbf{\scriptsize Negative Convexity}};
    \node[BrickRed] at (2.2,2.2) {\scriptsize (Price appreciation capped)};
\end{tikzpicture}
\end{graphbox}

\subsection{Yield Spreads \& Duration Formulas}

\begin{formulabox}[Master Yield Spreads \& Duration Formulas]
\begin{align*}
\text{G-Spread} &= y_{\text{corporate}} - y_{\text{interpolated government}}, \qquad \text{I-Spread} = y_{\text{corporate}} - \text{Swap Rate} \\
\text{Z-Spread:} \quad PV &= \sum_{t=1}^n \frac{CF_t}{(1 + S_t + Z)^t} \quad (\text{Added to each spot rate } S_t) \\
\text{Option-Adjusted Spread (OAS):} \quad OAS &= Z\text{-spread} - \text{Option Value (in bps)} \\
&\text{Callable: } OAS < Z\text{-spread} \quad (\text{Short call option}) \\
&\text{Putable: } OAS > Z\text{-spread} \quad (\text{Long put option}) \\
\text{Modified Duration:} \quad ModDur &= \frac{MacDur}{1 + y/k}, \qquad ApproxDur = \frac{PV_- - PV_+}{2 \times \Delta y \times PV_0} \\
\text{Effective Duration:} \quad EffDur &= \frac{PV_- - PV_+}{2 \times \Delta \text{Curve} \times PV_0} \quad (\text{For bonds with embedded options}) \\
\text{Money Duration:} \quad MoneyDur &= ModDur \times PV_{\text{Full}}, \qquad PVBP = MoneyDur \times 0.0001 = \frac{PV_- - PV_+}{2}
\end{align*}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 8: DERIVATIVES
% =========================================================================
\section{Derivatives and Risk Management}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 5--8\% (11 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 148--161 $\bullet$ \textbf{Bank Qs:} 146

\subsection{The 4 Master Option Payoff \& Profit Diagrams}

\begin{graphbox}[Call \& Put Option Payoffs and Profits at Expiration]
\centering
\begin{tikzpicture}[scale=0.78]
    % Top Left: Long Call
    \begin{scope}[shift={(-4.5, 4.0)}]
        \draw[thick,->] (-0.5,0) -- (4.5,0) node[right] {$S_T$};
        \draw[thick,->] (0,-1.5) -- (0,2.5) node[above] {Payoff / Profit};
        \draw[dashed] (2.0,-1.5) -- (2.0,2.5);
        \node[below] at (2.0,0) {$X$};
        % Payoff: max(0, ST - X)
        \draw[very thick, NavyBlue] (0,0) -- (2.0,0) -- (4.0,2.0) node[right] {\tiny Payoff};
        % Profit: max(0, ST - X) - C0
        \draw[thick, ForestGreen] (0,-0.8) -- (2.0,-0.8) -- (4.0,1.2) node[right] {\tiny Profit};
        \node[left] at (0,-0.8) {\tiny $-C_0$};
        \node[below, ForestGreen] at (2.8,0) {\tiny $X+C_0$};
        \node at (2.0,2.3) {\textbf{\scriptsize Long Call}};
    \end{scope}

    % Top Right: Short Call
    \begin{scope}[shift={(4.5, 4.0)}]
        \draw[thick,->] (-0.5,0) -- (4.5,0) node[right] {$S_T$};
        \draw[thick,->] (0,-2.5) -- (0,1.5) node[above] {Payoff / Profit};
        \draw[dashed] (2.0,-2.5) -- (2.0,1.5);
        \node[below] at (2.0,0) {$X$};
        % Payoff: -max(0, ST - X)
        \draw[very thick, NavyBlue] (0,0) -- (2.0,0) -- (4.0,-2.0) node[right] {\tiny Payoff};
        % Profit: C0 - max(0, ST - X)
        \draw[thick, BrickRed] (0,0.8) -- (2.0,0.8) -- (4.0,-1.2) node[right] {\tiny Profit};
        \node[left] at (0,0.8) {\tiny $+C_0$};
        \node[below, BrickRed] at (2.8,0) {\tiny $X+C_0$};
        \node at (2.0,1.3) {\textbf{\scriptsize Short Call}};
    \end{scope}

    % Bottom Left: Long Put
    \begin{scope}[shift={(-4.5, -1.0)}]
        \draw[thick,->] (-0.5,0) -- (4.5,0) node[right] {$S_T$};
        \draw[thick,->] (0,-1.5) -- (0,2.5) node[above] {Payoff / Profit};
        \draw[dashed] (2.5,-1.5) -- (2.5,2.5);
        \node[below] at (2.5,0) {$X$};
        % Payoff: max(0, X - ST)
        \draw[very thick, NavyBlue] (0,2.5) -- (2.5,0) -- (4.2,0) node[right] {\tiny Payoff};
        % Profit: max(0, X - ST) - P0
        \draw[thick, ForestGreen] (0,1.7) -- (2.5,-0.8) -- (4.2,-0.8) node[right] {\tiny Profit};
        \node[below] at (4.2,-0.8) {\tiny $-P_0$};
        \node[below, ForestGreen] at (1.7,0) {\tiny $X-P_0$};
        \node at (2.0,2.3) {\textbf{\scriptsize Long Put}};
    \end{scope}

    % Bottom Right: Short Put
    \begin{scope}[shift={(4.5, -1.0)}]
        \draw[thick,->] (-0.5,0) -- (4.5,0) node[right] {$S_T$};
        \draw[thick,->] (0,-2.5) -- (0,1.5) node[above] {Payoff / Profit};
        \draw[dashed] (2.5,-2.5) -- (2.5,1.5);
        \node[below] at (2.5,0) {$X$};
        % Payoff: -max(0, X - ST)
        \draw[very thick, NavyBlue] (0,-2.5) -- (2.5,0) -- (4.2,0) node[right] {\tiny Payoff};
        % Profit: P0 - max(0, X - ST)
        \draw[thick, BrickRed] (0,-1.7) -- (2.5,0.8) -- (4.2,0.8) node[right] {\tiny Profit};
        \node[above] at (4.2,0.8) {\tiny $+P_0$};
        \node[below, BrickRed] at (1.7,0) {\tiny $X-P_0$};
        \node at (2.0,1.3) {\textbf{\scriptsize Short Put}};
    \end{scope}
\end{tikzpicture}
\end{graphbox}

\subsection{One-Period Binomial Option Model \& Put-Call Parity}

\begin{graphbox}[One-Period Binomial Tree Diagram]
\centering
\begin{tikzpicture}[scale=0.9,
    node/.style={circle, draw=NavyBlue, fill=FormulaBg, font=\small\bfseries, minimum size=1.0cm},
    arr/.style={-Latex, thick, NavyBlue}
]
    \node[node] (S0) at (0, 0) {$S_0$};
    \node[node] (Su) at (4, 1.6) {$S_u$};
    \node[node] (Sd) at (4, -1.6) {$S_d$};

    \draw[arr] (S0) -- (Su) node[midway, above left] {Up: $u = \frac{S_u}{S_0}$ ($\pi$)};
    \draw[arr] (S0) -- (Sd) node[midway, below left] {Down: $d = \frac{S_d}{S_0}$ ($1 - \pi$)};

    \node[right=0.2cm of Su] {$C_u = \max(0, S_u - X)$};
    \node[right=0.2cm of Sd] {$C_d = \max(0, S_d - X)$};

    \node[NavyBlue] at (2,-2.8) {\textbf{$\pi = \frac{(1 + r) - d}{u - d}, \quad C_0 = \frac{\pi C_u + (1 - \pi) C_d}{1 + r}, \quad \Delta = \frac{C_u - C_d}{S_u - S_d}$}};
\end{tikzpicture}
\end{graphbox}

\begin{formulabox}[Put-Call Parity \& Synthetic Asset Matrix]
$$\mathbf{C + \frac{X}{(1 + r)^T} = S + P} \qquad \Longleftrightarrow \qquad \mathbf{\text{Fiduciary Call} = \text{Protective Put}}$$
\begin{itemize}
    \item \textbf{Synthetic Stock:} $S = C + \frac{X}{(1 + r)^T} - P$ (Long Call + Long Bond + Short Put)
    \item \textbf{Synthetic Call:} $C = S + P - \frac{X}{(1 + r)^T}$ (Long Stock + Long Put + Short Bond)
    \item \textbf{Synthetic Put:} $P = C + \frac{X}{(1 + r)^T} - S$ (Long Call + Long Bond + Short Stock)
    \item \textbf{Synthetic Bond:} $\frac{X}{(1 + r)^T} = S + P - C$ (Long Stock + Long Put + Short Call)
\end{itemize}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 9: ALTERNATIVE INVESTMENTS
% =========================================================================
\section{Alternative Investments}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 6--9\% (11 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 162--176 $\bullet$ \textbf{Bank Qs:} 153

\subsection{Private Equity J-Curve \& Commodity Term Structure}

\begin{graphbox}[Private Equity J-Curve Pattern]
\centering
\begin{tikzpicture}[scale=0.9]
    \draw[thick,->] (0,0) -- (8.5,0) node[right] {Year};
    \draw[thick,->] (0,-2.0) -- (0,3.5) node[above] {Cumulative Net Cash Flow (\$)};

    % J-Curve
    \draw[very thick, NavyBlue] (0,0) .. controls (1.5,-1.8) and (3.0,-1.8) .. (4.5,-0.2) .. controls (5.5,1.5) and (7.0,3.0) .. (8.0,3.2);

    % Zero line
    \draw[dashed, slate!80] (0,0) -- (8.0,0);

    % Phases
    \node[text=BrickRed] at (2.0,-1.0) {\scriptsize \textbf{Investment Period}};
    \node[text=BrickRed] at (2.0,-1.4) {\tiny (Fees \& capital calls)};

    \node[text=ForestGreen] at (6.5,1.8) {\scriptsize \textbf{Harvesting Period}};
    \node[text=ForestGreen] at (6.5,1.4) {\tiny (Exits, IPOs, cash returns)};
\end{tikzpicture}
\end{graphbox}

\begin{graphbox}[Commodity Futures Curve: Contango vs. Backwardation]
\centering
\begin{tikzpicture}[scale=0.9]
    \draw[thick,->] (0,0) -- (7.5,0) node[right] {Maturity};
    \draw[thick,->] (0,0) -- (0,3.5) node[above] {Futures Price ($F$)};

    % Spot price S0
    \draw[dashed, slate!80] (0,1.8) node[left] {$S_0$ (Spot)} -- (7.0,1.8);

    % Contango curve: F > S
    \draw[very thick, BrickRed] (0,1.8) .. controls (2.5,2.4) and (4.5,2.9) .. (7.0,3.2) node[right] {\textbf{Contango ($F > S$)}};

    % Backwardation curve: F < S
    \draw[very thick, ForestGreen] (0,1.8) .. controls (2.5,1.2) and (4.5,0.8) .. (7.0,0.5) node[right] {\textbf{Backwardation ($F < S$)}};

    % Roll Yield notes
    \node[text=BrickRed] at (4.5,2.3) {\tiny \textbf{Negative Roll Yield} (rolling expiring to higher price)};
    \node[text=ForestGreen] at (4.5,1.2) {\tiny \textbf{Positive Roll Yield} (convenience yield exceeds storage)};
\end{tikzpicture}
\end{graphbox}

\subsection{Hedge Fund Fee Mechanics \& Real Estate Valuation}

\begin{formulabox}[Hedge Fund 2/20 Fees \& Real Estate Capitalization]
\begin{itemize}
    \item \textbf{Management Fee:} Computed on Beginning or Ending Assets Under Management (AUM).
    \item \textbf{Incentive Fee (20\%):}
    \begin{itemize}
        \item \textbf{Soft Hurdle:} If return exceeds hurdle rate, fee is calculated on \textbf{entire return}.
        \item \textbf{Hard Hurdle:} Fee is calculated \textbf{only on excess return} above the hurdle rate.
        \item \textbf{High-Water Mark (HWM):} Fee is only earned on value \textbf{above the highest past year-end value}.
    \end{itemize}
    \item \textbf{Real Estate Valuation:}
    $$\text{Cap Rate} = \frac{\text{Net Operating Income (NOI)}}{\text{Property Value}} \implies \text{Property Value} = \frac{\text{NOI}}{\text{Cap Rate}}$$
\end{itemize}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 10: PORTFOLIO MANAGEMENT
% =========================================================================
\section{Portfolio Management}
\textbf{Session 2} $\bullet$ \textbf{Exam Weight:} 8--11\% (15 Qs) $\bullet$ \textbf{Schweser Secret Sauce:} pp. 177--199 $\bullet$ \textbf{Bank Qs:} 352

\subsection{Efficient Frontier, CAL, CML \& SML Visual Compendium}

\begin{graphbox}[Markowitz Efficient Frontier \& Capital Allocation Line (CAL)]
\centering
\begin{tikzpicture}[scale=0.9]
    \draw[thick,->] (0,0) -- (7.5,0) node[right] {Total Risk ($\sigma$)};
    \draw[thick,->] (0,0) -- (0,4.8) node[above] {Expected Return ($E(R)$)};

    % Risk-free rate
    \coordinate (Rf) at (0, 1.0);
    \filldraw[NavyBlue] (Rf) circle (2pt) node[left] {$R_f$};

    % Efficient Frontier curve
    \draw[very thick, NavyBlue] (1.8,1.6) .. controls (2.0,2.8) and (3.5,3.6) .. (6.5,4.3) node[right] {\textbf{Efficient Frontier}};
    % Inefficient lower half
    \draw[dashed, slate!70] (1.8,1.6) .. controls (2.2,0.8) and (4.0,0.5) .. (6.5,0.4);

    % Minimum Variance Portfolio
    \filldraw[BrickRed] (1.8,1.6) circle (2.5pt) node[left] {\tiny Global Min Var};

    % Optimal Risky Portfolio (Tangency)
    \coordinate (P) at (3.5, 3.2);
    \filldraw[ForestGreen] (P) circle (2.5pt) node[above left] {\textbf{Optimal Portfolio $P$}};

    % CAL line
    \draw[very thick, ForestGreen] (Rf) -- (6.0,4.7) node[right] {\textbf{CAL (Slope = Sharpe)}};

    % Indifference curves
    \draw[dashed, RoyalBlue] (1.0,2.6) .. controls (2.5,2.7) and (3.5,3.2) .. (5.0,4.5);
\end{tikzpicture}
\end{graphbox}

\begin{graphbox}[Security Market Line (SML) vs. Capital Market Line (CML)]
\centering
\begin{tikzpicture}[scale=0.85]
    % Left: CML (Total Risk sigma)
    \begin{scope}[shift={(-4.2,0)}]
        \draw[thick,->] (0,0) -- (4.5,0) node[right] {$\sigma$};
        \draw[thick,->] (0,0) -- (0,3.8) node[above] {$E(R)$};
        \coordinate (Rf1) at (0, 0.8);
        \node[left] at (Rf1) {$R_f$};
        \draw[very thick, NavyBlue] (Rf1) -- (4.0,3.5) node[right] {\textbf{CML}};
        \filldraw[NavyBlue] (2.2,2.2) circle (2pt) node[below right] {$M$};
        \node at (2.0,4.1) {\textbf{\small Capital Market Line (CML)}};
        \node[text=NavyBlue] at (2.0,-0.6) {\scriptsize Evaluates \textbf{Total Risk ($\sigma$)}};
        \node[text=slate!80] at (2.0,-0.9) {\scriptsize Applies to \textbf{Efficient Portfolios only}};
    \end{scope}

    % Right: SML (Systematic Risk Beta)
    \begin{scope}[shift={(4.2,0)}]
        \draw[thick,->] (0,0) -- (4.5,0) node[right] {$\beta$};
        \draw[thick,->] (0,0) -- (0,3.8) node[above] {$E(R)$};
        \coordinate (Rf2) at (0, 0.8);
        \node[left] at (Rf2) {$R_f$};
        \draw[very thick, ForestGreen] (Rf2) -- (4.0,3.5) node[right] {\textbf{SML (CAPM)}};
        \filldraw[ForestGreen] (2.0,2.15) circle (2pt) node[below right] {$\beta=1$ ($M$)};

        % Undervalued and overvalued points
        \filldraw[RoyalBlue] (1.5,2.4) circle (2pt) node[above] {\scriptsize \textbf{Undervalued ($\alpha > 0$)}};
        \filldraw[BrickRed] (2.8,2.0) circle (2pt) node[below] {\scriptsize \textbf{Overvalued ($\alpha < 0$)}};

        \node at (2.0,4.1) {\textbf{\small Security Market Line (SML)}};
        \node[text=ForestGreen] at (2.0,-0.6) {\scriptsize Evaluates \textbf{Systematic Risk ($\beta$)}};
        \node[text=slate!80] at (2.0,-0.9) {\scriptsize Applies to \textbf{ALL Assets \& Portfolios}};
    \end{scope}
\end{tikzpicture}
\end{graphbox}

\subsection{Cognitive Errors vs. Emotional Biases Complete Matrix}

\begin{table}[h!]
\centering
\small
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{p{3.2cm} p{3.2cm} X p{3.2cm}}
\toprule
\rowcolor{HeaderBg}
\textbf{Bias Classification} & \textbf{Specific Bias} & \textbf{Behavioral Description} & \textbf{Advisor Response Strategy} \\
\midrule
\rowcolor{slate!40}
\textbf{Cognitive Errors:} & \textbf{Conservatism} & Clings to prior view; fails to update beliefs when new information arrives. & \textbf{Moderate via education}: \\
\textit{Belief Perseverance} & \textbf{Confirmation} & Looks only for data supporting view; discounts negative reports. & Provide objective data; \\
\rowcolor{slate!40}
(Rooted in flawed logic; & \textbf{Representativeness} & Overweights recent trends or classifies based on superficial resemblance. & walk through Bayesian update \\
can be corrected through & \textbf{Illusion of Control} & Believes one can influence uncontrollable market outcomes. & step-by-step; show total \\
\rowcolor{slate!40}
education and process) & \textbf{Hindsight} & Believes past unpredictable events were foreseeable (``I knew it all along''). & long-term portfolio perspective. \\
\midrule
\textbf{Cognitive Errors:} & \textbf{Anchoring \& Adjust} & Fixates on initial price (purchase price) when making valuation revisions. & Re-anchor on fundamentals; \\
\textit{Information Processing} & \textbf{Mental Accounting} & Treats money differently depending on source or bucket (ignoring correlation). & Show consolidated portfolio; \\
\rowcolor{slate!40}
 & \textbf{Framing} & Decision changes depending on how question or risk is presented. & Present neutral frames; \\
 & \textbf{Availability} & Overweights easily recalled or dramatic events. & Base on long-term data. \\
\midrule
\rowcolor{slate!40}
\textbf{Emotional Biases} & \textbf{Loss Aversion} & Pain of loss is $2\times$ greater than joy of gain $\implies$ sells winners, holds losers. & \textbf{Adapt to the bias}: \\
(Rooted in spontaneous & \textbf{Overconfidence} & Overestimates knowledge; under-diversifies; excessive trading. & Hard to eliminate; accommodate \\
\rowcolor{slate!40}
feelings; must be adapted & \textbf{Self-Control} & Prioritizes present consumption over future savings goals. & through rules, pre-set \\
to rather than corrected) & \textbf{Status Quo} & Inertia; maintains default options without reviewing alternatives. & asset allocation bands, and \\
\rowcolor{slate!40}
 & \textbf{Endowment} & Values inherited or owned shares higher simply because of ownership. & structured liquidity \\
 & \textbf{Regret Aversion} & Avoids taking action out of fear of making mistake $\implies$ herding. & reserves. \\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Performance Attribution Ratios}
\begin{formulabox}[Sharpe, Treynor, M-Squared, Jensen's Alpha \& Information Ratio]
\begin{align*}
\text{Sharpe Ratio} &= \frac{R_p - R_f}{\sigma_p} \quad (\text{Evaluates Total Risk; best when portfolio is entire wealth}) \\
\text{Treynor Ratio} &= \frac{R_p - R_f}{\beta_p} \quad (\text{Evaluates Systematic Risk; best when portfolio is part of diversified wealth}) \\
M^2 \text{ (M-Squared)} &= (R_p - R_f)\frac{\sigma_M}{\sigma_p} - (R_M - R_f) \quad (\text{Leveraged/deleveraged return difference vs market}) \\
\text{Jensen's Alpha } (\alpha) &= R_p - [R_f + \beta_p (R_M - R_f)] \quad (\text{Excess return above CAPM benchmark}) \\
\text{Information Ratio (IR)} &= \frac{\bar{R}_p - \bar{R}_b}{\sigma_{(R_p - R_b)}} = \frac{\text{Active Return}}{\text{Tracking Error}} \quad (\text{Evaluates manager's active stock selection})
\end{align*}
\end{formulabox}

\newpage
% =========================================================================
% TOPIC 11: TI BA II PLUS CALCULATOR SHORTCUTS & EXAM STRATEGY
% =========================================================================
\section{TI BA II Plus Calculator Shortcuts \& Exam Strategies}
\textbf{Reference:} Essential Exam Strategies (Schweser Secret Sauce pp. 209--220)

\subsection{Essential Calculator Configuration Settings}
\begin{stepbox}[Pre-Exam Setup]
\begin{itemize}
    \item \textbf{Floating Decimals (9 Decimals):} \texttt{[2nd] [FORMAT] 9 [ENTER]}
    \item \textbf{Set Algebraic Operating System (AOS):} \texttt{[2nd] [FORMAT] [$\downarrow$] [$\downarrow$] [$\downarrow$] [$\downarrow$]} $\to$ \texttt{[2nd] [SET]} (changes from ``Chn'' to ``AOS'')
    \item \textbf{Ensure P/Y = 1:} \texttt{[2nd] [P/Y] 1 [ENTER] [2nd] [QUIT]}
\end{itemize}
\end{stepbox}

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

with open("CFA_Level_1_Comprehensive_Master_Revision_Sheet.tex", "w", encoding="utf-8") as f:
    f.write(latex_content)

print("Generated CFA_Level_1_Comprehensive_Master_Revision_Sheet.tex successfully!")
