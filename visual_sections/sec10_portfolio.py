def get_portfolio():
    return r"""
\section{Topic 10: Portfolio Construction}

\subsection{Figure 11: Characteristics of Different Types of Investors (Secret Sauce p.~192)}

\begin{center}
\footnotesize
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.4cm}|p{2.0cm}|p{2.2cm}|p{1.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Investor Type} & \textbf{Risk Tolerance} & \textbf{Investment Horizon} & \textbf{Liquidity Needs} & \textbf{Income Needs \& Key Constraints} \\
\hline
\textbf{Individuals} & Depends on individual & Depends on individual & Depends on individual & Life-cycle dependent (wealth accumulation vs.\ retirement spending); taxable. \\
\hline
\textbf{Banks} & \textbf{Low} & \textbf{Short} & \textbf{High} & Must pay interest on deposits; heavy Basel regulatory capital; hold liquid short-term debt. \\
\hline
\textbf{Endowments} & \textbf{High} & \textbf{Long (Perpetual)} & \textbf{Low} & Support ongoing university budget; standard 4--5\% spending rule; capture illiquidity premium. \\
\hline
\textbf{Foundations} & \textbf{Medium to High} & \textbf{Long (Perpetual)} & \textbf{Moderate} & Mandated annual payout (e.g., US 5\% rule to maintain tax-exempt status); charitable grants. \\
\hline
\textbf{Insurance (Life)} & \textbf{Low} & \textbf{Long} & \textbf{Low to Moderate} & Fund predictable actuarial life claims; strict regulatory reserve rules; duration matching. \\
\hline
\textbf{Insurance (P\&C)} & \textbf{Low} & \textbf{Short} & \textbf{High} & Highly unpredictable underwriting claims (natural disasters); short-duration liquid debt. \\
\hline
\textbf{Mutual Funds} & Depends on fund & Depends on fund & \textbf{High} & Must satisfy daily retail investor redemptions without fire sales; pass-through tax entities. \\
\hline
\textbf{DB Pensions} & \textbf{High} (young plan)\par \textbf{Low} (mature plan) & \textbf{Long} (active plan)\par \textbf{Short} (mature plan) & \textbf{Low} (young plan)\par \textbf{High} (mature plan) & Contractual obligation to pay retiree lifetime pensions; ERISA / LDI liability matching. \\
\hline
\textbf{Sovereign Wealth} & \textbf{High} & \textbf{Long} & \textbf{Low} & Intergenerational wealth transfer, commodity revenue sterilization, or fiscal stabilization. \\
\hline
\end{tabularx}
\end{center}

\subsection{Visual Efficient Frontier, CAL, CML \& SML Comparison}

\begin{center}
\resizebox{0.92\linewidth}{!}{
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

        \node[above, font=\footnotesize\bfseries] at (2.2, 3.4) {Capital Market Line (Total Risk $\sigma$)};
    \end{scope}

    % Grid 2: SML & Alpha
    \begin{scope}[shift={(6.2,0)}]
        \draw[->, thick, SlateGrey] (0,0) -- (5.0,0) node[right, font=\scriptsize] {Systematic Risk ($\beta$)};
        \draw[->, thick, SlateGrey] (0,0) -- (0,3.6) node[above, font=\scriptsize] {Expected Return $E(R)$};

        % SML Line
        \draw[very thick, DarkCrimson] (0, 0.8) -- (4.5, 3.2) node[right, font=\tiny\bfseries] {SML (CAPM)};
        \filldraw[DarkCrimson] (0, 0.8) circle (1.5pt) node[left, font=\tiny] {$R_f$};
        \filldraw[DarkCrimson] (2.2, 2.0) circle (1.5pt) node[below right, font=\tiny] {$\beta=1, E(R_m)$};

        % Undervalued & Overvalued
        \filldraw[ForestGreen] (2.2, 2.6) circle (2pt) node[above, font=\tiny\bfseries] {Undervalued ($\alpha > 0$, BUY)};
        \draw[dashed, ForestGreen] (2.2, 2.0) -- (2.2, 2.6);

        \filldraw[DarkCrimson] (2.2, 1.4) circle (2pt) node[below, font=\tiny\bfseries] {Overvalued ($\alpha < 0$, SELL)};
        \draw[dashed, DarkCrimson] (2.2, 1.4) -- (2.2, 2.0);

        \node[above, font=\footnotesize\bfseries] at (2.2, 3.4) {Security Market Line (Systematic Risk $\beta$)};
    \end{scope}
\end{tikzpicture}
}
\end{center}

\subsection{Modern Portfolio Mathematics, Ratios \& Behavioral Biases}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|>{\raggedright\arraybackslash}p{4.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Portfolio Concept} & \textbf{Mathematical Equation} & \textbf{Operational Context \& Traps} \\
\hline
\textbf{Portfolio Variance} & $\sigma_p^2 = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \rho_{1,2} \sigma_1 \sigma_2$ & Diversification benefit exists whenever correlation $\rho < 1$. Maximum risk reduction occurs at $\rho = -1$. \\
\hline
\textbf{Capital Asset Pricing Model (CAPM)} & $E(R_i) = R_f + \beta_i [E(R_m) - R_f]$ \newline $\beta_i = \frac{\text{Cov}(R_i, R_m)}{\sigma_m^2} = \frac{\rho_{i,m}\sigma_i}{\sigma_m}$ & Plots on SML. Assets with return above SML are \textbf{undervalued} (positive alpha $\alpha > 0$). Assets below are \textbf{overvalued}. \\
\hline
\textbf{Sharpe vs.\ Treynor} & \textbf{Sharpe:} $\frac{R_p - R_f}{\sigma_p}$ \newline \textbf{Treynor:} $\frac{R_p - R_f}{\beta_p}$ & Use \textbf{Sharpe} when evaluating an investor's \textbf{entire wealth} (total risk); use \textbf{Treynor} or Jensen's Alpha for additions to diversified portfolios. \\
\hline
\textbf{Cognitive vs.\ Emotional Biases} & \textbf{Cognitive:} Belief perseverance, framing, anchoring, mental accounting. \newline \textbf{Emotional:} Loss aversion, regret, overconfidence. & \textbf{Cognitive errors can be moderated} via client education; \textbf{Emotional biases must be adapted to} by tailoring portfolio allocations! \\
\hline
\textbf{IPS Risk Preference} & Ability vs.\ Willingness conflicts & If \textbf{Ability is Low} and \textbf{Willingness is High}, the advisor MUST classify the investor as having \textbf{LOW risk tolerance}! \\
\hline
\end{tabularx}
\end{center}

\end{document}
"""
