def get_chapter():
    return r"""
\chapter{Quantitative Methods: Probability, Inference, Regression \& Big Data}

\section{Time Value of Money: Compounding Axioms \& Continuous Limits}

The fundamental axiom of finance posits that a dollar received today possesses greater subjective and objective economic value than a dollar received in the future due to its capacity to earn interest, the eroding impact of inflation, and uncertainty of future receipts.

\subsection{Continuous Compounding Derivation}

\begin{proofbox}{Mathematical Derivation of Continuous Compounding}
Consider a nominal annual interest rate $r$ compounded $m$ times per year over $N$ years. The terminal future value $FV_N$ of an initial present value $PV$ is given by:
\begin{equation*}
    FV_N = PV \left( 1 + \frac{r}{m} \right)^{mN}
\end{equation*}
To evaluate the economic limit as compounding frequency approaches infinity ($m \to \infty$), define the substitution variable $k = \frac{m}{r}$, such that $m = kr$. As $m \to \infty$, $k \to \infty$:
\begin{align*}
    \lim_{m \to \infty} FV_N &= PV \cdot \lim_{k \to \infty} \left( 1 + \frac{1}{k} \right)^{krN} = PV \left[ \lim_{k \to \infty} \left( 1 + \frac{1}{k} \right)^k \right]^{rN}
\end{align*}
By the fundamental definition of Euler's constant $e \equiv \lim_{k \to \infty} \left( 1 + \frac{1}{k} \right)^k \approx 2.71828$:
\begin{equation}
    \mathbf{FV_N = PV \cdot e^{rN}} \quad \iff \quad \mathbf{PV = FV_N \cdot e^{-rN}}
\end{equation}
\textbf{Continuous Effective Annual Rate (EAR):}
\begin{equation}
    \text{EAR}_{\text{continuous}} = e^r - 1 \quad \iff \quad r_{\text{continuous}} = \ln(1 + \text{EAR})
\end{equation}
\end{proofbox}

\subsection{Ordinary Annuity, Annuity Due \& Perpetuity Convergence}

\begin{theorybox}{Annuity Formulations \& Mathematical Proofs}
\begin{enumerate}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{Ordinary Annuity Present Value (End-of-Period Cash Flows):}
    \begin{equation}
        PV = PMT \left[ \frac{1 - (1 + r)^{-N}}{r} \right]
    \end{equation}
    \item \textbf{Annuity Due Present Value (Beginning-of-Period Cash Flows):}
    Cash flows occur one period earlier, compounding by an additional factor of $(1 + r)$:
    \begin{equation}
        PV_{\text{due}} = PV_{\text{ordinary}} \times (1 + r)
    \end{equation}
    \item \textbf{Perpetuity Present Value:}
    Taking the infinite series limit ($N \to \infty$) of the ordinary annuity formula:
    \begin{equation}
        PV_{\text{perpetuity}} = \lim_{N \to \infty} PMT \left[ \frac{1 - (1 + r)^{-N}}{r} \right] = \frac{PMT}{r}
    \end{equation}
    \item \textbf{Growing Perpetuity Present Value (Gordon Formulation):}
    For cash flows growing at a constant periodic rate $g$ where $r > g$:
    \begin{equation}
        PV = \frac{PMT_1}{r - g} = \frac{PMT_0(1 + g)}{r - g}
    \end{equation}
\end{enumerate}
\end{theorybox}

\section{Money Market Yield Conventions: The Complete Hierarchy}

Short-term sovereign debt (e.g., T-bills) trades on discount and money market yield conventions requiring rigorous conversion.

\subsection{Yield Conversion Formulations}

\begin{theorybox}{Money Market Yield Formulations}
Let $F$ be the Face (Par) Value, $P$ be the Purchase Price, $D = F - P$ be the Dollar Discount, and $t$ be the Days to Maturity:
\begin{align}
    \text{\textbf{Bank Discount Yield (BDY)}} &= \frac{D}{F} \times \frac{360}{t} = \left( \frac{F - P}{F} \right) \frac{360}{t} \\[4pt]
    \text{\textbf{Money Market Yield (MMY / CD Equivalent)}} &= \frac{D}{P} \times \frac{360}{t} = \text{HPY} \times \frac{360}{t} = \frac{360 \times \text{BDY}}{360 - (t \times \text{BDY})} \\[4pt]
    \text{\textbf{Effective Annual Yield (EAY)}} &= (1 + \text{HPY})^{\frac{365}{t}} - 1 = \left( 1 + \frac{D}{P} \right)^{\frac{365}{t}} - 1 \\[4pt]
    \text{\textbf{Bond Equivalent Yield (BEY)}} &= \text{HPY} \times \frac{365}{t} = \text{MMY} \times \frac{365}{360}
\end{align}
\end{theorybox}

\begin{proofbox}{The Yield Magnitude Hierarchy Theorem}
For any positive discount ($D > 0$) on an instrument with maturity $t \le 365$ days:
\begin{equation}
    \mathbf{\text{EAY} > \text{BEY} > \text{MMY} > \text{BDY}}
\end{equation}
\textbf{Mathematical Proof of the Hierarchy:}
\begin{enumerate}[leftmargin=1.2em, itemsep=2pt]
    \item \textbf{MMY vs.\ BDY:} $\text{MMY} = \frac{D}{P}\frac{360}{t}$ and $\text{BDY} = \frac{D}{F}\frac{360}{t}$. Because $P < F$, the denominator of MMY is strictly smaller than BDY $\implies \text{MMY} > \text{BDY}$.
    \item \textbf{BEY vs.\ MMY:} $\text{BEY} = \text{MMY} \times \frac{365}{360}$. Because $\frac{365}{360} \approx 1.01389 > 1 \implies \text{BEY} > \text{MMY}$.
    \item \textbf{EAY vs.\ BEY:} BEY uses simple annual scaling ($\text{HPY} \times \frac{365}{t}$), whereas EAY incorporates intra-year compound interest $(1 + \text{HPY})^{365/t} - 1$. By Bernoulli's inequality, compounding strictly exceeds linear multiplication $\implies \text{EAY} > \text{BEY}$.
\end{enumerate}
\end{proofbox}

\section{Statistical Moments, Chebyshev's Inequality \& Volatility Drag}

\subsection{The Four Statistical Moments of Return Distributions}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.8cm}|C|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Moment Order} & \textbf{Statistical Measure} & \textbf{Economic Meaning in Portfolio Risk} \\
\hline
\textbf{First Moment} & Arithmetic Mean ($\mu$) & Expected center of gravity of asset returns. \\
\hline
\textbf{Second Moment} & Variance ($\sigma^2$) & Total dispersion / volatility around the mean. \\
\hline
\textbf{Third Moment} & Skewness ($S$) & Degree of asymmetry. Positive skew (long right tail; $\text{Mode} < \text{Median} < \text{Mean}$); Negative skew (frequent small gains, catastrophic crash risk; $\text{Mean} < \text{Median} < \text{Mode}$). \\
\hline
\textbf{Fourth Moment} & Kurtosis ($K$) & Fatness of tails relative to normal distribution. Normal distribution has $K = 3$. Excess Kurtosis $= K - 3$. Leptokurtic ($K > 3$) denotes elevated probability of extreme market tail events. \\
\hline
\end{tabularx}

\subsection{Chebyshev's Inequality vs.\ Normal Empirical Rule}

\begin{theorybox}{Chebyshev's Inequality}
For \textbf{any} distribution (regardless of shape, skewness, or kurtosis), the minimum proportion of observations lying within $k$ standard deviations ($k > 1$) of the mean is:
\begin{equation}
    P(|X - \mu| < k\sigma) \ge 1 - \frac{1}{k^2}
\end{equation}
\begin{itemize}[leftmargin=1.5em, itemsep=1pt]
    \item For $k = 2$: At least $1 - \frac{1}{4} = 75\%$ of observations lie within $\mu \pm 2\sigma$.
    \item For $k = 3$: At least $1 - \frac{1}{9} = 88.89\%$ of observations lie within $\mu \pm 3\sigma$.
    \item \textbf{Empirical Rule (Strictly for Gaussian Normal Distributions):}
    $68.27\%$ within $\mu \pm 1\sigma$; $95.45\%$ within $\mu \pm 2\sigma$; $99.73\%$ within $\mu \pm 3\sigma$.
\end{itemize}
\end{theorybox}

\subsection{The Mathematics of Volatility Drag (Geometric vs.\ Arithmetic Mean)}

The compound geometric return ($R_G$) is mathematically related to the arithmetic mean return ($R_A$) and return variance ($\sigma^2$) via Taylor series approximation:
\begin{equation}
    R_G \approx R_A - \frac{\sigma^2}{2}
\end{equation}
The penalty $\frac{\sigma^2}{2}$ is \textbf{volatility drag}. As return dispersion increases, terminal wealth accumulation degrades even if arithmetic return remains constant.

\section{Probability Theory \& Bayes' Theorem}

\subsection{Multiplication, Addition \& Total Probability Rules}

\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Joint Probability:} $P(AB) = P(A|B) \cdot P(B) = P(B|A) \cdot P(A)$
    \item \textbf{Addition Rule:} $P(A \cup B) = P(A) + P(B) - P(AB)$
    \item \textbf{Total Probability Rule:} For mutually exclusive and exhaustive events $S_1, S_2, \dots, S_n$:
    \begin{equation}
        P(A) = \sum_{i=1}^n P(A|S_i) \cdot P(S_i)
    \end{equation}
\end{itemize}

\subsection{Bayes' Theorem Formulation}

\begin{theorybox}{Bayes' Theorem for Updating Prior Probabilities}
\begin{equation}
    P(\text{Event}|\text{Information}) = \frac{P(\text{Information}|\text{Event}) \times P(\text{Event})}{P(\text{Information})}
\end{equation}
Expanding the denominator via the Total Probability Rule:
\begin{equation}
    P(E|I) = \frac{P(I|E) \cdot P(E)}{P(I|E) \cdot P(E) + P(I|E^c) \cdot P(E^c)}
\end{equation}
Where $P(E)$ is the prior probability, $P(I|E)$ is the likelihood, and $P(E|I)$ is the revised posterior probability.
\end{theorybox}

\section{Sampling, Central Limit Theorem \& Estimation}

\subsection{The Central Limit Theorem (CLT)}

\begin{theorybox}{The Central Limit Theorem Axiom}
For any population distribution with mean $\mu$ and finite variance $\sigma^2$, the sampling distribution of the sample mean $\bar{X}$ computed from random samples of size $n$ approaches a \textbf{normal distribution} with mean $\mu$ and variance $\sigma^2 / n$ as sample size $n$ becomes sufficiently large ($n \ge 30$), regardless of the shape of the underlying population distribution:
\begin{equation}
    \bar{X} \sim \mathcal{N}\left(\mu, \frac{\sigma^2}{n}\right) \quad \text{as } n \to \infty
\end{equation}
\textbf{Standard Error of the Sample Mean:}
\begin{equation}
    \sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}} \quad \text{or estimated as} \quad s_{\bar{X}} = \frac{s}{\sqrt{n}}
\end{equation}
\end{theorybox}

\subsection{Confidence Interval Construction}

\begin{align}
    \text{Confidence Interval} &= \bar{X} \pm (\text{Critical Value}) \times (\text{Standard Error}) \\[3pt]
    \text{Known Variance } \sigma^2 &: \quad \bar{X} \pm z_{\alpha/2} \left( \frac{\sigma}{\sqrt{n}} \right) \\[3pt]
    \text{Unknown Variance, Normal Pop., } n < 30 &: \quad \bar{X} \pm t_{\alpha/2, df=n-1} \left( \frac{s}{\sqrt{n}} \right)
\end{align}

\section{Hypothesis Testing: The Complete Decision Engine}

Hypothesis testing provides a statistical framework for evaluating population parameters using sample statistics.

\subsection{The Four-Quadrant Decision Matrix (Type I vs.\ Type II Error)}

\begin{center}
\small
\begin{tabularx}{0.88\linewidth}{|l|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Decision $\backslash$ Truth} & \textbf{Null Hypothesis $H_0$ is True} & \textbf{Null Hypothesis $H_0$ is False} \\
\hline
\textbf{Do Not Reject $H_0$} & Correct Decision ($1 - \alpha$) & \textbf{Type II Error ($\beta$)} \\
\hline
\textbf{Reject $H_0$} & \textbf{Type I Error ($\alpha$ -- Significance Level)} & Correct Decision ($1 - \beta$ -- \textbf{Power of Test}) \\
\hline
\end{tabularx}
\end{center}

\subsection{Master Test Selection Matrix}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.8cm}|C|C|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Hypothesis Objective} & \textbf{Population Condition} & \textbf{Sample Size / Variance} & \textbf{Appropriate Test Statistic} \\
\hline
\textbf{Single Mean} & Normal distribution & $\sigma^2$ Known & $z = \frac{\bar{X} - \mu_0}{\sigma / \sqrt{n}}$ \\
\hline
\textbf{Single Mean} & Normal or Non-Normal ($n \ge 30$) & $\sigma^2$ Unknown & $t = \frac{\bar{X} - \mu_0}{s / \sqrt{n}}$ with $df = n - 1$ \\
\hline
\textbf{Difference Between Two Means} & Independent samples, normal & $\sigma_1^2 = \sigma_2^2$ Unknown & Pooled $t$-test with $df = n_1 + n_2 - 2$ \\
\hline
\textbf{Mean of Differences} & Dependent / Paired samples & Normal differences & Paired $t$-test: $t = \frac{\bar{d} - \mu_{d0}}{s_d / \sqrt{n}}$ with $df = n - 1$ \\
\hline
\textbf{Single Variance} & Normal distribution & Testing $\sigma^2 = \sigma_0^2$ & Chi-Square test: $\chi^2 = \frac{(n-1)s^2}{\sigma_0^2}$ with $df = n - 1$ \\
\hline
\textbf{Equality of Two Variances} & Independent normal populations & Testing $\sigma_1^2 = \sigma_2^2$ & $F$-test: $F = \frac{s_1^2}{s_2^2}$ ($s_1^2 \ge s_2^2$) with $df_1 = n_1 - 1, df_2 = n_2 - 1$ \\
\hline
\end{tabularx}

\subsection{Parametric vs.\ Non-Parametric Tests}

\begin{matrixbox}{Non-Parametric Statistical Inference}
When distributional assumptions (e.g., normality) are severely violated or data is ranked/ordinal:
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Spearman Rank Correlation:} Tests monotonic relationship between two ranked variables, robust to extreme outliers.
    \item \textbf{Wilcoxon Signed-Rank Test:} Non-parametric alternative to the paired $t$-test.
    \item \textbf{Mann-Whitney $U$ Test:} Non-parametric alternative to the independent two-sample $t$-test.
\end{itemize}
\end{matrixbox}

\section{Simple Linear Regression: OLS Derivation \& ANOVA Diagnostics}

Simple linear regression models the relationship between a dependent variable $Y$ and an independent variable $X$:
\begin{equation}
    Y_i = b_0 + b_1 X_i + \epsilon_i
\end{equation}

\subsection{Ordinary Least Squares (OLS) Estimator Derivation}

\begin{proofbox}{Derivation of OLS Normal Equations}
The OLS criterion minimizes the Sum of Squared Errors:
\begin{equation*}
    \min_{b_0, b_1} SSE = \sum_{i=1}^n \epsilon_i^2 = \sum_{i=1}^n (Y_i - b_0 - b_1 X_i)^2
\end{equation*}
Setting partial derivatives with respect to $b_0$ and $b_1$ to zero:
\begin{align*}
    \frac{\partial SSE}{\partial b_0} &= -2 \sum (Y_i - b_0 - b_1 X_i) = 0 \implies \sum Y_i = n b_0 + b_1 \sum X_i \implies \mathbf{b_0 = \bar{Y} - b_1 \bar{X}} \\[4pt]
    \frac{\partial SSE}{\partial b_1} &= -2 \sum X_i (Y_i - b_0 - b_1 X_i) = 0
\end{align*}
Substituting $b_0 = \bar{Y} - b_1 \bar{X}$ into the second equation yields:
\begin{equation}
    \mathbf{b_1 = \frac{\sum (X_i - \bar{X})(Y_i - \bar{Y})}{\sum (X_i - \bar{X})^2} = \frac{\text{Cov}(X, Y)}{s_X^2} = r_{X,Y} \left( \frac{s_Y}{s_X} \right)}
\end{equation}
\end{proofbox}

\subsection{ANOVA Partitioning \& Goodness of Fit ($R^2$)}

Total variation in $Y$ is partitioned into explained and unexplained components:
\begin{align*}
    \text{\textbf{Total Sum of Squares (SST)}} &= \text{\textbf{Regression Sum of Squares (SSR)}} + \text{\textbf{Sum of Squared Errors (SSE)}} \\[4pt]
    \sum (Y_i - \bar{Y})^2 &= \sum (\hat{Y}_i - \bar{Y})^2 + \sum (Y_i - \hat{Y}_i)^2 \\[4pt]
    \text{\textbf{Goodness of Fit:}} \quad R^2 &= \frac{SSR}{SST} = 1 - \frac{SSE}{SST} = (r_{X,Y})^2
\end{align*}
The \textbf{Standard Error of the Estimate (SEE)} measures the standard deviation of residuals:
\begin{align*}
    SEE &= \sqrt{\frac{SSE}{n - 2}}
\end{align*}
\textbf{$F$-Test for Overall Regression Model Significance:}
\begin{equation}
    F = \frac{\text{Mean Square Regression (MSR)}}{\text{Mean Square Error (MSE)}} = \frac{SSR / 1}{SSE / (n - 2)} \quad \text{with } df_1 = 1, df_2 = n - 2
\end{equation}
In a simple linear regression, $F = t_{b_1}^2$.

\section{Big Data, Machine Learning \& Resampling Techniques}

\subsection{Machine Learning Taxonomy}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.0cm}|Y|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{ML Paradigm} & \textbf{Core Methodology \& Target Function} & \textbf{Primary Financial Applications} \\
\hline
\textbf{Supervised Learning} & Algorithm trains on labeled input-output pairs ($X, Y$) to predict future continuous targets (\textbf{Regression}) or categorical labels (\textbf{Classification}). & Credit default prediction, earnings forecasting, algorithmic price momentum signals. \\
\hline
\textbf{Unsupervised Learning} & Algorithm detects hidden patterns, clusters, or dimensionality reductions in unlabeled data ($X$). & Customer segmentation, asset cluster analysis, Principal Component Analysis (PCA) for yield curves. \\
\hline
\textbf{Deep Learning (Neural Networks)} & Multi-layered artificial neural networks with non-linear activation functions capturing complex hierarchical representations. & Natural Language Processing (NLP) of central bank speeches and 10-K filings, algorithmic market execution. \\
\hline
\textbf{Reinforcement Learning} & Agent learns optimal decision policy through trial-and-error interactions with an environment to maximize cumulative reward. & Dynamic portfolio rebalancing, optimal trade execution scheduling to minimize market impact. \\
\hline
\end{tabularx}

\subsection{Resampling Methods \& Simulation}

\begin{theorybox}{Resampling \& Simulation Mechanics}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Bootstrap Resampling:} Repeatedly draws samples of size $n$ \textbf{with replacement} from the original sample dataset to estimate standard errors and confidence intervals without making parametric distributional assumptions.
    \item \textbf{Jackknife Resampling:} Systematically recomputes statistics by omitting one observation at a time ($n$ samples of size $n-1$). Deterministic; used to reduce estimator bias.
    \item \textbf{Monte Carlo Simulation:} Generates thousands of simulated future paths using specified probability distributions and pseudo-random numbers to model complex derivatives and portfolio terminal wealth distributions.
    \item \textbf{Historical Simulation:} Re-runs historical asset price shocks directly against current portfolio holdings. Eliminates distributional assumptions but assumes history will repeat.
\end{itemize}
\end{theorybox}

\newpage
"""
