def get_frontmatter():
    return r"""
\title{\textbf{\LARGE CFA LEVEL I SUPER MASTER REVISION COMPENDIUM}\\[6pt]
\large Pedagogical Synthesis Across All 2,810 CFA Exam Space Questions \& Schweser Secret Sauce 2025\\[4pt]
\normalsize \textit{Structured Progression: Tier 1 (Foundational) $\longrightarrow$ Tier 2 (Analytical Mechanics) $\longrightarrow$ Tier 3 (Deep-Thinking Application)}}
\author{\textbf{CFA Exam Space Mastery Engine} \quad | \quad 100\% Question Bank Coverage Verification}
\date{Exam Year 2025--2026 \quad | \quad Complete Master Reference Edition}
\maketitle

\vspace{-0.3cm}

\begin{tierbox}{Executive Pedagogical Blueprint: How to Read this Compendium}
This compendium consolidates the entirety of the CFA Level I curriculum based on an exhaustive, question-by-question analysis of all \textbf{2,810 practice questions} from CFA Exam Space, cross-referenced with \textbf{Schweser Secret Sauce 2025}. To maximize cognitive retention and eliminate exam distress, every topic is strictly structured into three sequential tiers:
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Tier 1: Foundational Frameworks, Taxonomy \& Core Definitions (Level 1 --- Simpler Concepts):} Ground yourself in the essential qualitative landscape, institutional entities, accounting conventions, and classification schemes before attempting calculations.
    \item \textbf{Tier 2: Analytical Mechanics, Calculation Algorithms \& Formulas (Level 2 --- Intermediate Mechanics):} Master every testable mathematical formula, algebraic variable, step-by-step numerical procedure, and Texas Instruments BA II Plus keystroke sequence.
    \item \textbf{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Question Bank Traps (Level 3 --- Advanced Mastery):} Navigate subtle distractor traps mined directly from the 2,810 questions, including IFRS vs.\ US GAAP divergence, conflicting project decisions, negative convexity compression, duration gap immunization, and ethics judgment boundaries.
\end{itemize}
\end{tierbox}

\vspace{-0.2cm}

\tableofcontents
\newpage

\section{Master Execution Strategy \& TI BA II Plus Keystroke Architecture}

Every calculation question on the CFA Level I exam is designed to be solved in under 90 seconds. To achieve this speed, you must configure and command the Texas Instruments BA II Plus calculator with mechanical precision.

\subsection{Essential Calculator Factory Configuration}

\begin{tipbox}{One-Time Mandatory Calculator Configuration (Do Not Skip!)}
Before opening the exam booklet, configure these settings:
\begin{enumerate}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Set 4 Decimal Places (or Floating):} Press \texttt{[2ND] [FORMAT]} $\to$ type \texttt{4} (or \texttt{9} for floating) $\to$ press \texttt{[ENTER]}. Default is 2, which causes rounding errors in FX, bond pricing, and probability!
    \item \textbf{Ensure Periods per Year (P/Y) is 1:} Press \texttt{[2ND] [I/Y]} $\to$ verify \texttt{P/Y = 1.0} (if not, press \texttt{1 [ENTER]}). Press \texttt{[$\downarrow$]} $\to$ verify \texttt{C/Y = 1.0}. Press \texttt{[2ND] [QUIT]}. \textit{Trap: If P/Y is left at 12, all TVM calculations will divide rates incorrectly!}
    \item \textbf{Select Algebraic Operating System (AOS):} Press \texttt{[2ND] [FORMAT]} $\to$ press \texttt{[$\downarrow$]} 4 times until \texttt{Chn} appears $\to$ press \texttt{[2ND] [SET]} to change to \texttt{AOS} $\to$ \texttt{[ENTER]} $\to$ \texttt{[2ND] [QUIT]}. Standard Chain mode evaluates $2 + 3 \times 4 = 20$; AOS correctly uses order of operations: $2 + (3 \times 4) = 14$.
\end{enumerate}
\end{tipbox}

\subsection{Master Calculator Register Map \& Keystroke Protocols}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{3.2cm}|>{\raggedright\arraybackslash}p{4.2cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Worksheet / Function} & \textbf{Key Sequence} & \textbf{Execution Rules, Context \& Common Pitfalls} \\
\hline
\textbf{TVM Clear \& Setup} & \texttt{[2ND] [CLR TVM]} & ALWAYS clear TVM before starting a new problem. Residual values in unused registers will corrupt your calculation! \\
\hline
\textbf{Annuity Mode (BGN vs.\ END)} & \texttt{[2ND] [BGN] [2ND] [SET] [2ND] [QUIT]} & Default is \textbf{END} mode (payments at period end). Switch to \textbf{BGN} mode for leases, annuities due, and college tuition paid today. Look for \texttt{BGN} indicator on screen; revert to \texttt{END} immediately after! \\
\hline
\textbf{Cash Flows (NPV / IRR)} & \texttt{[CF]} $\to$ \texttt{[2ND] [CLR WORK]} \newline Enter \texttt{CF0}, \texttt{C01}, \texttt{F01}\dots \newline Press \texttt{[NPV]} $\to$ enter \texttt{I} $\to$ \texttt{[$\downarrow$]} \texttt{[CPT]} \newline Press \texttt{[IRR]} $\to$ \texttt{[CPT]} & \textbf{Rule of Signs:} \texttt{CF0} is an outflow and MUST be entered as negative using \texttt{[+/-]}. If sign is positive, NPV and IRR will produce incorrect answers or errors. \\
\hline
\textbf{Bond Pricing Worksheet} & \texttt{[2ND] [BOND]} $\to$ \texttt{[2ND] [CLR WORK]} \newline \texttt{SDT} (Settlement), \texttt{CPN} (Coupon), \texttt{RDT} (Maturity), \texttt{RV} (Par=100), \texttt{ACT/360}, \texttt{2/Y}, \texttt{PRI} / \texttt{YLD} & Enter dates as \texttt{MM.DDYY}. Calculates dirty price, accrued interest, and yields precisely between coupon payment dates without manual day-count counting. \\
\hline
\textbf{Statistics (1-Var \& 2-Var)} & \texttt{[2ND] [DATA]} $\to$ \texttt{[2ND] [CLR WORK]} \newline Enter $X$ and $Y$ values \newline Press \texttt{[2ND] [STAT]} $\to$ \texttt{[$\downarrow$]} for $\bar{X}, S_x, \sigma_x, n, \bar{Y}, S_y, r, b, a$ & Use \texttt{1-V} mode for single asset returns. Note: \textbf{$S_x$} is the sample standard deviation ($n-1$ denominator, use for sample data); \textbf{$\sigma_x$} is the population standard deviation ($N$ denominator). \\
\hline
\textbf{Loan Amortization} & After TVM solved: \texttt{[2ND] [AMORT]} \newline Enter \texttt{P1} (start period) $\to$ \texttt{[ENTER]} \newline Enter \texttt{P2} (end period) $\to$ \texttt{[ENTER]} \newline Scroll down for \texttt{BAL}, \texttt{PRN}, \texttt{INT} & Instantly breaks down principal paid (\texttt{PRN}), interest paid (\texttt{INT}), and remaining loan balance (\texttt{BAL}) for any single period or multi-period range. Essential for leases and mortgages! \\
\hline
\textbf{Depreciation Worksheet} & \texttt{[2ND] [DEPR]} $\to$ \texttt{[2ND] [CLR WORK]} \newline Select \texttt{SL}, \texttt{DB}, \texttt{SYD} $\to$ Enter \texttt{LIF}, \texttt{CST}, \texttt{SAL} $\to$ compute depreciation & Solves multi-year depreciation schedules and carrying values for long-lived tangible assets in FSA under both straight-line and accelerated methods. \\
\hline
\end{tabularx}
\end{center}

\newpage
"""
