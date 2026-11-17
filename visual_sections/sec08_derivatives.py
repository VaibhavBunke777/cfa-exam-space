def get_derivatives():
    return r"""
\section{Topic 8: Derivatives and Risk Management}

\subsection{Visual Option Payoffs: Calls vs.\ Puts (Long vs.\ Short Positions)}

\begin{center}
\resizebox{0.92\linewidth}{!}{
\begin{tikzpicture}
    % Grid 1: Long Call
    \begin{scope}[shift={(0,0)}]
        \draw[->, thick, SlateGrey] (0,-1) -- (4.2,-1) node[right, font=\scriptsize] {$S_T$};
        \draw[->, thick, SlateGrey] (0,-1) -- (0,2.2) node[above, font=\scriptsize] {Profit};
        \draw[dotted, SlateGrey] (0,0) -- (4.2,0);
        \draw[thick, ForestGreen] (0,-0.6) -- (2.0,-0.6) -- (3.8,1.8) node[right, font=\scriptsize\bfseries] {Long Call};
        \filldraw[ForestGreen] (2.0,0) circle (1.5pt) node[below=2pt, font=\tiny] {$X$};
        \filldraw[ForestGreen] (2.6,0) circle (1.5pt) node[below=2pt, font=\tiny] {$X+c_0$};
        \node[above, font=\footnotesize\bfseries] at (2.0,2.0) {Long Call (Unlimited Upside)};
    \end{scope}

    % Grid 2: Short Call
    \begin{scope}[shift={(5.5,0)}]
        \draw[->, thick, SlateGrey] (0,-2.2) -- (4.2,-2.2) node[right, font=\scriptsize] {$S_T$};
        \draw[->, thick, SlateGrey] (0,-2.2) -- (0,1.0) node[above, font=\scriptsize] {Profit};
        \draw[dotted, SlateGrey] (0,0) -- (4.2,0);
        \draw[thick, DarkCrimson] (0,0.6) -- (2.0,0.6) -- (3.8,-1.8) node[right, font=\scriptsize\bfseries] {Short Call};
        \filldraw[DarkCrimson] (2.0,0) circle (1.5pt) node[above=2pt, font=\tiny] {$X$};
        \node[above, font=\footnotesize\bfseries] at (2.0,1.0) {Short Call (Capped Upside)};
    \end{scope}

    % Grid 3: Long Put
    \begin{scope}[shift={(0,-3.8)}]
        \draw[->, thick, SlateGrey] (0,-1) -- (4.2,-1) node[right, font=\scriptsize] {$S_T$};
        \draw[->, thick, SlateGrey] (0,-1) -- (0,2.2) node[above, font=\scriptsize] {Profit};
        \draw[dotted, SlateGrey] (0,0) -- (4.2,0);
        \draw[thick, ForestGreen] (0,1.4) -- (2.0,-0.6) -- (3.8,-0.6) node[right, font=\scriptsize\bfseries] {Long Put};
        \filldraw[ForestGreen] (2.0,0) circle (1.5pt) node[below=2pt, font=\tiny] {$X$};
        \node[above, font=\footnotesize\bfseries] at (2.0,2.0) {Long Put (Downside Bear)};
    \end{scope}

    % Grid 4: Short Put
    \begin{scope}[shift={(5.5,-3.8)}]
        \draw[->, thick, SlateGrey] (0,-2.2) -- (4.2,-2.2) node[right, font=\scriptsize] {$S_T$};
        \draw[->, thick, SlateGrey] (0,-2.2) -- (0,1.0) node[above, font=\scriptsize] {Profit};
        \draw[dotted, SlateGrey] (0,0) -- (4.2,0);
        \draw[thick, DarkCrimson] (0,-1.4) -- (2.0,0.6) -- (3.8,0.6) node[right, font=\scriptsize\bfseries] {Short Put};
        \filldraw[DarkCrimson] (2.0,0) circle (1.5pt) node[above=2pt, font=\tiny] {$X$};
        \node[above, font=\footnotesize\bfseries] at (2.0,1.0) {Short Put (Capped Gain)};
    \end{scope}
\end{tikzpicture}
}
\end{center}

\subsection{Visual One-Period Binomial Option Model Tree}

\begin{center}
\resizebox{0.88\linewidth}{!}{
\begin{tikzpicture}[
    node distance=1.8cm,
    snode/.style={rectangle, draw=RoyalBlue, fill=LightBlueBg, rounded corners=3pt, font=\small\bfseries, align=center},
    arrow/.style={-Latex, thick, SlateGrey}
]
    \node[snode] (root) {$S_0 = 100$\\$c_0 = \text{?}$};
    \node[snode, above right=0.8cm and 3.0cm of root] (up) {$S_u = S_0 \times u = 125$\\$c_u = \max(0, S_u - X) = 25$};
    \node[snode, below right=0.8cm and 3.0cm of root] (down) {$S_d = S_0 \times d = 80$\\$c_d = \max(0, S_d - X) = 0$};

    \draw[arrow] (root) -- node[above, font=\footnotesize] {Up Move ($\pi$)} (up);
    \draw[arrow] (root) -- node[below, font=\footnotesize] {Down Move ($1-\pi$)} (down);

    \node[draw, fill=LightGreenBg, rounded corners=2pt, right=1.0cm of down, font=\footnotesize, align=left] at (4.5, 0) {
        \textbf{Risk-Neutral Probability:} $\pi = \frac{(1 + r) - d}{u - d}$\\[3pt]
        \textbf{Option Price:} $c_0 = \frac{\pi c_u + (1 - \pi) c_d}{1 + r}$\\[3pt]
        \textbf{Hedge Ratio (Delta):} $h = \frac{c_u - c_d}{S_u - S_d}$
    };
\end{tikzpicture}
}
\end{center}

\subsection{Put-Call Parity, Synthetic Assets \& Forward Valuation}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|>{\raggedright\arraybackslash}p{4.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Contract Mechanism} & \textbf{Mathematical Equation} & \textbf{Replication Architecture \& Traps} \\
\hline
\textbf{Put-Call Parity} & $\underbrace{c + \frac{X}{(1 + r)^T}}_{\text{Fiduciary Call}} = \underbrace{p + S}_{\text{Protective Put}}$ & \textbf{Synthetic Stock:} $S = c - p + \frac{X}{(1 + r)^T}$ \newline \textbf{Synthetic Call:} $c = p + S - \frac{X}{(1 + r)^T}$ \\
\hline
\textbf{Forward Price ($t=0$)} & $F_0(T) = (S_0 - \gamma + \theta)(1 + r)^T$ & $\gamma$ is PV of underlying benefits (dividends); $\theta$ is PV of storage/carrying costs. Value at start is zero ($V_0 = 0$). \\
\hline
\textbf{Forward Value ($t$)} & $V_t = S_t - \gamma_t + \theta_t - \frac{F_0(T)}{(1 + r)^{T - t}}$ & Value fluctuates throughout life as spot price and rates move. At expiration $T$: $V_T = S_T - F_0(T)$. \\
\hline
\textbf{Futures vs.\ Forwards} & \textbf{Futures:} Standardized, exchange-traded, daily MTM, clearinghouse novation. & Maintenance margin breaches trigger margin call requiring funds to restore to \textbf{Initial Margin level}. \\
\hline
\textbf{Option Sensitivity} & $S \uparrow \implies c \uparrow, p \downarrow; \quad X \uparrow \implies c \downarrow, p \uparrow$ \newline $r \uparrow \implies c \uparrow, p \downarrow; \quad \sigma \uparrow \implies c \uparrow, p \uparrow$ & Volatility ($\sigma$) is the ONLY parameter that increases the value of both European calls and puts simultaneously! \\
\hline
\end{tabularx}
\end{center}

\newpage
"""
