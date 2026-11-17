def get_quant():
    return r"""
\section{Topic 2: Quantitative Methods (287 Questions Mapped)}

Quantitative Methods provides the mathematical language of valuation, probability, hypothesis testing, and regression analysis. Approximately 35\% of Quant questions require multi-step algebraic or calculator computation.

\subsection{Tier 1: Foundational Frameworks, Taxonomy \& Moments of Distribution}

\begin{tierbox}{Moments of Return Distributions \& Summary Metrics}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Measures of Central Tendency:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Arithmetic Mean:} $\bar{X} = \frac{1}{n}\sum_{i=1}^n X_i$. Best estimate of next period's expected return.
        \item \textbf{Geometric Mean:} $\bar{R}_G = \left[\prod_{i=1}^n (1 + R_i)\right]^{1/n} - 1$. Measures compound multi-year growth. Always $\bar{R}_G \le \bar{R}_A$; the difference widens as return volatility increases!
        \item \textbf{Harmonic Mean:} $\bar{X}_H = \frac{n}{\sum_{i=1}^n \frac{1}{X_i}}$. Standard metric for average price paid in dollar-cost averaging.
        \item \textbf{Trimmed Mean vs.\ Winsorized Mean:} Trimmed removes extreme $k\%$ outliers completely; Winsorized replaces extreme values with the nearest retained percentile.
    \end{itemize}
    \item \textbf{Measures of Dispersion:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Sample Variance ($s^2$):} $s^2 = \frac{\sum (X_i - \bar{X})^2}{n - 1}$ (uses $n-1$ degrees of freedom to avoid sample bias).
        \item \textbf{Coefficient of Variation (CV):} $CV = \frac{s}{\bar{X}}$. Measures risk per unit of mean return (relative dispersion).
    \end{itemize}
    \item \textbf{Skewness (3rd Moment):} Symmetrical distribution has skewness $= 0$.
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Positive Skew (Right-Tailed):} Long right tail with extreme gains. $\text{Mean} > \text{Median} > \text{Mode}$.
        \item \textbf{Negative Skew (Left-Tailed):} Long left tail with extreme losses. $\text{Mean} < \text{Median} < \text{Mode}$.
    \end{itemize}
    \item \textbf{Kurtosis (4th Moment):} Normal distribution has Kurtosis $= 3$. Excess Kurtosis $= K - 3$.
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Leptokurtic (Excess $> 0$):} Fat tails, tall peak. Higher probability of extreme tail risk events than normal.
        \item \textbf{Platykurtic (Excess $< 0$):} Thin tails, flat peak. Lower probability of extreme outliers.
    \end{itemize}
\end{itemize}
\end{tierbox}

\subsection{Tier 2: Analytical Mechanics \& Calculation Suite}

\subsubsection{Master Quantitative Formula Table}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{3.2cm}|>{\raggedright\arraybackslash}p{5.0cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Concept / Metric} & \textbf{Mathematical Formula} & \textbf{Application Rules \& Key Context} \\
\hline
\textbf{Effective Annual Rate (EAR)} & $EAR = \left(1 + \frac{r_{\text{stated}}}{m}\right)^m - 1$ \newline \textit{Continuous:} $EAR = e^r - 1$ & Translates any compounding frequency $m$ (monthly $m=12$, quarterly $m=4$, semi-annual $m=2$) into annual yield. \\
\hline
\textbf{Ordinary Annuity vs.\ Annuity Due} & $PV_{\text{due}} = PV_{\text{ordinary}} \times (1 + r)$ \newline $FV_{\text{due}} = FV_{\text{ordinary}} \times (1 + r)$ & Annuity due payments occur at period start ($t=0$). PV and FV are both larger by exactly $(1+r)$. Use \texttt{BGN} mode! \\
\hline
\textbf{Perpetuity \& Growing Perpetuity} & $PV_{\text{perp}} = \frac{PMT}{r}$ \newline $PV_{\text{grow}} = \frac{PMT_1}{r - g}$ & Applies when cash flows continue infinitely. For growing perpetuity, $PMT_1 = PMT_0(1+g)$ and requires $r > g$. \\
\hline
\textbf{Addition \& Multiplication Rules} & $P(A \cup B) = P(A) + P(B) - P(AB)$ \newline $P(AB) = P(A|B) \times P(B)$ & If independent: $P(A|B) = P(A)$, so $P(AB) = P(A)P(B)$. If mutually exclusive: $P(AB) = 0$. \\
\hline
\textbf{Total Probability Rule \& Bayes' Theorem} & $P(A) = \sum P(A|S_i)P(S_i)$ \newline $P(S_j|A) = \frac{P(A|S_j)P(S_j)}{P(A)}$ & Updates prior belief $P(S_j)$ to posterior probability $P(S_j|A)$ upon observing new information event $A$. \\
\hline
\textbf{Binomial Probability} & $P(X = x) = \binom{n}{x} p^x (1 - p)^{n - x}$ & Mean $= np$; Variance $= np(1-p)$. Models up/down moves in binomial tree pricing models. \\
\hline
\textbf{Central Limit Theorem \& Standard Error} & $\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$ \quad or \quad $s_{\bar{X}} = \frac{s}{\sqrt{n}}$ & For sample size $n \ge 30$, sample mean distribution approaches normal with mean $\mu$ and standard error $\sigma/\sqrt{n}$. \\
\hline
\textbf{Confidence Intervals for Mean} & $\bar{X} \pm z_{\alpha/2}\left(\frac{\sigma}{\sqrt{n}}\right)$ \newline $\bar{X} \pm t_{\alpha/2, n-1}\left(\frac{s}{\sqrt{n}}\right)$ & Use $z$-stat if variance is known or sample large; use $t$-stat with $df = n - 1$ if variance is unknown. Key $z$-scores: $90\% \to 1.645$, $95\% \to 1.960$, $99\% \to 2.576$. \\
\hline
\end{tabularx}
\end{center}

\subsection{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Exam Traps}

\subsubsection{Hypothesis Testing Decision Logic \& Error Matrix}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{3.2cm}|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Decision $\backslash$ True State} & \textbf{Null Hypothesis ($H_0$) is True} & \textbf{Null Hypothesis ($H_0$) is False} \\
\hline
\textbf{Do Not Reject $H_0$} & Correct Decision (Confidence Level $= 1 - \alpha$) & \textbf{Type II Error ($\beta$)} \newline (Failing to reject a false $H_0$) \\
\hline
\textbf{Reject $H_0$} & \textbf{Type I Error ($\alpha$)} \newline (Significance Level: Rejecting true $H_0$) & Correct Decision \newline \textbf{Power of the Test ($1 - \beta$)} \\
\hline
\end{tabularx}
\end{center}

\begin{trapbox}{High-Yield Hypothesis Testing, Regression \& Big Data Traps}
\begin{itemize}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{p-Value Decision Rule:} The $p$-value is the smallest significance level at which $H_0$ can be rejected. If $p\text{-value} < \alpha$, \textbf{reject $H_0$}. If $p\text{-value} \ge \alpha$, \textbf{fail to reject $H_0$}.
    \item \textbf{Two-Tailed vs.\ One-Tailed Rejection Regions:} For a two-tailed test at $\alpha = 0.05$, the rejection threshold is split into two tails of $0.025$ each ($z = \pm 1.96$). For a one-tailed test ($H_a: \mu > \mu_0$), the entire $0.05$ rejection area is in the right tail ($z = +1.645$).
    \item \textbf{Simple Linear Regression Slope \& Intercept:}
    \begin{align*}
        b_1 &= \frac{\text{Cov}(X, Y)}{s_X^2} = r_{X,Y} \frac{s_Y}{s_X}, \qquad b_0 = \bar{Y} - b_1 \bar{X}
    \end{align*}
    Testing whether slope is significantly different from zero uses $t = \frac{b_1 - 0}{s_{b_1}}$ with degrees of freedom $df = n - 2$. In simple linear regression, $R^2 = (r_{X,Y})^2$.
    \item \textbf{Bootstrap vs.\ Jackknife Resampling (Tested in 9 QB Questions):}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Bootstrap:} Resamples repeatedly from the original dataset \textbf{with replacement}. Each resample has the identical size $n$ as the original.
        \item \textbf{Jackknife:} Takes $n$ samples of size $n - 1$ by systematically dropping one observation at a time \textbf{without replacement}.
    \end{itemize}
    \item \textbf{Big Data \& Machine Learning Algorithms:} Supervised ML uses labeled training data to predict targets (e.g., linear regression, classification trees, support vector machines). Unsupervised ML uses unlabeled data to uncover hidden patterns (e.g., k-means clustering, PCA). Overfitting occurs when an algorithm learns noise in the training set (low bias, excessive variance).
\end{itemize}
\end{trapbox}

\newpage
"""
