def get_chapter():
    return r"""
\chapter{Derivatives: Commitments, Contingent Claims \& Valuation}

\section{Derivative Markets, Instrument Taxonomy \& Settlement}

A derivative is a financial instrument whose economic value is derived from the performance of an underlying asset, index, interest rate, or commodity.

\subsection{Forward Commitments vs.\ Contingent Claims}

\begin{theorybox}{The Fundamental Bifurcation of Derivative Contracts}
\begin{enumerate}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{Forward Commitments:} Bilateral agreements legally binding both parties to transact at a specified future date at an agreed price. Symmetric payoff profile (unbounded upside and downside).
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Forward Contracts:} Bespoke, OTC contracts settled at maturity.
        \item \textbf{Futures Contracts:} Standardized, exchange-traded contracts subject to daily mark-to-market margin settlement.
        \item \textbf{Swaps:} Series of forward commitments to exchange cash flow streams over multiple periods.
    \end{itemize}
    \item \textbf{Contingent Claims:} Unilateral contracts granting the holder the right, but not the obligation, to buy or sell the underlying asset. Asymmetric payoff profile (capped downside for buyer, unlimited or substantial upside).
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Call Options:} Right to buy the underlying asset at strike price $X$.
        \item \textbf{Put Options:} Right to sell the underlying asset at strike price $X$.
        \item \textbf{Credit Default Swaps (CDS):} Bilateral contingent contracts providing payoff upon credit event.
    \end{itemize}
\end{enumerate}
\end{theorybox}

\subsection{Exchange-Traded vs.\ Over-the-Counter (OTC) Derivatives}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|Y|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Structural Dimension} & \textbf{Exchange-Traded Futures \& Options} & \textbf{Over-the-Counter (OTC) Derivatives} \\
\hline
\textbf{Contract Terms} & Standardized expiration dates, contract sizes, and delivery grades set by exchange. & Fully customized to user specifications (bespoke notions, flexible maturities). \\
\hline
\textbf{Counterparty Risk} & \textbf{Virtually Zero.} Central Clearinghouse (CCP) interposes via \textbf{novation} as buyer to every seller and seller to every buyer. & \textbf{Bilateral Risk.} Direct exposure to counterparty default (mitigated via ISDA Master Agreements and CSAs). \\
\hline
\textbf{Settlement Mechanism} & \textbf{Daily mark-to-market.} Variation margin collected/paid daily; maintenance margin enforced. & Settled periodically or at terminal maturity; bilateral collateral calls. \\
\hline
\textbf{Liquidity \& Exit} & Highly liquid; positions closed via equal and offsetting trades in open market. & Illiquid; requires bilateral termination, assignment, or entering an offsetting OTC contract. \\
\hline
\end{tabularx}

\section{Forward Rate Agreements (FRAs) \& Interest Rate Swaps}

\subsection{Forward Rate Agreements (FRAs)}

An FRA is an OTC forward contract on a benchmark interest rate (e.g., SOFR or Euribor).
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Notation ($m \times n$):} An FRA that expires in $m$ months based on an underlying rate for $(n - m)$ months (e.g., a $3 \times 9$ FRA expires in 3 months on a 6-month loan).
    \item \textbf{Settlement Payoff (Paid at Expiration $t = m$):}
    Because interest is conventionally paid in arrears at the end of the loan ($t = n$), the settlement payment must be \textbf{discounted back to the settlement date}:
    \begin{equation}
        \text{\textbf{FRA Payoff (Long)}} = \text{Notional} \times \left[ \frac{(r_{\text{floating}} - r_{\text{FRA}}) \times \frac{\text{Days}}{360}}{1 + \left( r_{\text{floating}} \times \frac{\text{Days}}{360} \right)} \right]
    \end{equation}
\end{itemize}

\subsection{Interest Rate Swaps: Pricing \& Replication}

A plain vanilla interest rate swap exchanges fixed-rate interest payments for floating-rate payments on a specified notional principal.

\begin{theorybox}{Swap Fixed Rate Pricing Formula}
At inception, the swap value is zero. The equilibrium swap fixed rate ($r_{\text{swap}}$) that equates the present value of the fixed leg to the floating leg is:
\begin{equation}
    \mathbf{r_{\text{swap}} = \frac{1 - Z_n}{\sum_{i=1}^n Z_i}}
\end{equation}
Where $Z_i = \frac{1}{(1 + z_i)^i}$ is the zero-coupon bond discount factor for period $i$.
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Synthetic Replication:} A receiver swap (receive fixed, pay floating) is economically equivalent to:
    \begin{equation*}
        \text{Long Fixed-Rate Bond} + \text{Short Floating-Rate Note (FRN)}
    \end{equation*}
    On every coupon reset date, the FRN trades exactly at par value!
\end{itemize}
\end{theorybox}

\section{Forward Pricing vs.\ Forward Valuation}

\begin{theorybox}{Forward Contract Master Mathematics}
\begin{enumerate}[leftmargin=1.5em, itemsep=4pt]
    \item \textbf{Forward Price at Inception ($t = 0$):}
    \begin{equation}
        F_0(T) = (S_0 - \text{PVD} + \text{PVC}) (1 + r)^T
    \end{equation}
    \item \textbf{Value of Forward Contract During Life ($t > 0$):}
    \begin{equation}
        V_t(T)_{\text{long}} = S_t - \text{PV}_{t,T}(\text{PVD}) + \text{PV}_{t,T}(\text{PVC}) - \frac{F_0(T)}{(1 + r)^{T - t}}
    \end{equation}
    \item \textbf{Value at Expiration ($t = T$):}
    \begin{equation}
        V_T(T)_{\text{long}} = S_T - F_0(T), \quad V_T(T)_{\text{short}} = F_0(T) - S_T
    \end{equation}
\end{enumerate}
\end{theorybox}

\section{Option Payoff Topography \& Moneyness}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.6cm}|Y|Y|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Option Position} & \textbf{Terminal Payoff ($\Pi_T$)} & \textbf{Net Profit ($NP_T$)} & \textbf{Max Gain} & \textbf{Max Loss} \\
\hline
\textbf{Long Call} & $\max(0, S_T - X)$ & $\max(0, S_T - X) - c_0$ & $\infty$ & $c_0$ \\
\hline
\textbf{Short Call} & $-\max(0, S_T - X)$ & $c_0 - \max(0, S_T - X)$ & $c_0$ & $-\infty$ \\
\hline
\textbf{Long Put} & $\max(0, X - S_T)$ & $\max(0, X - S_T) - p_0$ & $X - p_0$ & $p_0$ \\
\hline
\textbf{Short Put} & $-\max(0, X - S_T)$ & $p_0 - \max(0, X - S_T)$ & $p_0$ & $-(X - p_0)$ \\
\hline
\end{tabularx}

\section{Put--Call Parity \& Synthetic Replication}

\begin{proofbox}{Rigorous Derivation of Put--Call Parity}
By the Law of One Price, a Fiduciary Call (Long Call $+$ Zero-Coupon Bond $\frac{X}{(1+r)^T}$) and a Protective Put (Long Stock $S_0$ $+$ Long Put $p_0$) have identical terminal payoffs $\max(S_T, X)$ in all states of the world:
\begin{equation}
    \mathbf{c_0 + \frac{X}{(1 + r)^T} = S_0 + p_0}
\end{equation}
\textbf{Put--Call--Forward Parity Formulation:}
\begin{equation}
    c_0 - p_0 = \frac{F_0(T) - X}{(1 + r)^T}
\end{equation}
\end{proofbox}

\section{The Binomial Option Valuation Framework}

\begin{proofbox}{Binomial Option Pricing Model}
Let $u$ be the up-factor and $d$ be the down-factor ($u > 1 + r > d > 0$):
\begin{align}
    \text{\textbf{Option Value:}} \quad \mathbf{c_0} &= \mathbf{\frac{\pi c_u + (1 - \pi) c_d}{1 + r}} \\[4pt]
    \text{\textbf{Risk-Neutral Probability:}} \quad \mathbf{\pi} &= \mathbf{\frac{(1 + r) - d}{u - d}} \\[4pt]
    \text{\textbf{Hedge Ratio (Delta):}} \quad \mathbf{h = \Delta} &= \mathbf{\frac{c_u - c_d}{S_0(u - d)}}
\end{align}
\end{proofbox}

\section{The Option Greeks Master Suite}

The Greeks measure the sensitivity of option prices to underlying market parameters:

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{1.8cm}|M{2.2cm}|Y|M{2.4cm}|}
\hline
\rowcolor{HeaderBg}
\textbf{Greek} & \textbf{Mathematical Derivative} & \textbf{Economic Sensitivity} & \textbf{Sign: Call / Put} \\
\hline
\textbf{Delta ($\Delta$)} & $\frac{\partial c}{\partial S}, \; \frac{\partial p}{\partial S}$ & Change in option price per \$1 change in underlying stock price. & Call: $\ge 0$ ($0$ to $1$)\par Put: $\le 0$ ($-1$ to $0$) \\
\hline
\textbf{Gamma ($\Gamma$)} & $\frac{\partial^2 c}{\partial S^2} = \frac{\partial \Delta}{\partial S}$ & Rate of change of Delta per \$1 move in stock price (curvature). Peaks for ATM options near expiration. & Call: $\mathbf{> 0}$\par Put: $\mathbf{> 0}$ \\
\hline
\textbf{Vega ($\nu$)} & $\frac{\partial c}{\partial \sigma}$ & Sensitivity of option price to a 1\% shift in implied volatility. Highest for ATM options. & Call: $\mathbf{> 0}$\par Put: $\mathbf{> 0}$ \\
\hline
\textbf{Theta ($\Theta$)} & $\frac{\partial c}{\partial t}$ & Daily loss of option value due to passage of time (\textbf{time decay}). Accelerates as expiration nears. & Call: $\mathbf{< 0}$\par Put: $\mathbf{< 0}$ \\
\hline
\textbf{Rho ($\rho$)} & $\frac{\partial c}{\partial r}$ & Sensitivity of option price to a 1\% increase in the risk-free rate. & Call: $\mathbf{> 0}$\par Put: $\mathbf{< 0}$ \\
\hline
\end{tabularx}
\end{center}

\subsection{Delta-Neutral Dynamic Hedging}

To eliminate directional equity exposure on a portfolio of short call options, a trader establishes a delta-hedged position:
\begin{equation}
    N_{\text{shares to buy}} = -N_{\text{calls}} \times \Delta_{\text{call}}
\end{equation}
Because Gamma causes Delta to shift dynamically as stock prices fluctuate, the trader must continuously rebalance the hedge (\textbf{dynamic delta hedging}).

\newpage
"""
