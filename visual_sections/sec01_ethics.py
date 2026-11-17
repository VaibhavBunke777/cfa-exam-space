def get_ethics():
    return r"""
\section{Topic 1: Ethical and Professional Standards}

\subsection{Visual Decision Framework: Mosaic Theory vs.\ Material Nonpublic Info}

\begin{center}
\resizebox{0.92\linewidth}{!}{
\begin{tikzpicture}[
    node distance=1.2cm,
    block/.style={rectangle, draw=SlateGrey!80, fill=white, rounded corners=3pt, text width=4.2cm, align=center, font=\small},
    greenblock/.style={rectangle, draw=ForestGreen, fill=LightGreenBg, rounded corners=3pt, text width=4.5cm, align=center, font=\small\bfseries},
    redblock/.style={rectangle, draw=DarkCrimson, fill=LightRedBg, rounded corners=3pt, text width=4.5cm, align=center, font=\small\bfseries},
    arrow/.style={-Latex, thick, SlateGrey!80}
]
    \node[block] (source) {\textbf{Information Input Source}};
    \node[block, above right=0.6cm and 1.2cm of source] (pub) {\textbf{Public Information}\\\footnotesize (Filings, press releases, reports)};
    \node[block, below right=0.6cm and 1.2cm of source] (nonpub) {\textbf{Nonpublic Information}\\\footnotesize (Corporate chatter, supplier checks)};

    \node[greenblock, right=1.2cm of pub] (action1) {PERMITTED TO TRADE\\\footnotesize Public Market Execution};
    \node[block, right=1.2cm of nonpub] (split) {Is it Material?\\\footnotesize (Price-moving impact)};
    \node[redblock, above right=0.4cm and 1.2cm of split] (material) {MATERIAL NONPUBLIC (MNPI)\\\footnotesize VIOLATION! DO NOT TRADE!};
    \node[greenblock, below right=0.4cm and 1.2cm of split] (mosaic) {NONMATERIAL NONPUBLIC\\\footnotesize Combined with Public Analysis =\\\textbf{MOSAIC THEORY (PERMITTED!)}};

    \draw[arrow] (source) |- (pub);
    \draw[arrow] (source) |- (nonpub);
    \draw[arrow] (pub) -- (action1);
    \draw[arrow] (nonpub) -- (split);
    \draw[arrow] (split) |- (material);
    \draw[arrow] (split) |- (mosaic);
\end{tikzpicture}
}
\end{center}

\subsection{Standards I--VII Master Action Matrix}

\begin{center}
\footnotesize
\begin{tabularx}{\linewidth}{|>{\bfseries}p{2.6cm}|>{\bfseries}p{3.2cm}|Y|}
\hline
\rowcolor{HeaderBg}
\textbf{Standard} & \textbf{Subsection} & \textbf{Mandatory Duty \& Core Prohibitions} \\
\hline
\multirow{4}{=}{\textbf{I: Professionalism}} 
& I(A) Knowledge of Law & Must comply with all applicable laws/regulations. \textbf{Obey stricter rule}. Dissociate from ongoing violations. \\ \cline{2-3}
& I(B) Independence & Guard objectivity against issuer/broker influence. Modest gifts OK; lavish gifts require employer permission. \\ \cline{2-3}
& I(C) Misrepresentation & No false statements regarding qualifications, services, or expected performance. \textbf{Zero plagiarism}. \\ \cline{2-3}
& I(D) Misconduct & Prohibits dishonesty, fraud, deceit, or personal acts reflecting adversely on professional competence. \\
\hline
\multirow{2}{=}{\textbf{II: Capital Markets}} 
& II(A) Material Nonpublic & Forbids trading or inducing others to trade based on material nonpublic info. Mosaic theory is permitted. \\ \cline{2-3}
& II(B) Market Manipulation & Prohibits transactions or communication intended to distort prices or trading volume (e.g., wash trades, false rumors). \\
\hline
\multirow{5}{=}{\textbf{III: Duties to Clients}} 
& III(A) Loyalty, Prudence & Fiduciary-like duty: place client interests above employer or personal interests. Exercise prudence. \\ \cline{2-3}
& III(B) Fair Dealing & Deal equitably when disseminating research or executing orders. Pro-rata allocation for partial block fills. \\ \cline{2-3}
& III(C) Suitability & Mandates developing and updating the Investment Policy Statement (IPS) annually before taking action. \\ \cline{2-3}
& III(D) Performance & Fair, balanced performance presentations. No cherry-picking accounts or guaranteeing returns. \\ \cline{2-3}
& III(E) Confidentiality & Maintain confidentiality of current, former, and prospective client data unless law mandates disclosure. \\
\hline
\multirow{3}{=}{\textbf{IV: Duties to Employers}} 
& IV(A) Loyalty & Do not compete with employer while employed. Preparation to compete on own time allowed; solicitation prohibited. \\ \cline{2-3}
& IV(B) Additional Comp & Written consent required from all parties before accepting external compensation creating conflicts. \\ \cline{2-3}
& IV(C) Supervisors & Must establish, implement, and enforce a reasonable supervisory compliance system across subordinates. \\
\hline
\multirow{3}{=}{\textbf{V: Investment Analysis}} 
& V(A) Diligence \& Basis & Rigorous diligence and reasonable basis for recommendations. Thorough investigation of third-party models. \\ \cline{2-3}
& V(B) Communication & Disclose investment process, limitations, and risks. Clearly separate objective facts from opinions. \\ \cline{2-3}
& V(C) Record Retention & Maintain records supporting research. CFA Institute recommends a \textbf{7-year minimum retention period}. \\
\hline
\multirow{3}{=}{\textbf{VI: Conflicts}} 
& VI(A) Disclosure & Full disclosure of conflicts (board seats, personal shareholdings). Must be prominent and clear. \\ \cline{2-3}
& VI(B) Priority of Trans & Execution sequence: \textbf{1. Clients $\longrightarrow$ 2. Employer $\longrightarrow$ 3. Personal Accounts}. No front-running. \\ \cline{2-3}
& VI(C) Referral Fees & Must disclose consideration or benefits received for referrals to employers, clients, and prospects. \\
\hline
\multirow{2}{=}{\textbf{VII: CFA Member / Cand.}} 
& VII(A) CFA Conduct & Do not compromise integrity, validity, or security of CFA exams. No sharing specific tested exam topics. \\ \cline{2-3}
& VII(B) Designation & Use ``CFA'' strictly as an adjective, not a noun. No partial candidate claims (e.g., no ``CFA Level II''). \\
\hline
\end{tabularx}
\end{center}

\subsection{Visual GIPS Compliance Architecture}

\begin{center}
\resizebox{0.92\linewidth}{!}{
\begin{tikzpicture}[
    node distance=1.1cm,
    gnode/.style={rectangle, draw=RoyalBlue, fill=LightBlueBg, rounded corners=3pt, text width=4.8cm, align=center, font=\small},
    wnode/.style={rectangle, draw=SlateGrey, fill=white, rounded corners=3pt, text width=4.8cm, align=center, font=\small},
    arrow/.style={-Latex, thick, RoyalBlue}
]
    \node[gnode] (firm) {\textbf{Firm-Wide Scope}\\\footnotesize Must define distinct business entity; no partial compliance};
    \node[wnode, right=1.2cm of firm] (comp) {\textbf{Composite Construction}\\\footnotesize Aggregate all actual, fee-paying, discretionary accounts};
    \node[wnode, below=1.0cm of firm] (track) {\textbf{Historical Track Record}\\\footnotesize Minimum 5 years (or inception), building to 10 years};
    \node[gnode, right=1.2cm of track] (verif) {\textbf{Third-Party Verification}\\\footnotesize Voluntary; tests firm-wide policies, not single composite};

    \draw[arrow] (firm) -- (comp);
    \draw[arrow] (firm) -- (track);
    \draw[arrow] (comp) -- (verif);
    \draw[arrow] (track) -- (verif);
\end{tikzpicture}
}
\end{center}

\newpage
"""
