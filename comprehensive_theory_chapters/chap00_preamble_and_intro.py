def get_preamble_and_intro():
    return r"""\documentclass[10pt,a4paper,oneside]{report}
\usepackage[a4paper, left=0.6in, right=0.6in, top=0.65in, bottom=0.65in]{geometry}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{booktabs,tabularx,array,colortbl,multirow}
\usepackage[table]{xcolor}
\usepackage{tikz}
\usetikzlibrary{shapes.geometric,arrows.meta,positioning,calc,fit,backgrounds}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{fancyhdr}
\usepackage{microtype}
\usepackage{titlesec}
\usepackage{tocloft}
\usepackage{enumitem}
\usepackage[colorlinks=true, linkcolor=NavyBlue, urlcolor=DeepTeal, citecolor=NavyBlue]{hyperref}

% Palette
\definecolor{NavyBlue}{RGB}{14, 34, 70}
\definecolor{RoyalBlue}{RGB}{25, 65, 135}
\definecolor{DeepTeal}{RGB}{12, 75, 90}
\definecolor{SlateGrey}{RGB}{55, 65, 80}
\definecolor{DarkCrimson}{RGB}{125, 18, 28}
\definecolor{ForestGreen}{RGB}{18, 95, 38}
\definecolor{AmberGold}{RGB}{165, 115, 12}
\definecolor{LightBlueBg}{RGB}{242, 246, 252}
\definecolor{LightGreenBg}{RGB}{240, 248, 242}
\definecolor{LightRedBg}{RGB}{253, 242, 242}
\definecolor{LightGreyBg}{RGB}{246, 248, 250}
\definecolor{HeaderBg}{RGB}{224, 234, 246}
\definecolor{SubHeaderBg}{RGB}{234, 240, 248}

% Column Types
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\newcolumntype{R}{>{\raggedleft\arraybackslash}X}
\newcolumntype{P}[1]{>{\raggedright\arraybackslash}p{#1}}
\newcolumntype{M}[1]{>{\centering\arraybackslash}p{#1}}

\renewcommand{\arraystretch}{1.2}
\setlength{\tabcolsep}{4.5pt}

% Universal Breakable Boxes
\tcbset{
  basebox/.style={
    breakable,
    enhanced,
    arc=3pt,
    boxrule=0.8pt,
    left=7pt,
    right=7pt,
    top=6pt,
    bottom=6pt,
    fonttitle=\bfseries\small
  }
}

\newtcolorbox{theorybox}[2][]{
  basebox,
  colback=LightBlueBg,
  colframe=NavyBlue,
  coltitle=white,
  title={#2},
  #1
}

\newtcolorbox{matrixbox}[2][]{
  basebox,
  colback=LightGreyBg,
  colframe=DeepTeal,
  coltitle=white,
  title={#2},
  #1
}

\newtcolorbox{trapbox}[2][]{
  basebox,
  colback=LightRedBg,
  colframe=DarkCrimson,
  coltitle=white,
  title={#2},
  #1
}

\newtcolorbox{proofbox}[2][]{
  basebox,
  colback=LightGreenBg,
  colframe=ForestGreen,
  coltitle=white,
  title={#2},
  #1
}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\bfseries\color{NavyBlue} CFA Level I Comprehensive Theoretical Treatise}
\fancyhead[R]{\small\color{SlateGrey} Complete Curriculum Mastery Edition}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0.5pt}

\titleformat{\chapter}[display]
  {\normalfont\Large\bfseries\color{NavyBlue}}{\chaptertitlename\ \thechapter}{10pt}{\huge\bfseries}[\vspace{4pt}\titlerule]
\titleformat{\section}{\large\bfseries\color{RoyalBlue}}{\thesection}{1em}{}[\titlerule]
\titleformat{\subsection}{\normalsize\bfseries\color{DeepTeal}}{\thesubsection}{1em}{}
\titleformat{\subsubsection}{\small\bfseries\color{SlateGrey}}{\thesubsubsection}{1em}{}

\titlespacing*{\chapter}{0pt}{-10pt}{15pt}
\titlespacing*{\section}{0pt}{12pt}{6pt}
\titlespacing*{\subsection}{0pt}{10pt}{4pt}

\begin{document}

\begin{titlepage}
\centering
\vspace*{1.5cm}
{\Huge\bfseries\color{NavyBlue} CFA LEVEL I\\[10pt] COMPREHENSIVE THEORETICAL TREATISE}\\[16pt]
{\Large\bfseries\color{DeepTeal} An Exhaustive, First-Principles Guide to Financial Analysis, Economic Modeling, Asset Valuation, and Portfolio Construction}\\[12pt]
{\large\color{SlateGrey} Complete Topic-by-Topic Theoretical Synthesis Across All 10 Candidate Body of Knowledge Areas}\\[25pt]

\rule{0.8\textwidth}{1.2pt}\\[25pt]

\begin{theorybox}{Treatise Pedagogical Blueprint: How This Document is Structured}
This treatise is authored as an exhaustive, university-level study compendium designed to provide complete conceptual, theoretical, and mathematical mastery of the CFA Level I syllabus. Every topic is treated from first principles, integrating:
\begin{itemize}[leftmargin=1.5em, itemsep=3pt]
    \item \textbf{Axiomatic Foundations \& Economic Intuition:} Unpacks why each framework exists, the market failures or analytical dilemmas it solves, and its theoretical assumptions.
    \item \textbf{Mathematical Derivations \& Step-by-Step Mechanisms:} Rigorous mathematical proofs, formulas with fully specified variables, and procedural algorithms.
    \item \textbf{Structural Flowcharts \& Comparative Schematics:} Professional visual diagrams mapping decision pathways, financial statement interlinkages, and valuation workflows.
    \item \textbf{Schweser Secret Sauce Benchmark Tables:} Pristine typesetting of critical curriculum matrices, including the \textbf{Issuer Credit/Maturity Spectrum}, \textbf{Investor Positioning Spectrum}, and \textbf{Institutional Investor Profiles}.
    \item \textbf{Analytical Nuances \& Boundary Conditions:} Examination of accounting divergence (IFRS vs.\ US GAAP), non-standard cash flows, duration gaps, and behavioral biases.
\end{itemize}
\end{theorybox}

\vfill
{\textbf{\large CFA Exam Space Mastery Engine}\\[4pt]
\small 100\% Original Formulation \quad | \quad Exam Years 2025--2026}
\vspace*{1.0cm}
\end{titlepage}

\tableofcontents
\newpage
"""
