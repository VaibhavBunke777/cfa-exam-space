def get_equities():
    return r"""
\section{Topic 6: Equity Investments}

\subsection{Visual Industry Life Cycle Curve \& Structural Stages}

\begin{center}
\resizebox{0.92\linewidth}{!}{
\begin{tikzpicture}
    % Axes
    \draw[->, thick, SlateGrey] (0,0) -- (11.0,0) node[right, font=\small] {Time};
    \draw[->, thick, SlateGrey] (0,0) -- (0,4.2) node[above, font=\small] {Industry Sales};

    % Life Cycle S-Curve
    \draw[very thick, RoyalBlue] (0.2,0.3) to[out=10, in=230] (2.2, 0.8) to[out=50, in=210] (5.0, 2.6) to[out=30, in=180] (7.8, 3.8) to[out=0, in=170] (9.6, 3.6) to[out=-10, in=140] (10.6, 2.8);

    % Stage Boundaries & Labels
    \draw[dashed, SlateGrey] (2.2, 0) -- (2.2, 3.8);
    \draw[dashed, SlateGrey] (5.0, 0) -- (5.0, 3.8);
    \draw[dashed, SlateGrey] (7.8, 0) -- (7.8, 3.8);
    \draw[dashed, SlateGrey] (9.6, 0) -- (9.6, 3.8);

    \node[font=\footnotesize\bfseries, align=center] at (1.2, 2.5) {1. Embryonic\\\scriptsize Slow growth\\\scriptsize High risk};
    \node[font=\footnotesize\bfseries, align=center] at (3.6, 3.2) {2. Growth\\\scriptsize Rapid growth\\\scriptsize Falling prices};
    \node[font=\footnotesize\bfseries, align=center] at (6.4, 3.2) {3. Shakeout\\\scriptsize Slowing growth\\\scriptsize Consolidation};
    \node[font=\footnotesize\bfseries, align=center] at (8.7, 2.8) {4. Mature\\\scriptsize Stable growth\\\scriptsize Cash cows};
    \node[font=\footnotesize\bfseries, align=center] at (10.3, 1.5) {5. Decline\\\scriptsize Negative\\\scriptsize Capacity cut};
\end{tikzpicture}
}
\end{center}

\subsection{Visual Porter's Five Forces Model}

\begin{center}
\resizebox{0.88\linewidth}{!}{
\begin{tikzpicture}[
    box/.style={rectangle, draw=RoyalBlue, fill=LightBlueBg, rounded corners=3pt, text width=3.8cm, align=center, font=\small\bfseries},
    centerbox/.style={rectangle, draw=DarkCrimson, fill=LightRedBg, rounded corners=3pt, text width=4.0cm, align=center, font=\small\bfseries},
    arrow/.style={Latex-Latex, thick, SlateGrey}
]
    \node[centerbox] (core) {Rivalry Among Existing Competitors\\\footnotesize Industry Concentration (HHI)};
    \node[box, above=1.0cm of core] (entrants) {Threat of New Entrants\\\footnotesize Barriers to entry, capital requirements};
    \node[box, below=1.0cm of core] (substitutes) {Threat of Substitutes\\\footnotesize Relative price/performance};
    \node[box, left=1.2cm of core] (suppliers) {Bargaining Power of Suppliers\\\footnotesize Input differentiation};
    \node[box, right=1.2cm of core] (buyers) {Bargaining Power of Buyers\\\footnotesize Buyer switching costs};

    \draw[arrow] (entrants) -- (core);
    \draw[arrow] (substitutes) -- (core);
    \draw[arrow] (suppliers) -- (core);
    \draw[arrow] (buyers) -- (core);
\end{tikzpicture}
}
\end{center}

\subsection{Equity Valuation Models \& Market Structures}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|>{\raggedright\arraybackslash}p{4.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Valuation Model} & \textbf{Mathematical Equation} & \textbf{Operational Context \& Traps} \\
\hline
\textbf{Gordon Growth Model} & $V_0 = \frac{D_0 (1 + g)}{r - g} = \frac{D_1}{r - g}$ \newline $g = b \times \text{ROE} = (1 - \text{Payout}) \times \text{ROE}$ & If question says ``just paid dividend'', multiply by $(1+g)$! Sustainable growth $g$ requires $r > g$. \\
\hline
\textbf{Justified P/E Multiples} & \textbf{Forward:} $\frac{P_0}{E_1} = \frac{1 - b}{r - g}$ \newline \textbf{Trailing:} $\frac{P_0}{E_0} = \frac{(1 - b)(1 + g)}{r - g}$ & If market P/E $<$ Justified P/E, stock is \textbf{undervalued} (BUY). If market P/E $>$ Justified P/E, stock is \textbf{overvalued} (SELL). \\
\hline
\textbf{Enterprise Value (EV)} & $\text{EV} = \text{Mkt Cap} + \text{Debt} + \text{Pref} + \text{Minority Int} - \text{Cash}$ & Multiples like $\text{EV}/\text{EBITDA}$ compare total capital enterprise value against pre-interest operating earnings. \\
\hline
\textbf{Index Weighting Methods} & \textbf{Price-Weighted:} $\frac{\sum P_i}{D}$ (splits alter $D$) \newline \textbf{Cap-Weighted:} $\sum P_i Q_i$ (mega-cap bias) \newline \textbf{Equal-Weighted:} $\frac{1}{N}\sum R_i$ (small-cap bias) & Price-weighted dominated by high-priced shares (DJIA); cap-weighted dominated by momentum large caps (S\&P 500). \\
\hline
\textbf{Margin Call Formula} & $P_{\text{margin call}} = P_0 \times \left(\frac{1 - \text{Initial Margin}}{1 - \text{Maintenance Margin}}\right)$ & Calculates the critical share price threshold below which an equity margin investor faces an immediate margin deposit call. \\
\hline
\textbf{EMH Efficiency Forms} & \textbf{Weak:} Past prices (No tech analysis) \newline \textbf{Semi-Strong:} Public info (No fund analysis) \newline \textbf{Strong:} All public and private insider info & Semi-strong EMH implies prices adjust instantaneously to new corporate filings, press releases, and earnings announcements. \\
\hline
\end{tabularx}
\end{center}

\newpage
"""
