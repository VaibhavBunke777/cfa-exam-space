def get_corpfin():
    return r"""
\section{Topic 5: Corporate Finance / Corporate Issuers (112 Questions Mapped)}

Corporate Finance evaluates corporate governance, working capital liquidity management, capital structure choices, and capital budgeting investment decisions.

\subsection{Tier 1: Foundational Frameworks, Governance \& Working Capital}

\begin{tierbox}{Corporate Governance \& Working Capital Fundamentals}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Principal-Agent Agency Conflicts:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Shareholders vs.\ Managers:} Managers may seek empire building, excessive compensation, or risk-avoidance to protect job security at the expense of shareholder wealth.
        \item \textbf{Shareholders vs.\ Creditors:} High-risk investments or taking on additional senior debt transfers value from creditors to equity holders (risk shifting).
    \end{itemize}
    \item \textbf{Working Capital Timeline:}
    \begin{align*}
        \text{\textbf{Operating Cycle}} &= \text{DIO} + \text{DSO} \\[3pt]
        \text{\textbf{Cash Conversion Cycle (CCC)}} &= \text{Operating Cycle} - \text{DPO} = \text{DIO} + \text{DSO} - \text{DPO}
    \end{align*}
    A shorter CCC releases cash tied up in working capital without requiring outside financing.
\end{itemize}
\end{tierbox}

\subsection{Tier 2: Analytical Mechanics \& Cost of Capital}

\subsubsection{WACC \& Component Cost of Capital Algorithms}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{3.2cm}|>{\raggedright\arraybackslash}p{5.0cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Capital Component} & \textbf{Mathematical Formula} & \textbf{Application Rules \& Weighting} \\
\hline
\textbf{Weighted Average Cost of Capital (WACC)} & $\text{WACC} = w_d r_d(1 - t) + w_p r_p + w_e r_e$ & Use target or market value weights ($w = \text{Market Value} / \text{Total Value}$). Do NOT use book values! \\
\hline
\textbf{Cost of Preferred Stock ($r_p$)} & $r_p = \frac{D_p}{P_p}$ & Preferred dividends are paid out of after-tax earnings and are NOT tax-deductible; no $(1-t)$ adjustment. \\
\hline
\textbf{Cost of Equity: CAPM ($r_e$)} & $r_e = R_f + \beta [E(R_m) - R_f]$ & $[E(R_m) - R_f]$ is the Equity Risk Premium (ERP). If given expected market return $E(R_m)$, subtract $R_f$! \\
\hline
\textbf{Cost of Equity: Dividend Discount Model} & $r_e = \frac{D_1}{P_0} + g = \frac{D_0(1 + g)}{P_0} + g$ & Sustainable growth rate $g = b \times \text{ROE} = (1 - \text{Payout}) \times \text{ROE}$. Assumes constant perpetual dividend growth. \\
\hline
\textbf{Cost of Equity: Bond Yield Plus Premium} & $r_e = r_d + \text{Risk Premium}$ & Heuristic approach: adds an empirical 3--5\% equity premium to the company's long-term pretax debt yield $r_d$. \\
\hline
\end{tabularx}
\end{center}

\subsection{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Exam Traps}

\subsubsection{Liquidity Drag vs.\ Liquidity Pull Comparison}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{3.2cm}|Y|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Liquidity Impairment} & \textbf{Mechanism} & \textbf{Exam Question Triggers \& Manifestations} \\
\hline
\textbf{Drag on Liquidity} & \textbf{Delayed or impeded cash inflows} & Uncollected trade receivables; rising bad debt allowances; obsolete inventory unable to be sold; tightened customer credit. \\
\hline
\textbf{Pull on Liquidity} & \textbf{Accelerated cash outflows or credit restriction} & Early payment of vendor payables; bank reducing revolving credit line; supplier demanding cash on delivery (COD); inability to roll commercial paper. \\
\hline
\end{tabularx}
\end{center}

\begin{trapbox}{High-Yield Corporate Finance Traps Mined from Question Bank}
\begin{itemize}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{NPV vs.\ IRR Conflicting Ranking Rule:} For mutually exclusive projects with differing cash flow timing or project scale, NPV and IRR rankings can conflict. IRR assumes cash flows are reinvested at the internal rate of return; NPV assumes reinvestment at the realistic cost of capital (WACC). \textbf{ALWAYS CHOOSE THE PROJECT WITH HIGHER NPV} because it maximizes total firm dollar wealth.
    \item \textbf{Pure-Play Method for Project Beta (Unlevering \& Relevering):}
    \begin{align*}
        \text{\textbf{Step 1 (Unlever Comparable):}} \quad \beta_{\text{asset}} &= \beta_{\text{equity, comp}} \times \left[\frac{1}{1 + (1 - t_{\text{comp}})\left(\frac{D_{\text{comp}}}{E_{\text{comp}}}\right)}\right] \\[3pt]
        \text{\textbf{Step 2 (Relever for Target):}} \quad \beta_{\text{target equity}} &= \beta_{\text{asset}} \times \left[1 + (1 - t_{\text{target}})\left(\frac{D_{\text{target}}}{E_{\text{target}}}\right)\right]
    \end{align*}
    \item \textbf{Modigliani-Miller Capital Structure Theories:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{MM Proposition I (No Taxes):} Capital structure is irrelevant; $V_L = V_U$; WACC is constant.
        \item \textbf{MM Proposition I (With Taxes):} Debt interest provides a tax shield: $V_L = V_U + (t \times D)$. Firm value is maximized at 100\% debt financing.
        \item \textbf{Static Trade-Off Theory:} Balances tax shield against expected costs of financial distress (bankruptcy costs). An \textbf{optimal capital structure} exists where WACC is minimized and firm value maximized.
        \item \textbf{Pecking Order Theory:} Information asymmetry dictates financing choice: 1. Internal cash flows, 2. Debt, 3. External equity as a costly last resort.
    \end{itemize}
\end{itemize}
\end{trapbox}

\newpage
"""
