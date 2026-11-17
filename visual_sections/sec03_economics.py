def get_economics():
    return r"""
\section{Topic 3: Economics}

\subsection{Visual 4-Market Structures Comparison Matrix}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.6cm}|C|C|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Feature} & \textbf{Perfect Competition} & \textbf{Monopolistic Comp.} & \textbf{Oligopoly} & \textbf{Monopoly} \\
\hline
\textbf{Number of Firms} & Very Many & Many & Few & Single \\
\hline
\textbf{Barriers to Entry} & None (Free entry/exit) & Low & High (Capital/patents) & Very High (Legal/natural) \\
\hline
\textbf{Product Nature} & Homogeneous (Identical) & Differentiated & Standard or Diff. & Unique (No close substitutes) \\
\hline
\textbf{Pricing Power} & Price Taker ($P = MR = MC$) & Some pricing power & Substantial (Interdependent) & Price Searcher / Maker \\
\hline
\textbf{Demand Curve} & Perfectly Elastic (Horizontal) & Downward (Elastic) & Kinked / Downward & Downward sloping \\
\hline
\textbf{Long-Run Profit} & \textbf{Zero Economic Profit} & \textbf{Zero Economic Profit} & Positive Economic Profit & Positive Economic Profit \\
\hline
\end{tabularx}
\end{center}

\subsection{Visual Firm Cost Curves: Breakeven vs.\ Shutdown Decision}

\begin{center}
\resizebox{0.88\linewidth}{!}{
\begin{tikzpicture}
    % Axes
    \draw[->, thick, SlateGrey] (0,0) -- (6.5,0) node[right, font=\small] {Quantity ($Q$)};
    \draw[->, thick, SlateGrey] (0,0) -- (0,4.5) node[above, font=\small] {Price / Cost ($P, C$)};

    % Curves
    % AVC
    \draw[thick, ForestGreen] (0.8, 2.5) to[out=-40, in=180] (3.0, 1.4) to[out=0, in=210] (5.8, 2.8) node[right, font=\footnotesize\bfseries] {AVC};
    % ATC
    \draw[thick, RoyalBlue] (0.8, 3.8) to[out=-45, in=180] (3.6, 2.2) to[out=0, in=220] (5.8, 3.8) node[right, font=\footnotesize\bfseries] {ATC};
    % MC
    \draw[very thick, DarkCrimson] (1.2, 1.2) to[out=-20, in=230] (2.2, 0.9) to[out=50, in=240] (3.0, 1.4) to[out=60, in=240] (3.6, 2.2) to[out=60, in=240] (5.2, 4.4) node[right, font=\footnotesize\bfseries] {MC};

    % Points
    \filldraw[RoyalBlue] (3.6, 2.2) circle (2pt) node[above left, font=\footnotesize\bfseries] {Breakeven ($P = \text{ATC}$)};
    \filldraw[ForestGreen] (3.0, 1.4) circle (2pt) node[below right, font=\footnotesize\bfseries] {Shutdown ($P = \text{AVC}$)};

    % Regions
    \node[draw, fill=LightGreenBg, rounded corners=2pt, font=\scriptsize, align=center] at (1.6, 3.6) {$P \ge \text{ATC}$:\\Economic Profit};
    \node[draw, fill=LightGreyBg, rounded corners=2pt, font=\scriptsize, align=center] at (1.8, 2.4) {$\text{AVC} \le P < \text{ATC}$:\\Operate Short-Run};
    \node[draw, fill=LightRedBg, rounded corners=2pt, font=\scriptsize, align=center] at (1.8, 0.5) {$P < \text{AVC}$:\\\textbf{Shut Down Now!}};
\end{tikzpicture}
}
\end{center}

\subsection{Macroeconomic Multipliers, FX Parity \& Business Cycles}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|>{\raggedright\arraybackslash}p{4.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Economic Concept} & \textbf{Mathematical Equation} & \textbf{Application Rules \& Traps} \\
\hline
\textbf{Fiscal Multiplier} & $\text{Multiplier} = \frac{1}{1 - MPC(1 - t)}$ & Measures aggregate demand expansion per dollar of new government spending. Balanced budget multiplier equals 1.0. \\
\hline
\textbf{Neutral Monetary Rate} & $r_{\text{neutral}} = r_{\text{trend real growth}} + \pi_{\text{target}}$ & Central bank rate $> r_{\text{neutral}} \implies$ \textbf{Contractionary}. \newline Central bank rate $< r_{\text{neutral}} \implies$ \textbf{Expansionary}. \\
\hline
\textbf{Covered Interest Parity} & $F_{P/B} = S_{P/B} \times \left(\frac{1 + r_P}{1 + r_B}\right)$ & Higher interest rate currency MUST trade at a forward discount to eliminate risk-free arbitrage. \\
\hline
\textbf{Real Exchange Rate} & $R_{P/B} = S_{P/B} \times \left(\frac{P_{\text{base}}}{P_{\text{price}}}\right)$ & Base currency purchasing power in price currency terms. \\
\hline
\textbf{Twin Deficits Identity} & $(X - M) = (S - I) + (T - G)$ & A budget deficit ($G > T$) and private investment exceeding savings ($I > S$) mandates a \textbf{trade deficit} ($M > X$). \\
\hline
\textbf{Economic Indicators} & \textbf{Leading:} Hours, permits, stock indices \newline \textbf{Coincident:} Payrolls, industrial production \newline \textbf{Lagging:} Unemployment duration, CPI & Leading indicators predict turning points; coincident describe current status; lagging confirm turning points. \\
\hline
\end{tabularx}
\end{center}

\newpage
"""
