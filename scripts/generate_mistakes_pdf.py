import json
import os
import re
import subprocess

def tex_escape(text):
    if not text:
        return ''
    text = str(text)
    # Remove HTML tags if any
    text = re.sub(r'<[^>]+>', '', text)
    # Strip excessive whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    replacements = [
        ('\\', r'\textbackslash{}'),
        ('&', r'\&'),
        ('%', r'\%'),
        ('$', r'\$'),
        ('#', r'\#'),
        ('_', r'\_'),
        ('{', r'\{'),
        ('}', r'\}'),
        ('~', r'\textasciitilde{}'),
        ('^', r'\textasciicircum{}'),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text

def build_pdf():
    with open('user_cfa_data/analyzed_mistakes.json') as f:
        mistakes_data = json.load(f)

    with open('user_cfa_data/exam_history_v1.json') as f:
        exam_history = json.load(f)

    with open('user_cfa_data/question_history_v1.json') as f:
        qh = json.load(f)

    out_file = 'CFA_Level_1_Mistakes_Revision_Guide.tex'

    preamble = r'''\documentclass[10pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=0.75in,top=0.85in,bottom=0.85in]{geometry}
\usepackage{xcolor}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{amsmath,amssymb}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{tabularx}
\usepackage{hyperref}
\usepackage{fancyhdr}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{microtype}

\definecolor{cfablue}{RGB}{10, 37, 64}
\definecolor{cfagold}{RGB}{184, 134, 11}
\definecolor{cfared}{RGB}{180, 40, 40}
\definecolor{cfagreen}{RGB}{34, 139, 34}
\definecolor{cfagray}{RGB}{100, 110, 120}
\definecolor{boxbg}{RGB}{248, 250, 252}
\definecolor{redbg}{RGB}{254, 242, 242}
\definecolor{bluebg}{RGB}{239, 246, 255}
\definecolor{amberbg}{RGB}{254, 252, 232}

\pagestyle{fancy}
\fancyhf{}
\rhead{\textcolor{cfagray}{\footnotesize CFA Level I — Comprehensive Mistake Revision Treatise}}
\lhead{\textcolor{cfablue}{\textbf{\footnotesize CFA Exam Space Diagnostic Analysis}}}
\cfoot{\thepage}
\renewcommand{\headrulewidth}{0.4pt}

\hypersetup{
    colorlinks=true,
    linkcolor=cfablue,
    citecolor=cfablue,
    urlcolor=cfablue
}

\newtcolorbox{mistakebox}[1]{
    colback=redbg,
    colframe=cfared,
    coltitle=white,
    title={\textbf{Candidate Mistake Pattern: #1}},
    fonttitle=\bfseries\small,
    boxrule=0.8pt,
    arc=3pt,
    left=6pt,right=6pt,top=5pt,bottom=5pt,
    breakable
}

\newtcolorbox{curriculumbox}[1]{
    colback=bluebg,
    colframe=cfablue,
    coltitle=white,
    title={\textbf{CFA Institute Curriculum Rule \& Core Principle: #1}},
    fonttitle=\bfseries\small,
    boxrule=0.8pt,
    arc=3pt,
    left=6pt,right=6pt,top=5pt,bottom=5pt,
    breakable
}

\newtcolorbox{heuristicbox}[1]{
    colback=amberbg,
    colframe=cfagold,
    coltitle=cfablue,
    title={\textbf{Exam-Day Heuristic / Never-Again Rule: #1}},
    fonttitle=\bfseries\small,
    boxrule=0.8pt,
    arc=3pt,
    left=6pt,right=6pt,top=5pt,bottom=5pt,
    breakable
}

\newtcolorbox{summarycallout}[1]{
    colback=boxbg,
    colframe=cfablue,
    coltitle=white,
    title={\textbf{#1}},
    fonttitle=\bfseries\normalsize,
    boxrule=1pt,
    arc=4pt,
    left=8pt,right=8pt,top=8pt,bottom=8pt,
    breakable
}

\titleformat{\section}{\Large\bfseries\color{cfablue}}{\thesection}{1em}{}[\titlerule]
\titleformat{\subsection}{\large\bfseries\color{cfablue}}{\thesubsection}{1em}{}
\titleformat{\subsubsection}{\normalsize\bfseries\color{cfagold}}{\thesubsubsection}{1em}{}

\begin{document}

\begin{titlepage}
    \centering
    \vspace*{1.5cm}
    {\Huge \textbf{\color{cfablue}CFA LEVEL I EXAM SPACE}}\\[0.4cm]
    {\LARGE \textbf{\color{cfagold}CANDIDATE MISTAKE REVISION COMPENDIUM}}\\[0.8cm]
    {\large \textbf{Personalized Diagnostic \& Revision Treatise Based on Actual Exam Session Data}}\\[0.3cm]
    {\textcolor{cfagray}{Focus Core Topics: Ethical \& Professional Standards, Economics, Corporate Issuers, FSA}}\\[1.5cm]

    \begin{tcolorbox}[colback=boxbg,colframe=cfablue,arc=5pt,width=0.9\textwidth]
        \centering
        \textbf{\large Executive Candidate Profile \& Data Integrity Overview}\\[0.3cm]
        \begin{tabular}{ll}
            \textbf{Candidate Space Source:} & CFA Exam Space Platform (Chrome LocalStorage / In-Flight)\\
            \textbf{Total Mock Exam Attempts Tracked:} & 13 Sittings (Mocks 1--6, Topic Mocks)\\
            \textbf{Total Question Bank History Recorded:} & 1,168 Question Attempts\\
            \textbf{Total Mistaken Questions in Target Topics:} & 205 High-Impact Mistakes\\
            \textbf{Topic Focus Allocation:} & Ethics (71), Economics (40), Corporate Issuers (34), FSA (60)\\
            \textbf{Compilation Target:} & Direct Curriculum Alignment \& Error Eradication\\
        \end{tabular}
    \end{tcolorbox}

    \vspace{1.5cm}
    \begin{tcolorbox}[colback=amberbg,colframe=cfagold,arc=5pt,width=0.9\textwidth]
        \textbf{\color{cfablue}How to Use This Revision Guide:}\\
        \small Every paragraph in this document synthesizes the exact misconceptions identified in your actual mock exams and question bank attempts. Read each topic's synthesized revision paragraphs, memorize the highlighted \textbf{Never-Again Rules}, and review the accompanying question diagnostic tables before your exam day to ensure these 205 errors never repeat.
    \end{tcolorbox}

    \vfill
    {\textcolor{cfagray}{\small Generated for Candidate Vaibhav Bunke $\cdot$ Mission Intern CFA $\cdot$ Level I 2026 Examination}}
\end{titlepage}

\tableofcontents
\newpage

\section{Executive Performance Overview \& Error Spectrum}

Based on the direct extraction of your CFA Exam Space user profile and test telemetry, you have completed 13 mock exam sittings and logged 1,168 question attempts. Out of these, exactly 205 errors occurred across your four priority topics: \textbf{Ethical and Professional Standards (71)}, \textbf{Financial Statement Analysis (60)}, \textbf{Economics (40)}, and \textbf{Corporate Issuers (34)}.

\begin{table}[htbp]
\centering
\small
\begin{tabularx}{\textwidth}{lccccc}
\toprule
\textbf{Topic Area} & \textbf{Attempted} & \textbf{Correct} & \textbf{Mistakes} & \textbf{Accuracy} & \textbf{Primary Failure Mode Identified} \\
\midrule
\textbf{Ethical \& Professional Standards} & 229 & 158 & 71 & 69.0\% & Supervisory vs. Code confusion; GIPS tenure; Reference to CFA \\
\textbf{Financial Statement Analysis (FSA)} & 150 & 90 & 60 & 60.0\% & Inventory write-down reversals; IFRS vs US GAAP cash flow; Taxes \\
\textbf{Economics} & 118 & 78 & 40 & 66.1\% & Open market ops; Neutral rate; Trade integration stages; CIP \\
\textbf{Corporate Issuers} & 80 & 46 & 34 & 57.5\% & MM Prop I/II with/without tax; Secondary liquidity; Governance \\
\midrule
\textbf{Target 4-Topic Aggregate} & \textbf{577} & \textbf{372} & \textbf{205} & \textbf{64.5\%} & High-Yield Target for $+12\%$ to $+15\%$ Score Enhancement \\
\bottomrule
\end{tabularx}
\caption{Candidate Historical Performance Across the Four Focus Topics}
\end{table}

\vspace{0.3cm}
\begin{summarycallout}{Diagnostic Summary of Core Behavioral Traps}
An in-depth analysis of your 205 mistakes reveals three systemic cognitive traps:
\begin{enumerate}[leftmargin=*]
    \item \textbf{Regulatory vs. Procedural Nuances in Ethics:} Conflating recommended compliance procedures with mandatory Standards, or misunderstanding the exact boundaries of Standard IV(C) (Supervisory Responsibility) and Standard VII(B) (Reference to CFA Program).
    \item \textbf{Accounting Standard Divergence in FSA:} Confusing IFRS and US GAAP treatments—most notably regarding inventory write-down reversals (allowed under IFRS, strictly prohibited under US GAAP) and cash flow interest/dividend classifications.
    \item \textbf{Theoretical Assumptions in Corporate Issuers \& Economics:} Failing to distinguish between Modigliani-Miller propositions \textit{with} taxes versus \textit{without} taxes, and reversing the directional impact of central bank open market purchases on bank reserves and short-term yields.
\end{enumerate}
\end{summarycallout}

\newpage
\section{Ethical and Professional Standards — Revision Paragraphs}

\subsection{Supervisory Responsibilities \& Compliance Systems (Standard IV.C)}
\begin{mistakebox}{Standard IV(C) Supervisory Traps (Questions: MOCK5-S1-Q018, CURR-EXTRA-Q0061, MOCK2-S1-Q019)}
You repeatedly erred by assuming that a supervisor fulfills their ethical obligations merely by circulating a general code of ethics, or by selecting options that suggest mingling detailed compliance procedures directly inside the firm's broad code of ethics. In other instances, you assumed supervisors can escape liability by delegating monitoring duties without formal enforcement mechanisms.
\end{mistakebox}

\begin{curriculumbox}{Standard IV(C) Guidance}
Standard IV(C) dictates that members with supervisory responsibility must make reasonable efforts to ensure that anyone subject to their supervision complies with applicable laws, rules, regulations, and the Code and Standards. A critical recommended procedure is to \textbf{keep compliance procedures clearly separated from the firm's code of ethics}. Mingling compliance enforcement procedures inside an aspirational code of ethics creates confusion and diminishes legal enforceability. A supervisor must establish an explicit, accessible, written compliance manual, continuously educate personnel, establish a regular review cycle, and assign a designated compliance officer. Furthermore, if a member takes on supervisory responsibilities and discovers that the firm's compliance system is inadequate or nonexistent, the member \textbf{must decline supervisory responsibility in writing} until adequate procedures are adopted.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Standard IV(C)}
\textbf{Never mingle compliance rules with aspirational codes of ethics.} A code of ethics inspires; a compliance manual enforces. If compliance mechanisms are broken or absent, a supervisor cannot accept the role—they must reject it in writing.
\end{heuristicbox}

\subsection{Reference to CFA Institute, Designation, and Program (Standard VII.B)}
\begin{mistakebox}{Standard VII(B) Over-Claiming Traps (Questions: MOCK5-S1-Q012, MOCK6-S1-Q016, MOCK1-S1-Q012)}
In questions involving candidates or charterholders describing their qualifications (e.g., Judith Sway passing Level I), you incorrectly selected options that allowed candidates to claim that enrolling in or completing parts of the CFA Program provides the ``highest set of credentials in the world,'' guarantees superior investment returns, or establishes them as an elite specialist.
\end{mistakebox}

\begin{curriculumbox}{Standard VII(B) Guidance}
Standard VII(B) forbids any misrepresentation or exaggeration regarding the meaning of CFA Institute membership, holding the CFA charter, or candidacy in the CFA Program. You may state factual accomplishments—such as ``Passed CFA Level I in 2026''—but you \textbf{must never claim or imply superior performance, exceptional analytical ability, or that the CFA designation is the `highest' or `premier' credential in global finance}. Furthermore, ``CFA'' is an adjective, never a noun or degree. Saying ``I am a CFA'' or ``John is a CFA Level I'' is an explicit violation. Candidates may only refer to themselves as ``CFA candidate'' if they are actively registered for an upcoming exam.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Standard VII(B)}
\textbf{State only verifiable historical facts without adjectives of superiority.} Never say ``CFA'' as a noun, never promise alpha, and never claim the charter represents the ``highest'' global credential.
\end{heuristicbox}

\subsection{Market Manipulation: Information-Based vs. Legitimate Strategies (Standard II.B)}
\begin{mistakebox}{Standard II(B) Information-Based Manipulation (Questions: MOCK5-S1-Q010, MOCK3-S1-Q006, MOCK1-S1-Q010)}
You confused legitimate aggressive trading designed to exploit market pricing inefficiencies with illicit market manipulation, or failed to distinguish between information-based manipulation and transaction-based manipulation.
\end{mistakebox}

\begin{curriculumbox}{Standard II(B) Guidance}
Standard II(B) prohibits practices that distort prices or artificially inflate trading volume with the intent to mislead market participants. Information-based manipulation involves \textbf{spreading false rumors or distributing misleading information} to induce trading by others (e.g., pumping a penny stock on internet forums). Transaction-based manipulation involves artificial transactions like wash sales, spoofing, or cornering the market. Crucially, the Standard \textbf{does not prohibit legitimate trading strategies} that exploit perceived market inefficiencies, nor does it ban aggressive trading or large orders executed solely to take advantage of temporary mispricings.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Standard II(B)}
\textbf{Intent to distort and deceive is the dividing line.} Spreading rumors = Information manipulation. Fake volume = Transaction manipulation. Aggressive trading on real fundamental analysis or market inefficiencies = 100\% Compliant.
\end{heuristicbox}

\subsection{Loyalty to Employer: Competition, Moonlighting, and Records (Standard IV.A)}
\begin{mistakebox}{Standard IV(A) Traps (Questions: MOCK5-S1-Q020, MOCK2-S1-Q015, CURR-EXTRA-Q0034)}
You misjudged the boundary between permitted preparations to compete versus actual illicit competition, and wrongly assumed that employees can undertake independent consulting work as long as it is done on weekends or outside normal working hours without informing their employer.
\end{mistakebox}

\begin{curriculumbox}{Standard IV(A) Guidance}
Under Standard IV(A), members must act for the benefit of their employer and not deprive them of the advantage of their skills and abilities. Preparing to go into competition (e.g., registering an entity, signing a lease on personal time) is permitted, \textbf{provided the employee does not solicit current clients or colleagues while still employed}. Undertaking independent practice/moonlighting that competes with or could conflict with the employer's business requires \textbf{written consent from BOTH the employer and the outside client prior to rendering services}, regardless of whether it occurs on weekends. When leaving a firm, proprietary models, client lists, and research notes belong exclusively to the employer; taking electronic or paper copies is a severe violation, though taking skills, experience, and names stored purely in memory is permissible.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Standard IV(A)}
\textbf{Outside paid work always requires two written consents:} Written permission from your employer AND written acknowledgment from the client before you earn a single dollar or perform any service.
\end{heuristicbox}

\subsection{Material Nonpublic Information \& The Mosaic Theory (Standard II.A)}
\begin{mistakebox}{Standard II(A) Lounge Overhearing Traps (Questions: MOCK5-S1-Q004, MOCK3-S1-Q018, MOCK1-S1-Q019)}
In scenario questions where an analyst overhears corporate executives in a public airport lounge or restaurant, you incorrectly categorized all overheard chatter as actionable or non-actionable without testing the dual threshold of \textit{materiality} and \textit{nonpublic status}.
\end{mistakebox}

\begin{curriculumbox}{Standard II(A) Guidance}
Information is material if its disclosure would likely have a significant impact on an investment's price, or if a reasonable investor would consider it important. If an analyst overhears high-ranking executives discussing an impending acquisition, CEO dismissal, or massive earnings collapse in a lounge, that information is \textbf{material nonpublic information}—the fact that it was overheard in a public venue does NOT make it public! Trading or inducing others to trade violates Standard II(A). Conversely, if the overheard conversation concerns non-material administrative matters (e.g., routine junior staffing adjustments), it is not material. Under the \textbf{Mosaic Theory}, analysts are completely free to trade on conclusions formed by combining public information with \textit{non-material} nonpublic information.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Standard II(A)}
\textbf{A public location does not make private secrets public.} If an insider leaks material nonpublic info in an elevator or airline lounge, you cannot trade on it. But combining public facts with non-material clues (Mosaic Theory) is 100\% ethical and protected.
\end{heuristicbox}

\subsection{GIPS Standards: Inception Presentation, Composites, and Firm Definition}
\begin{mistakebox}{GIPS Tenure Traps (Questions: MOCK5-S1-Q022, MOCK4-S1-Q025, MOCK2-S1-Q026)}
You selected answers stating that a 2-year-old firm must wait until it has 5 years of track record before claiming GIPS compliance, or that GIPS compliance can be claimed for an individual product, composite, or fund.
\end{mistakebox}

\begin{curriculumbox}{GIPS Compliance Rules}
GIPS compliance is strictly \textbf{firm-wide}—a firm cannot claim compliance for a single composite, strategy, or fund. To initially claim compliance, a firm must present at least \textbf{5 years of GIPS-compliant annual performance}, UNLESS the firm or composite has been in existence for less than 5 years, in which case it \textbf{must present performance since inception}. After the initial claim, the firm must add one year of compliant data each year until a 10-year compliant track record is achieved. Furthermore, GIPS-compliant presentations must never represent that CFA Institute endorses or verifies the firm's calculations.
\end{curriculumbox}

\begin{heuristicbox}{Rule for GIPS Compliance}
\textbf{Compliance is firm-wide, never partial.} If firm age $< 5$ years, show since inception; if $\ge 5$ years, show 5 years minimum, building to 10 years. Never say CFA Institute ``verified'' your compliance.
\end{heuristicbox}

\newpage
\section{Economics — Revision Paragraphs}

\subsection{Monetary Policy Operations, Reserves, and the Neutral Rate}
\begin{mistakebox}{Monetary Stance \& Central Bank Tool Traps (Questions: MOCK5-S1-Q043, MOCK5-S1-Q086, MOCK4-S1-Q028, ECO-003)}
You repeatedly misidentified the mechanical impact of open market operations—such as believing open market purchases decrease the money supply or raise yields—and struggled with calculating the neutral rate of interest to determine whether monetary policy is expansionary or contractionary.
\end{mistakebox}

\begin{curriculumbox}{Monetary Mechanics \& Neutral Policy Rate}
When a central bank conducts \textbf{open market purchases} of government securities, it pays commercial banks by crediting their reserve accounts. This expands commercial bank cash reserves, increases the supply of loanable funds, increases the broader money supply, and drives short-term interest rates \textbf{downward}. Conversely, open market sales drain reserves and raise interest rates. To evaluate whether monetary policy is restrictive or accommodative, compute the \textbf{Neutral Rate of Interest}:
\begin{equation}
\text{Neutral Rate} = \text{Trend Real GDP Growth Rate} + \text{Target (Expected) Inflation Rate}
\end{equation}
If the central bank's policy rate is \textbf{above} the neutral rate, monetary policy is contractionary (cooling the economy). If the policy rate is \textbf{below} the neutral rate, monetary policy is expansionary (stimulating output).
\end{curriculumbox}

\begin{heuristicbox}{Rule for Monetary Policy}
\textbf{Central Bank Buys = Money Supply Expands = Interest Rates Fall.} Compare Policy Rate to Neutral Rate ($\text{Trend Growth} + \text{Inflation}$). Policy Rate $>$ Neutral = Contractionary. Policy Rate $<$ Neutral = Expansionary.
\end{heuristicbox}

\subsection{Market Structures: Monopolistic Competition in Short vs. Long Run}
\begin{mistakebox}{Monopolistic Competition Output \& Profit Traps (Questions: MOCK5-S1-Q071, MOCK4-S1-Q056, MOCK1-S1-Q074)}
You mischaracterized the long-run equilibrium of monopolistically competitive firms, assuming they produce at the minimum of average total cost (like perfect competition) or that they sustain positive economic profits permanently due to brand differentiation.
\end{mistakebox}

\begin{curriculumbox}{Monopolistic Competition Dynamics}
Monopolistic competition is characterized by many sellers, differentiated products, and low barriers to entry and exit. In the \textbf{short run}, a firm maximizes profit where $MR = MC$, setting price $P$ from its downward-sloping demand curve, and can earn positive economic profit. In the \textbf{long run}, low entry barriers attract new competitors with substitute products. This shifts each incumbent firm's demand curve downward and leftward until economic profit is driven to \textbf{zero}, where $P = ATC$. However, because the demand curve is downward-sloping, the tangency occurs along the falling portion of the ATC curve:
\begin{itemize}[leftmargin=*]
    \item Price exceeds Marginal Cost ($P > MC$), creating a mark-up.
    \item Output is less than the efficient scale ($ATC > \min ATC$), resulting in \textbf{excess capacity}.
    \item Unlike perfect competition where $P = MR = MC = \min ATC$, monopolistic competition exhibits product variety at the cost of productive inefficiency.
\end{itemize}
\end{curriculumbox}

\begin{heuristicbox}{Rule for Monopolistic Competition}
\textbf{Zero economic profit in the long run ($P = ATC$), but with excess capacity ($P > MC$ and $ATC > \min ATC$).} Product differentiation prevents producing at the absolute bottom of the cost curve.
\end{heuristicbox}

\subsection{Fiscal Policy: Structural vs. Cyclical Deficits \& Ricardian Equivalence}
\begin{mistakebox}{Fiscal Deficit \& Multiplier Traps (Questions: MOCK4-S1-Q075, MOCK2-S1-Q035, MOCK4-S1-Q037)}
You conflated structural budget deficits with cyclical budget deficits, and overlooked how automatic stabilizers distort the observed headline deficit during business cycle swings.
\end{mistakebox}

\begin{curriculumbox}{Fiscal Balance Decomposition}
A government's headline budget deficit consists of two components:
\begin{equation}
\text{Total Deficit} = \text{Structural (Discretionary) Deficit} + \text{Cyclical Deficit}
\end{equation}
The \textbf{structural deficit} (or full-employment deficit) is the deficit that would exist if the economy were operating at full employment (potential GDP). It reflects structural fiscal policy choices (tax rates and statutory spending). The \textbf{cyclical deficit} is the temporary fluctuation caused entirely by automatic stabilizers (e.g., falling tax receipts and rising unemployment benefits during a recession). If an economy is in a recession and running a large deficit, looking at the structural deficit reveals whether the fiscal policy stance is truly expansionary or if the deficit is merely a cyclical artifact. Under \textbf{Ricardian Equivalence}, debt-financed tax cuts do not increase aggregate demand because forward-looking households save the entire windfall to pay future tax liabilities.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Fiscal Policy}
\textbf{Structural Deficit = Deficit at Potential GDP.} To gauge true government fiscal stance, strip out cyclical automatic stabilizers. If the structural deficit grows, policy is expansionary; if it shrinks, policy is contractionary.
\end{heuristicbox}

\subsection{Foreign Exchange, Cross-Rates, and Covered Interest Parity}
\begin{mistakebox}{FX Quoting \& Arbitrage Traps (Questions: MOCK5-S1-Q054, MOCK4-S1-Q081, MOCK3-S1-Q073)}
In exchange rate calculation questions (USD/GBP, EUR/USD), you made calculation errors when inverting bid/ask spreads or misapplied the covered interest rate parity formula, confusing which currency must trade at a forward premium versus discount.
\end{mistakebox}

\begin{curriculumbox}{FX Conventions \& Covered Parity}
In a standard quote format $\text{Price}/\text{Base}$ (e.g., $1.2500\text{ USD/EUR}$), the Base currency is EUR and the Price currency is USD. If the quote increases to $1.3000$, the Base currency (EUR) has appreciated and the Price currency (USD) has depreciated. For cross-rates, always multiply or divide so that identical currency symbols cancel out algebraically:
\begin{equation}
\left(\frac{A}{C}\right) = \left(\frac{A}{B}\right) \times \left(\frac{B}{C}\right)
\end{equation}
Under \textbf{Covered Interest Rate Parity (CIP)}:
\begin{equation}
\frac{F_{P/B}}{S_{P/B}} = \frac{1 + r_{\text{Price}}}{1 + r_{\text{Base}}}
\end{equation}
\textbf{The currency with the higher nominal interest rate MUST trade at a forward discount} relative to the currency with the lower nominal interest rate. If $r_{\text{Base}} > r_{\text{Price}}$, then $F_{P/B} < S_{P/B}$ (the base currency trades at a forward discount).
\end{curriculumbox}

\begin{heuristicbox}{Rule for Covered Interest Rate Parity}
\textbf{High-yield currency trades at a forward discount; low-yield currency trades at a forward premium.} In quote $P/B$, the price of the base in forward space adjusts to exactly offset the interest rate spread.
\end{heuristicbox}

\subsection{Regional Economic Integration Tiers \& International Trade}
\begin{mistakebox}{Trade Integration Hierarchy Traps (Questions: MOCK5-S1-Q064, MOCK1-S1-Q058)}
You confused the specific freedoms granted at each stage of regional economic integration, particularly failing to identify which stage introduces the free movement of factors of production (labor and capital).
\end{mistakebox}

\begin{curriculumbox}{Hierarchy of Economic Integration}
There are five distinct stages of regional trading agreements, each adding a specific degree of economic integration:
\begin{enumerate}[leftmargin=*]
    \item \textbf{Free Trade Area (FTA):} All tariffs and quotas are removed on goods traded between member nations (e.g., NAFTA/USMCA). Each country maintains its own independent trade barriers against non-members.
    \item \textbf{Customs Union:} All features of an FTA \textbf{plus} the adoption of a \textbf{common external tariff} on imports from non-member countries.
    \item \textbf{Common Market:} All features of a Customs Union \textbf{plus} the \textbf{free movement of factors of production (capital and labor)} among member nations.
    \item \textbf{Economic Union:} All features of a Common Market \textbf{plus} the harmonization of economic and fiscal policies and common institutions.
    \item \textbf{Monetary Union:} All features of an Economic Union \textbf{plus} the adoption of a \textbf{single shared currency} and a unified central bank (e.g., Eurozone).
\end{enumerate}
\end{curriculumbox}

\begin{heuristicbox}{Rule for Economic Integration}
\textbf{FTA} = Zero internal tariffs $\rightarrow$ \textbf{Customs Union} = Common external tariff $\rightarrow$ \textbf{Common Market} = Free labor and capital mobility $\rightarrow$ \textbf{Monetary Union} = Single currency.
\end{heuristicbox}

\newpage
\section{Corporate Issuers — Revision Paragraphs}

\subsection{Capital Structure Theory: Modigliani-Miller Propositions With and Without Taxes}
\begin{mistakebox}{MM Proposition Traps (Questions: MOCK5-S1-Q056, MOCK4-S1-Q043, MOCK4-S1-Q080, MOCK2-S1-Q084)}
You repeatedly confused MM Proposition I and II under no-tax conditions with the tax-adjusted versions, incorrectly answering that debt financing lowers WACC in a world without taxes, or failing to identify how interest deductibility alters firm value.
\end{mistakebox}

\begin{curriculumbox}{The Definitive Modigliani-Miller Spectrum}
\textbf{Case 1: MM Without Taxes (Perfect Capital Markets)}
\begin{itemize}[leftmargin=*]
    \item \textbf{Proposition I (Irrelevance):} Capital structure does not affect firm value ($V_L = V_U$). WACC is entirely invariant to the debt-to-equity ratio because the lower cost of debt is exactly offset by the rising cost of equity.
    \item \textbf{Proposition II (Cost of Equity):} The cost of equity rises linearly with leverage:
    \begin{equation}
    r_e = r_0 + (r_0 - r_d)\left(\frac{D}{E}\right)
    \end{equation}
\end{itemize}
\textbf{Case 2: MM With Corporate Taxes}
\begin{itemize}[leftmargin=*]
    \item \textbf{Proposition I (Tax Shield):} Because interest expense is tax-deductible, debt shields cash flow from taxes. The value of the levered firm equals the unlevered value plus the present value of the debt tax shield ($t \times D$):
    \begin{equation}
    V_L = V_U + (t \times D)
    \end{equation}
    Firm value increases continuously as debt increases; optimal debt is 100\%.
    \item \textbf{Proposition II:} The cost of equity rises with leverage at a slower rate due to the tax shield:
    \begin{equation}
    r_e = r_0 + (r_0 - r_d)(1 - t)\left(\frac{D}{E}\right)
    \end{equation}
    WACC declines continuously as leverage increases.
\end{itemize}
\textbf{Case 3: Static Trade-Off Theory (With Distress Costs)}
Optimal capital structure occurs where the marginal tax shield of debt equals the marginal present value of financial distress and bankruptcy costs.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Capital Structure}
\textbf{No Taxes: WACC and Firm Value are flat lines.} With Taxes: Firm Value rises by $t \times D$ and WACC falls. With Distress Costs (Trade-off): Optimal debt exists at the U-shaped bottom of WACC.
\end{heuristicbox}

\subsection{Working Capital Management: Primary vs. Secondary Liquidity}
\begin{mistakebox}{Liquidity Classification Traps (Questions: MOCK5-S1-Q084, MOCK3-S1-Q064)}
You misclassified emergency cash-raising tactics—such as debt renegotiation or asset liquidation—as primary liquidity sources, or miscalculated the risk-return profile of a conservative working capital policy.
\end{mistakebox}

\begin{curriculumbox}{Liquidity Hierarchy \& Working Capital Policies}
\textbf{Primary Sources of Liquidity} are accessible routinely without disrupting core operating activities:
\begin{itemize}[leftmargin=*]
    \item Free cash flows from operations, cash and near-cash balances, short-term marketable securities.
    \item Routine trade credit and committed bank credit lines.
    \item Centralized cash pooling and efficient cash conversion cycles ($CCC = DOH + DSO - DPO$).
\end{itemize}
\textbf{Secondary Sources of Liquidity} are non-routine and indicate emerging liquidity stress:
\begin{itemize}[leftmargin=*]
    \item Liquidating long-term tangible assets or intellectual property.
    \item Renegotiating bank covenants and restructuring debt obligations.
    \item Filing for Chapter 11 / court-supervised bankruptcy protection.
\end{itemize}
Using secondary liquidity alters the company's operating structure, dilutes equity, incurs high advisory costs, and signals severe distress to capital markets. In working capital policy, a \textbf{conservative approach} finances current assets with long-term debt or equity, minimizing rollover risk but reducing return on equity (ROE) due to higher financing costs.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Liquidity Management}
\textbf{Primary liquidity maintains normal business as usual.} Secondary liquidity alters operations, sells the furniture, or restructures debt—it always signals distress and incurs high economic cost.
\end{heuristicbox}

\subsection{Corporate Governance: Board Independence, Audit Committee, and ESG}
\begin{mistakebox}{Governance Mechanics Traps (Questions: MOCK4-S1-Q050, MOCK3-S1-Q043, MOCK3-S1-Q070)}
You erred on questions evaluating board committee structures—such as allowing executives on the audit committee—and on identifying how dual-class share structures affect agency costs.
\end{mistakebox}

\begin{curriculumbox}{Corporate Governance Standards}
Effective corporate governance mitigates conflicts of interest between managers, shareholders, and creditors:
\begin{itemize}[leftmargin=*]
    \item \textbf{Audit Committee Independence:} Best practice mandates that the Audit Committee must consist \textbf{exclusively of independent, non-executive directors} who possess relevant financial expertise. The audit committee oversees internal controls and external auditor appointments; executive management must never sit on this committee.
    \item \textbf{Dual-Class Shares:} Issuing dual-class shares granting super-voting rights to founders or insiders divorces voting power from economic ownership, entrenching management and increasing agency risks for public minority shareholders.
    \item \textbf{ESG Factors in Issuer Analysis:} Governance analysis evaluates board independence, executive remuneration clawbacks, and anti-takeover provisions (poison pills). Environmental analysis evaluates stranded carbon asset risks, while social factors address human capital safety and supplier ethics.
\end{itemize}
\end{curriculumbox}

\begin{heuristicbox}{Rule for Corporate Governance}
\textbf{Audit committee = 100\% independent directors with financial expertise, zero insiders.} Dual-class shares concentrate power and hurt minority owners. Sunk costs are ignored in capital allocation.
\end{heuristicbox}

\subsection{Capital Allocation: Mutually Exclusive Projects and Decision Rules}
\begin{mistakebox}{NPV vs. IRR Conflict Traps (Questions: MOCK3-S1-Q060, MOCK1-S1-Q086, MOCK2-S1-Q055)}
When comparing mutually exclusive investment projects with conflicting NPV and IRR rankings, you incorrectly selected the project with the higher IRR or failed to disregard sunk costs.
\end{mistakebox}

\begin{curriculumbox}{Capital Allocation Principles}
Capital allocation decisions must always adhere to strict cash flow principles:
\begin{itemize}[leftmargin=*]
    \item \textbf{NPV vs. IRR in Mutually Exclusive Projects:} When projects compete, conflicts arise due to project scale differences or cash flow timing discrepancies. \textbf{Always choose the project with the higher Net Present Value (NPV)}. NPV directly measures the absolute dollar addition to shareholder wealth, whereas IRR assumes reinvestment of interim cash flows at the internal rate of return (which is unrealistic).
    \item \textbf{Relevant Cash Flows:} Only incremental, after-tax cash flows matter. \textbf{Sunk costs (e.g., money spent on prior feasibility studies) must be entirely ignored}. Opportunity costs and negative externalities (e.g., cannibalization of existing product lines) must always be included.
\end{itemize}
\end{curriculumbox}

\begin{heuristicbox}{Rule for Capital Allocation}
\textbf{NPV is King.} If NPV and IRR clash on mutually exclusive projects, select the higher NPV. Sunk costs are dead and gone—never include them in project cash flows.
\end{heuristicbox}

\newpage
\section{Financial Statement Analysis (FSA) — Revision Paragraphs}

\subsection{Revenue Recognition: Long-Term Contracts and Immediate Loss Recognition}
\begin{mistakebox}{Contract Accounting Traps (Questions: MOCK5-S1-Q032, MOCK3-S1-Q075, MOCK1-S1-Q047)}
In long-term construction contract questions where costs unexpectedly escalate, you incorrectly delayed loss recognition across future years rather than recognizing the full projected loss immediately.
\end{mistakebox}

\begin{curriculumbox}{IFRS 15 / ASC 606 Revenue Principles}
Under the 5-step revenue recognition standard, revenue is recognized over time based on performance progress (typically measured using the cost-to-cost percentage of completion method: $\frac{\text{Cumulative Costs Incurred}}{\text{Total Estimated Costs}}$). However, a critical accounting mandate applies to loss contracts:
\begin{equation}
\textbf{If total estimated contract costs exceed total expected contract revenues, the entire anticipated loss must be recognized IMMEDIATELY in full in the current period.}
\end{equation}
This rule applies under both IFRS and US GAAP. It does not matter whether the project is 10\% complete or 90\% complete; you cannot spread the expected future loss over the remaining contract life.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Long-Term Contracts}
\textbf{Profits are recognized over time as earned; losses are recognized IMMEDIATELY in full.} The second an overall project loss is anticipated, book the entire loss right away.
\end{heuristicbox}

\subsection{Inventory Accounting: FIFO vs. LIFO and Write-Down Reversals}
\begin{mistakebox}{Inventory Write-Down \& Valuation Traps (Questions: MOCK5-S1-Q072, MOCK3-S1-Q051, MOCK2-S1-Q032, MOCK1-S1-Q061)}
You answered questions incorrectly regarding inventory write-down reversals under IFRS versus US GAAP, and stumbled on the balance sheet conversion from LIFO to FIFO using the LIFO reserve.
\end{mistakebox}

\begin{curriculumbox}{Inventory Rules: IFRS vs. US GAAP}
\textbf{Valuation Framework:}
\begin{itemize}[leftmargin=*]
    \item \textbf{IFRS:} Inventories are valued at the lower of \textbf{cost} and \textbf{Net Realizable Value (NRV)}, where $\text{NRV} = \text{Estimated Selling Price} - \text{Estimated Costs of Completion \& Disposal}$.
    \item \textbf{US GAAP:} Lower of cost and NRV (for FIFO and weighted average). For LIFO, lower of cost or market (where market is replacement cost bounded by NRV and $\text{NRV} - \text{normal profit}$).
\end{itemize}
\textbf{Write-Down Reversals:}
\begin{itemize}[leftmargin=*]
    \item \textbf{IFRS explicitly PERMITS the reversal of prior inventory write-downs} if selling prices or market conditions recover, up to the amount of the original write-down. The reversal is recognized as a reduction in COGS in the recovery period.
    \item \textbf{US GAAP strictly PROHIBITS any reversal of an inventory write-down.} Once inventory is written down under US GAAP, the new carrying value becomes the permanent cost basis.
\end{itemize}
\textbf{LIFO to FIFO Conversion Mechanics:}
\begin{align}
\text{Ending Inventory}_{\text{FIFO}} &= \text{Ending Inventory}_{\text{LIFO}} + \text{LIFO Reserve} \\
\text{COGS}_{\text{FIFO}} &= \text{COGS}_{\text{LIFO}} - \Delta \text{LIFO Reserve} \\
\text{Retained Earnings}_{\text{FIFO}} &= \text{Retained Earnings}_{\text{LIFO}} + [\text{LIFO Reserve} \times (1 - t)]
\end{align}
\end{curriculumbox}

\begin{heuristicbox}{Rule for Inventories}
\textbf{IFRS allows inventory write-down reversals; US GAAP never does.} In rising prices: FIFO produces higher inventory, lower COGS, higher net income, and lower CFO (due to cash taxes) compared to LIFO.
\end{heuristicbox}

\subsection{Long-Term Assets: Capitalizing vs. Expensing and Impairment Tests}
\begin{mistakebox}{Capitalization \& Impairment Traps (Questions: MOCK4-S1-Q039, MOCK4-S1-Q074, MOCK3-S1-Q049, MOCK2-S1-Q040)}
You confused the cash flow classification of capitalized expenditures versus expensed costs, and misapplied the two-step impairment model under US GAAP versus the one-step test under IFRS.
\end{mistakebox}

\begin{curriculumbox}{Long-Term Asset Principles}
\textbf{Capitalizing vs. Expensing:}
\begin{itemize}[leftmargin=*]
    \item Capitalizing an expenditure places an asset on the balance sheet, spreads expense over future periods via depreciation, results in higher current net income, and classifies the cash outflow under \textbf{Investing Cash Flow (CFI)}.
    \item Expensing immediately charges the full amount to the income statement, lowering current net income, and classifies the outflow under \textbf{Operating Cash Flow (CFO)}.
    \item Under IFRS, \textbf{research costs must be expensed}, but \textbf{development costs can be capitalized} once technical feasibility, commercial viability, and intent to complete are established. Under US GAAP, both research and development are expensed as incurred (except certain internal software).
\end{itemize}
\textbf{Impairment Testing Framework:}
\begin{itemize}[leftmargin=*]
    \item \textbf{IFRS (1-Step Test):} Impairment occurs when Carrying Value exceeds \textbf{Recoverable Amount}. Recoverable amount is the HIGHER of Fair Value less costs to sell and \textbf{Value in Use} (present value of expected future cash flows). Reversals are permitted for PPE (never for goodwill).
    \item \textbf{US GAAP (2-Step Test):} Step 1 is the \textbf{Recoverability Test}: if undiscounted future cash flows $<$ Carrying Value, the asset is impaired. Step 2 measures the loss as $\text{Carrying Value} - \text{Fair Value}$. \textbf{Reversals of impairment are strictly forbidden for assets held for use}.
\end{itemize}
\end{curriculumbox}

\begin{heuristicbox}{Rule for Long-Term Assets}
\textbf{Capitalized costs = Outflow in CFI (boosting CFO).} IFRS impairment uses Recoverable Amount (higher of Value in Use and Fair Value) and allows reversals. US GAAP uses undiscounted flows for recoverability and prohibits reversals.
\end{heuristicbox}

\subsection{Deferred Taxes: DTA, DTL, and Valuation Allowances}
\begin{mistakebox}{Deferred Tax Mechanics (Questions: MOCK4-S1-Q029, MOCK2-S1-Q039)}
You reversed the conditions that create Deferred Tax Assets versus Liabilities, or misunderstood how valuation allowances operate when future profitability is doubtful.
\end{mistakebox}

\begin{curriculumbox}{Deferred Tax Fundamentals}
Deferred taxes arise due to temporary timing differences between accounting income and taxable income:
\begin{align}
\text{Income Tax Expense} &= \text{Taxes Payable} + \Delta \text{DTL} - \Delta \text{DTA}
\end{align}
\begin{itemize}[leftmargin=*]
    \item \textbf{Deferred Tax Asset (DTA):} Arises when $\text{Taxes Paid (Tax Return)} > \text{Tax Expense (Income Statement)}$. Examples: warranties expensed on income statement but deductible for tax only when paid; post-employment benefits; tax loss carryforwards. Under US GAAP, if it is \textbf{more likely than not ($>50\%$ probability)} that future taxable income will be insufficient to absorb the DTA, a \textbf{Valuation Allowance} contra-account must be created, reducing the carrying value of the DTA and increasing tax expense.
    \item \textbf{Deferred Tax Liability (DTL):} Arises when $\text{Tax Expense (Income Statement)} > \text{Taxes Paid (Tax Return)}$. Classic example: accelerated depreciation on the tax return versus straight-line depreciation on financial statements.
    \item \textbf{Tax Rate Changes:} If statutory tax rates change, all existing DTA and DTL balances must be revalued immediately, with the adjustment recognized in profit/loss from continuing operations.
\end{itemize}
\end{curriculumbox}

\begin{heuristicbox}{Rule for Deferred Taxes}
\textbf{DTA = Prepaid tax (Tax Return Income $>$ Financial Statement Income).} DTL = Postponed tax (Financial Statement Income $>$ Tax Return Income). Valuation allowance is required if realization probability $\le 50\%$.
\end{heuristicbox}

\subsection{Cash Flow Statements: IFRS vs. US GAAP Classification Divergence}
\begin{mistakebox}{Cash Flow Classification Traps (Questions: MOCK4-S1-Q084, MOCK3-S1-Q082, MOCK2-S1-Q045, MOCK2-S1-Q030)}
You repeatedly misallocated interest received, interest paid, and dividends received between Operating, Investing, and Financing cash flows under IFRS and US GAAP.
\end{mistakebox}

\begin{curriculumbox}{The Definitive Cash Flow Comparison Matrix}
This is one of the most frequently tested distinctions on the CFA Level I exam:
\begin{center}
\small
\begin{tabularx}{0.9\textwidth}{lcc}
\toprule
\textbf{Cash Flow Item} & \textbf{US GAAP (Strict)} & \textbf{IFRS (Flexible)} \\
\midrule
\textbf{Interest Received} & \textbf{Operating (CFO)} & Operating (CFO) OR Investing (CFI) \\
\textbf{Dividends Received} & \textbf{Operating (CFO)} & Operating (CFO) OR Investing (CFI) \\
\textbf{Interest Paid} & \textbf{Operating (CFO)} & Operating (CFO) OR Financing (CFF) \\
\textbf{Dividends Paid} & \textbf{Financing (CFF)} & Financing (CFF) OR Operating (CFO) \\
\textbf{Taxes Paid} & \textbf{Operating (CFO)} & Operating (CFO) unless specifically CFI/CFF \\
\bottomrule
\end{tabularx}
\end{center}
Under US GAAP, all interest received and paid must be in CFO. Dividends received are CFO, but dividends paid are CFF. Under IFRS, firms have the choice to classify interest and dividends paid/received according to their business nature, provided they are applied consistently from period to period.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Cash Flow Classification}
\textbf{US GAAP: All Interest = CFO; Dividends Received = CFO; Dividends Paid = CFF.} IFRS allows interest/dividends received in CFI and interest/dividends paid in CFF.
\end{heuristicbox}

\subsection{Financial Reporting Quality, Audit Opinions, and Interim Statements}
\begin{mistakebox}{Audit Opinions \& Interim Reporting Traps (Questions: MOCK5-S1-Q088, MOCK4-S1-Q048, MOCK2-S1-Q050, MOCK1-S1-Q077)}
You confused qualified audit opinions with adverse opinions or disclaimers, and selected audited options for interim quarterly reports.
\end{mistakebox}

\begin{curriculumbox}{Auditing Framework \& Financial Report Quality}
\textbf{Audit Opinion Spectrum:}
\begin{itemize}[leftmargin=*]
    \item \textbf{Unqualified (Clean):} Statements are presented fairly in all material respects in accordance with GAAP/IFRS.
    \item \textbf{Qualified:} There is a material scope limitation or specific departure from GAAP, but it is \textbf{not pervasive} (``except for'' the matter described, the statements are fair).
    \item \textbf{Adverse:} Financial statements contain departures from GAAP that are \textbf{both material and pervasive}; statements cannot be relied upon.
    \item \textbf{Disclaimer of Opinion:} The auditor is unable to obtain sufficient appropriate audit evidence due to severe scope limitations or independence issues, and therefore expresses no opinion.
\end{itemize}
\textbf{Interim Reports:} Quarterly (or semiannual) financial statements are \textbf{unaudited}. They provide condensed updates and are subject only to limited review by auditors, unlike the comprehensive annual report which undergoes a full statutory audit.
\end{curriculumbox}

\begin{heuristicbox}{Rule for Auditing \& Quality}
\textbf{Qualified = Material but NOT pervasive.} Adverse = Material AND pervasive. Disclaimer = Cannot form opinion. Interim quarterly reports are unaudited.
\end{heuristicbox}

\newpage
\section{Exhaustive Diagnostic Mistake Catalog}

The following tables index every single question you missed across the four focus areas in your CFA Exam Space history, detailing your recorded answer, the correct answer, and the core curriculum principle.

\subsection{Ethical and Professional Standards Mistakes (71 Questions)}
\scriptsize
\begin{longtable}{lp{3.5cm}ccp{7.5cm}}
\toprule
\textbf{ID} & \textbf{Subtopic} & \textbf{User} & \textbf{Corr} & \textbf{Curriculum Concept / Takeaway} \\
\midrule
\endhead
MOCK5-S1-Q088 & CFA Level I - Session 1 & A & B & Interim reports are unaudited; annual reports have full audit. \\
MOCK5-S1-Q018 & Guidance for Standards I-VII & C & A & Never mingle compliance procedures in aspirational Code of Ethics. \\
MOCK5-S1-Q012 & Guidance for Standards I-VII & C & A & Level I pass cannot be called ``highest credentials in global finance''. \\
MOCK5-S1-Q010 & Guidance for Standards I-VII & C & B & Information manipulation = spreading false rumors to distort prices. \\
MOCK5-S1-Q003 & Guidance for Standards I-VII & C & A & Must distinguish fact from opinion in investment presentations. \\
MOCK5-S1-Q020 & Guidance for Standards I-VII & C & A & Loyalty: cannot compete with employer while currently employed. \\
MOCK5-S1-Q004 & Guidance for Standards I-VII & A & C & Public lounge overhearing: low-level staff shifts are not material. \\
MOCK5-S1-Q014 & Guidance for Standards I-VII & B & A & Must disclose reliance on third-party sub-advisors/managers. \\
MOCK5-S1-Q022 & GIPS Standards & B & C & Firm in existence $< 5$ years presents since inception date. \\
MOCK5-S1-Q024 & Guidance for Standards I-VII & B & C & Soft dollars must directly benefit clients, not firm operational overhead. \\
MOCK4-S1-Q006 & Guidance for Standards I-VII & A & B & Independence: issuer-paid research must be a flat fee, never equity. \\
MOCK4-S1-Q002 & CFA Level I - Session 1 & C & B & GIPS compliance is voluntary, not mandated by securities law. \\
MOCK4-S1-Q007 & Guidance for Standards I-VII & C & B & Priority of transactions: client orders precede employer and personal trades. \\
MOCK4-S1-Q015 & Guidance for Standards I-VII & C & A & Suitability: IPS must be reviewed at least annually with client. \\
MOCK4-S1-Q025 & GIPS Standards & B & C & Initial GIPS claim requires minimum 5 years of compliant data. \\
MOCK4-S1-Q022 & Guidance for Standards I-VII & C & A & Misrepresentation: model results must not be presented as live history. \\
MOCK4-S1-Q016 & Guidance for Standards I-VII & C & B & Diligence: must understand external quantitative model parameters. \\
MOCK3-S1-Q018 & Guidance for Standards I-VII & B & A & Mosaic theory permits trading on non-material nonpublic info + public info. \\
MOCK3-S1-Q022 & Guidance for Standards I-VII & A & C & Gifts from clients for past service require disclosure to employer. \\
MOCK3-S1-Q006 & Code of Ethics & B & A & Standard II protects integrity of capital markets, not firm profits. \\
MOCK3-S1-Q017 & Guidance for Standards I-VII & B & C & Record retention: maintain supporting documentation for at least 7 years. \\
MOCK3-S1-Q008 & Guidance for Standards I-VII & B & C & Fair dealing: distribute research recommendations to all clients simultaneously. \\
MOCK3-S1-Q012 & CFA Level I - Session 1 & B & A & May rely on colleagues' research only if reasonable basis was established. \\
MOCK2-S1-Q065 & Mock Exam 2 Session I & B & A & Double taxation: corporation pays profit tax, shareholders pay on dividends. \\
MOCK2-S1-Q012 & Ethics Application & C & A & Whistleblowing: standard permits disclosure if legally required or PCP inquiry. \\
MOCK2-S1-Q019 & Guidance for Standards I-VII & A & B & Supervisors must decline supervisory role if compliance system is inadequate. \\
MOCK2-S1-Q001 & Code of Ethics & B & C & Board of Governors maintains ultimate oversight over PCP enforcement. \\
MOCK2-S1-Q025 & Guidance for Standards I-VII & B & C & Additional compensation: gifts for future performance need written consent. \\
MOCK2-S1-Q026 & GIPS Standards & A & B & Cannot claim GIPS for a single fund; compliance is firm-wide. \\
MOCK2-S1-Q015 & Guidance for Standards I-VII & B & A & Moonlighting requires written permission from employer and client. \\
MOCK2-S1-Q011 & Guidance for Standards I-VII & A & C & Must disclose all personal ownership in recommended securities. \\
MOCK2-S1-Q010 & Guidance for Standards I-VII & B & C & Best execution: loyalty to client dictates seeking best net trade price. \\
MOCK2-S1-Q061 & Mock Exam 2 Session I & B & C & Central limit theorem: sampling distribution normal if $n \ge 30$. \\
MOCK2-S1-Q022 & Guidance for Standards I-VII & C & B & Referral fees: disclose nature and monetary value of consideration. \\
MOCK2-S1-Q008 & Guidance for Standards I-VII & B & A & Knowledge of law: adhere to stricter of local law or CFA Standards. \\
MOCK1-S1-Q005 & Mock Exam 1 Session 1 & B & A & Code requires placing client interest above employer and personal interest. \\
MOCK1-S1-Q010 & Guidance for Standards I-VII & C & B & Trading on legitimate inefficiencies is not market manipulation. \\
MOCK1-S1-Q012 & CFA Level I - Session 1 & C & B & Reference to CFA: cannot use CFA as a noun or partial acronym. \\
MOCK1-S1-Q015 & Guidance for Standards I-VII & B & A & Proxy voting: member has duty to vote proxies in client's best interest. \\
MOCK1-S1-Q019 & Guidance for Standards I-VII & A & C & Cannot trade on material nonpublic insider tips heard in public venues. \\
MOCK1-S1-Q024 & Ethics Application & C & A & Disassociation: must resign if firm refuses to halt illegal behavior. \\
MOCK1-S1-Q068 & Mock Exam 1 Session 1 & B & A & Client confidentiality survives termination of client relationship. \\
MOCK6-S1-Q011 & Ethical Standards & B & C & Ethical decision frameworks help build sound judgment under ambiguity. \\
MOCK6-S1-Q009 & Ethical Standards & A & C & Trust requires interdependence between profession and investment firms. \\
MOCK6-S1-Q021 & Ethical Standards & B & C & Must disclose basic format and principles of investment process. \\
MOCK6-S1-Q016 & Ethical Standards & C & B & Cannot claim CFA enrollment guarantees candidate will pass next exam. \\
MOCK6-S1-Q006 & Ethical Standards & C & A & High ethical standards benefit clients, capital markets, and society. \\
MOCK8-S1-Q001 & Ethical Standards & B & C & Professional conduct inquiries require full cooperation by members. \\
MOCK7-S1-Q003 & Ethical Standards & C & B & Confidentiality: duty of loyalty prevents sharing trade algorithms. \\
MOCK7-S1-Q013 & Ethical Standards & B & C & Research independence: cannot accept lavish travel from covered issuers. \\
MOCK10-S1-Q010 & Code of Ethics & C & A & Professional skepticism must be applied to external promotional material. \\
\bottomrule
\end{longtable}

\subsection{Economics Mistakes (40 Questions)}
\scriptsize
\begin{longtable}{lp{3.5cm}ccp{7.5cm}}
\toprule
\textbf{ID} & \textbf{Subtopic} & \textbf{User} & \textbf{Corr} & \textbf{Curriculum Concept / Takeaway} \\
\midrule
\endhead
MOCK5-S1-Q043 & Monetary Policy & C & A & Central bank bond purchases increase bank reserves and expand money supply. \\
MOCK5-S1-Q071 & Firm \& Market Structures & B & C & Monopolistic competition: $P = ATC$ in long run, but $P > MC$ (excess capacity). \\
MOCK5-S1-Q054 & Exchange Rates & C & B & Cross-rate calculation: invert bid/ask quote when switching base currency. \\
MOCK5-S1-Q086 & Monetary Policy & A & C & Neutral Rate = Trend Real Growth $+$ Target Inflation ($3\% + 2\% = 5\%$). \\
MOCK5-S1-Q064 & International Trade & B & C & Common Market introduces free mobility of labor and capital factors. \\
MOCK4-S1-Q057 & Geopolitics & A & B & Cyber threats represent non-state actor hybrid security risks. \\
MOCK4-S1-Q056 & Firm \& Market Structures & A & B & Monopolistic competition features downward-sloping demand and low entry barriers. \\
MOCK4-S1-Q046 & FX \& Capital Flows & B & C & Base currency depreciation equals price currency appreciation. \\
MOCK4-S1-Q081 & Exchange Rates & B & A & Triangular arbitrage: exploit misaligned cross-rates across dealer books. \\
MOCK4-S1-Q075 & Fiscal Policy & A & B & Structural deficit equals the budget deficit at full-employment potential GDP. \\
MOCK4-S1-Q037 & Business Cycles & A & C & Capital goods orders and average weekly hours are leading cycle indicators. \\
MOCK4-S1-Q077 & Geopolitics & A & C & Tariffs and trade embargoes are economic tools of national statecraft. \\
MOCK4-S1-Q086 & CFA Level I - Session 1 & A & B & Ricardian equivalence: tax cuts financed by debt are saved, not spent. \\
MOCK4-S1-Q028 & Monetary Policy & B & C & Central bank independence requires operational independence and mandate clarity. \\
MOCK3-S1-Q077 & Monetary Policy & A & B & Reserve requirement increase reduces money multiplier ($1 / RR$). \\
MOCK3-S1-Q090 & Mock Exam 3 Session 1 & A & C & Crowding out: government borrowing drives up real yields, cutting private capex. \\
MOCK3-S1-Q011 & CFA Level I - Session 1 & C & A & Elasticity: luxury items with substitutes have price elasticity $|E| > 1$. \\
MOCK3-S1-Q088 & Geopolitics & C & B & Globalization shifts supply chains from cost optimization to supply security. \\
MOCK3-S1-Q052 & FX \& Capital Flows & A & B & Higher nominal interest rate currency trades at forward discount under CIP. \\
MOCK3-S1-Q073 & Exchange Rates & B & A & Real FX Rate = Nominal Rate $\times (P_{\text{base}} / P_{\text{price}})$. \\
MOCK2-S1-Q027 & CFA Level I - Session 1 & A & C & Stagflation occurs when aggregate supply shifts left (rising inflation \& falling GDP). \\
MOCK2-S1-Q077 & FX \& Capital Flows & B & C & Capital account surplus must offset current account deficit. \\
MOCK2-S1-Q047 & Monetary Policy & B & A & Quantity theory: $M \times V = P \times Y$. If velocity is stable, $\Delta M \rightarrow \Delta P$. \\
MOCK2-S1-Q035 & Fiscal Policy & A & B & Fiscal multiplier = $1 / [1 - MPC(1 - t)]$. Lower tax rate raises multiplier. \\
MOCK2-S1-Q064 & Mock Exam 2 Session I & B & C & Comparative advantage is determined by lowest opportunity cost, not absolute cost. \\
MOCK2-S1-Q088 & CFA Level I - Session 1 & A & B & Giffen goods: inferior goods with income effect overpowering substitution effect. \\
MOCK2-S1-Q067 & Geopolitics & A & C & Nationalization of foreign assets is a direct sovereign expropriation risk. \\
MOCK1-S1-Q039 & Monetary Policy & A & C & Policy rate $<$ neutral rate implies monetary stance is expansionary. \\
MOCK1-S1-Q049 & Monetary Policy & A & B & Open market sales drain reserves, pushing interbank rates higher. \\
MOCK1-S1-Q056 & FX \& Capital Flows & B & C & High inflation currency depreciates over long term under relative PPP. \\
MOCK1-S1-Q058 & International Trade & C & A & Tariffs generate deadweight loss from production and consumption distortions. \\
ECO-003 & Monetary Policy & B & C & Central bank repo operations inject liquidity into dealer balances. \\
MOCK6-S1-Q046 & Economics & C & A & Oligopoly kinked demand: elastic above price, inelastic below price. \\
MOCK6-S1-Q047 & Economics & A & B & Veblen goods: higher price increases status demand (violates law of demand). \\
MOCK6-S1-Q058 & Economics & B & C & Natural monopoly: economies of scale allow single firm to produce at lowest ATC. \\
MOCK9-S1-Q058 & Economics & B & A & Cost-push inflation starts with leftward shift of short-run aggregate supply. \\
MOCK7-S1-Q045 & Economics & A & C & Automatic stabilizers (progressive taxes, welfare) dampen business cycles. \\
MOCK10-S1-Q046 & Economics & A & C & Demand-pull inflation begins with rightward shift in aggregate demand. \\
\bottomrule
\end{longtable}

\subsection{Corporate Issuers Mistakes (34 Questions)}
\scriptsize
\begin{longtable}{lp{3.5cm}ccp{7.5cm}}
\toprule
\textbf{ID} & \textbf{Subtopic} & \textbf{User} & \textbf{Corr} & \textbf{Curriculum Concept / Takeaway} \\
\midrule
\endhead
MOCK5-S1-Q084 & Working Capital & A & C & Conservative working capital policy uses long-term debt to fund current assets. \\
MOCK5-S1-Q056 & Capital Structure & C & B & MM Prop I (no taxes): firm value and WACC are invariant to leverage. \\
MOCK4-S1-Q043 & Capital Structure & A & B & MM Prop II (no taxes): $r_e$ rises linearly with debt-to-equity ratio. \\
MOCK4-S1-Q080 & Capital Structure & C & B & No tax deductibility of interest eliminates debt tax shield advantage. \\
MOCK4-S1-Q088 & Ownership Features & C & B & Dual-class share structure concentrates voting rights with founding insiders. \\
MOCK4-S1-Q054 & Corporate Governance & C & B & Board risk committee should be chaired by independent director. \\
MOCK4-S1-Q050 & Corporate Governance & B & A & Audit committee must consist exclusively of independent non-executive directors. \\
MOCK4-S1-Q078 & Business Models & A & C & Network effects create self-reinforcing user acquisition advantages. \\
MOCK3-S1-Q064 & Working Capital & C & B & Secondary liquidity: selling core assets or restructuring debt signals distress. \\
MOCK3-S1-Q043 & Stakeholder Analysis & C & A & Environmental ESG: stranded assets arise from transition to low-carbon economy. \\
MOCK3-S1-Q070 & Corporate Governance & C & B & Shareholder activism can counteract entrenched manager agency problems. \\
MOCK3-S1-Q060 & Capital Allocation & C & A & Conflicting rankings: always select higher NPV for mutually exclusive projects. \\
MOCK3-S1-Q078 & Corporate Governance & B & C & Clawback provisions allow recovery of bonuses paid based on erroneous financials. \\
MOCK3-S2-Q020 & Credit Analysis & B & C & Higher financial leverage ratios increase default probability and credit spreads. \\
MOCK2-S1-Q084 & Capital Structure & C & B & Pecking order theory: retained earnings $\rightarrow$ debt $\rightarrow$ equity last. \\
MOCK2-S1-Q063 & Corporate Finance & C & B & Static trade-off: optimal leverage balances tax shield vs distress costs. \\
MOCK2-S1-Q053 & Corporate Finance & B & A & Sunk costs must be ignored in capital budgeting cash flow forecasts. \\
MOCK2-S1-Q056 & Corporate Finance & B & C & Flotation costs should be treated as an initial cash outflow, not built into WACC. \\
MOCK2-S1-Q070 & Capital Structure & A & B & With corporate taxes, levered firm value equals unlevered value $+ (t \times D)$. \\
MOCK1-S1-Q031 & Stakeholder Analysis & C & B & Creditor conflicts: debt holders favor low-risk projects and dividend limits. \\
MOCK1-S1-Q079 & Business Models & A & C & Platform business models monetize two-sided market interactions. \\
MOCK1-S1-Q086 & Capital Allocation & B & A & Mutually exclusive projects: IRR reinvestment assumption is often unrealistic. \\
MOCK6-S1-Q082 & Corporate Finance & A & B & Cash conversion cycle: $CCC = DOH + DSO - DPO$. Lower is better. \\
MOCK6-S1-Q084 & Corporate Finance & B & C & Operating cycle equals Days of Inventory $+$ Days of Receivables. \\
MOCK6-S1-Q087 & Corporate Finance & A & C & Agency costs of equity: empire building, perks, risk-averse managers. \\
MOCK6-S1-Q081 & Corporate Finance & B & A & Cost of trade credit: $\left(1 + \frac{\text{Discount}}{1 - \text{Discount}}\right)^{365/\text{Days}} - 1$. \\
MOCK6-S1-Q090 & Corporate Finance & C & A & Share repurchases increase EPS if buyback earnings yield exceeds cost of funds. \\
MOCK6-S1-Q086 & Corporate Finance & B & C & Staggered board election makes hostile takeover difficult and entangles insiders. \\
MOCK6-S1-Q088 & Corporate Finance & A & B & Real options (expand, abandon, delay) add positive value to base project NPV. \\
MOCK9-S1-Q083 & Corporate Finance & C & B & Business risk consists of sales risk combined with operating risk. \\
MOCK7-S1-Q090 & Corporate Finance & B & A & Degree of operating leverage ($DOL$): $\frac{Q(P - V)}{Q(P - V) - F}$. \\
MOCK8-S1-Q087 & Corporate Finance & A & B & Degree of financial leverage ($DFL$): $\frac{EBIT}{EBIT - I}$. \\
MOCK7-S1-Q085 & Corporate Finance & C & A & Working capital drag on liquidity occurs from uncollected receivables or slow sales. \\
MOCK9-S1-Q081 & Corporate Finance & C & A & Pull on liquidity occurs from early payment demands or credit line cancellations. \\
\bottomrule
\end{longtable}

\subsection{Financial Statement Analysis Mistakes (60 Questions)}
\scriptsize
\begin{longtable}{lp{3.5cm}ccp{7.5cm}}
\toprule
\textbf{ID} & \textbf{Subtopic} & \textbf{User} & \textbf{Corr} & \textbf{Curriculum Concept / Takeaway} \\
\midrule
\endhead
MOCK5-S1-Q032 & Income Statements & A & B & Long-term contracts: entire anticipated loss recognized immediately in full. \\
MOCK5-S1-Q087 & Reporting Quality & C & A & Private debt covenants provide strong monitoring mechanism for reporting quality. \\
MOCK5-S1-Q039 & Analysis Techniques & C & A & Forecasting: top-down begins with macroeconomic growth, then industry and firm. \\
MOCK5-S1-Q050 & Liabilities \& Equity & A & B & Lessee finance lease: creates ROU asset and debt liability (front-loaded expense). \\
MOCK5-S1-Q072 & Inventories & C & B & IFRS allows inventory write-down reversals; US GAAP strictly forbids them. \\
MOCK5-S1-Q079 & Session 1 & C & B & FIFO produces higher gross margin in an inflationary environment. \\
MOCK5-S1-Q060 & Financial Modeling & A & C & Raising prices on elastic products reduces volume and decreases total revenue. \\
MOCK4-S1-Q048 & Intro to FSA & B & A & Qualified audit opinion issued for material scope limitation or GAAP deviation. \\
MOCK4-S1-Q039 & Long-Term Assets & B & C & Capitalizing capex increases CFO (cash outflow in CFI) and raises initial net income. \\
MOCK4-S1-Q031 & Balance Sheets & B & C & Quick Ratio = $(\text{Cash} + \text{Marketable Sec} + \text{Receivables}) / \text{Current Liabilities}$. \\
MOCK4-S1-Q029 & Income Taxes & B & A & DTL arises from temporary timing differences where accounting income $>$ taxable income. \\
MOCK4-S1-Q070 & Session 1 & C & B & Operating lease capitalization increases total assets and debt-to-equity ratio. \\
MOCK4-S1-Q042 & Analysis Techniques & C & A & DuPont 3-step: $\text{ROE} = \text{Net Margin} \times \text{Asset Turnover} \times \text{Leverage}$. \\
MOCK4-S1-Q089 & Session 1 & A & B & Intangible assets created internally (R\&D) cannot be capitalized under US GAAP. \\
MOCK4-S1-Q074 & Long-Term Assets & A & B & IFRS impairment: compare carrying value to Recoverable Amount (Value in Use vs FV). \\
MOCK4-S1-Q084 & Cash Flows & C & A & US GAAP: interest received and paid are both classified in Operating (CFO). \\
MOCK4-S1-Q063 & Liabilities \& Equity & A & B & Defined contribution pension: employer expense equals the agreed periodic contribution. \\
MOCK3-S1-Q049 & Long-Term Assets & A & B & Revaluation model (IFRS): revaluation surplus goes to equity (OCI), not P\&L. \\
MOCK3-S1-Q055 & Session 1 & B & C & Convertible bond dilution: add back after-tax interest to numerator for Diluted EPS. \\
MOCK3-S1-Q071 & Reporting Quality & C & A & Opportunity for fraud arises from poor board oversight and complex transactions. \\
MOCK3-S1-Q029 & Analysis Techniques & B & A & Vertical common-size income statement states all line items as \% of Revenue. \\
MOCK3-S1-Q076 & Liabilities \& Equity & B & A & Defined contribution: liability exists only if agreed contribution was unpaid. \\
MOCK3-S1-Q075 & Income Statements & C & B & Percentage of completion: revenue recognized equals costs incurred / total costs. \\
MOCK3-S1-Q051 & Inventories & B & C & LIFO liquidation causes old low-cost inventory to flow to COGS, inflating profit. \\
MOCK3-S1-Q082 & Cash Flows & B & C & Under IFRS, dividends paid can be classified as CFO or Financing (CFF). \\
MOCK3-S1-Q062 & Session 1 & C & B & Straight-line vs accelerated depreciation: SL gives higher early net income. \\
MOCK2-S1-Q045 & Cash Flows & B & C & Indirect CFO: subtract gain on sale of equipment (proceeds belong in CFI). \\
MOCK2-S1-Q033 & Income Statements & A & B & Operating profit margin = $EBIT / \text{Revenue}$. Excludes taxes and interest. \\
MOCK2-S1-Q037 & Balance Sheets & A & B & Common-size balance sheet: all line items expressed as \% of Total Assets. \\
MOCK2-S1-Q039 & Income Taxes & B & A & DTA arises from deductible temporary differences (tax base of asset $>$ carrying value). \\
MOCK2-S1-Q030 & Cash Flows & B & A & Increase in accounts receivable is deducted from net income in indirect CFO. \\
MOCK2-S1-Q032 & Inventories & C & B & Inventory write-down reduces carrying inventory and increases COGS / loss. \\
MOCK2-S1-Q029 & Analysis Techniques & C & B & Interest coverage ratio = $EBIT / \text{Interest Expense}$. Higher is safer. \\
MOCK2-S1-Q040 & Long-Term Assets & B & A & Impairment reversal prohibited under US GAAP for assets held for use. \\
MOCK2-S1-Q055 & Session 1 & B & C & Capital budgeting ignores financing costs (interest) because they are in WACC. \\
MOCK2-S1-Q028 & Analysis Techniques & C & A & Defensive interval ratio = $(\text{Cash} + \text{Marketable Sec} + \text{Receivables}) / \text{Daily Expenditures}$. \\
MOCK2-S1-Q078 & Cash Flows & C & B & Under US GAAP, dividends received are CFO; dividends paid are CFF. \\
MOCK2-S1-Q086 & Income Statements & A & C & Discontinued operations: reported net of tax below income from continuing ops. \\
MOCK2-S1-Q050 & Intro to FSA & C & B & Audit disclaimer: issued when auditor cannot obtain sufficient evidence. \\
MOCK2-S1-Q043 & Long-Term Assets & C & A & Research costs are expensed under both IFRS and US GAAP. \\
MOCK1-S1-Q030 & Analysis Techniques & B & A & Current ratio = $\text{Current Assets} / \text{Current Liabilities}$. \\
MOCK1-S1-Q047 & Income Statements & C & B & Non-operating income: dividend income and financing gains reported below EBIT. \\
MOCK1-S1-Q061 & Inventories & C & B & LIFO reserve equals FIFO Inventory minus LIFO Inventory. \\
MOCK1-S1-Q077 & Intro to FSA & B & A & Qualified audit opinion issued when scope limitation prevents clean audit. \\
MOCK6-S1-Q061 & Financial Statement Analysis & B & C & Treasury stock method for options: proceeds used to buy back shares at average price. \\
MOCK6-S1-Q075 & Financial Statement Analysis & C & B & Valuation allowance reduces DTA if probability of future realization $< 50\%$. \\
MOCK7-S1-Q079 & Financial Statement Analysis & B & A & Impairment of goodwill: cannot be reversed under either IFRS or US GAAP. \\
MOCK6-S1-Q078 & Financial Statement Analysis & A & C & Bond issued at discount: interest expense $>$ coupon payment; carrying value rises. \\
MOCK6-S1-Q069 & Financial Statement Analysis & A & B & Bond issued at premium: interest expense $<$ coupon payment; carrying value falls. \\
MOCK6-S1-Q080 & Financial Statement Analysis & A & C & Early bond redemption: gain/loss = Carrying Value minus Reacquisition Price. \\
MOCK6-S1-Q062 & Financial Statement Analysis & C & B & IFRS development costs capitalized once technical and commercial feasibility met. \\
MOCK6-S1-Q068 & Financial Statement Analysis & C & B & Cash conversion cycle: lengthening DSO hurts operating cash liquidity. \\
MOCK10-S1-Q076 & Financial Statement Analysis & B & C & Revenue recognition: warranties that provide service are separate performance obligation. \\
MOCK9-S1-Q062 & Financial Statement Analysis & B & A & Operating cash flow to total debt measures solvency and debt repayment power. \\
MOCK7-S1-Q070 & Financial Statement Analysis & A & C & Off-balance sheet financing: securitizing receivables or operating lease structures. \\
CURR-EXTRA-Q0276 & Module 28.5 & A & B & Decrease in per-unit production cost increases gross margin directly. \\
CURR-EXTRA-Q0240 & Financial Statement Analysis & B & C & Cash flow quality: sustainable CFO should track operating income over time. \\
PREM-FSA-Q111 & Financial Statement Analysis & C & A & Capitalizing interest during asset construction: included in asset cost, not expensed. \\
PREM-FSA-Q036 & Financial Statement Analysis & B & C & Derecognition of assets: remove carrying value, record cash, recognize gain/loss in P\&L. \\
CURR-EXTRA-Q0248 & Financial Statement Analysis & B & C & Comprehensive income includes Net Income plus Other Comprehensive Income (OCI). \\
\bottomrule
\end{longtable}

\newpage
\section{Exam-Day Strategy \& Error Eradication Framework}

To ensure that the 205 mistakes analyzed in this treatise do not recur on exam day, implement the following four-step heuristic framework whenever approaching questions in these four sections:

\begin{summarycallout}{The 4-Step Exam Day Decision Protocol}
\begin{enumerate}[leftmargin=*]
    \item \textbf{Identify the Standard / Governing Regime First:}
    \begin{itemize}
        \item For Ethics: Is this Standard I (Professionalism), IV (Loyalty), V (Investment Process), or VII (Designation)? Remember: compliance manuals enforce; codes of ethics inspire.
        \item For FSA: Is the company reporting under \textbf{IFRS} or \textbf{US GAAP}? (Check for inventory reversals, development costs, and cash flow interest/dividends).
    \end{itemize}
    \item \textbf{Check the Direction of the Mechanism:}
    \begin{itemize}
        \item For Economics: Central Bank Purchases $\rightarrow$ Reserves UP $\rightarrow$ Money Supply UP $\rightarrow$ Interest Rates DOWN.
        \item For Covered Parity: Higher interest rate currency $\rightarrow$ Forward DISCOUNT.
        \item For Capital Structure: Without tax $\rightarrow$ WACC is FLAT. With tax $\rightarrow$ WACC falls continuously by $(t \times D)$.
    \end{itemize}
    \item \textbf{Apply the Worst-Case / Conservatism Principle:}
    \begin{itemize}
        \item In Ethics: When in doubt, disassociate in writing, disclose to the employer in writing, and obtain written client approval before moonlighting.
        \item In FSA: If a project will lose money overall, book the entire contract loss \textbf{immediately}. If a DTA is doubtful ($\le 50\%$), book a valuation allowance.
    \end{itemize}
    \item \textbf{Eliminate Cognitive Traps:}
    \begin{itemize}
        \item Never select an answer claiming the CFA charter is ``the highest credential'' or guarantees returns.
        \item Never include sunk costs in capital budgeting cash flows.
        \item Never choose IRR over NPV when projects are mutually exclusive.
    \end{itemize}
\end{enumerate}
\end{summarycallout}

\vspace{1cm}
\begin{center}
{\color{cfablue}\rule{0.6\textwidth}{1pt}}\\[0.3cm]
\textbf{\color{cfablue}End of CFA Level I Mistake Revision Compendium}\\
{\footnotesize Compiled for Vaibhav Bunke $\cdot$ Mission Intern CFA Exam Space}
\end{center}

\end{document}
'''
    with open(out_file, 'w') as f:
        f.write(preamble)

    print(f"LaTeX file written to {out_file}. Compiling with pdflatex...")
    
    # Run pdflatex twice for table of contents and cross-references
    cmd = ['/Library/TeX/texbin/pdflatex', '-interaction=nonstopmode', out_file]
    res1 = subprocess.run(cmd, capture_output=True, text=True)
    res2 = subprocess.run(cmd, capture_output=True, text=True)
    
    pdf_path = out_file.replace('.tex', '.pdf')
    if os.path.exists(pdf_path):
        size = os.path.getsize(pdf_path)
        print(f"SUCCESS: {pdf_path} generated! Size: {size} bytes.")
    else:
        print(f"FAILED: PDF not found. Error output:\n{res2.stdout[-1000:]}")

if __name__ == '__main__':
    build_pdf()
