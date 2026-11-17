def get_equities():
    return r"""
\section{Topic 6: Equity Investments (420 Questions Mapped)}

Equities covers market structure mechanisms, index calculation methodologies, industry lifecycle frameworks, and intrinsic valuation models (DDM, Multiples, EV).

\subsection{Tier 1: Foundational Frameworks, Taxonomy \& Market Organization}

\begin{tierbox}{Market Structures, Order Types \& Equity Instruments}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Market Execution Architecture:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Quote-Driven (Dealer):} Dealers post bid/ask quotes and trade from proprietary inventory (e.g., bond and FX markets).
        \item \textbf{Order-Driven:} Order-matching systems execute client buy/sell orders based on price priority, then time precedence.
        \item \textbf{Brokered Markets:} Brokers locate counterparties for large or customized unique assets (e.g., real estate, private equity).
    \end{itemize}
    \item \textbf{Execution \& Contingent Orders:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Market Order:} Immediate execution at the best prevailing price; sacrifices price certainty for execution certainty.
        \item \textbf{Limit Order:} Executes only at limit price or better. Buy limit below current market; Sell limit above market.
        \item \textbf{Stop-Loss Order:} Triggered when price drops to stop level $\to$ becomes market order to sell, protecting long positions.
        \item \textbf{Stop-Buy Order:} Triggered when price rises to stop level $\to$ becomes market order to buy, limiting losses on short positions.
    \end{itemize}
    \item \textbf{Equity Types:} Common shares (voting rights, residual claim); Preference shares (fixed dividend, senior to common in liquidation, non-voting); Cumulative preferred (unpaid dividends accumulate and must be paid before common dividends); Participating preferred (receives standard dividend plus extra if company profits exceed threshold); American Depository Receipts (ADRs, US dollar-denominated shares representing foreign equity).
\end{itemize}
\end{tierbox}

\subsection{Tier 2: Analytical Mechanics \& Valuation Models}

\subsubsection{Equity Index Weighting Methodologies}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.8cm}|>{\raggedright\arraybackslash}p{4.2cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Weighting System} & \textbf{Index Computation Formula} & \textbf{Structural Biases \& Adjustment Mechanics} \\
\hline
\textbf{Price-Weighted} \newline (e.g., DJIA, Nikkei) & $\text{Index} = \frac{\sum_{i=1}^N P_i}{D}$ & High-priced stocks exert disproportionate influence. Stock splits artificially reduce a stock's weight; requires adjusting divisor $D$. \\
\hline
\textbf{Market-Cap Weighted} \newline (e.g., S\&P 500, MSCI) & $\text{Index} = \frac{\sum P_{i,t} Q_{i,t}}{\sum P_{i,0} Q_{i,0}} \times \text{Base}$ & Large-cap firms dominate performance. Overvalued momentum stocks receive automatically higher weights. Float-adjusted removes restricted shares. \\
\hline
\textbf{Equal-Weighted} & $\text{Index Return} = \frac{1}{N}\sum R_i$ & Small-cap stocks have equal weight to mega-caps (small-cap bias). Requires frequent rebalancing sales as prices diverge. \\
\hline
\end{tabularx}
\end{center}

\subsubsection{Intrinsic Valuation Models Suite}

\begin{align*}
    \text{\textbf{Gordon Growth Model (GGM):}} \quad V_0 &= \frac{D_0 (1 + g)}{r - g} = \frac{D_1}{r - g} \\[4pt]
    \text{\textbf{Sustainable Growth Rate:}} \quad g &= b \times \text{ROE} = (1 - \text{Payout Ratio}) \times \text{ROE} \\[4pt]
    \text{\textbf{Two-Stage DDM:}} \quad V_0 &= \sum_{t=1}^n \frac{D_t}{(1 + r)^t} + \frac{P_n}{(1 + r)^n}, \quad P_n = \frac{D_{n+1}}{r - g_L} \\[4pt]
    \text{\textbf{Enterprise Value (EV):}} \quad \text{EV} &= \text{Market Cap} + \text{Debt} + \text{Pref} + \text{Minority Int} - \text{Cash}
\end{align*}

\subsection{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Exam Traps}

\subsubsection{Efficient Market Hypothesis (EMH) Taxonomy}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.8cm}|p{3.5cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Efficiency Level} & \textbf{Information Reflected} & \textbf{Analytical Strategy Implication} \\
\hline
\textbf{Weak-Form} & All past market trading data (prices, volume). & \textbf{Technical analysis cannot generate abnormal returns}. Fundamental analysis can exploit mispricing. \\
\hline
\textbf{Semi-Strong Form} & All publicly available information (financial filings, news, macro). & \textbf{Neither technical nor fundamental analysis can generate abnormal returns}. Only private insider information can profit. \\
\hline
\textbf{Strong-Form} & All information (public and private insider information). & \textbf{No investor can achieve abnormal returns}, even with material insider information. Market prices reflect true intrinsic value. \\
\hline
\end{tabularx}
\end{center}

\begin{trapbox}{High-Yield Equity Valuation Traps Mined from Question Bank}
\begin{itemize}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{Gordon Growth Model Timing Trap:} Ensure whether the problem provides the \textbf{last dividend paid} ($D_0$) or the \textbf{expected next dividend} ($D_1$). If the problem states ``just paid a dividend of \$2.00'', that is $D_0 \implies$ MUST multiply by $(1 + g)$! If it states ``expected dividend next year is \$2.00'', that is already $D_1$.
    \item \textbf{Justified Multiples from Fundamentals:}
    \begin{align*}
        \text{Justified Forward P/E:} \quad \frac{P_0}{E_1} &= \frac{1 - b}{r - g}, \qquad \text{Justified Trailing P/E:} \quad \frac{P_0}{E_0} = \frac{(1 - b)(1 + g)}{r - g}
    \end{align*}
    If market P/E $<$ Justified P/E, the stock is \textbf{undervalued} (BUY). If market P/E $>$ Justified P/E, the stock is \textbf{overvalued} (SELL).
    \item \textbf{Industry Concentration:} Herfindahl-Hirschman Index $\text{HHI} = \sum s_i^2$ (uses market shares expressed as percentages, e.g., $30\% \to 30^2 = 900$). An uncompetitive, highly concentrated monopoly approaches $\text{HHI} = 10,000$.
\end{itemize}
\end{trapbox}

\newpage
"""
