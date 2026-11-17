def get_derivatives():
    return r"""
\section{Topic 8: Derivatives and Risk Management (146 Questions Mapped)}

Derivatives tests the mechanical pricing and valuation of forward commitments, option sensitivity factors, no-arbitrage replication, and binomial tree option pricing.

\subsection{Tier 1: Foundational Frameworks \& Contract Architecture}

\begin{tierbox}{Forward Commitments vs.\ Contingent Claims Architecture}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Forward Commitments:} Legally binding obligations to buy or sell the underlying asset at a specified future date at an agreed price (Forwards, Futures, Swaps). Both parties face two-sided downside and upside risk. Value at initiation is zero ($V_0 = 0$).
    \item \textbf{Contingent Claims:} Asymmetric contracts where the buyer acquires the right, but not the obligation, to buy (Call) or sell (Put) the underlying asset at the strike price (Options, CDS). The buyer pays an upfront premium; downside is capped at the premium, while upside is unlimited (call) or large (put).
    \item \textbf{Forwards vs.\ Futures Execution:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Forwards:} Private Over-the-Counter (OTC); fully customized terms; bilateral counterparty default risk; settled in a single cash flow at maturity.
        \item \textbf{Futures:} Publicly exchange-traded; standardized contracts; zero counterparty default risk due to daily clearinghouse novation; \textbf{marked-to-market daily}. Maintenance margin breaches trigger immediate margin calls requiring funds to restore the account to the \textbf{Initial Margin level}.
    \end{itemize}
\end{itemize}
\end{tierbox}

\subsection{Tier 2: Analytical Mechanics \& Forward Valuation}

\subsubsection{Forward Pricing vs.\ Forward Valuation Algorithms}

\begin{align*}
    \text{\textbf{Forward Price (at Initiation $t=0$):}} \quad F_0(T) &= (S_0 - \gamma + \theta)(1 + r)^T, \qquad V_0 = 0 \\[4pt]
    \text{\textbf{Forward Value (During Life at Time $t$):}} \quad V_t &= (S_t - \gamma_t + \theta_t) - \frac{F_0(T)}{(1 + r)^{T - t}} \\[4pt]
    \text{\textbf{Forward Value (at Expiration $T$):}} \quad V_T &= S_T - F_0(T)
\end{align*}
where $\gamma$ is the present value of income/dividends benefits, and $\theta$ is the present value of storage/carrying costs.

\subsubsection{Option Pricing Sensitivity Matrix (Greeks Directional Effects)}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{4.2cm}|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Underlying Variable Change} & \textbf{European Call ($c$)} & \textbf{European Put ($p$)} \\
\hline
\textbf{Underlying Asset Price ($S \uparrow$)} & \textbf{Increases ($\Delta > 0$)} & Decreases ($\Delta < 0$) \\
\hline
\textbf{Exercise / Strike Price ($X \uparrow$)} & Decreases & \textbf{Increases} \\
\hline
\textbf{Time to Expiration ($T \uparrow$)} & \textbf{Increases} & \textbf{Increases} \textit{(except deep ITM Euro puts)} \\
\hline
\textbf{Risk-Free Interest Rate ($r \uparrow$)} & \textbf{Increases} & Decreases \\
\hline
\textbf{Volatility of Underlying ($\sigma \uparrow$)} & \textbf{Increases ($\nu > 0$)} & \textbf{Increases ($\nu > 0$)} \\
\hline
\textbf{Underlying Benefits / Dividends ($\gamma \uparrow$)} & Decreases & \textbf{Increases} \\
\hline
\textbf{Underlying Carrying Costs ($\theta \uparrow$)} & \textbf{Increases} & Decreases \\
\hline
\end{tabularx}
\end{center}

\subsection{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Exam Traps}

\subsubsection{Put-Call Parity \& Synthetic Asset Replication Suite}

\begin{align*}
    \text{\textbf{Put-Call Parity:}} \quad \underbrace{c + \frac{X}{(1 + r)^T}}_{\text{Fiduciary Call}} &= \underbrace{p + S}_{\text{Protective Put}} \\[4pt]
    \text{\textbf{Synthetic Stock:}} \quad S &= c - p + \frac{X}{(1 + r)^T} \\[3pt]
    \text{\textbf{Synthetic Call:}} \quad c &= p + S - \frac{X}{(1 + r)^T} \\[3pt]
    \text{\textbf{Synthetic Put:}} \quad p &= c - S + \frac{X}{(1 + r)^T}
\end{align*}

\begin{trapbox}{High-Yield Derivatives Traps Mined from Question Bank}
\begin{itemize}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{One-Period Binomial Option Pricing Algorithm:}
    \begin{align*}
        \text{Up factor: } u &= \frac{S_u}{S_0}, \quad \text{Down factor: } d = \frac{S_d}{S_0} \\[3pt]
        \text{Risk-neutral probability: } \pi &= \frac{(1 + r) - d}{u - d} \\[3pt]
        \text{Call option price: } c_0 &= \frac{\pi c_u + (1 - \pi) c_d}{1 + r}, \qquad \text{Hedge ratio (Delta): } h = \frac{c_u - c_d}{S_u - S_d}
    \end{align*}
    \item \textbf{Forward Value vs.\ Forward Price Trap:} The forward \textit{price} $F_0(T)$ is fixed at contract initiation and does not change. The forward \textit{value} $V_t$ starts at zero and fluctuates as spot prices and interest rates change throughout the contract life.
    \item \textbf{American vs.\ European Early Exercise:} American options can be exercised at any point prior to expiration. For an American call on an asset with \textbf{no dividend payments}, early exercise is NEVER optimal because the option is worth more alive (time value $+$ downside protection). However, for an American put or a dividend-paying call, early exercise can be optimal!
\end{itemize}
\end{trapbox}

\newpage
"""
