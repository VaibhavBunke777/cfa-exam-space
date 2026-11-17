def get_corpfin():
    return r"""
\section{Topic 5: Corporate Issuers (Corporate Finance)}

\subsection{Visual Working Capital Timeline: Operating vs.\ Cash Conversion Cycle}

\begin{center}
\resizebox{0.92\linewidth}{!}{
\begin{tikzpicture}
    % Timeline base
    \draw[->, thick, SlateGrey] (0,0) -- (11.5,0) node[right, font=\small] {Time (Days)};

    % Key Milestones
    \filldraw[RoyalBlue] (0,0) circle (2.5pt) node[below=4pt, font=\scriptsize, align=center] {Inventory\\Purchased};
    \filldraw[AmberGold] (3.5,0) circle (2.5pt) node[below=4pt, font=\scriptsize, align=center] {Payables\\Settled (Cash Out)};
    \filldraw[ForestGreen] (7.0,0) circle (2.5pt) node[below=4pt, font=\scriptsize, align=center] {Finished Goods\\Sold to Customer};
    \filldraw[DarkCrimson] (11.0,0) circle (2.5pt) node[below=4pt, font=\scriptsize, align=center] {Receivables Collected\\(Cash In)};

    % Brackets
    \draw[thick, SlateGrey, |-|] (0, 0.8) -- node[above, font=\footnotesize\bfseries] {Days Inventory Outstanding (DIO = 70d)} (7.0, 0.8);
    \draw[thick, SlateGrey, |-|] (7.0, 0.8) -- node[above, font=\footnotesize\bfseries] {Days Sales Outstanding (DSO = 40d)} (11.0, 0.8);
    \draw[very thick, RoyalBlue, |-|] (0, 1.6) -- node[above, font=\small\bfseries] {Operating Cycle = DIO + DSO (110 Days)} (11.0, 1.6);

    \draw[thick, AmberGold, |-|] (0, -1.3) -- node[below, font=\footnotesize\bfseries] {Days Payables (DPO = 35d)} (3.5, -1.3);
    \draw[very thick, DarkCrimson, |-|] (3.5, -1.3) -- node[below, font=\small\bfseries] {Cash Conversion Cycle (CCC = DIO + DSO - DPO = 75 Days)} (11.0, -1.3);
\end{tikzpicture}
}
\end{center}

\subsection{Visual NPV Profile \& Conflicting Project Crossover}

\begin{center}
\resizebox{0.88\linewidth}{!}{
\begin{tikzpicture}
    % Axes
    \draw[->, thick, SlateGrey] (0,0) -- (6.5,0) node[right, font=\small] {Discount Rate ($k$)};
    \draw[->, thick, SlateGrey] (0,-1) -- (0,3.5) node[above, font=\small] {NPV (\$ millions)};

    % Curves
    \draw[thick, RoyalBlue] (0, 3.2) -- (5.5, -0.6) node[right, font=\footnotesize\bfseries] {Project A};
    \draw[thick, ForestGreen] (0, 2.2) -- (4.2, -0.6) node[right, font=\footnotesize\bfseries] {Project B};

    % Crossover Point
    \filldraw[DarkCrimson] (1.8, 1.45) circle (2pt) node[above right, font=\footnotesize\bfseries] {Crossover Rate ($k^*$)};
    \draw[dashed, DarkCrimson] (1.8, 0) -- (1.8, 1.45);

    % Decision rule
    \node[draw, fill=LightGreenBg, rounded corners=2pt, font=\scriptsize, align=center] at (1.0, 0.5) {$k < k^*$:\\Project A higher NPV};
    \node[draw, fill=LightBlueBg, rounded corners=2pt, font=\scriptsize, align=center] at (3.5, 1.0) {$k > k^*$:\\Project B higher NPV};
\end{tikzpicture}
}
\end{center}

\subsection{Liquidity Management, WACC \& Capital Structure}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|>{\raggedright\arraybackslash}p{4.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Corporate Mechanism} & \textbf{Operational Equation / Framework} & \textbf{Key Decision Rule \& Trap} \\
\hline
\textbf{Drags vs.\ Pulls on Liquidity} & \textbf{Drags:} Delayed inflows (uncollected AR, obsolete inventory). \newline \textbf{Pulls:} Accelerated outflows (early payments, reduced credit lines). & Confusing a reduced bank credit line (pull) with slow customer cash payments (drag). \\
\hline
\textbf{Cost of Capital (WACC)} & $\text{WACC} = w_d r_d(1 - t) + w_p r_p + w_e r_e$ & Use target or market value weights. Pre-tax cost of debt must be adjusted by $(1 - t)$. \\
\hline
\textbf{Cost of Equity Models} & \textbf{CAPM:} $r_e = R_f + \beta [E(R_m) - R_f]$ \newline \textbf{DDM:} $r_e = \frac{D_1}{P_0} + g$ & In CAPM, $[E(R_m) - R_f]$ is Equity Risk Premium; if given expected market return, subtract $R_f$! \\
\hline
\textbf{Pure-Play Project Beta} & $\beta_{\text{asset}} = \beta_{\text{equity, comp}} \left[\frac{1}{1 + (1 - t)(D/E)_{\text{comp}}}\right]$ \newline $\beta_{\text{target equity}} = \beta_{\text{asset}} \left[1 + (1 - t)(D/E)_{\text{target}}\right]$ & Unlever comparable firm using its own tax and leverage; relever using target firm's parameters. \\
\hline
\textbf{Mutually Exclusive Projects} & If NPV and IRR conflict: \textbf{Select project with HIGHER NPV} strictly. & NPV assumes reinvestment at WACC; IRR assumes reinvestment at IRR. NPV maximizes shareholder wealth. \\
\hline
\textbf{Capital Structure Theories} & \textbf{MM I (No tax):} $V_L = V_U$ \newline \textbf{MM I (Tax):} $V_L = V_U + (t \times D)$ \newline \textbf{Trade-Off:} Optimal debt balances tax shield vs.\ distress. & Pecking Order Theory: Firms prefer internal cash $\to$ debt $\to$ equity due to asymmetric information. \\
\hline
\end{tabularx}
\end{center}

\newpage
"""
