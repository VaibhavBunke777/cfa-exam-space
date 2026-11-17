def get_chapter():
    return r"""
\chapter{Economics: Microeconomic Theory, Macro Dynamics \& Currency Parity}

\section{Consumer Demand, Elasticities \& Surplus Economics}

\subsection{Price, Income \& Cross-Price Elasticities of Demand}

\begin{theorybox}{The Complete Suite of Demand Elasticities}
\begin{enumerate}[leftmargin=1.5em, itemsep=4pt]
    \item \textbf{Own-Price Elasticity of Demand ($\epsilon_p$):}
    \begin{equation}
        \epsilon_p = \frac{\% \Delta Q_d}{\% \Delta P} = \left( \frac{\partial Q_d}{\partial P} \right) \left( \frac{P}{Q_d} \right)
    \end{equation}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item If $|\epsilon_p| > 1$: \textbf{Elastic}. Price cut increases total revenue ($\frac{\partial TR}{\partial P} < 0$).
        \item If $|\epsilon_p| = 1$: \textbf{Unit Elastic}. Total revenue is maximized ($\frac{\partial TR}{\partial P} = 0$).
        \item If $|\epsilon_p| < 1$: \textbf{Inelastic}. Price hike increases total revenue ($\frac{\partial TR}{\partial P} > 0$).
    \end{itemize}

    \item \textbf{Income Elasticity of Demand ($\epsilon_I$):}
    \begin{equation}
        \epsilon_I = \frac{\% \Delta Q_d}{\% \Delta I} = \left( \frac{\partial Q_d}{\partial I} \right) \left( \frac{I}{Q_d} \right)
    \end{equation}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item Normal Goods ($\epsilon_I > 0$): Demand rises with income (Luxury if $\epsilon_I > 1$; Necessity if $0 < \epsilon_I \le 1$).
        \item Inferior Goods ($\epsilon_I < 0$): Demand falls as income rises.
    \end{itemize}

    \item \textbf{Cross-Price Elasticity of Demand ($\epsilon_{xy}$):}
    \begin{equation}
        \epsilon_{xy} = \frac{\% \Delta Q_{d,x}}{\% \Delta P_y} = \left( \frac{\partial Q_{d,x}}{\partial P_y} \right) \left( \frac{P_y}{Q_{d,x}} \right)
    \end{equation}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item Substitutes ($\epsilon_{xy} > 0$): Higher price for good $Y$ increases demand for good $X$.
        \item Complements ($\epsilon_{xy} < 0$): Higher price for good $Y$ decreases demand for good $X$.
    \end{itemize}
\end{enumerate}
\end{theorybox}

\subsection{Consumer Surplus, Producer Surplus \& Deadweight Loss}

In competitive equilibrium without government distortion, total economic surplus (Consumer Surplus $+$ Producer Surplus) is maximized:
\begin{align*}
    \text{\textbf{Consumer Surplus (CS)}} &= \int_0^{Q^*} [P(Q) - P^*] \, dQ \\[3pt]
    \text{\textbf{Producer Surplus (PS)}} &= \int_0^{Q^*} [P^* - MC(Q)] \, dQ
\end{align*}

\begin{matrixbox}{Market Interventions \& Deadweight Loss (DWL)}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Price Ceiling (Binding below $P^*$):} Creates persistent shortage ($Q_d > Q_s$), generates deadweight loss, causes non-price rationing and black markets.
    \item \textbf{Price Floor (Binding above $P^*$):} Creates persistent surplus ($Q_s > Q_d$), generates deadweight loss (e.g., minimum wage unemployment).
    \item \textbf{Tariffs and Import Quotas:} Elevate domestic prices above world price $P_w$. Domestic producer surplus expands, consumer surplus contracts by a greater amount, generating net welfare loss:
    \begin{equation}
        \text{Deadweight Loss} = \text{Production Distortion Loss} + \text{Consumption Distortion Loss}
    \end{equation}
    Tariffs transfer revenue to the domestic government, whereas quotas transfer quota rents to foreign exporters unless rights are auctioned.
\end{itemize}
\end{matrixbox}

\subsection{Substitution and Income Effects: Normal, Inferior \& Giffen Goods}

When the price of good $X$ decreases:
\begin{enumerate}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Substitution Effect:} Always positive (consumer buys more of the relatively cheaper good).
    \item \textbf{Income Effect:} Increased purchasing power:
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Normal Good:} Income effect reinforces substitution effect $\implies Q_d$ surges strongly.
        \item \textbf{Ordinary Inferior Good:} Income effect is negative but weaker than substitution effect $\implies Q_d$ still increases net.
        \item \textbf{Giffen Good:} Negative income effect is so potent it overwhelms the positive substitution effect $\implies$ demand curve slopes \textbf{upward} ($\frac{\partial Q_d}{\partial P} > 0$).
        \item \textbf{Veblen Good:} Demand rises with price due to conspicuous consumption / status signaling (not rooted in utility-maximizing consumer choice axioms).
    \end{itemize}
\end{enumerate}

\section{Firm Cost Curves \& Breakeven / Shutdown Theorems}

\subsection{Cost Structure Mathematics}

\begin{align}
    \text{Total Cost (TC)} &= \text{Total Fixed Cost (TFC)} + \text{Total Variable Cost (TVC)} \\[3pt]
    \text{Average Total Cost (ATC)} &= \frac{TC}{Q} = \frac{TFC}{Q} + \frac{TVC}{Q} = AFC + AVC \\[3pt]
    \text{Marginal Cost (MC)} &= \frac{\partial TC}{\partial Q} = \frac{\partial TVC}{\partial Q}
\end{align}
\textit{Mathematical Property:} The $MC$ curve intersects both $AVC$ and $ATC$ at their respective \textbf{minimum points}.

\subsection{The Breakeven \& Shutdown Decisions}

\begin{matrixbox}{Operational Breakeven vs.\ Shutdown Decision Matrix}
\begin{center}
\begin{tabularx}{0.95\linewidth}{|C|C|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Price Regime} & \textbf{Short-Run Operational Decision} & \textbf{Long-Run Strategic Decision} \\
\hline
$P \ge \text{ATC}$ & Operate at economic profit ($P > \text{ATC}$) or normal profit ($P = \text{ATC}$). & Expand capacity or stay in industry; new entrants arrive if $P > \text{ATC}$. \\
\hline
$\text{AVC} \le P < \text{ATC}$ & \textbf{Continue operating in short run.} Revenue covers all variable costs and contributes toward fixed costs. & \textbf{Exit industry in long run} when fixed contracts expire. \\
\hline
$P < \text{AVC}$ & \textbf{Shut down operations immediately.} Operating adds operating losses on top of fixed costs. & \textbf{Liquidate assets} and exit immediately. \\
\hline
\end{tabularx}
\end{center}
\end{matrixbox}

\section{The Four Classic Market Structures}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.5cm}|C|C|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Dimension} & \textbf{Perfect Competition} & \textbf{Monopolistic Competition} & \textbf{Oligopoly} & \textbf{Monopoly} \\
\hline
\textbf{Number of Sellers} & Infinite; price takers & Many; price searchers & Few interdependent firms & Single dominant producer \\
\hline
\textbf{Product Differentiation} & Perfectly homogeneous & Differentiated (branding, quality) & Homogeneous or differentiated & Completely unique, no close substitutes \\
\hline
\textbf{Barriers to Entry} & None; frictionless entry/exit & Low; easy entry & Significant (economies of scale, capex) & Insurmountable (patents, natural franchise) \\
\hline
\textbf{Pricing Power} & Zero ($P = MR = MC$) & Low to moderate ($P > MC$) & High (strategic pricing) & Very high ($MR = MC < P$) \\
\hline
\textbf{Long-Run Economic Profit} & Zero ($P = \min ATC$) & Zero ($P = ATC$ tangent) & Positive or zero & Positive (sustained abnormal profits) \\
\hline
\end{tabularx}

\subsection{Oligopoly Models: Kinked Demand, Cournot \& Bertrand}

\begin{theorybox}{Core Analytical Models of Oligopoly}
\begin{itemize}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{Kinked Demand Curve Model (Sweezy):}
    Firms assume rivals will \textbf{match price decreases} (inelastic demand for price cuts) but \textbf{ignore price increases} (elastic demand for price hikes). This produces a kink in the demand curve and a vertical discontinuity in the marginal revenue curve, explaining price rigidity.
    \item \textbf{Cournot Duopoly Model:}
    Firms compete on \textbf{output quantity} simultaneously, treating rival output as fixed. Equilibrium output lies between monopoly and perfect competition:
    \begin{equation}
        Q_{\text{Cournot}} = \frac{N}{N + 1} Q_{\text{competitive}}
    \end{equation}
    \item \textbf{Bertrand Duopoly Model:}
    Firms produce homogeneous goods and compete on \textbf{price}. Aggressive price-undercutting continues until price equals marginal cost ($P = MC$), replicating the perfectly competitive outcome even with only two firms.
    \item \textbf{Natural Monopoly Regulation:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textit{Marginal Cost Pricing ($P = MC$):} Socially optimal, but forces natural monopoly into negative profit; requires state subsidies.
        \item \textit{Average Cost Pricing ($P = ATC$):} Most common regulatory compromise; earns normal economic profit without subsidies.
    \end{itemize}
\end{itemize}
\end{theorybox}

\section{Aggregate Output, Economic Growth \& Business Cycles}

\subsection{GDP Accounting Framework}

\begin{align}
    \text{\textbf{Expenditure Approach:}} \quad GDP &= C + I + G + (X - M) \\[3pt]
    \text{\textbf{Income Approach:}} \quad GDP &= \text{Compensation of Employees} + \text{Gross Operating Surplus} \nonumber \\
    &\quad + \text{Gross Mixed Income} + \text{Taxes less Subsidies on Production}
\end{align}
\textbf{The Fundamental Macroeconomic Savings-Investment Identity:}
\begin{equation}
    (S - I) \equiv (G - T) + (X - M) \quad \iff \quad (X - M) = (S - I) + (T - G)
\end{equation}
This identity demonstrates that a trade deficit ($X < M$) must be financed by a shortfall of domestic private savings relative to investment ($S < I$) or a government fiscal deficit ($G > T$).

\subsection{Aggregate Demand (AD) and Aggregate Supply (AS) Dynamics}

\begin{matrixbox}{Equilibrium Macroeconomic Gaps}
\begin{itemize}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{Recessionary Gap:} Real GDP falls below Potential GDP ($Y < Y_{\text{potential}}$). High cyclical unemployment puts downward pressure on wages. In the long run, short-run AS shifts rightward to restore full employment at a lower price level.
    \item \textbf{Inflationary Gap:} Real GDP temporarily exceeds Potential GDP ($Y > Y_{\text{potential}}$). Severe resource constraints and labor shortages drive up input wages, shifting SRAS leftward back to long-run potential GDP at a higher price level.
    \item \textbf{Stagflation:} Caused by a sudden negative supply shock (e.g., sharp surge in energy prices) shifting SRAS leftward. Real GDP falls while the price level surges simultaneously (recession combined with inflation). Extremely difficult for central banks to manage.
\end{itemize}
\end{matrixbox}

\section{Fiscal and Monetary Policy Frameworks}

\subsection{Monetary Policy: Multipliers \& Central Bank Operations}

\begin{theorybox}{Money Multiplier \& Transmission Mechanism}
\begin{equation}
    \text{\textbf{Money Multiplier}} = \frac{1}{\text{Reserve Requirement Ratio (RRR)}}
\end{equation}
\textbf{The Neutral Interest Rate:}
\begin{equation}
    r_{\text{neutral}} = \text{Long-Term Trend Real GDP Growth Rate} + \text{Target Inflation Rate}
\end{equation}
\begin{itemize}[leftmargin=1.5em, itemsep=1pt]
    \item Policy Rate $> r_{\text{neutral}}$: \textbf{Contractionary Monetary Policy}.
    \item Policy Rate $< r_{\text{neutral}}$: \textbf{Expansionary Monetary Policy}.
\end{itemize}
\textbf{Monetary Transmission Channels:}
1. Interest Rate Channel $\implies$ 2. Bank Lending Channel $\implies$ 3. Asset Price / Wealth Channel $\implies$ 4. Exchange Rate Channel.
\end{theorybox}

\subsection{Fiscal Policy: Multipliers \& Ricardian Equivalence}

\begin{theorybox}{Fiscal Multiplier Formulations}
Let $c$ be the Marginal Propensity to Consume (MPC) and $t$ be the Marginal Tax Rate:
\begin{align}
    \text{\textbf{Fiscal Spending Multiplier}} &= \frac{1}{1 - c(1 - t)} \\[4pt]
    \text{\textbf{Balanced Budget Multiplier}} &= 1.0
\end{align}
\textbf{Ricardian Equivalence Proposition:}
Tax cuts financed by issuing sovereign debt do not stimulate aggregate consumption. Rational forward-looking households anticipate that current deficits necessitate future tax increases; they save 100\% of the tax cut to pay future taxes, completely neutralizing the fiscal stimulus.
\end{theorybox}

\section{International Trade \& Foreign Exchange Parity Relations}

\subsection{Exchange Rate Quotation Conventions}

In the quote convention $A/B$ (Price Currency / Base Currency):
\begin{equation*}
    S_{A/B} \implies \text{Number of units of Currency } A \text{ required to buy 1 unit of Currency } B
\end{equation*}

\subsection{The Suite of FX Parity Relationships}

\begin{theorybox}{International Parity Conditions}
\begin{enumerate}[leftmargin=1.5em, itemsep=4pt]
    \item \textbf{Covered Interest Rate Parity (CIRP -- Enforced by Arbitrage):}
    \begin{equation}
        F_{A/B} = S_{A/B} \left[ \frac{1 + r_A}{1 + r_B} \right] \approx S_{A/B} \left[ 1 + (r_A - r_B) \right]
    \end{equation}
    The forward premium or discount exactly offsets the interest rate differential. The currency with the higher interest rate trades at a forward discount.

    \item \textbf{Uncovered Interest Rate Parity (UIRP):}
    \begin{equation}
        E(S_{A/B, T}) = S_{A/B} \left[ \frac{1 + r_A}{1 + r_B} \right]^T \implies \% \Delta S_{A/B}^e \approx r_A - r_B
    \end{equation}
    Assumes investors are risk-neutral. If UIRP fails empirically, investors exploit the \textbf{FX Carry Trade} (borrowing in low-yielding funding currency to invest in high-yielding target currency).

    \item \textbf{Relative Purchasing Power Parity (Relative PPP):}
    \begin{equation}
        \% \Delta S_{A/B} \approx \pi_A - \pi_B
    \end{equation}
    Over multi-year horizons, the currency of the country with higher inflation ($\pi_A$) depreciates relative to the currency of the low-inflation country.

    \item \textbf{International Fisher Effect (IFE):}
    Combining Relative PPP and the Fisher Effect ($r_{\text{nominal}} \approx r_{\text{real}} + \pi$):
    \begin{equation}
        E(\% \Delta S_{A/B}) \approx r_A - r_B
    \end{equation}
\end{enumerate}
\end{theorybox}

\newpage
"""
