def get_fixedincome():
    return r"""
\section{Topic 7: Fixed Income}

\subsection{Figure 1: Issuer Credit / Maturity Spectrum (Secret Sauce p.~121)}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.6cm}|C|C|C|}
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

\subsection{Figure 2: Investor Positioning in Credit / Maturity Spectrum (Secret Sauce p.~122)}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.6cm}|C|C|C|}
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

\subsection{Visual Bond Price-Yield Curve, Duration Tangent \& Convexity}

\begin{center}
\resizebox{0.88\linewidth}{!}{
\begin{tikzpicture}
    % Axes
    \draw[->, thick, SlateGrey] (0,0) -- (6.8,0) node[right, font=\small] {Yield to Maturity ($y$)};
    \draw[->, thick, SlateGrey] (0,0) -- (0,4.5) node[above, font=\small] {Bond Price ($P$)};

    % Price-Yield Convex Curve
    \draw[very thick, RoyalBlue] (0.5, 4.2) to[out=-60, in=170] (3.0, 2.0) to[out=-10, in=175] (6.0, 1.0) node[right, font=\footnotesize\bfseries] {Actual Bond Price (Convex)};

    % Tangent line at y_0
    \draw[thick, dashed, DarkCrimson] (1.0, 3.4) -- (5.0, 0.6) node[right, font=\footnotesize\bfseries] {Duration Estimate (Linear Tangent)};

    % Base Point
    \filldraw[RoyalBlue] (3.0, 2.0) circle (2pt) node[above right, font=\footnotesize\bfseries] {$(y_0, P_0)$};
    \draw[dotted, SlateGrey] (3.0, 0) -- (3.0, 2.0);
    \node[below, font=\footnotesize] at (3.0, 0) {$y_0$};

    % Convexity Error Bracket
    \draw[thick, ForestGreen, <->] (1.5, 2.25) -- (1.5, 3.0) node[midway, left, font=\scriptsize\bfseries] {Convexity Error (+)};
    \draw[thick, ForestGreen, <->] (4.5, 1.05) -- (4.5, 1.35) node[midway, right, font=\scriptsize\bfseries] {Convexity Error (+)};
\end{tikzpicture}
}
\end{center}

\subsection{Duration, Convexity \& Spread Mechanics}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.2cm}|>{\raggedright\arraybackslash}p{4.8cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Fixed Income Metric} & \textbf{Mathematical Equation} & \textbf{Operational Context \& Traps} \\
\hline
\textbf{Full (Dirty) vs.\ Flat Price} & $PV_{\text{Full}} = PV_{\text{Flat}} + \text{Accrued Interest}$ \newline $\text{Accrued Interest} = PMT \times \left(\frac{t}{T}\right)$ & Government bonds use Actual/Actual day counts; corporate and municipal bonds use 30/360. \\
\hline
\textbf{Modified Duration} & $\text{ModDur} = \frac{\text{MacDur}}{1 + \frac{y}{m}} \approx \frac{PV_- - PV_+}{2 \times PV_0 \times \Delta y}$ & Percentage price sensitivity to parallel yield shifts. Effective Duration mandatory for embedded options. \\
\hline
\textbf{Money Duration \& PVBP} & $\text{MoneyDur} = \text{ModDur} \times PV_{\text{Full}}$ \newline $\text{PVBP} = \frac{PV_- - PV_+}{2} \approx \text{MoneyDur} \times 0.0001$ & PVBP (Price Value of a Basis Point / DV01) measures dollar price change for a 1 bp (0.01\%) shift in yield. \\
\hline
\textbf{Total Price Change} & $\%\Delta PV \approx -\text{ModDur}\Delta y + \frac{1}{2}\text{Convexity}(\Delta y)^2$ & Duration provides linear approximation; convexity adds positive correction for both rate increases and drops! \\
\hline
\textbf{Duration Gap Immunization} & $\text{Duration Gap} = \text{MacDur} - \text{Horizon}$ & $\text{Gap} > 0 \implies$ \textbf{Price risk} (lose if $y \uparrow$). \newline $\text{Gap} < 0 \implies$ \textbf{Reinvestment risk} (gain if $y \uparrow$). \newline $\text{Gap} = 0 \implies$ \textbf{Immunized} against rate shifts! \\
\hline
\textbf{Spread Hierarchy} & $\text{OAS} = \text{Z-Spread} - \text{Option Value}$ & For \textbf{callable bonds}: $\text{OAS} < \text{Z-Spread}$. \newline For \textbf{putable bonds}: $\text{OAS} > \text{Z-Spread}$. \\
\hline
\end{tabularx}
\end{center}

\newpage
"""
