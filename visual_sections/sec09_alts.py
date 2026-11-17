def get_alts():
    return r"""
\section{Topic 9: Alternative Investments}

\subsection{Visual Private Capital Financing Stages Lifecycle}

\begin{center}
\resizebox{0.92\linewidth}{!}{
\begin{tikzpicture}[
    node distance=1.1cm,
    stage/.style={rectangle, draw=RoyalBlue, fill=LightBlueBg, rounded corners=3pt, text width=2.4cm, align=center, font=\scriptsize\bfseries},
    exit/.style={rectangle, draw=DarkCrimson, fill=LightRedBg, rounded corners=3pt, text width=2.4cm, align=center, font=\scriptsize\bfseries},
    arrow/.style={-Latex, thick, RoyalBlue}
]
    \node[stage] (angel) {1. Angel\\\tiny Individual angels\\\tiny Idea/concept};
    \node[stage, right=0.5cm of angel] (seed) {2. Seed\\\tiny Proof of concept\\\tiny Product testing};
    \node[stage, right=0.5cm of seed] (early) {3. Early Stage\\\tiny Series A/B\\\tiny Commercial ramp};
    \node[stage, right=0.5cm of early] (later) {4. Later Stage\\\tiny Expansion\\\tiny Working capital};
    \node[stage, right=0.5cm of later] (mezz) {5. Mezzanine\\\tiny Pre-IPO debt\\\tiny Equity kickers};
    \node[exit, right=0.5cm of mezz] (exitnode) {6. Exit\\\tiny IPO / Trade Sale\\\tiny Secondary Buyout};

    \draw[arrow] (angel) -- (seed);
    \draw[arrow] (seed) -- (early);
    \draw[arrow] (early) -- (later);
    \draw[arrow] (later) -- (mezz);
    \draw[arrow] (mezz) -- (exitnode);
\end{tikzpicture}
}
\end{center}

\subsection{Visual Commodity Futures Term Structure: Contango vs.\ Backwardation}

\begin{center}
\resizebox{0.88\linewidth}{!}{
\begin{tikzpicture}
    % Axes
    \draw[->, thick, SlateGrey] (0,0) -- (6.8,0) node[right, font=\small] {Maturity / Tenor ($T$)};
    \draw[->, thick, SlateGrey] (0,0) -- (0,3.8) node[above, font=\small] {Futures Price ($F$)};

    % Curves
    \draw[very thick, DarkCrimson] (0.5, 1.2) to[out=25, in=190] (6.0, 3.2) node[right, font=\footnotesize\bfseries] {Contango ($F > S$)};
    \draw[very thick, ForestGreen] (0.5, 3.2) to[out=-25, in=170] (6.0, 1.2) node[right, font=\footnotesize\bfseries] {Backwardation ($F < S$)};

    % Spot Point
    \filldraw[SlateGrey] (0.5, 2.2) circle (2pt) node[left, font=\footnotesize\bfseries] {Spot ($S_0$)};

    % Explanatory labels
    \node[draw, fill=LightRedBg, rounded corners=2pt, font=\scriptsize, align=center] at (3.2, 3.4) {Contango: High storage costs\\\textbf{Negative Roll Yield}};
    \node[draw, fill=LightGreenBg, rounded corners=2pt, font=\scriptsize, align=center] at (3.2, 0.8) {Backwardation: High convenience yield\\\textbf{Positive Roll Yield}};
\end{tikzpicture}
}
\end{center}

\subsection{Waterfalls, Fee Mechanics \& Alternative Asset Classes}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|>{\raggedright\arraybackslash}p{4.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Alternative Feature} & \textbf{Structural Architecture} & \textbf{Key Context \& Traps} \\
\hline
\textbf{American Waterfall} & Carried interest distributed on a \textbf{deal-by-deal basis} as each investment is exited. & \textbf{Favors the General Partner (GP)}. Requires a mandatory \textbf{clawback provision} if later deals produce losses! \\
\hline
\textbf{European Waterfall} & LPs must receive \textbf{100\% of capital plus hurdle return across the whole fund} before GP gets carry. & \textbf{Favors Limited Partners (LPs)}. Eliminates clawback risk; delays GP incentive payments until aggregate profit proven. \\
\hline
\textbf{Hard vs.\ Soft Hurdle} & \textbf{Hard:} Carry earned ONLY on return exceeding hurdle. \newline \textbf{Soft:} Carry earned on \textbf{ALL return} once hurdle met. & Soft hurdle typically utilizes a GP catch-up clause allocating 100\% of profits to GP until agreed split achieved. \\
\hline
\textbf{Commodity Returns} & $\text{Total Return} = \text{Spot Return} + \text{Roll Return} + \text{Collateral Return}$ & Roll return $= \frac{S_t - F_t}{S_t}$. Negative in contango; positive in backwardation. \\
\hline
\textbf{Real Estate Valuation} & $\text{Property Value} = \frac{\text{Net Operating Income (NOI)}}{\text{Capitalization Rate}}$ & Appraisal-based indices exhibit artificial \textbf{return smoothing} (understating volatility). Transaction indices more volatile. \\
\hline
\textbf{Digital Assets} & \textbf{Proof of Work:} Energy-intensive computational mining. \newline \textbf{Proof of Stake:} Validator staking; energy efficient. & Custody risks include private key loss and exchange counterparty insolvency. \\
\hline
\end{tabularx}
\end{center}

\newpage
"""
