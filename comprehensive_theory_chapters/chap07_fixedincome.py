def get_chapter():
    return r"""
\chapter{Fixed Income: Debt Architecture, Valuation, Risk \& Credit}

\section{Fixed-Income Instrument Architecture \& Seniority Hierarchy}

A bond is a contractual debt obligation between the issuer (borrower) and the bondholder (lender), defined by the bond indenture (legal trust agreement).

\subsection{Core Instrument Attributes \& Bond Covenants}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Structural Feature} & \textbf{Contractual Definition \& Financial Mechanics} \\
\hline
\textbf{Cash Flow Structure} & Fixed coupon, floating-rate notes (FRN pegged to SOFR or Euribor plus quoted margin), zero-coupon bonds (issued at deep discount, amortizing par value over life), step-up notes, and deferred coupon / payment-in-kind (PIK) notes. \\
\hline
\textbf{Affirmative Covenants} & Legally binds issuer to perform specified actions: maintain collateral in good repair, preserve financial reporting integrity, carry asset insurance, and maintain minimum coverage ratios (e.g., EBITDA / Interest $\ge 3.0$). \\
\hline
\textbf{Negative Covenants} & Strict prohibitions protecting bondholders from shareholder expropriation: limits on total debt issuance, restrictions on dividend payouts or share repurchases, caps on capex, prohibitions against pledging assets to junior lenders (negative pledge clause), and limitations on mergers or asset sales. \\
\hline
\textbf{Contingent Claims / Embedded Options} &
\begin{itemize}[leftmargin=1.2em, itemsep=1pt]
    \item \textbf{Callable Bond:} Grants the issuer the right to redeem the bond prior to maturity at specified call prices. Protects the issuer against declining interest rates. Caps upside price appreciation and introduces \textbf{negative convexity}.
    \item \textbf{Putable Bond:} Grants the bondholder the right to sell the bond back to the issuer at par. Protects the investor against rising rates or credit downgrades. Establishes a price floor.
    \item \textbf{Convertible Bond:} Grants the bondholder the right to exchange the bond for a specified number of common shares: $\text{Conversion Value} = \text{Conversion Ratio} \times \text{Current Stock Price}$.
\end{itemize} \\
\hline
\end{tabularx}

\subsection{Priority of Claims \& Seniority Spectrum}

In corporate liquidation or bankruptcy restructuring, claims are settled strictly according to the \textbf{Absolute Priority Rule}:
\begin{align*}
    \text{First Lien Secured} &\succ \text{Second Lien Secured} \succ \text{Senior Unsecured} \\
    &\succ \text{Senior Subordinated} \succ \text{Subordinated} \succ \text{Preferred Equity} \succ \text{Common Equity}
\end{align*}
Lower-ranked debtholders absorb credit losses first, protecting senior tranches and resulting in lower recovery rates for subordinated debt.

\section{The Schweser Secret Sauce Benchmark Credit / Maturity Spectrum}

The global fixed-income universe is structured across two primary risk dimensions: \textbf{maturity horizon} (interest rate duration risk) and \textbf{credit quality} (default and recovery risk). The following two curriculum matrices map this institutional ecosystem.

\subsection{Figure 1: Issuer Credit / Maturity Spectrum (Secret Sauce p.~121)}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.8cm}|C|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Credit Quality $\backslash$ Maturity} & \textbf{Short-Term ($< 1$ Year)} & \textbf{Intermediate-Term ($1$--$10$ Years)} & \textbf{Long-Term ($> 10$ Years)} \\
\hline
\textbf{"Default Risk Free"} & \textbf{Treasury bills (T-bills)} & \textbf{Treasury notes (T-notes)} & \textbf{Treasury bonds (T-bonds)} \\
\hline
\textbf{Investment Grade} & \textbf{Repurchase Agreements (Repo)}\par \textbf{Commercial Paper (CP)}\par \textbf{Asset-Backed CP (ABCP)} & \textbf{Unsecured Corporate Bonds}\par \textbf{Asset-Backed Securities (ABS)} & \textbf{Unsecured Corporate Bonds}\par \textbf{Mortgage-Backed Securities (MBS)} \\
\hline
\textbf{High Yield} & \textit{(Limited / Illiquid short debt)} & \textbf{Secured Corporate Bonds}\par \textbf{Leveraged Loans} & \textit{(High-yield subordinated bonds)} \\
\hline
\end{tabularx}
\end{center}

\subsection{Figure 2: Investor Positioning in Credit / Maturity Spectrum (Secret Sauce p.~122)}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.8cm}|C|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Credit Quality $\backslash$ Maturity} & \textbf{Short-Term ($< 1$ Year)} & \textbf{Intermediate-Term ($1$--$10$ Years)} & \textbf{Long-Term ($> 10$ Years)} \\
\hline
\textbf{"Default Risk Free"} & $\longleftrightarrow$ \textbf{Financial Intermediaries} $\longleftrightarrow$\par $\longleftrightarrow$ \textbf{Central Banks} $\longleftrightarrow$\par \textbf{Money Market Funds} & $\longleftrightarrow$ \textbf{Financial Intermediaries} $\longleftrightarrow$\par $\longleftrightarrow$ \textbf{Central Banks} $\longleftrightarrow$ & $\uparrow$\par \textbf{Pension Funds}\par \textbf{Insurance Companies} \\
\hline
\textbf{Investment Grade} & \textbf{Corporate Issuers} (CP Issuance)\par \textbf{Money Market Funds} & \textbf{Bond Funds and ETFs}\par \textbf{Asset Managers} & \textbf{Pension Funds}\par \textbf{Insurance Companies}\par $\downarrow$ \\
\hline
\textbf{High Yield} & \textit{(Ultra-short credit funds)} & \textbf{Asset Managers}\par \textbf{Hedge Funds}\par \textbf{Distressed Debt Funds} & \textit{(Private credit / Mezzanine funds)} \\
\hline
\end{tabularx}
\end{center}

\begin{theorybox}{Economic Rationale of Institutional Investor Positioning}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Central Banks \& Financial Intermediaries:} Confine their holdings primarily to sovereign default-risk-free paper (T-bills and short/intermediate notes) to facilitate monetary policy operations and manage bank regulatory liquidity reserves under Basel III High-Quality Liquid Assets (HQLA) rules.
    \item \textbf{Pension Funds \& Life Insurance Companies:} Target long-term investment-grade bonds and long sovereign debt to execute \textbf{Liability-Driven Investment (LDI)}. Their liabilities consist of multi-decade future pension and annuity payouts; duration-matching requires long-duration fixed-income assets to immunize against discount rate fluctuations.
    \item \textbf{Money Market Funds \& Corporate Treasuries:} Confined by prospectus and regulation to high-quality short-term instruments (CP, Repo, T-bills) with negligible interest rate duration and negligible default probability.
    \item \textbf{Hedge Funds \& Distressed Debt Funds:} Specialize in intermediate high-yield, leveraged loans, and distressed debt to capture elevated credit spreads, illiquidity premia, and reorganization upside.
\end{itemize}
\end{theorybox}

\section{Spot Rates, Forward Rates \& The Bootstrapping Algorithm}

A spot rate $z_t$ is the yield-to-maturity on a zero-coupon bond maturing at period $t$. Forward rates $f_{j,k}$ represent interest rates agreed upon today for a loan to be initiated at future period $j$ and maturing at period $j+k$.

\begin{proofbox}{Forward Rate Parity \& Spot Rate Linkage}
Under the no-arbitrage condition, investing for 2 periods at spot rate $z_2$ must equal investing for 1 period at spot rate $z_1$ and rolling over at forward rate $f_{1,1}$:
\begin{equation}
    (1 + z_2)^2 = (1 + z_1)(1 + f_{1,1}) \implies f_{1,1} = \frac{(1 + z_2)^2}{1 + z_1} - 1
\end{equation}
\textbf{General Forward Rate Formula:}
\begin{equation}
    (1 + z_{j+k})^{j+k} = (1 + z_j)^j (1 + f_{j,k})^k \implies \mathbf{f_{j,k} = \left[ \frac{(1 + z_{j+k})^{j+k}}{(1 + z_j)^j} \right]^{\frac{1}{k}} - 1}
\end{equation}
\end{proofbox}

\subsection{The Bootstrapping Algorithm for Deriving Spot Curves}

Because zero-coupon sovereign bonds do not exist at all maturities, analysts derive the zero-coupon spot rate curve by \textbf{bootstrapping} from par coupon bonds:
\begin{enumerate}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{Step 1:} Set the 1-year spot rate equal to the 1-year par bond yield ($z_1 = y_1$).
    \item \textbf{Step 2:} Using the 2-year par bond trading at 100 with coupon $PMT_2$:
    \begin{align*}
        100 &= \frac{PMT_2}{1 + z_1} + \frac{100 + PMT_2}{(1 + z_2)^2}
    \end{align*}
    Substitute known $z_1$ and solve algebraically for $z_2$:
    \begin{equation}
        z_2 = \sqrt{\frac{100 + PMT_2}{100 - \frac{PMT_2}{1 + z_1}}} - 1
    \end{equation}
    \item \textbf{Step 3:} Sequentially solve for $z_3, z_4, \dots, z_n$ in recursive cascade.
\end{enumerate}

\section{Theories of the Term Structure of Interest Rates}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Term Structure Theory} & \textbf{Economic Premise \& Yield Curve Shape Implications} \\
\hline
\textbf{Pure Expectations Theory} & Forward rates are unbiased predictors of future spot rates: $f_{j,k} = E(z_{j,k})$. An upward-sloping yield curve implies the market expects short-term rates to rise; an inverted curve implies rates will fall. \\
\hline
\textbf{Liquidity Preference Theory} & Investors demand a risk premium for holding longer-term bonds due to greater interest rate duration risk. Because the liquidity premium increases monotonically with maturity, yield curves typically slope upward even if rates are expected to stay flat. \\
\hline
\textbf{Segmented Markets Theory} & Supply and demand in each maturity bucket are determined by institutional constraints (e.g., banks demand short debt; pensions demand long debt). Yields in each segment are determined independently without cross-maturity substitution. \\
\hline
\textbf{Preferred Habitat Theory} & Institutional investors have preferred maturity habitats (ALM matching), but can be induced to shift maturities if offered a sufficient yield premium. \\
\hline
\end{tabularx}

\section{Bond Valuation Mathematics: Pricing, Yields \& Accrued Interest}

\subsection{The Fundamental Bond Pricing Equation}

\begin{equation}
    P = \sum_{t=1}^n \frac{PMT}{(1 + y)^t} + \frac{FV}{(1 + y)^n}
\end{equation}
Where $PMT = \text{Coupon Rate} \times FV / m$, $n = \text{Maturity Years} \times m$, and $y$ is the market discount rate per period.

\subsection{Clean Price vs.\ Dirty Price (Accrued Interest)}

\begin{align}
    \text{\textbf{Full Price (Dirty Price)}} &= \text{\textbf{Flat Price (Clean Price)}} + \text{\textbf{Accrued Interest (AI)}} \\[4pt]
    \text{Accrued Interest} &= PMT \times \left( \frac{t}{T} \right)
\end{align}
Where $t$ is the number of days elapsed since the last coupon payment, and $T$ is the total number of days in the coupon period. Actual/Actual for sovereigns; 30/360 for corporates.

\section{Credit Spreads \& Spread Decomposition}

\begin{theorybox}{Taxonomy of Fixed-Income Spreads}
\begin{itemize}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{G-Spread:} Yield spread over matching benchmark sovereign bond ($y_{\text{corp}} - y_{\text{govt}}$).
    \item \textbf{I-Spread:} Yield spread over interpolated standard benchmark swap rate (SOFR or Euribor).
    \item \textbf{Z-Spread (Zero-Volatility Spread):} The constant spread added to \textbf{every spot rate on the zero curve} to match bond full price:
    \begin{equation}
        P_{\text{full}} = \sum_{t=1}^n \frac{PMT_t}{(1 + z_t + Z)^t} + \frac{FV}{(1 + z_n + Z)^n}
    \end{equation}
    \item \textbf{Option-Adjusted Spread (OAS):} Strips out embedded option value via binomial tree:
    \begin{align}
        \text{\textbf{Callable Bond:}} \quad \text{OAS} &= \text{Z-spread} - \text{Option Value (bps)} \quad (\mathbf{\text{OAS} \le \text{Z-spread}}) \\[3pt]
        \text{\textbf{Putable Bond:}} \quad \text{OAS} &= \text{Z-spread} + \text{Option Value (bps)} \quad (\mathbf{\text{OAS} \ge \text{Z-spread}})
    \end{align}
\end{itemize}
\end{theorybox}

\section{Asset-Backed Securities (ABS) \& Prepayment Risk}

\begin{trapbox}{The Two Dimensions of Prepayment Risk}
\begin{enumerate}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{Contraction Risk (Rates Fall):} Refinancing surges $\implies$ prepayments accelerate $\implies$ principal returned early $\implies$ forced reinvestment at lower rates. Security exhibits \textbf{shortened duration} and \textbf{negative convexity}.
    \item \textbf{Extension Risk (Rates Rise):} Refinancing halts $\implies$ prepayments plunge $\implies$ principal delayed $\implies$ locked into below-market yields. Security exhibits \textbf{lengthened duration} and amplified price drop.
\end{enumerate}
\end{trapbox}

\section{Duration, Convexity \& The Complete Interest Rate Risk Suite}

\begin{theorybox}{Duration Suite Formulations}
\begin{enumerate}[leftmargin=1.5em, itemsep=4pt]
    \item \textbf{Macaulay Duration ($\text{MacDur}$):} Cash-flow-weighted average receipt time:
    \begin{equation}
        \text{MacDur} = \frac{\sum_{t=1}^n \frac{t \cdot CF_t}{(1 + y)^t}}{P}
    \end{equation}
    \item \textbf{Modified Duration ($\text{ModDur}$):} Percentage price change per 100 bps shift:
    \begin{equation}
        \text{ModDur} = \frac{\text{MacDur}}{1 + y} \implies \frac{\Delta P}{P} \approx -\text{ModDur} \times \Delta y
    \end{equation}
    \item \textbf{Effective Duration ($\text{EffDur}$):} For bonds with embedded options:
    \begin{equation}
        \text{EffDur} = \frac{P_- - P_+}{2 \times P_0 \times \Delta y}
    \end{equation}
    \item \textbf{Money Duration \& PVBP:}
    \begin{equation}
        \text{MoneyDur} = \text{ModDur} \times P_{\text{full}}, \quad \text{PVBP} = \frac{P_- - P_+}{2} \approx \text{MoneyDur} \times 0.0001
    \end{equation}
\end{enumerate}
\end{theorybox}

\begin{proofbox}{Full Taylor Series Price Approximation with Convexity}
\begin{equation}
    \frac{\Delta P}{P} \approx \left[ -\text{ModDur} \times \Delta y \right] + \left[ \frac{1}{2} \times \text{Convexity} \times (\Delta y)^2 \right]
\end{equation}
\textbf{Approximate Convexity Formula:}
\begin{equation}
    \text{ApproxConv} = \frac{P_- + P_+ - 2P_0}{(\Delta y)^2 \times P_0}
\end{equation}
\end{proofbox}

\begin{center}
\resizebox{0.86\linewidth}{!}{
\begin{tikzpicture}
    % Axes
    \draw[->, thick, SlateGrey] (0,0) -- (6.8,0) node[right, font=\small] {Yield to Maturity ($y$)};
    \draw[->, thick, SlateGrey] (0,0) -- (0,4.5) node[above, font=\small] {Bond Price ($P$)};

    % Price-Yield Convex Curve
    \draw[very thick, RoyalBlue] (0.5, 4.2) to[out=-60, in=170] (3.0, 2.0) to[out=-10, in=175] (6.0, 1.0) node[right, font=\footnotesize\bfseries] {Actual Bond Price (Convex)};

    % Tangent line at y_0
    \draw[thick, dashed, DarkCrimson] (1.0, 3.4) -- (5.0, 0.6) node[right, font=\footnotesize\bfseries] {Duration Tangent};

    % Base Point
    \filldraw[ForestGreen] (3.0, 2.0) circle (2.2pt) node[above right, font=\footnotesize\bfseries] {$(y_0, P_0)$};
    \draw[dotted, SlateGrey, thick] (3.0, 0) -- (3.0, 2.0);

    % Error Annotations
    \draw[<->, thick, AmberGold] (1.5, 2.95) -- (1.5, 3.35) node[midway, left, font=\tiny\bfseries] {Convexity Error (+)};
    \draw[<->, thick, AmberGold] (4.5, 1.35) -- (4.5, 0.95) node[midway, right, font=\tiny\bfseries] {Convexity Error (+)};
\end{tikzpicture}
}
\end{center}

\subsection{Duration Gap Analysis \& Balance Sheet Immunization}

\begin{matrixbox}{The Duration Gap Framework}
\begin{equation}
    \text{\textbf{Duration Gap}} = \text{\textbf{Macaulay Duration (MacDur)}} - \text{\textbf{Investment Horizon}}
\end{equation}
\begin{center}
\begin{tabularx}{0.95\linewidth}{|C|C|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Duration Gap Condition} & \textbf{Dominant Risk Factor} & \textbf{Net Portfolio Impact of Rising Interest Rates} \\
\hline
$\text{MacDur} > \text{Horizon}$ (\textbf{Positive Gap}) & \textbf{Market Price Risk} & Capital loss outweighs reinvestment gain $\implies$ \textbf{Total portfolio value falls}. \\
\hline
$\text{MacDur} < \text{Horizon}$ (\textbf{Negative Gap}) & \textbf{Reinvestment Risk} & Reinvestment compounding outweighs capital loss $\implies$ \textbf{Total portfolio value rises}. \\
\hline
$\text{MacDur} = \text{Horizon}$ (\textbf{Zero Gap}) & \textbf{Immunized} & Price risk and reinvestment risk \textbf{offset} $\implies$ Portfolio realizes locked-in target yield. \\
\hline
\end{tabularx}
\end{center}
\end{matrixbox}

\section{Credit Analysis Architecture: The 4 Cs of Credit}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Credit Pillar} & \textbf{Analytical Focus \& Financial Ratios} \\
\hline
\textbf{Capacity} & Operational ability of the borrower to service debt on time.
\begin{itemize}[leftmargin=1.2em, itemsep=1pt]
    \item \textbf{Leverage Ratios:} Debt / Capital, Debt / EBITDA.
    \item \textbf{Coverage Ratios:} EBITDA / Interest Expense, EBIT / Interest Expense.
    \item \textbf{Cash Flow Ratios:} Free Operating Cash Flow / Debt, FFO / Debt.
\end{itemize} \\
\hline
\textbf{Collateral} & Quality, marketability, and asset backing available to satisfy claims upon liquidation (depreciation rate, intellectual property vs.\ tangible plant/property). \\
\hline
\textbf{Covenants} & Legal protections in the bond indenture restricting borrower activities (affirmative and negative covenants). \\
\hline
\textbf{Character} & Integrity and competence of corporate management, track record of honoring financial commitments, aggressive vs.\ conservative accounting policies. \\
\hline
\end{tabularx}

\newpage
"""
