def get_portfolio():
    return r"""
\section{Topic 10: Portfolio Construction (352 Questions Mapped)}

Portfolio Construction tests the mechanics of diversification, the Investment Policy Statement (IPS), Modern Portfolio Theory (MPT), CAPM pricing, performance attribution, and behavioral finance biases.

\subsection{Tier 1: Foundational Frameworks, Taxonomy \& Secret Sauce Investor Profiles}

\subsubsection{Figure 11: Characteristics of Different Types of Investors (Secret Sauce p.~192)}

\begin{center}
\footnotesize
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.4cm}|p{2.0cm}|p{2.2cm}|p{1.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Investor Type} & \textbf{Risk Tolerance} & \textbf{Investment Horizon} & \textbf{Liquidity Needs} & \textbf{Income Needs \& Regulatory / Liability Context} \\
\hline
\textbf{Individuals} & Depends on individual & Depends on individual & Depends on individual & Tailored to personal life-cycle stage (wealth accumulation vs.\ retirement spending); taxable. \\
\hline
\textbf{Banks} & \textbf{Low} & \textbf{Short} & \textbf{High} & Must pay interest on deposits; heavy Basel regulatory capital; invest in short-term T-bills and CP. \\
\hline
\textbf{Endowments} & \textbf{High} & \textbf{Long (Perpetual)} & \textbf{Low} & Support university budgets; standard spending policy (4--5\%); perpetual horizon captures illiquidity premium. \\
\hline
\textbf{Foundations} & \textbf{Medium to High} & \textbf{Long (Perpetual)} & \textbf{Moderate} & Mandated grant payout rules (e.g., US 5\% annual spending to preserve tax-exempt status); no contractual liabilities. \\
\hline
\textbf{Insurance (Life)} & \textbf{Low} & \textbf{Long} & \textbf{Low to Moderate} & Fund predictable actuarial life claims; strict regulatory reserve requirements; match long-duration liabilities. \\
\hline
\textbf{Insurance (P\&C)} & \textbf{Low} & \textbf{Short} & \textbf{High} & Highly unpredictable underwriting claims (natural disasters); short-duration liquid high-quality debt. \\
\hline
\textbf{Mutual Funds} & Depends on fund & Depends on fund & \textbf{High} & Must meet daily retail investor redemptions without fire sales; pass-through tax entities. \\
\hline
\textbf{DB Pensions} & \textbf{High} (young workforce)\par \textbf{Low} (mature plan) & \textbf{Long} (active plan)\par \textbf{Short} (mature plan) & \textbf{Low} (young plan)\par \textbf{High} (mature plan) & Contractual obligation to pay retiree lifetime benefits; ERISA / fiduciary rules; Liability-Driven Investment (LDI). \\
\hline
\textbf{Sovereign Wealth} & \textbf{High} & \textbf{Long} & \textbf{Low} & Intergenerational wealth transfer, commodity revenue sterilization, or fiscal stabilization; tax-exempt. \\
\hline
\end{tabularx}
\end{center}

\begin{tierbox}{IPS Risk Profile Determination: Ability vs.\ Willingness}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Ability to Bear Risk:} Determined objectively by financial circumstances (long time horizon, high net worth relative to spending, stable employment, ample emergency cash cushion).
    \item \textbf{Willingness to Bear Risk:} Determined subjectively by psychological comfort and attitudes toward risk.
    \item \textbf{Resolution Rule:} When \textbf{Ability is Low} but \textbf{Willingness is High}, the advisor MUST evaluate the client as having \textbf{LOW RISK TOLERANCE} because taking excess risk would impair the client's financial survival! When Ability is High but Willingness is Low, the advisor seeks to educate the client, but must never force unwanted risk.
\end{itemize}
\end{tierbox}

\subsection{Tier 2: Analytical Mechanics \& Modern Portfolio Theory}

\subsubsection{Two-Asset Portfolio Variance \& Capital Allocation Line}

\begin{align*}
    \text{\textbf{Portfolio Variance:}} \quad \sigma_p^2 &= w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \text{Cov}_{1,2} = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \rho_{1,2} \sigma_1 \sigma_2 \\[4pt]
    \text{\textbf{Capital Allocation Line:}} \quad E(R_c) &= R_f + \left[\frac{E(R_p) - R_f}{\sigma_p}\right] \sigma_c \quad \text{\footnotesize (Slope is the Sharpe Ratio)} \\[4pt]
    \text{\textbf{Capital Market Line:}} \quad E(R_p) &= R_f + \left[\frac{E(R_m) - R_f}{\sigma_m}\right] \sigma_p \quad \text{\footnotesize (Efficient portfolios only)}
\end{align*}

\subsection{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Exam Traps}

\subsubsection{CAPM, Security Market Line (SML) \& Mispricing Decisions}

\begin{align*}
    \text{\textbf{Security Market Line (SML):}} \quad E(R_i) &= R_f + \beta_i [E(R_m) - R_f], \qquad \text{where } \beta_i = \frac{\text{Cov}(R_i, R_m)}{\sigma_m^2} = \frac{\rho_{i,m} \sigma_i}{\sigma_m}
\end{align*}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{3.2cm}|C|C|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Valuation Status} & \textbf{Estimated Return vs.\ SML} & \textbf{Jensen's Alpha ($\alpha_i$)} & \textbf{Plot Position \& Action} \\
\hline
\textbf{Undervalued} & Estimated Return $>$ SML Required & $\alpha_i > 0$ & Plots \textbf{ABOVE} SML $\implies$ \textbf{BUY} \\
\hline
\textbf{Fairly Priced} & Estimated Return $=$ SML Required & $\alpha_i = 0$ & Plots \textbf{ON} SML $\implies$ Hold \\
\hline
\textbf{Overvalued} & Estimated Return $<$ SML Required & $\alpha_i < 0$ & Plots \textbf{BELOW} SML $\implies$ \textbf{SELL} \\
\hline
\end{tabularx}
\end{center}

\begin{trapbox}{High-Yield Portfolio Management Traps Mined from Question Bank}
\begin{itemize}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{CML vs.\ SML Distinction:} The Capital Market Line (CML) graphs Expected Return against \textbf{Total Risk ($\sigma$)} and applies \textit{only} to fully diversified efficient portfolios. The Security Market Line (SML) graphs Expected Return against \textbf{Systematic Risk ($\beta$)} and applies to \textbf{ALL assets} (efficient or inefficient individual stocks and portfolios).
    \item \textbf{Sharpe vs.\ Treynor Portfolio Evaluation Selection:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item Use \textbf{Sharpe Ratio} ($\frac{R_p - R_f}{\sigma_p}$) when evaluating a portfolio that represents the client's \textbf{entire wealth} (penalizes total risk, including uncompensated unsystematic risk).
        \item Use \textbf{Treynor Ratio} ($\frac{R_p - R_f}{\beta_p}$) or \textbf{Jensen's Alpha} when evaluating an investment manager being considered as an addition to an already well-diversified fund (penalizes only systematic risk).
    \end{itemize}
    \item \textbf{Cognitive Errors vs.\ Emotional Biases Resolution:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Cognitive Errors (Belief perseverance, Framing, Anchoring, Mental Accounting):} Stem from faulty reasoning; can be corrected through \textbf{client education and information}.
        \item \textbf{Emotional Biases (Loss Aversion, Overconfidence, Regret Aversion, Endowment Bias):} Stem from psychological impulse; advisors must \textbf{adapt the portfolio asset allocation} to accommodate emotional biases rather than attempt to change the client's personality.
    \end{itemize}
\end{itemize}
\end{trapbox}

\newpage
"""
