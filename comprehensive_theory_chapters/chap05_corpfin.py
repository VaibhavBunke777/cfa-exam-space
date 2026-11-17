def get_chapter():
    return r"""
\chapter{Corporate Issuers: Corporate Finance \& Governance}

\section{Corporate Governance \& Stakeholder Mechanisms}

Corporate governance encompasses the system of internal controls, policies, and market mechanisms by which corporations are directed and monitored. It resolves conflicts of interest inherent in the separation of corporate ownership and operational control.

\subsection{Agency Theory \& Conflicting Interests}

\begin{theorybox}{The Taxonomy of Corporate Agency Conflicts}
\begin{enumerate}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{Shareholder vs.\ Manager (Principal--Agent Problem):} Managers may prioritize personal utility (executive perquisites, job security, empire building via value-destroying M\&A) over shareholder wealth maximization.
    \item \textbf{Controlling vs.\ Minority Shareholders (Principal--Principal Problem):} In firms with concentrated ownership or dual-class share structures, controlling blockholders may expropriate wealth from minority holders via "tunneling" (related-party transactions at non-market prices).
    \item \textbf{Shareholders vs.\ Creditors:} Equity holders, possessing asymmetric payoff structures (unlimited upside, limited liability downside), have an incentive to engage in \textbf{asset substitution} (investing in excessively risky projects) or issue additional debt of equal seniority, diluting existing debt value.
    \item \textbf{Broader Stakeholder Conflicts:} Tensions between shareholders and employees, customers, suppliers, and communities regarding long-term environmental sustainability and human capital safety.
\end{enumerate}
\end{theorybox}

\subsection{Shareholder Voting Systems: Straight vs.\ Cumulative Voting}

\begin{theorybox}{Mechanics of Minority Shareholder Board Representation}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Straight Voting:} Each share receives one vote per open board seat. A majority shareholder holding 51\% of shares can elect 100\% of the board of directors.
    \item \textbf{Cumulative Voting:} Shareholders can allocate their total votes (Shares $\times$ Open Seats) in any combination across candidates. This empowers minority shareholders to pool votes and secure board representation.
    \item \textbf{Formula for Shares Required to Elect $k$ Directors:}
    To guarantee election of $k$ directors on a board with $D$ total open seats and $N_{\text{shares}}$ total voting shares:
    \begin{equation}
        \text{\textbf{Shares Required}} = \left\lfloor \frac{k \times N_{\text{shares}}}{D + 1} \right\rfloor + 1
    \end{equation}
\end{itemize}
\end{theorybox}

\subsection{Internal \& External Governance Mechanisms}

\begin{tabularx}{\linewidth}{|>{\bfseries}p{3.5cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Governance Pillar} & \textbf{Structural Mechanism \& Fiduciary Responsibilities} \\
\hline
\textbf{Board of Directors} & Fiduciary duty of loyalty (acting in good faith for the firm) and care (exercising prudent judgment). Must maintain a balance of independent executive vs.\ non-executive directors. Staggered boards (classified boards) deter hostile takeovers but insulate entrenched management. \\
\hline
\textbf{Audit Committee} & Composed entirely of independent, financially literate directors. Selects, compensates, and monitors external independent auditors; oversees internal accounting controls and financial reporting integrity. \\
\hline
\textbf{Compensation Committee} & Independent directors who design executive remuneration schemes aligning management with long-term shareholder value (equity-linked incentives, clawback provisions, multi-year vesting schedules). \\
\hline
\textbf{Nominations \& Governance} & Oversees board succession, director recruitment, board self-evaluations, and adherence to governance charters. \\
\hline
\textbf{External Takeover Market} & Threat of hostile takeover (proxy contest, tender offer) disciplines underperforming management. Anti-takeover defenses include poison pills (shareholder rights plans) and golden parachutes. \\
\hline
\textbf{Creditor Oversight} & Bond indentures and credit agreements incorporate affirmative covenants (maintaining minimum current ratio, insurance coverage) and negative covenants (restrictions on dividend payouts, leverage caps, asset sales). \\
\hline
\end{tabularx}

\section{Capital Allocation: Principles, Project Types \& Decision Rules}

Capital allocation is the process of allocating corporate financial resources to long-term investment projects.

\subsection{Project Categorization \& Analytical Hurdles}

\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Replacement Projects to Maintain Business:} Minimal analysis required; routine decisions to maintain existing operations.
    \item \textbf{Replacement Projects for Cost Reduction:} Detailed analysis required to estimate cost savings against obsolescence.
    \item \textbf{Expansion Projects:} Involve high forecasting uncertainty regarding market demand and competitive entry.
    \item \textbf{New Products and Services:} Highest uncertainty, requiring extensive cross-departmental financial projections.
    \item \textbf{Mandatory Environmental / Regulatory Projects:} Non-revenue generating; evaluated to determine the lowest-cost compliance pathway.
\end{itemize}

\subsection{Fundamental Axioms of Capital Budgeting}

\begin{matrixbox}{Five Inviolable Principles of Capital Allocation}
\begin{enumerate}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Cash Flow Basis (Not Net Income):} Decisions are based strictly on after-tax cash flows. Non-cash accounting charges (e.g., depreciation) matter solely for their tax shield value ($t \cdot \text{Depr}$).
    \item \textbf{Incremental Principle:} Evaluate only the difference in total corporate cash flows with the project versus without the project:
    \begin{equation*}
        \Delta CF_t = CF_{t,\text{with}} - CF_{t,\text{without}}
    \end{equation*}
    \item \textbf{Opportunity Costs Included:} Foregone cash flows from the next-best alternative must be charged as an outlay.
    \item \textbf{Sunk Costs Excluded:} Unrecoverable past expenditures (e.g., pre-project feasibility studies) are economically irrelevant to future capital commitments.
    \item \textbf{Financing Costs Excluded from Cash Flows:} Interest expense and debt repayments are explicitly excluded from operational cash flows; financing costs are captured entirely in the discount rate (WACC).
\end{enumerate}
\end{matrixbox}

\subsection{Capital Budgeting Criteria Formulation}

\begin{theorybox}{Core Capital Budgeting Evaluation Metrics}
\begin{enumerate}[leftmargin=1.5em, itemsep=4pt]
    \item \textbf{Net Present Value (NPV):}
    \begin{equation}
        \text{NPV} = \sum_{t=0}^n \frac{CF_t}{(1 + r)^t} = -CF_0 + \sum_{t=1}^n \frac{CF_t}{(1 + r)^t}
    \end{equation}
    \textit{Criterion:} Accept if $\text{NPV} > 0$. NPV directly quantifies the nominal increase in total shareholder wealth.

    \item \textbf{Internal Rate of Return (IRR):}
    The discount rate that equates the present value of future cash inflows to initial outlay ($\text{NPV} = 0$):
    \begin{equation}
        \sum_{t=0}^n \frac{CF_t}{(1 + \text{IRR})^t} = 0
    \end{equation}
    \textit{Criterion:} Accept if $\text{IRR} > r$ (where $r$ is the required hurdle rate / WACC).

    \item \textbf{Profitability Index (PI):}
    \begin{equation}
        \text{PI} = \frac{\text{PV of Future Cash Flows}}{\text{Initial Outlay}} = 1 + \frac{\text{NPV}}{CF_0}
    \end{equation}
    \textit{Criterion:} Accept if $\text{PI} > 1.0$. PI measures value created per dollar invested (crucial under capital rationing).
\end{enumerate}
\end{theorybox}

\subsection{The NPV vs.\ IRR Conflict: Crossover Rates \& Reinvestment Assumptions}

\begin{trapbox}{The Root Cause of Conflicting Project Rankings}
\begin{itemize}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{Implicit Reinvestment Rate Assumption:}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item \textbf{NPV Method:} Assumes intermediate cash flows are reinvested at the \textbf{cost of capital ($r$)}.
        \item \textbf{IRR Method:} Assumes intermediate cash flows are reinvested at the \textbf{internal rate of return ($\text{IRR}$)}.
    \end{itemize}
    \item \textbf{Theoretical Rule of Primacy:} \textbf{NPV always takes absolute precedence} over IRR because NPV directly measures the expected change in total firm equity value.
\end{itemize}
\end{trapbox}

\begin{proofbox}{Derivation of the Crossover Rate}
The crossover rate is the discount rate $r^*$ at which two mutually exclusive projects ($A$ and $B$) produce identical NPVs:
\begin{align*}
    \text{NPV}_A(r^*) &= \text{NPV}_B(r^*) \implies \sum_{t=0}^n \frac{CF_{t,A} - CF_{t,B}}{(1 + r^*)^t} = 0
\end{align*}
The crossover rate is mathematically identical to the \textbf{IRR of the incremental cash flow series} $\Delta CF_t = CF_{t,A} - CF_{t,B}$.
\end{proofbox}

\subsection{Analytical Treatment of Flotation Costs}

When a firm issues new equity or debt to finance a project, investment bankers charge flotation fees (typically 2\% to 7\%):
\begin{trapbox}{Correct vs.\ Incorrect Treatment of Flotation Costs}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Correct Treatment:} Treat flotation costs as an \textbf{initial cash outflow ($CF_0$)} at time $t=0$:
    \begin{equation}
        \text{Initial Outlay} = \text{Project Capex} + \text{Flotation Cost (\$) }
    \end{equation}
    \item \textbf{Incorrect Method (Flotation in WACC):} Adjusting the cost of equity upwardly to embed flotation fees in WACC is incorrect because it permanently penalizes cash flows in distant years ($t = 10, 20$), compounding an artificial penalty across time.
\end{itemize}
\end{trapbox}

\section{Cost of Capital: WACC Architecture \& Estimation}

\begin{theorybox}{The WACC Master Formulation}
\begin{equation}
    \text{WACC} = w_d \cdot r_d (1 - t) + w_p \cdot r_p + w_e \cdot r_e
\end{equation}
Target weights must reflect \textbf{market values} of debt, preferred equity, and common stock ($w_d + w_p + w_e = 1.0$).
\end{theorybox}

\subsection{Project Risk \& The Pure-Play Method (Hamada Equation)}

\begin{enumerate}[leftmargin=1.5em, itemsep=3pt]
    \item Unlever comparable firm equity beta ($\beta_L$) to obtain asset beta ($\beta_U$):
    \begin{equation}
        \beta_{U} = \beta_{L,\text{comp}} \left[ \frac{1}{1 + (1 - t_{\text{comp}}) \frac{D_{\text{comp}}}{E_{\text{comp}}}} \right]
    \end{equation}
    \item Relever the asset beta ($\beta_U$) to reflect project/target capital structure:
    \begin{equation}
        \beta_{L,\text{project}} = \beta_{U} \left[ 1 + (1 - t_{\text{project}}) \frac{D_{\text{project}}}{E_{\text{project}}} \right]
    \end{equation}
\end{enumerate}

\section{Working Capital Management \& Inventory Models}

\subsection{Cash Conversion Cycle (CCC) \& Drags vs.\ Pulls}

\begin{align}
    \text{\textbf{Cash Conversion Cycle (CCC)}} &= \text{Days Inventory (DOH)} + \text{Days Receivables (DSO)} - \text{Days Payables (DPO)}
\end{align}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Drags on Liquidity:} Delayed receipts (high DSO, slow-moving obsolete inventory).
    \item \textbf{Pulls on Liquidity:} Accelerated outflows (early payments, cancelled credit lines).
\end{itemize}

\subsection{Inventory Optimization: Economic Order Quantity (EOQ)}

\begin{theorybox}{The Economic Order Quantity (EOQ) Model}
Balancing inventory order costs ($S$) and holding/carrying costs ($H$):
\begin{equation}
    \text{\textbf{Total Cost}} = \left( \frac{D}{Q} \right) S + \left( \frac{Q}{2} \right) H
\end{equation}
Setting the first derivative with respect to order size $Q$ to zero yields the optimal order quantity:
\begin{equation}
    \mathbf{Q^* = \sqrt{\frac{2 \cdot D \cdot S}{H}}}
\end{equation}
Where $D$ is annual demand (units), $S$ is fixed cost per order, and $H$ is annual holding cost per unit.
\end{theorybox}

\section{Dividend Policy, Share Repurchases \& Capital Structure}

\subsection{Chronological Dividend Timeline}

\begin{center}
\begin{tabularx}{0.95\linewidth}{|>{\bfseries}p{3.2cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Dividend Milestone} & \textbf{Operational \& Legal Definition} \\
\hline
\textbf{Declaration Date} & Board of Directors formally approves and announces the dividend amount and payment dates. Creates an accounting liability. \\
\hline
\textbf{Ex-Dividend Date} & First trading date on which the buyer of the stock is \textbf{not entitled} to receive the declared dividend (typically one business day prior to holder-of-record date). Stock price drops by approximately the after-tax dividend amount at market open. \\
\hline
\textbf{Holder-of-Record Date} & Date on which an investor must be listed in company records as an official owner to receive the dividend. \\
\hline
\textbf{Payment Date} & Date on which dividend cash or shares are disbursed to registered shareholders. \\
\hline
\end{tabularx}
\end{center}

\subsection{Share Repurchase Financial Statement Mechanics}

\begin{matrixbox}{Impact of Share Repurchases on EPS and Book Value Per Share}
\begin{itemize}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Impact on EPS (Debt-Financed Repurchase):}
    \begin{equation*}
        \text{EPS will \textbf{INCREASE} after repurchase if: } \quad \frac{\text{Earnings}}{\text{Price}} > r_d(1 - t) \iff \text{P/E} < \frac{1}{r_d(1 - t)}
    \end{equation*}
    If the firm's earnings yield ($E/P$) exceeds the after-tax borrowing cost, repurchasing shares boosts EPS.
    \item \textbf{Impact on Book Value Per Share (BVPS):}
    \begin{itemize}[leftmargin=1.2em, itemsep=1pt]
        \item If Repurchase Market Price $>$ Pre-Buyback BVPS $\implies$ \textbf{BVPS Decreases}.
        \item If Repurchase Market Price $<$ Pre-Buyback BVPS $\implies$ \textbf{BVPS Increases}.
    \end{itemize}
\end{itemize}
\end{matrixbox}

\subsection{Modigliani--Miller Theorems \& Capital Structure}

\begin{theorybox}{MM Proposition Suite Matrix}
\begin{enumerate}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{MM Proposition I (No Taxes):} $V_L = V_U$. Capital structure is irrelevant to firm value.
    \item \textbf{MM Proposition II (No Taxes):} $r_e = r_0 + (r_0 - r_d)\frac{D}{E}$. WACC remains constant.
    \item \textbf{MM Proposition I (With Corporate Taxes):} $V_L = V_U + t \cdot D$. Tax shield creates value.
    \item \textbf{MM Proposition II (With Corporate Taxes):} $r_e = r_0 + (r_0 - r_d)(1 - t)\frac{D}{E}$. WACC declines continuously.
    \item \textbf{Static Trade-Off Theory:} $V_L = V_U + t \cdot D - \text{PV}(\text{Distress Costs})$. Optimal leverage balances tax benefits against bankruptcy costs.
    \item \textbf{Pecking Order Theory:} Hierarchy: Internal Cash $\to$ Debt $\to$ Equity as last resort.
\end{enumerate}
\end{theorybox}

\newpage
"""
