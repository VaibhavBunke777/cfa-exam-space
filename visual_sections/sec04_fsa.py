def get_fsa():
    return r"""
\section{Topic 4: Financial Statement Analysis}

\subsection{Visual Financial Statement Interlinkage Architecture}

\begin{center}
\resizebox{0.92\linewidth}{!}{
\begin{tikzpicture}[
    node distance=1.2cm,
    stmt/.style={rectangle, draw=RoyalBlue, fill=LightBlueBg, rounded corners=3pt, text width=4.5cm, align=center, font=\small\bfseries},
    conn/.style={rectangle, draw=SlateGrey, fill=white, rounded corners=2pt, text width=3.8cm, align=center, font=\scriptsize},
    arrow/.style={-Latex, thick, RoyalBlue}
]
    \node[stmt] (is) {\textbf{Income Statement}\\Revenues $-$ Expenses = \textbf{Net Income}};
    \node[stmt, right=2.0cm of is] (cfs) {\textbf{Cash Flow Statement}\\$\text{CFO} + \text{CFI} + \text{CFF} = \Delta\textbf{Cash}$};
    \node[stmt, below=1.8cm of is] (bs1) {\textbf{Balance Sheet ($t=0$)}\\$\text{Assets}_0 = \text{Liab}_0 + \text{Equity}_0$};
    \node[stmt, below=1.8cm of cfs] (bs2) {\textbf{Balance Sheet ($t=1$)}\\$\text{Assets}_1 = \text{Liab}_1 + \text{Equity}_1$};

    \draw[arrow] (is) -- node[above, font=\scriptsize] {Starts CFO (Indirect)} (cfs);
    \draw[arrow] (is) -- node[left, font=\scriptsize, align=center] {$\text{RE}_1 = \text{RE}_0 + \text{NI}$\\$-\text{Dividends}$} (bs2);
    \draw[arrow] (cfs) -- node[right, font=\scriptsize] {$\text{Cash}_1 = \text{Cash}_0 + \Delta\text{Cash}$} (bs2);
    \draw[arrow] (bs1) -- node[below, font=\scriptsize] {$\Delta\text{Working Capital}$ feeds CFO} (bs2);
\end{tikzpicture}
}
\end{center}

\subsection{Visual DuPont 5-Stage ROE Decomposition Tree}

\begin{align*}
    \text{\textbf{ROE}} &= \underbrace{\left(\frac{\text{Net Income}}{\text{EBT}}\right)}_{\text{Tax Burden (1 - Tax Rate)}} \times \underbrace{\left(\frac{\text{EBT}}{\text{EBIT}}\right)}_{\text{Interest Burden}} \times \underbrace{\left(\frac{\text{EBIT}}{\text{Revenue}}\right)}_{\text{Operating Margin}} \times \underbrace{\left(\frac{\text{Revenue}}{\text{Assets}}\right)}_{\text{Asset Turnover}} \times \underbrace{\left(\frac{\text{Assets}}{\text{Equity}}\right)}_{\text{Financial Leverage}}
\end{align*}

\subsection{Master US GAAP vs.\ IFRS Accounting Rules Matrix}

\begin{center}
\footnotesize
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.8cm}|Y|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Accounting Area} & \textbf{US GAAP Rules} & \textbf{IFRS Rules} \\
\hline
\textbf{Interest Received} & \textbf{Operating Cash Flow (CFO)} strictly & Operating (CFO) \textbf{or} Investing (CFI) \\
\hline
\textbf{Interest Paid} & \textbf{Operating Cash Flow (CFO)} strictly & Operating (CFO) \textbf{or} Financing (CFF) \\
\hline
\textbf{Dividends Received} & \textbf{Operating Cash Flow (CFO)} strictly & Operating (CFO) \textbf{or} Investing (CFI) \\
\hline
\textbf{Dividends Paid} & \textbf{Financing Cash Flow (CFF)} strictly & Operating (CFO) \textbf{or} Financing (CFF) \\
\hline
\textbf{Inventory Valuation} & LIFO permitted; valued at \textbf{lower of cost or market} (replacement cost with ceiling/floor). & \textbf{LIFO strictly prohibited}; valued at \textbf{lower of cost or net realizable value (NRV)}. \\
\hline
\textbf{Inventory Reversals} & \textbf{Strictly prohibited} once written down. & \textbf{Permitted} up to original historical cost. \\
\hline
\textbf{Long-Lived Impairment} & \textbf{2-Step Test:} 1. Recoverability (Carrying value $>$ Undiscounted cash flows); 2. Loss $=$ Carrying Value $-$ Fair Value. \textbf{No reversals allowed}. & \textbf{1-Step Test:} Carrying Value $>$ Recoverable Amount ($\max[\text{NRV}, \text{Value in Use}]$). \textbf{Reversals permitted} up to original cost. \\
\hline
\textbf{Lessee Leases} & Dual Model: Operating lease reports single lease cost in CFO; Finance lease reports split CFO (interest) / CFF (principal). & Single Model: All leases treated as finance lease; front-loaded expense (interest $+$ depreciation); split CFO/CFF. \\
\hline
\textbf{R\&D Costs} & Both Research and Development costs are \textbf{expensed as incurred} (except software for sale). & Research is expensed; \textbf{Development costs capitalized} once commercial feasibility demonstrated. \\
\hline
\end{tabularx}
\end{center}

\subsection{LIFO vs.\ FIFO Inflation Dynamics \& Conversion Suite}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|C|C|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Financial Statement Line} & \textbf{FIFO (Rising Prices)} & \textbf{LIFO (Rising Prices)} & \textbf{LIFO to FIFO Conversion Equation} \\
\hline
\textbf{Ending Inventory} & Higher & Lower & $\text{Inventory}_{\text{FIFO}} = \text{Inventory}_{\text{LIFO}} + \text{LIFO Reserve}$ \\
\hline
\textbf{Cost of Goods Sold} & Lower & Higher & $\text{COGS}_{\text{FIFO}} = \text{COGS}_{\text{LIFO}} - \Delta\text{LIFO Reserve}$ \\
\hline
\textbf{Net Income / Taxes} & Higher & Lower & Net Income higher by $\Delta\text{LIFO Reserve}(1 - t)$ \\
\hline
\textbf{Operating Cash Flow} & Lower (higher tax paid) & Higher (tax shield) & $\text{CFO}_{\text{FIFO}} = \text{CFO}_{\text{LIFO}} - \Delta\text{LIFO Reserve} \times t$ \\
\hline
\textbf{Retained Earnings} & Higher & Lower & $\text{Equity}_{\text{FIFO}} = \text{Equity}_{\text{LIFO}} + \text{LIFO Reserve}(1 - t)$ \\
\hline
\end{tabularx}
\end{center}

\newpage
"""
