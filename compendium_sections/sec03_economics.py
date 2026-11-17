def get_economics():
    return r"""
\section{Topic 3: Economics (194 Questions Mapped)}

Economics tests microeconomic market structures, macroeconomic fiscal and monetary transmission mechanisms, and international foreign exchange and capital flow dynamics.

\subsection{Tier 1: Foundational Frameworks \& Market Structure Taxonomy}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.6cm}|C|C|C|C|}
\hline
\rowcolor{HeaderBg}
\textbf{Characteristic} & \textbf{Perfect Competition} & \textbf{Monopolistic Comp.} & \textbf{Oligopoly} & \textbf{Monopoly} \\
\hline
\textbf{Number of Sellers} & Many & Many & Few & Single \\
\hline
\textbf{Barriers to Entry} & None (Free entry/exit) & Low & High (Capital/patents) & Very High (Legal/natural) \\
\hline
\textbf{Product Nature} & Homogeneous (Identical) & Differentiated & Homogeneous or Diff. & Unique (No substitutes) \\
\hline
\textbf{Pricing Power} & Price Taker ($P = MR = MC$) & Some pricing power & Substantial (Interdependent) & Price Searcher / Maker \\
\hline
\textbf{Demand Elasticity} & Perfectly elastic (Horizontal) & Highly elastic & Kinked / Elastic & Downward sloping ($P > MR$) \\
\hline
\textbf{Long-Run Profit} & Zero economic profit & Zero economic profit & Positive economic profit & Positive economic profit \\
\hline
\end{tabularx}
\end{center}

\subsection{Tier 2: Analytical Mechanics \& Macroeconomic Policy}

\subsubsection{Shutdown vs.\ Breakeven Decision Rules}

\begin{tierbox}{Firm Operational Decisions: Short-Run vs.\ Long-Run}
At the profit-maximizing output level where \textbf{$MR = MC$}:
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{$P \ge ATC$:} Economic Profit $\ge 0$. The firm covers all explicit and implicit opportunity costs. \textbf{Operate in short run and long run}.
    \item \textbf{$AVC \le P < ATC$:} Economic Loss. Revenues cover all variable costs and a portion of fixed costs. Because fixed costs are sunk in the short run, operating minimizes loss. \textbf{Operate in short run; exit in long run}.
    \item \textbf{$P < AVC$:} Operating Loss exceeds fixed costs. Every unit produced increases total dollar losses. \textbf{Shut down immediately in the short run!}
\end{itemize}
\end{tierbox}

\subsubsection{Macroeconomic Policy Multipliers \& Interest Rate Frameworks}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{3.2cm}|>{\raggedright\arraybackslash}p{5.0cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Policy Mechanism} & \textbf{Mathematical Formula} & \textbf{Operational Impact \& Decision Rule} \\
\hline
\textbf{Fiscal Multiplier} & $\text{Multiplier} = \frac{1}{1 - MPC(1 - t)}$ & Measures total change in aggregate demand resulting from an autonomous change in government spending. \\
\hline
\textbf{Balanced Budget Multiplier} & $\text{Multiplier}_{\text{balanced}} = 1.0$ & Equal simultaneous increases in government spending and taxes increase aggregate demand by exactly the amount of spending. \\
\hline
\textbf{Quantity Theory of Money} & $M \times V = P \times Y$ & Velocity $V$ and real output $Y$ assumed stable in long run $\implies$ money supply growth drives price inflation $\Delta P$. \\
\hline
\textbf{Neutral Monetary Policy Rate} & $r_{\text{neutral}} = r_{\text{trend real growth}} + \pi_{\text{target}}$ & If central bank policy rate $> r_{\text{neutral}} \implies$ \textbf{Contractionary}. \newline If central bank policy rate $< r_{\text{neutral}} \implies$ \textbf{Expansionary}. \\
\hline
\end{tabularx}
\end{center}

\subsection{Tier 3: Deep-Thinking Synthesis, Edge Cases \& Exam Traps}

\subsubsection{Business Cycle Indicator Classification Matrix}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries\raggedright\arraybackslash}p{2.6cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Indicator Type} & \textbf{Official Component Series (Mined Across Exam Questions)} \\
\hline
\textbf{Leading Indicators} \newline (Predict turning points) & Average weekly hours in manufacturing; initial unemployment claims; new manufacturer orders; building permits for private housing; S\&P 500 stock index; 10-year Treasury minus fed funds spread; Index of Consumer Expectations. \\
\hline
\textbf{Coincident Indicators} \newline (Reflect current state) & Employees on nonagricultural payrolls; personal income less transfer payments; manufacturing and trade sales; industrial production index. \\
\hline
\textbf{Lagging Indicators} \newline (Confirm turning points) & Average duration of unemployment; inventory-to-sales ratio; change in labor cost per unit of output; commercial and industrial bank loans; prime bank lending rate; consumer price index for services. \\
\hline
\end{tabularx}
\end{center}

\begin{trapbox}{High-Yield FX Mechanics \& Macroeconomic Identities}
\begin{itemize}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{FX Quotation Convention ($P/B$):} In the quote \textbf{1.2500 USD/EUR}, EUR is the \textbf{Base currency} ($B$) and USD is the \textbf{Price currency} ($P$). The quote indicates: 1 unit of Base currency costs 1.2500 units of Price currency. If quote rises to 1.3000, EUR (base) appreciates and USD (price) depreciates!
    \item \textbf{Covered Interest Rate Parity (CIRP):}
    \begin{align*}
        F_{P/B} &= S_{P/B} \times \frac{1 + r_P}{1 + r_B}
    \end{align*}
    The currency with the higher nominal interest rate MUST trade at a forward discount relative to the lower interest rate currency to prevent risk-free covered arbitrage.
    \item \textbf{Twin Deficits Macroeconomic Balance Identity:}
    \begin{align*}
        (X - M) &= (S - I) + (T - G)
    \end{align*}
    A fiscal budget deficit ($G > T$) and domestic investment exceeding domestic savings ($I > S$) mandates an economy-wide \textbf{Current Account Trade Deficit} ($M > X$) financed by foreign capital inflow!
    \item \textbf{Ricardian Equivalence Principle:} Tax cuts financed by issuing sovereign debt do NOT stimulate aggregate demand. Rational forward-looking households recognize that government borrowing today implies higher taxes tomorrow, and therefore save 100\% of the tax cut.
\end{itemize}
\end{trapbox}

\newpage
"""
