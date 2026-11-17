def get_fsa():
    return r"""
\section{Topic 4: Financial Statement Analysis (442 Questions Mapped)}

Financial Statement Analysis (FSA) is the largest single topic area in the question bank. Questions heavily test financial reporting choices, the direction of ratio impacts, and subtle accounting divergence between US GAAP and IFRS.

\subsection{Tier 1: Foundational Frameworks \& Financial Statement Taxonomy}

\begin{tierbox}{Core Structure of Financial Reports \& Audit Opinions}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{The Core Interlinkage:} Assets $=$ Liabilities $+$ Equity. Ending Retained Earnings $=$ Beginning Retained Earnings $+$ Net Income $-$ Dividends Declared.
    \item \textbf{IFRS 15 / ASC 606 5-Step Revenue Recognition Model:}
    1. Identify contract with customer $\to$ 2. Identify distinct performance obligations $\to$ 3. Determine transaction price $\to$ 4. Allocate transaction price across obligations $\to$ 5. Recognize revenue as/when performance obligations are satisfied.
    \item \textbf{Independent Auditor Opinions:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Unqualified (Clean):} Financial statements present fairly in conformity with applicable accounting standards.
        \item \textbf{Qualified:} Statements are fairly presented \textit{except} for a specific, isolated departure.
        \item \textbf{Adverse:} Statements are materially misstated and do not conform to standards.
        \item \textbf{Disclaimer of Opinion:} Auditor cannot form an opinion due to severe scope limitations.
    \end{itemize}
\end{itemize}
\end{tierbox}

\subsection{Tier 2: Analytical Mechanics \& Financial Ratio Decomposition}

\subsubsection{DuPont Analysis: 3-Step \& 5-Step Decompositions}

\begin{align*}
    \text{\textbf{3-Step DuPont:}} \quad \text{ROE} &= \underbrace{\left(\frac{\text{Net Income}}{\text{Revenue}}\right)}_{\text{Net Profit Margin}} \times \underbrace{\left(\frac{\text{Revenue}}{\text{Average Assets}}\right)}_{\text{Asset Turnover}} \times \underbrace{\left(\frac{\text{Average Assets}}{\text{Average Equity}}\right)}_{\text{Financial Leverage}} \\[4pt]
    \text{\textbf{5-Step DuPont:}} \quad \text{ROE} &= \underbrace{\left(\frac{\text{Net Income}}{\text{EBT}}\right)}_{\text{Tax Burden (1 - Tax Rate)}} \times \underbrace{\left(\frac{\text{EBT}}{\text{EBIT}}\right)}_{\text{Interest Burden}} \times \underbrace{\left(\frac{\text{EBIT}}{\text{Revenue}}\right)}_{\text{Operating Margin}} \times \underbrace{\left(\frac{\text{Revenue}}{\text{Assets}}\right)}_{\text{Asset Turnover}} \times \underbrace{\left(\frac{\text{Assets}}{\text{Equity}}\right)}_{\text{Financial Leverage}}
\end{align*}

\subsubsection{Free Cash Flow Calculation Suite}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.6cm}|>{\raggedright\arraybackslash}p{6.0cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Metric} & \textbf{Computational Equation} & \textbf{Reconciliation \& Interpretation} \\
\hline
\textbf{FCFF (from NI)} & $\text{FCFF} = \text{NI} + \text{NCC} + \text{Interest}(1 - t) - \text{FCInv} - \text{WCInv}$ & Cash flow available to all capital providers (debt and equity) after operating and capital expenditures. \\
\hline
\textbf{FCFF (from CFO)} & $\text{FCFF} = \text{CFO} + \text{Interest}(1 - t) - \text{FCInv}$ & Under US GAAP, interest paid is deducted inside CFO; adding back $\text{Interest}(1-t)$ restores capital-structure neutrality. \\
\hline
\textbf{FCFE} & $\text{FCFE} = \text{CFO} - \text{FCInv} + \text{Net Borrowing}$ & Cash available to equity holders after funding capital expenditures and net debt service. \\
\hline
\end{tabularx}
\end{center}

\subsection{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Exam Traps}

\subsubsection{US GAAP vs.\ IFRS Cash Flow Classification Matrix}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{3.8cm}|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Cash Flow Item} & \textbf{US GAAP (Strict)} & \textbf{IFRS (Flexible)} \\
\hline
\textbf{Interest Received} & Operating (CFO) & Operating (CFO) \textbf{or} Investing (CFI) \\
\hline
\textbf{Interest Paid} & Operating (CFO) & Operating (CFO) \textbf{or} Financing (CFF) \\
\hline
\textbf{Dividends Received} & Operating (CFO) & Operating (CFO) \textbf{or} Investing (CFI) \\
\hline
\textbf{Dividends Paid} & Financing (CFF) & Operating (CFO) \textbf{or} Financing (CFF) \\
\hline
\textbf{Taxes Paid} & Operating (CFO) & Operating (CFO), unless specifically linked to CFI or CFF \\
\hline
\end{tabularx}
\end{center}

\subsubsection{Inventory Inflation Dynamics \& LIFO Conversion Suite}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{3.2cm}|C|C|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Financial Metric} & \textbf{FIFO (Rising Prices)} & \textbf{LIFO (Rising Prices)} & \textbf{Conversion Formula (LIFO $\longrightarrow$ FIFO)} \\
\hline
\textbf{Ending Inventory} & Higher & Lower & $\text{Inventory}_{\text{FIFO}} = \text{Inventory}_{\text{LIFO}} + \text{LIFO Reserve}$ \\
\hline
\textbf{Cost of Goods Sold (COGS)} & Lower & Higher & $\text{COGS}_{\text{FIFO}} = \text{COGS}_{\text{LIFO}} - \Delta\text{LIFO Reserve}$ \\
\hline
\textbf{Net Income / Taxes} & Higher & Lower & Net Income is higher under FIFO by $\Delta\text{LIFO Reserve}(1 - t)$ \\
\hline
\textbf{Operating Cash Flow (CFO)} & Lower (Higher taxes) & Higher (Tax shield) & $\text{CFO}_{\text{FIFO}} = \text{CFO}_{\text{LIFO}} - \Delta\text{LIFO Reserve} \times t$ \\
\hline
\textbf{Retained Earnings / Equity} & Higher & Lower & $\text{Equity}_{\text{FIFO}} = \text{Equity}_{\text{LIFO}} + \text{LIFO Reserve}(1 - t)$ \\
\hline
\end{tabularx}
\end{center}

\begin{trapbox}{High-Yield Accounting Traps: Leases, Impairment \& Deferred Taxes}
\begin{itemize}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{LIFO Liquidation Warning:} Occurs when inventory units sold exceed units purchased, causing older, lower-cost inventory layers to enter COGS. This artificially lowers COGS, inflates reported gross margins and net income, and produces an unsustainable surge in taxable income.
    \item \textbf{Long-Lived Asset Impairment Test Comparison:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{IFRS (1-Step Test):} Compare Carrying Value to Recoverable Amount ($\max[\text{Fair Value} - \text{Costs to Sell}, \text{Value in Use}]$). Impairment loss recognized if Carrying Value $>$ Recoverable Amount. \textbf{Reversals permitted} up to original depreciated historical cost.
        \item \textbf{US GAAP (2-Step Test):} Step 1: Carrying Value $>$ Undiscounted future cash flows (Recoverability Test). Step 2: Loss $=$ Carrying Value $-$ Fair Value. \textbf{Impairment reversals are STRICTLY PROHIBITED} for assets held for use!
    \end{itemize}
    \item \textbf{Lessee Accounting Differences (IFRS 16 vs.\ US GAAP ASC 842):} Both capitalize a Right-of-Use (ROU) asset and lease liability on the Balance Sheet. Under IFRS, all leases are treated as finance leases (depreciation $+$ interest expense $\implies$ front-loaded expense, split between CFO interest and CFF principal). Under US GAAP, operating leases report a single straight-line lease expense entirely within CFO!
    \item \textbf{Deferred Tax Assets (DTA) vs.\ Liabilities (DTL):}
    \begin{align*}
        \text{Carrying Value} > \text{Tax Base of Asset} &\implies \text{\textbf{DTL (Future Tax Liability)}} \\
        \text{Carrying Value} < \text{Tax Base of Asset} &\implies \text{\textbf{DTA (Future Tax Benefit)}}
    \end{align*}
    If the statutory tax rate increases: DTL increases (increasing deferred tax expense and reducing NI); DTA increases (reducing tax expense). Under US GAAP, if it is more likely than not ($>50\%$) that a DTA will not be realized, it must be reduced by a \textbf{Valuation Allowance} contra-account.
\end{itemize}
\end{trapbox}

\newpage
"""
