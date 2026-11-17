def get_chapter():
    return r"""
\chapter{Portfolio Construction: Modern Portfolio Theory, Risk \& IPS}

\section{The Portfolio Perspective \& Institutional Investor Archetypes}

Modern portfolio theory asserts that an asset's risk and return should not be evaluated in isolation, but by how it contributes to the overall risk and return of an investor's entire wealth portfolio.

\subsection{The Diversification Ratio}

\begin{equation}
    \text{\textbf{Diversification Ratio}} = \frac{\sigma_{\text{portfolio}}}{\sum_{i=1}^N w_i \sigma_i} \le 1.0
\end{equation}
Because cross-asset correlations are generally less than $+1.0$, the standard deviation of an unweighted or weighted portfolio is strictly less than the weighted average standard deviation of its constituent securities. A lower ratio denotes superior diversification efficiency.

\subsection{Figure 11: Characteristics of Institutional Investors (Secret Sauce p.~192)}

\begin{center}
\footnotesize
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.2cm}|p{2.1cm}|p{2.3cm}|p{1.9cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Investor Type} & \textbf{Risk Tolerance} & \textbf{Investment Horizon} & \textbf{Liquidity Needs} & \textbf{Income Needs \& Key Constraints} \\
\hline
\textbf{Individuals} & Highly variable (life-cycle driven) & Highly variable (multi-stage) & Highly variable (cash reserves) & Tax optimization crucial (taxable accounts); personal milestones (retirement, bequest). \\
\hline
\textbf{Banks} & \textbf{Low} & \textbf{Short} & \textbf{High} & Must service demand deposits; strict Basel III capital/liquidity ratios (LCR, NSFR); short-term debt focus. \\
\hline
\textbf{Endowments} & \textbf{High} & \textbf{Long (Perpetual)} & \textbf{Low} & Support ongoing university operational budget; standard 4--5\% annual spending rule; illiquidity premium capture. \\
\hline
\textbf{Foundations} & \textbf{Medium to High} & \textbf{Long (Perpetual)} & \textbf{Moderate} & Mandated annual payout (e.g., US 5\% rule to preserve tax-exempt status); philanthropic grants. \\
\hline
\textbf{Insurance (Life)} & \textbf{Low} & \textbf{Long} & \textbf{Low to Moderate} & Fund predictable actuarial life mortality claims; Solvency II reserves; asset-liability duration matching. \\
\hline
\textbf{Insurance (P\&C)} & \textbf{Low} & \textbf{Short} & \textbf{High} & Highly unpredictable underwriting claims (natural disasters, property loss); liquid, short-duration debt. \\
\hline
\textbf{Mutual Funds} & Defined by fund mandate & Defined by fund mandate & \textbf{High} & Must satisfy daily retail investor redemptions without fire sales; pass-through tax entities. \\
\hline
\textbf{DB Pensions} & \textbf{High} (young plan)\par \textbf{Low} (mature plan) & \textbf{Long} (active plan)\par \textbf{Short} (mature plan) & \textbf{Low} (young plan)\par \textbf{High} (mature plan) & Contractual obligation to pay retiree lifetime pensions; ERISA / LDI liability matching; funded status critical. \\
\hline
\textbf{Sovereign Wealth} & \textbf{High} & \textbf{Long} & \textbf{Low} & Intergenerational wealth transfer, commodity revenue sterilization, or fiscal stabilization. \\
\hline
\end{tabularx}
\end{center}

\section{The Investment Policy Statement (IPS) Architecture}

The Investment Policy Statement (IPS) serves as the foundational governance document governing all portfolio management decisions.

\subsection{Risk Objectives: Ability vs.\ Willingness}

\begin{trapbox}{Resolving the Ability vs.\ Willingness Conflict}
An investor's overall risk tolerance is synthesized from two distinct dimensions:
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Ability to Take Risk (Objective):} Dictated by financial status, investment horizon, net worth relative to liabilities, and stability of human capital income. Long horizons and high liquid reserves confer high ability.
    \item \textbf{Willingness to Take Risk (Subjective):} Dictated by psychological comfort with market volatility and loss aversion.
    \item \textbf{The Inviolable Resolution Rule:} If Ability is \textbf{LOW} but Willingness is \textbf{HIGH}, \textbf{ABILITY ALWAYS CONSTRAINS THE PORTFOLIO}. An advisor must never expose a client to risk they lack the financial capacity to absorb.
    \item If Ability is \textbf{HIGH} but Willingness is \textbf{LOW}, the advisor should educate the client, but must not violate their psychological risk tolerance without consent.
\end{itemize}
\end{trapbox}

\subsection{The RRTTLLU Constraints Framework}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.0cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Constraint Element} & \textbf{Operational Definition \& Portfolio Application} \\
\hline
\textbf{Return Objective} & Specific nominal or real return target (e.g., inflation $+ 4\%$) required to fund future consumption or satisfy institutional spending rules. \\
\hline
\textbf{Risk Objective} & Quantified risk limits: maximum standard deviation ($\sigma$), target downside Tracking Error, or Value-at-Risk (VaR) thresholds. \\
\hline
\textbf{Time Horizon} & Length of time over which assets will be invested. Multi-stage horizons dictate changing asset allocations over life. \\
\hline
\textbf{Tax Considerations} & Differential tax treatments across capital gains, qualified dividends, and interest income. Location of assets between taxable and tax-exempt accounts. \\
\hline
\textbf{Liquidity Needs} & Anticipated cash outflows over the planning horizon (e.g., tuition, real estate down payment, emergency reserves). \\
\hline
\textbf{Legal \& Regulatory} & Statutory restrictions, such as ERISA fiduciary standards, UCITS concentration caps, and trust law governing prudent investor rules. \\
\hline
\textbf{Unique Circumstances} & Client-specific preferences: ESG mandates, religious restrictions, or concentrated illiquid holdings (e.g., founder equity). \\
\hline
\end{tabularx}

\section{Modern Portfolio Theory \& Capital Allocation}

\subsection{Two-Asset Portfolio Expected Return \& Variance}

\begin{proofbox}{Mathematics of Two-Asset Diversification}
\begin{align}
    E(R_p) &= w_1 E(R_1) + w_2 E(R_2) \\[4pt]
    \sigma_p^2 &= w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \rho_{12} \sigma_1 \sigma_2
\end{align}
\textbf{Correlation Regimes:}
\begin{itemize}[leftmargin=1.2em, itemsep=1pt]
    \item \textbf{Perfect Positive ($\rho_{12} = +1$):} $\sigma_p = w_1 \sigma_1 + w_2 \sigma_2$. Pure linear combination; zero diversification benefit.
    \item \textbf{Zero Correlation ($\rho_{12} = 0$):} $\sigma_p = \sqrt{w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2} < w_1 \sigma_1 + w_2 \sigma_2$. Significant risk reduction.
    \item \textbf{Perfect Negative ($\rho_{12} = -1$):} Complete risk elimination ($\sigma_p = 0$) achieved at weight $w_1 = \frac{\sigma_2}{\sigma_1 + \sigma_2}$.
\end{itemize}
\end{proofbox}

\subsection{The Efficient Frontier, CAL \& Separation Theorem}

\begin{theorybox}{Tobin's Two-Fund Separation Theorem}
The portfolio choice problem cleanly separates into two completely independent decision steps:
\begin{enumerate}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{The Investment Decision (Objective):} Determine the optimal risky tangent portfolio ($M$) on the Efficient Frontier. This step is identical for all rational investors regardless of personal risk preferences.
    \item \textbf{The Financing Decision (Subjective):} Allocate total wealth between the risk-free asset ($R_f$) and the market portfolio ($M$) along the \textbf{Capital Allocation Line (CAL)}, dictated purely by the individual investor's risk-aversion coefficient ($A$).
\end{enumerate}
\end{theorybox}

\begin{center}
\resizebox{0.90\linewidth}{!}{
\begin{tikzpicture}
    % Grid 1: Efficient Frontier & CML
    \begin{scope}[shift={(0,0)}]
        \draw[->, thick, SlateGrey] (0,0) -- (5.0,0) node[right, font=\scriptsize] {Total Risk ($\sigma$)};
        \draw[->, thick, SlateGrey] (0,0) -- (0,3.6) node[above, font=\scriptsize] {Expected Return $E(R)$};

        % Markowitz Bullet
        \draw[very thick, RoyalBlue] (1.2, 1.4) to[out=60, in=190] (4.2, 3.2) node[right, font=\tiny\bfseries] {Efficient Frontier};
        \draw[thick, dashed, SlateGrey] (1.2, 1.4) to[out=-40, in=170] (4.2, 0.4);

        % CML Line
        \draw[thick, ForestGreen] (0, 0.8) -- (4.5, 3.4) node[right, font=\tiny\bfseries] {CML (Slope = Sharpe)};
        \filldraw[ForestGreen] (0, 0.8) circle (1.5pt) node[left, font=\tiny] {$R_f$};
        \filldraw[RoyalBlue] (2.2, 2.05) circle (1.8pt) node[above left, font=\tiny\bfseries] {Market $M$};

        \node[above, font=\footnotesize\bfseries] at (2.2, 3.4) {Capital Market Line ($\sigma$)};
    \end{scope}

    % Grid 2: Security Market Line
    \begin{scope}[shift={(6.2,0)}]
        \draw[->, thick, SlateGrey] (0,0) -- (5.0,0) node[right, font=\scriptsize] {Systematic Risk ($\beta$)};
        \draw[->, thick, SlateGrey] (0,0) -- (0,3.6) node[above, font=\scriptsize] {Expected Return $E(R)$};

        % SML Line
        \draw[very thick, DarkCrimson] (0, 0.8) -- (4.5, 3.2) node[right, font=\tiny\bfseries] {SML (Slope = ERP)};
        \filldraw[DarkCrimson] (0, 0.8) circle (1.5pt) node[left, font=\tiny] {$R_f$};
        \filldraw[DarkCrimson] (2.2, 2.0) circle (1.8pt) node[below right, font=\tiny\bfseries] {Market ($\beta=1$)};
        \draw[dotted, SlateGrey] (2.2, 0) -- (2.2, 2.0);

        % Alpha Mispricing
        \filldraw[ForestGreen] (1.5, 2.2) circle (1.5pt) node[above, font=\tiny\bfseries] {Undervalued ($\alpha > 0$)};
        \filldraw[DarkCrimson] (3.2, 1.8) circle (1.5pt) node[below, font=\tiny\bfseries] {Overvalued ($\alpha < 0$)};

        \node[above, font=\footnotesize\bfseries] at (2.2, 3.4) {Security Market Line ($\beta$)};
    \end{scope}
\end{tikzpicture}
}
\end{center}

\section{Asset Allocation Architecture \& Rebalancing Corridors}

\subsection{Strategic (SAA) vs.\ Tactical (TAA) Asset Allocation}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|Y|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Allocation Dimension} & \textbf{Strategic Asset Allocation (SAA)} & \textbf{Tactical Asset Allocation (TAA)} \\
\hline
\textbf{Time Horizon} & Long-term (5--20 years). Re-evaluated periodically. & Short-to-intermediate term (months to quarters). \\
\hline
\textbf{Analytical Driver} & Long-term Capital Market Expectations (CMEs) and investor risk/return objectives. & Transitory market mispricings and short-term economic momentum anomalies. \\
\hline
\textbf{Active Risk (Tracking)} & Forms the zero active-risk policy benchmark portfolio. & Deliberate active tilt away from SAA to capture tactical alpha. \\
\hline
\end{tabularx}

\subsection{Portfolio Rebalancing Corridors: Economic Determinants}

\begin{theorybox}{Optimal Rebalancing Corridor Widths}
Rebalancing involves restoring portfolio weights back to target SAA when market movements trigger drift:
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Transaction Costs:} Higher transaction costs / illiquidity $\implies$ \textbf{Wider Corridors} (avoid costly frequent turnover).
    \item \textbf{Asset Volatility:} Higher asset class volatility $\implies$ \textbf{Narrower Corridors} (prevents rapid accumulation of unmanaged risk).
    \item \textbf{Correlation with Other Holdings:} Higher correlation $\implies$ \textbf{Wider Corridors} (drifting together preserves relative balance).
    \item \textbf{Client Risk Aversion:} Higher risk aversion $\implies$ \textbf{Narrower Corridors} (tight risk control).
    \item \textbf{Tax Considerations:} Taxable accounts $\implies$ \textbf{Wider Corridors} (defers capital gains realization).
\end{itemize}
\end{theorybox}

\section{Downside Risk Metrics: VaR \& Expected Shortfall}

Traditional standard deviation treats upside and downside volatility symmetrically. Institutional risk management focuses on \textbf{downside asymmetric risk}:

\begin{theorybox}{Downside Risk Measurement Suite}
\begin{enumerate}[leftmargin=1.5em, itemsep=4pt]
    \item \textbf{Target Downside Deviation (Semi-Deviation):}
    Considers returns falling strictly below target benchmark $B$:
    \begin{equation}
        s_{\text{target}} = \sqrt{\frac{\sum_{t=1}^n \min(0, R_t - B)^2}{n - 1}}
    \end{equation}

    \item \textbf{Value-at-Risk (VaR):}
    The minimum expected loss over a specific time horizon $T$ at a given confidence level ($1 - \alpha$).
    Under the Parametric (Delta-Normal) Method:
    \begin{equation}
        \text{\textbf{VaR}} = -[\mu_p - z_\alpha \cdot \sigma_p] \times \text{Portfolio Value}
    \end{equation}
    Where $z_{0.05} = 1.645$ and $z_{0.01} = 2.326$ (one-tailed critical values).

    \item \textbf{Conditional VaR (CVaR / Expected Shortfall):}
    The expected value of the loss \textbf{conditional on the loss exceeding the VaR threshold}:
    \begin{equation}
        \text{CVaR} = E[L \mid L > \text{VaR}]
    \end{equation}
    CVaR is a coherent risk measure that captures catastrophic tail risk beyond VaR.
\end{enumerate}
\end{theorybox}

\section{The Capital Asset Pricing Model (CAPM) \& Security Market Line (SML)}

\begin{proofbox}{Derivation of Systematic Risk Beta ($\beta$) \& SML}
\begin{equation}
    \mathbf{\beta_i = \frac{\text{Cov}(R_i, R_m)}{\sigma_m^2} = \rho_{i,m} \frac{\sigma_i}{\sigma_m}}
\end{equation}
\textbf{The Security Market Line (CAPM Equation):}
\begin{equation}
    E(R_i) = R_f + \beta_i \left[ E(R_m) - R_f \right]
\end{equation}
\textbf{Jensen's Alpha Evaluation:}
\begin{equation}
    \text{Alpha } \alpha_i = R_{i,\text{forecast}} - \left[ R_f + \beta_i (R_m - R_f) \right]
\end{equation}
If $\alpha > 0 \implies$ \textbf{Undervalued} (Plots above SML $\implies$ Buy). If $\alpha < 0 \implies$ \textbf{Overvalued} (Plots below SML $\implies$ Sell).
\end{proofbox}

\section{Portfolio Performance Evaluation: Risk-Adjusted Ratios}

\begin{theorybox}{Portfolio Performance Metrics}
\begin{enumerate}[leftmargin=1.5em, itemsep=4pt]
    \item \textbf{Sharpe Ratio (Total Risk):}
    \begin{equation}
        \text{SR}_p = \frac{R_p - R_f}{\sigma_p}
    \end{equation}
    \item \textbf{Treynor Ratio (Systematic Risk):}
    \begin{equation}
        \text{TR}_p = \frac{R_p - R_f}{\beta_p}
    \end{equation}
    \item \textbf{$M^2$ (Modigliani--Modigliani Measure):}
    \begin{equation}
        M^2 = (R_p - R_f) \frac{\sigma_m}{\sigma_p} - (R_m - R_f) = \text{SR}_p \cdot \sigma_m - (R_m - R_f)
    \end{equation}
    \item \textbf{Information Ratio (IR):}
    \begin{equation}
        \text{IR} = \frac{R_p - R_B}{\sigma_{(R_p - R_B)}} = \frac{\text{Active Return}}{\text{Tracking Error}}
    \end{equation}
\end{enumerate}
\end{theorybox}

\section{Behavioral Finance: Cognitive Errors vs.\ Emotional Biases}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|Y|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Behavioral Dimension} & \textbf{Cognitive Errors (Information Processing / Beliefs)} & \textbf{Emotional Biases (Psychological / Impulsive)} \\
\hline
\textbf{Underlying Mechanism} & Stem from faulty reasoning, heuristic shortcuts, or informational processing limitations. & Stem from emotional impulses, feelings, or subconscious psychological defense mechanisms. \\
\hline
\textbf{Corrective Approach} & \textbf{Can be mitigated} through education, training, and objective decision-making frameworks. & \textbf{Must be accommodated} in portfolio construction; extremely difficult to train away. \\
\hline
\textbf{Key Biases} &
\begin{itemize}[leftmargin=1.1em, itemsep=1pt]
    \item \textbf{Conservatism:} Underreacting to new information.
    \item \textbf{Confirmation:} Seeking only supporting evidence.
    \item \textbf{Representativeness:} Classifying based on past stereotypes.
    \item \textbf{Anchoring:} Over-relying on initial figures.
    \item \textbf{Mental Accounting:} Treating money differently based on source or use.
\end{itemize} &
\begin{itemize}[leftmargin=1.1em, itemsep=1pt]
    \item \textbf{Loss Aversion:} Disutility of loss is $\approx 2\times$ utility of equal gain.
    \item \textbf{Overconfidence:} Overestimating knowledge and underestimating risk.
    \item \textbf{Endowment:} Valuing owned assets higher than unowned ones.
    \item \textbf{Status Quo:} Inertia; failing to rebalance.
    \item \textbf{Regret Aversion:} Avoiding decisions to avoid feeling regret.
\end{itemize} \\
\hline
\end{tabularx}

\newpage
"""
