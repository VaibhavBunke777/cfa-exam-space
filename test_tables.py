content = r"""\documentclass[10pt,a4paper,oneside]{article}
\usepackage[a4paper, left=0.6in, right=0.6in, top=0.65in, bottom=0.65in]{geometry}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{booktabs,tabularx,array,colortbl,multirow}
\usepackage[table]{xcolor}
\usepackage{tikz}
\usetikzlibrary{shapes.geometric,arrows.meta,positioning,calc,fit}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}

\definecolor{NavyBlue}{RGB}{20, 45, 85}
\definecolor{DeepTeal}{RGB}{18, 90, 105}
\definecolor{SlateGrey}{RGB}{70, 80, 95}
\definecolor{LightBlueBg}{RGB}{242, 246, 252}
\definecolor{HeaderBg}{RGB}{230, 238, 248}

\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\renewcommand{\arraystretch}{1.2}

\begin{document}

\subsection*{Figure 1: Issuer Credit / Maturity Spectrum (Secret Sauce p.~121)}
\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.8cm}|C|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Credit Quality $\backslash$ Maturity} & \textbf{Short-Term ($< 1$ Year)} & \textbf{Intermediate-Term ($1$--$10$ Years)} & \textbf{Long-Term ($> 10$ Years)} \\
\hline
\textbf{``Default Risk Free''} & Treasury bills (T-bills) & Treasury notes (T-notes) & Treasury bonds (T-bonds) \\
\hline
\textbf{Investment Grade} & Repurchase Agreements (Repo)\par Commercial Paper (CP)\par Asset-Backed CP (ABCP) & Unsecured Corporate Bonds\par Asset-Backed Securities (ABS) & Unsecured Corporate Bonds\par Mortgage-Backed Securities (MBS) \\
\hline
\textbf{High Yield} & \textit{(Limited / illiquid short debt)} & Secured Corporate Bonds\par Leveraged Loans & \textit{(High risk long-term debt)} \\
\hline
\end{tabularx}
\end{center}

\vspace{0.5cm}

\subsection*{Figure 2: Investor Positioning in Credit / Maturity Spectrum (Secret Sauce p.~122)}
\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.8cm}|C|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Credit Quality $\backslash$ Maturity} & \textbf{Short-Term ($< 1$ Year)} & \textbf{Intermediate-Term ($1$--$10$ Years)} & \textbf{Long-Term ($> 10$ Years)} \\
\hline
\textbf{``Default Risk Free''} & $\longleftrightarrow$ Financial Intermediaries $\longleftrightarrow$\par $\longleftrightarrow$ Central Banks $\longleftrightarrow$\par Money Market Funds & $\longleftrightarrow$ Financial Intermediaries $\longleftrightarrow$\par $\longleftrightarrow$ Central Banks $\longleftrightarrow$ & $\uparrow$\par Pension Funds\par Insurance Companies \\
\hline
\textbf{Investment Grade} & Corporate Issuers (Funding CP)\par Money Market Funds & Bond Funds and ETFs\par Asset Managers & Pension Funds\par Insurance Companies\par $\downarrow$ \\
\hline
\textbf{High Yield} & \textit{(Specialized money funds)} & Asset Managers\par Hedge Funds\par Distressed Debt Funds & \textit{(Mezzanine / High yield mandates)} \\
\hline
\end{tabularx}
\end{center}

\vspace{0.5cm}

\subsection*{Figure 11: Characteristics of Different Types of Investors (Secret Sauce p.~192)}
\begin{center}
\footnotesize
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.6cm}|p{2.0cm}|p{2.2cm}|p{2.0cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Investor Type} & \textbf{Risk Tolerance} & \textbf{Investment Horizon} & \textbf{Liquidity Needs} & \textbf{Income Needs \& Key Constraints} \\
\hline
\textbf{Individuals} & Depends on individual & Depends on individual & Depends on individual & Depends on individual goals (retirement, college, estate). \\
\hline
\textbf{Banks} & Low & Short & High & Must pay interest on deposits; heavy regulatory capital (Basel III); hold short-term liquid debt. \\
\hline
\textbf{Endowments} & High & Long (Perpetual) & Low & Fund university operations / grants; spending rule (often 4--5\%); earn illiquidity premium. \\
\hline
\textbf{Foundations} & Medium to High & Long (Perpetual) & Moderate & Mandated spending to retain tax status (e.g., 5\% annual payout); tax-exempt. \\
\hline
\textbf{Insurance (Life)} & Low & Long & Low to Moderate & Fund long-term actuarial claims; match long-duration policy liabilities; strict regulations. \\
\hline
\textbf{Insurance (P\&C)} & Low & Short & High & Highly uncertain underwriting claims (disasters); require high-quality short-term liquid assets. \\
\hline
\textbf{Mutual Funds} & Depends on fund & Depends on fund & High & Meet daily retail redemptions without fire sales; pass-through tax entities. \\
\hline
\textbf{DB Pensions} & High (young plan)\par Low (mature plan) & Long (active workforce)\par Short (retirees) & Low (young plan)\par High (mature plan) & Pay contractual retirement pensions; funded status dictates risk capacity; ERISA / LDI matching. \\
\hline
\textbf{Sovereign Wealth} & High & Long & Low & Intergenerational wealth transfer, commodity revenue sterilization, or fiscal stabilization. \\
\hline
\end{tabularx}
\end{center}

\end{document}
"""

with open("test_tables_doc.tex", "w") as f:
    f.write(content)

