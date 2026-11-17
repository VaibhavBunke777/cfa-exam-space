with open("compendium_sections/sec11_crossref_matrix.py", "w") as f:
    f.write(r"""def get_crossref():
    return r'''
\section{Master Question Bank Synthesis: 2,810 Question Instant Decision Index}

This master matrix provides the instant cognitive triggers, exact Secret Sauce references, and common distractor traps across the primary question archetypes tested throughout the 2,810 CFA Exam Space questions.

\begin{center}
\footnotesize
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.8cm}|p{2.2cm}|Y|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Topic \& Question Pattern} & \textbf{Secret Sauce Ref.} & \textbf{Instant Solving Rule / Formula Trigger} & \textbf{Classic Distractor Trap to Avoid} \\
\hline
\textbf{Ethics: Mosaic Theory} & Secret Sauce \newline pp.~8--10 & Nonmaterial nonpublic info $+$ public info $=$ \textbf{Permitted to trade and issue reports}. & Do NOT classify as a violation just because nonpublic details were used. \\
\hline
\textbf{Ethics: Stricter Law} & Secret Sauce \newline pp.~3--5 & Always adhere to the \textbf{stricter standard} (local law or CFA Code). & Disregarding Code because local regulation is lax violates Standard I(A). \\
\hline
\textbf{Ethics: GIPS Verification} & Secret Sauce \newline pp.~24--26 & Verification is \textbf{firm-wide only} by independent 3rd party; cannot verify single composite. & Claiming compliance for a single department or strategy is strictly prohibited. \\
\hline
\textbf{Quant: Hypothesis Test} & Secret Sauce \newline pp.~35--38 & Reject $H_0$ if \textbf{$p\text{-value} < \alpha$} or test statistic lies in critical rejection region. & Confusing Type I error ($\alpha$, rejecting true $H_0$) with Type II ($\beta$). \\
\hline
\textbf{Quant: Resampling} & Secret Sauce \newline pp.~39--40 & \textbf{Bootstrap} resamples with replacement ($n$ from $n$); \textbf{Jackknife} leaves one out ($n-1$). & Thinking bootstrap changes sample size; each bootstrap replicate has size $n$. \\
\hline
\textbf{Econ: Shutdown Rule} & Secret Sauce \newline pp.~48--50 & Shut down immediately if \textbf{$P < AVC$}; stay open in short run if $AVC \le P < ATC$. & Concluding firm shuts down whenever incurring economic loss (ignores fixed cost). \\
\hline
\textbf{Econ: Covered Parity} & Secret Sauce \newline pp.~60--63 & $F_{P/B} = S_{P/B} \times \frac{1 + r_P}{1 + r_B}$. High interest currency trades at forward discount. & Inverting price/base currency convention ($P/B$) in the parity fraction. \\
\hline
\textbf{Econ: Leading Indicator} & Secret Sauce \newline pp.~54--56 & Average weekly hours in manufacturing, building permits, stock indices, and yield curve spread. & Picking prime rate or duration of unemployment (those are lagging!). \\
\hline
\textbf{FSA: Cash Flow GAAP/IFRS} & Secret Sauce \newline pp.~78--80 & Under US GAAP, interest received/paid and dividends received are \textbf{all CFO}; IFRS allows flexibility. & Classifying interest paid as CFF under US GAAP (only IFRS allows CFF). \\
\hline
\textbf{FSA: LIFO Reserve} & Secret Sauce \newline pp.~84--86 & $\text{COGS}_{\text{FIFO}} = \text{COGS}_{\text{LIFO}} - \Delta\text{LIFO Res}$; $\text{Inv}_{\text{FIFO}} = \text{Inv}_{\text{LIFO}} + \text{Res}$. & Forgetting that taxes adjust retained earnings by $\text{Reserve} \times (1 - t)$. \\
\hline
\textbf{FSA: Asset Impairment} & Secret Sauce \newline pp.~92--94 & IFRS permits impairment reversal up to original cost; \textbf{US GAAP strictly forbids reversals}. & Assuming US GAAP permits reversal if fair value recovers in later years. \\
\hline
\textbf{Corp Fin: Drag vs.\ Pull} & Secret Sauce \newline pp.~108--110 & \textbf{Drag} $=$ delayed inflows (bad debts, slow AR); \textbf{Pull} $=$ accelerated outflows (paying AP early). & Confusing a reduced credit line (pull) with slow customer collection (drag). \\
\hline
\textbf{Corp Fin: Project Ranking} & Secret Sauce \newline pp.~111--113 & For mutually exclusive projects with conflicting NPV/IRR, \textbf{always select higher NPV}. & Picking the higher IRR (IRR assumes unrealistic reinvestment rate). \\
\hline
\textbf{Equities: Gordon Model} & Secret Sauce \newline pp.~168--170 & $V_0 = \frac{D_0(1 + g)}{r - g} = \frac{D_1}{r - g}$. Sustainable $g = (1 - \text{Payout}) \times \text{ROE}$. & Using $D_0$ in the numerator without multiplying by $(1 + g)$ when dividend was paid. \\
\hline
\textbf{Equities: Justified P/E} & Secret Sauce \newline pp.~172--174 & Justified Forward $\frac{P_0}{E_1} = \frac{1 - b}{r - g}$. If market P/E $<$ Justified, stock is \textbf{undervalued}. & Mistaking forward P/E ($E_1$) for trailing P/E ($E_0$, which has $(1+g)$ term). \\
\hline
\textbf{Fixed Income: Figure 1/2} & Secret Sauce \newline pp.~121--122 & CP is short-term IG debt with rollover risk; pension funds/life insurers match long debt. & Assuming banks hold long maturities (banks hold short liquid debt for deposits). \\
\hline
\textbf{Fixed Income: Duration Gap} & Secret Sauce \newline pp.~140--142 & $\text{Gap} = \text{MacDur} - \text{Horizon}$. Gap $>0 \implies$ price risk; $\text{Gap} <0 \implies$ reinvestment risk. & Assuming rising interest rates always hurt (if Gap $<0$, rising rates help!). \\
\hline
\textbf{Fixed Income: OAS vs.\ Z} & Secret Sauce \newline pp.~136--138 & $\text{OAS} = \text{Z-Spread} - \text{Call Option Value}$. For callable bonds, $\text{OAS} < \text{Z-Spread}$. & Forgetting that call option belongs to issuer, lowering investor's spread. \\
\hline
\textbf{Derivatives: Parity} & Secret Sauce \newline pp.~152--154 & $c + \frac{X}{(1+r)^T} = p + S$ (Fiduciary Call $=$ Protective Put). Synthetic $S = c - p + PV(X)$. & Inverting signs in synthetic replication formulas. \\
\hline
\textbf{Alts: Waterfall} & Secret Sauce \newline pp.~212--214 & \textbf{American} $=$ deal-by-deal (favors GP, needs clawback); \textbf{European} $=$ whole fund (favors LP). & Forgetting clawback is necessary under American waterfall when later deals lose. \\
\hline
\textbf{Portfolio: SML Alpha} & Secret Sauce \newline pp.~196--198 & If Estimated Return $>$ SML Required Return $\implies$ \textbf{Undervalued} (Plots ABOVE SML, BUY). & Assuming plotting above SML means overpriced (higher return means underpriced!). \\
\hline
\end{tabularx}
\end{center}

\newpage

\subsection{CFA Exam Space Master Question Bank Distribution \& Blueprint}

\begin{center}
\small
\begin{tabularx}{\linewidth}{|>{\bfseries}p{5.5cm}|C|C|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Topic Area} & \textbf{Exam Weight} & \textbf{QB Questions} & \textbf{Core Pedagogical Focus in Compendium} \\
\hline
\textbf{Ethical \& Professional Standards} & 15--20\% & 336 & Standards I--VII, GIPS compliance, mosaic theory, gift limits. \\
\hline
\textbf{Quantitative Methods} & 6--9\% & 287 & TVM, probability distributions, hypothesis testing, regression. \\
\hline
\textbf{Economics} & 6--9\% & 194 & Market structures, shutdown rules, fiscal/monetary policy, FX parity. \\
\hline
\textbf{Financial Statement Analysis} & 11--14\% & 442 & GAAP vs.\ IFRS, LIFO/FIFO, leases, impairment, DuPont decomposition. \\
\hline
\textbf{Corporate Issuers (Corporate Finance)} & 6--9\% & 112 & Working capital drags/pulls, WACC, capital allocation, MM theorems. \\
\hline
\textbf{Equity Investments} & 11--14\% & 420 & Order types, index weighting, Gordon growth, justified multiples, EV. \\
\hline
\textbf{Fixed Income} & 11--14\% & 368 & Secret Sauce Figures 1 \& 2, bond pricing, duration gaps, OAS, credit. \\
\hline
\textbf{Derivatives} & 5--8\% & 146 & Forward commitments, put-call parity, synthetics, binomial trees. \\
\hline
\textbf{Alternative Investments} & 7--10\% & 153 & Private capital lifecycle, waterfalls (American vs.\ Euro), commodities. \\
\hline
\textbf{Portfolio Construction} & 8--11\% & 352 & Secret Sauce Figure 11 (Institutions), CAL/CML/SML, behavioral biases. \\
\hline
\rowcolor{SubHeaderBg}
\textbf{TOTAL MASTER BANK} & \textbf{100\%} & \textbf{2,810 Questions} & \textbf{100\% Verified Question-to-LOS Coverage} \\
\hline
\end{tabularx}
\end{center}

\vspace{0.4cm}

\begin{tierbox}{Final Exam Day Confidence Checklist}
\begin{enumerate}[leftmargin=1.5em, itemsep=2.5pt]
    \item \textbf{Speed \& Pacing:} Allocate 90 seconds per question (180 questions across two 135-minute sessions). If a question is not resolved in 120 seconds, flag it, mark your best elimination guess, and proceed immediately.
    \item \textbf{Calculator Hygiene:} Check your calculator screen for the \texttt{BGN} indicator before every question. Unless explicitly valuing an annuity due or lease inception, keep your calculator in \texttt{END} mode! Clear TVM registers (\texttt{[2ND] [CLR TVM]}) between calculations.
    \item \textbf{Question Stem Traps:} Actively identify negative qualifiers: \textbf{``MOST LIKELY''}, \textbf{``LEAST LIKELY''}, \textbf{``EXCEPT''}, \textbf{``BEFORE TAX''}, \textbf{``AFTER TAX''}, \textbf{``ANNUALIZED''}.
    \item \textbf{Trust the Preparation:} The 2,810 practice questions on CFA Exam Space, combined with this Super Master Compendium and Schweser Secret Sauce, provide comprehensive coverage of the Level I syllabus. Walk into the exam room with total technical clarity!
\end{enumerate}
\end{tierbox}

\end{document}
'''
""")

print("Updated sec11.")
