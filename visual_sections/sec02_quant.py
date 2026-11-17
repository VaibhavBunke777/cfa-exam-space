def get_quant():
    return r"""
\section{Topic 2: Quantitative Methods}

\subsection{Visual Normal Distribution \& Confidence Interval Bands}

\begin{center}
\resizebox{0.92\linewidth}{!}{
\begin{tikzpicture}
    % Axes
    \draw[->, thick, SlateGrey] (-4.5,0) -- (4.5,0) node[right, font=\small] {$Z$};
    \draw[->, thick, SlateGrey] (0,0) -- (0,3.2) node[above, font=\small] {$f(Z)$};

    % Bell Curve
    \draw[very thick, RoyalBlue, domain=-4:4, samples=80] plot (\x, {2.8*exp(-\x*\x/2)});

    % Shaded Regions
    \draw[dashed, ForestGreen, thick] (-1,0) -- (-1, {2.8*exp(-0.5)});
    \draw[dashed, ForestGreen, thick] (1,0) -- (1, {2.8*exp(-0.5)});
    \node[ForestGreen, font=\footnotesize\bfseries] at (0, 1.2) {68.26\% within $\pm 1\sigma$};

    \draw[dashed, AmberGold, thick] (-1.96,0) -- (-1.96, {2.8*exp(-1.96*1.96/2)});
    \draw[dashed, AmberGold, thick] (1.96,0) -- (1.96, {2.8*exp(-1.96*1.96/2)});
    \node[AmberGold, font=\footnotesize\bfseries] at (0, 0.6) {95.0\% within $\pm 1.96\sigma$};

    \draw[dashed, DarkCrimson, thick] (-2.58,0) -- (-2.58, {2.8*exp(-2.58*2.58/2)});
    \draw[dashed, DarkCrimson, thick] (2.58,0) -- (2.58, {2.8*exp(-2.58*2.58/2)});
    \node[DarkCrimson, font=\footnotesize\bfseries] at (0, 0.18) {99.0\% within $\pm 2.58\sigma$};

    % Axis Labels
    \node[below, font=\footnotesize] at (0,0) {$\mu$};
    \node[below, font=\footnotesize] at (-1,0) {$-1\sigma$};
    \node[below, font=\footnotesize] at (1,0) {$+1\sigma$};
    \node[below, font=\footnotesize] at (-1.96,0) {$-1.96$};
    \node[below, font=\footnotesize] at (1.96,0) {$+1.96$};
    \node[below, font=\footnotesize] at (-2.58,0) {$-2.58$};
    \node[below, font=\footnotesize] at (2.58,0) {$+2.58$};
\end{tikzpicture}
}
\end{center}

\subsection{Hypothesis Testing Decision Logic Tree}

\begin{center}
\resizebox{0.92\linewidth}{!}{
\begin{tikzpicture}[
    node distance=1.1cm,
    stepbox/.style={rectangle, draw=SlateGrey, fill=LightGreyBg, rounded corners=3pt, text width=3.8cm, align=center, font=\small},
    decbox/.style={diamond, draw=RoyalBlue, fill=LightBlueBg, aspect=2, text width=2.8cm, align=center, font=\footnotesize\bfseries},
    resbox/.style={rectangle, draw=DarkCrimson, fill=LightRedBg, rounded corners=3pt, text width=3.6cm, align=center, font=\small\bfseries},
    arrow/.style={-Latex, thick, SlateGrey}
]
    \node[stepbox] (start) {\textbf{Formulate Hypotheses}\\$H_0$: Null (Status Quo)\\$H_a$: Alternative};
    \node[stepbox, right=1.2cm of start] (teststat) {\textbf{Compute Test Statistic}\\$t = \frac{\bar{X} - \mu_0}{s/\sqrt{n}}$ \quad or \quad $z = \frac{\bar{X} - \mu_0}{\sigma/\sqrt{n}}$};
    \node[decbox, right=1.2cm of teststat] (decision) {$p\text{-value} < \alpha$?\\or $|t| > |t_{\text{crit}}|$?};
    \node[resbox, above right=0.3cm and 1.2cm of decision] (reject) {\textbf{REJECT $H_0$}\\Statistically Significant\\(Risk of Type I error $\alpha$)};
    \node[stepbox, below right=0.3cm and 1.2cm of decision] (fail) {\textbf{DO NOT REJECT $H_0$}\\Insufficient Evidence\\(Risk of Type II error $\beta$)};

    \draw[arrow] (start) -- (teststat);
    \draw[arrow] (teststat) -- (decision);
    \draw[arrow] (decision) |- node[above, font=\footnotesize] {Yes} (reject);
    \draw[arrow] (decision) |- node[below, font=\footnotesize] {No} (fail);
\end{tikzpicture}
}
\end{center}

\subsection{Core Quantitative Mathematics \& Formulas}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|>{\raggedright\arraybackslash}p{4.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Analytical Concept} & \textbf{Mathematical Formula} & \textbf{Key Context \& Rules} \\
\hline
\textbf{Effective Annual Rate (EAR)} & $EAR = \left(1 + \frac{r}{m}\right)^m - 1$ \newline \textit{Continuous:} $EAR = e^r - 1$ & Translates any stated rate with compounding frequency $m$ into equivalent annual compound yield. \\
\hline
\textbf{Ordinary Annuity vs.\ Due} & $PV_{\text{due}} = PV_{\text{ordinary}} \times (1 + r)$ \newline $FV_{\text{due}} = FV_{\text{ordinary}} \times (1 + r)$ & Annuity due cash flows occur at start of each period ($t=0$). PV and FV are higher by $(1+r)$. \\
\hline
\textbf{Perpetuities} & $PV_{\text{perp}} = \frac{PMT}{r}$ \newline $PV_{\text{grow}} = \frac{PMT_1}{r - g}$ & Infinite cash flow stream. Growing perpetuity requires $r > g$ and uses $PMT_1 = PMT_0(1+g)$. \\
\hline
\textbf{Money Market Yields} & $BDY = \frac{D}{F} \times \frac{360}{t}$ \newline $MMY = \frac{360 \times BDY}{360 - (t \times BDY)}$ & Yield Hierarchy for discount instruments: \newline \textbf{$EAY > MMY > BDY$}. BDY uses 360-day year and face value $F$. \\
\hline
\textbf{Bayes' Formula} & $P(S_j|A) = \frac{P(A|S_j) \times P(S_j)}{P(A)}$ & Updates prior belief $P(S_j)$ to posterior probability $P(S_j|A)$ upon observing new event $A$. \\
\hline
\textbf{Central Limit Theorem} & $\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$ \quad or \quad $s_{\bar{X}} = \frac{s}{\sqrt{n}}$ & Sample mean distribution approaches normal for $n \ge 30$, regardless of underlying distribution shape. \\
\hline
\textbf{Linear Regression} & $b_1 = \frac{\text{Cov}(X,Y)}{s_X^2} = r_{X,Y}\frac{s_Y}{s_X}$ \newline $b_0 = \bar{Y} - b_1 \bar{X}, \quad R^2 = r_{X,Y}^2$ & Tests slope with $t = \frac{b_1 - 0}{s_{b_1}}$ using $df = n - 2$. $R^2$ is fraction of variation in $Y$ explained by $X$. \\
\hline
\textbf{Resampling Methods} & \textbf{Bootstrap:} with replacement, size $n$ \newline \textbf{Jackknife:} without replacement, size $n-1$ & Non-parametric tools to estimate standard errors and confidence intervals without normality assumptions. \\
\hline
\end{tabularx}
\end{center}

\newpage
"""
