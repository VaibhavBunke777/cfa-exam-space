def get_fixedincome():
    return r"""
\section{Topic 7: Fixed Income (368 Questions Mapped)}

Fixed Income carries extensive weight across bond valuation, yield spreads, interest rate duration risk, and credit analysis. The curriculum features distinct structural matrices classifying debt issuance and investor positioning across maturity and credit risk.

\subsection{Tier 1: Foundational Frameworks, Taxonomy \& Secret Sauce Spectra}

\subsubsection{Figure 1: Issuer Credit / Maturity Spectrum (Secret Sauce p.~121)}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.6cm}|C|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Credit Quality $\backslash$ Maturity} & \textbf{Short-Term ($< 1$ Year)} & \textbf{Intermediate-Term ($1$--$10$ Years)} & \textbf{Long-Term ($> 10$ Years)} \\
\hline
\textbf{``Default Risk Free''} & \textbf{Treasury bills (T-bills)} & \textbf{Treasury notes (T-notes)} & \textbf{Treasury bonds (T-bonds)} \\
\hline
\textbf{Investment Grade} & \textbf{Repurchase Agreements (Repo)}\par \textbf{Commercial Paper (CP)}\par \textbf{Asset-Backed CP (ABCP)} & \textbf{Unsecured Corporate Bonds}\par \textbf{Asset-Backed Securities (ABS)} & \textbf{Unsecured Corporate Bonds}\par \textbf{Mortgage-Backed Securities (MBS)} \\
\hline
\textbf{High Yield} & \textit{(Limited / Illiquid short debt)} & \textbf{Secured Corporate Bonds}\par \textbf{Leveraged Loans} & \textit{(High-yield subordinated bonds)} \\
\hline
\end{tabularx}
\end{center}

\vspace{-0.2cm}

\subsubsection{Figure 2: Investor Positioning in Credit / Maturity Spectrum (Secret Sauce p.~122)}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.6cm}|C|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Credit Quality $\backslash$ Maturity} & \textbf{Short-Term ($< 1$ Year)} & \textbf{Intermediate-Term ($1$--$10$ Years)} & \textbf{Long-Term ($> 10$ Years)} \\
\hline
\textbf{``Default Risk Free''} & $\longleftrightarrow$ \textbf{Financial Intermediaries} $\longleftrightarrow$\par $\longleftrightarrow$ \textbf{Central Banks} $\longleftrightarrow$\par \textbf{Money Market Funds} & $\longleftrightarrow$ \textbf{Financial Intermediaries} $\longleftrightarrow$\par $\longleftrightarrow$ \textbf{Central Banks} $\longleftrightarrow$ & $\uparrow$\par \textbf{Pension Funds}\par \textbf{Insurance Companies} \\
\hline
\textbf{Investment Grade} & \textbf{Corporate Issuers} (CP Issuance)\par \textbf{Money Market Funds} & \textbf{Bond Funds and ETFs}\par \textbf{Asset Managers} & \textbf{Pension Funds}\par \textbf{Insurance Companies}\par $\downarrow$ \\
\hline
\textbf{High Yield} & \textit{(Ultra-short credit funds)} & \textbf{Asset Managers}\par \textbf{Hedge Funds}\par \textbf{Distressed Debt Funds} & \textit{(Private credit / Mezzanine funds)} \\
\hline
\end{tabularx}
\end{center}

\begin{tierbox}{Commercial Paper Mechanics \& Rollover Liquidity Risk}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Commercial Paper (CP):} Short-term unsecured promissory notes issued by creditworthy investment-grade corporations to finance seasonal working capital and accounts receivable. Tenors range from overnight to 270 days (US) or 364 days (Euro-CP).
    \item \textbf{Rollover Risk:} CP is continuously reissued (rolled over) as existing paper matures. If market liquidity freezes or the issuer experiences credit downgrades, the firm cannot reissue new paper. To manage rollover risk, issuers maintain committed \textbf{backup bank lines of credit}.
\end{itemize}
\end{tierbox}

\subsection{Tier 2: Analytical Mechanics \& Valuation Suite}

\subsubsection{Bond Pricing Mechanics \& Accrued Interest Conventions}

\begin{align*}
    \text{\textbf{Bond Pricing:}} \quad PV &= \sum_{t=1}^N \frac{PMT}{\left(1 + \frac{y}{m}\right)^t} + \frac{FV}{\left(1 + \frac{y}{m}\right)^N} \\[4pt]
    \text{\textbf{Full (Dirty) Price:}} \quad PV_{\text{Full}} &= PV_{\text{Flat}} + \text{Accrued Interest}, \qquad \text{where } \text{Accrued Interest} = PMT \times \left(\frac{t}{T}\right)
\end{align*}

\subsubsection{Spread Taxonomy Suite}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.6cm}|>{\raggedright\arraybackslash}p{4.2cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Spread Measure} & \textbf{Benchmark Baseline} & \textbf{Application \& Option Treatment} \\
\hline
\textbf{G-Spread} & On-the-run government bond yield of matching maturity. & Evaluates nominal credit and liquidity spread over sovereign debt. \\
\hline
\textbf{I-Spread} & Standard interest rate swap rate of matching tenor. & Preferred in European and international corporate bond trading. \\
\hline
\textbf{Z-Spread} & Entire sovereign spot yield curve. & Constant basis point spread added to every zero spot rate to equate discounted cash flows to full bond price. \\
\hline
\textbf{Option-Adjusted Spread (OAS)} & Entire spot curve adjusted for embedded option value. & \textbf{$\text{OAS} = \text{Z-Spread} - \text{Option Value}$}. For callable bonds: $\text{OAS} < \text{Z-Spread}$. For putable bonds: $\text{OAS} > \text{Z-Spread}$. \\
\hline
\end{tabularx}
\end{center}

\subsection{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Exam Traps}

\subsubsection{Duration \& Convexity Risk Suite}

\begin{align*}
    \text{\textbf{Modified Duration:}} \quad \text{ModDur} &= \frac{\text{MacDur}}{1 + \frac{y}{m}} \approx \frac{PV_- - PV_+}{2 \times PV_0 \times \Delta y} \\[4pt]
    \text{\textbf{Effective Duration:}} \quad \text{EffDur} &= \frac{PV_- - PV_+}{2 \times PV_0 \times \Delta\text{Curve}} \quad \text{\footnotesize (Bonds with embedded options)} \\[4pt]
    \text{\textbf{Money Duration:}} \quad \text{MoneyDur} &= \text{ModDur} \times PV_{\text{Full}} \\[4pt]
    \text{\textbf{PVBP (DV01):}} \quad \text{PVBP} &= \frac{PV_- - PV_+}{2} \approx \text{MoneyDur} \times 0.0001 \\[4pt]
    \text{\textbf{Total Price Change:}} \quad \%\Delta PV &\approx -\text{ModDur} \times \Delta y + \frac{1}{2} \text{Convexity} \times (\Delta y)^2
\end{align*}

\begin{trapbox}{High-Yield Fixed Income Traps Mined from Question Bank}
\begin{itemize}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{Duration Gap Immunization Rule:}
    \begin{align*}
        \text{\textbf{Duration Gap}} &= \text{Macaulay Duration} - \text{Investment Horizon}
    \end{align*}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{Duration Gap $> 0$ (MacDur $>$ Horizon):} \textbf{Price risk dominates}. If interest rates rise, capital losses outweigh higher reinvestment income $\implies$ investor loses.
        \item \textbf{Duration Gap $< 0$ (MacDur $<$ Horizon):} \textbf{Reinvestment risk dominates}. If interest rates rise, reinvestment compounding outweighs capital losses $\implies$ investor benefits.
        \item \textbf{Duration Gap $= 0$ (MacDur $=$ Horizon):} \textbf{Perfect Immunization!} Capital price loss equals reinvestment gain for one-time parallel interest rate shifts!
    \end{itemize}
    \item \textbf{Negative Convexity in Callable Bonds:} At low yields, as interest rates drop, the price of a callable bond does not rise freely; it is capped near the call strike price (price compression). Here, Modified Duration drops and Convexity becomes \textbf{negative}, meaning price rises less when yields fall than it drops when yields rise!
    \item \textbf{Expected Loss Formula:} $\text{Expected Loss} = \text{Probability of Default (PD)} \times (1 - \text{Recovery Rate}) = \text{PD} \times \text{Loss Given Default (LGD)}$.
\end{itemize}
\end{trapbox}

\newpage
"""
