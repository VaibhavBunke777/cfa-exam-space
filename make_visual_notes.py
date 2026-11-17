import os
import subprocess
import re
import sys

target_tex = "CFA_Level_1_Secret_Sauce_Visual_Master_Notes.tex"

preamble = r"""\documentclass[10pt,a4paper,oneside]{article}
\usepackage[a4paper, left=0.55in, right=0.55in, top=0.6in, bottom=0.6in]{geometry}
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
\usepackage{enumitem}
\usepackage[colorlinks=true, linkcolor=NavyBlue, urlcolor=DeepTeal, citecolor=NavyBlue]{hyperref}

% Palette
\definecolor{NavyBlue}{RGB}{16, 38, 76}
\definecolor{RoyalBlue}{RGB}{28, 70, 140}
\definecolor{DeepTeal}{RGB}{14, 80, 95}
\definecolor{SlateGrey}{RGB}{60, 70, 85}
\definecolor{DarkCrimson}{RGB}{130, 20, 30}
\definecolor{ForestGreen}{RGB}{20, 100, 40}
\definecolor{AmberGold}{RGB}{170, 120, 15}
\definecolor{LightBlueBg}{RGB}{242, 246, 252}
\definecolor{LightGreenBg}{RGB}{240, 248, 242}
\definecolor{LightRedBg}{RGB}{253, 242, 242}
\definecolor{LightGreyBg}{RGB}{246, 248, 250}
\definecolor{HeaderBg}{RGB}{226, 236, 248}
\definecolor{SubHeaderBg}{RGB}{236, 242, 250}

% Responsive Columns
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\newcolumntype{R}{>{\raggedleft\arraybackslash}X}
\newcolumntype{P}[1]{>{\raggedright\arraybackslash}p{#1}}
\newcolumntype{M}[1]{>{\centering\arraybackslash}p{#1}}

\renewcommand{\arraystretch}{1.2}
\setlength{\tabcolsep}{4.0pt}

% Universal Breakable Boxes
\tcbset{
  basebox/.style={
    breakable,
    enhanced,
    arc=3pt,
    boxrule=0.8pt,
    left=6pt,
    right=6pt,
    top=5pt,
    bottom=5pt,
    fonttitle=\bfseries\small
  }
}

\newtcolorbox{corebox}[2][]{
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

\newtcolorbox{visualbox}[2][]{
  basebox,
  colback=white,
  colframe=SlateGrey,
  coltitle=white,
  title={#2},
  #1
}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\bfseries\color{NavyBlue} CFA Level I Secret Sauce: Visual Master Notes}
\fancyhead[R]{\small\color{SlateGrey} High-Density Visual Summaries Across All 10 Topics}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0.5pt}

\titleformat{\section}{\large\bfseries\color{NavyBlue}}{\thesection}{1em}{}[\titlerule]
\titleformat{\subsection}{\normalsize\bfseries\color{DeepTeal}}{\thesubsection}{1em}{}
\titleformat{\subsubsection}{\small\bfseries\color{SlateGrey}}{\thesubsubsection}{1em}{}

\begin{document}

\title{\textbf{\LARGE CFA LEVEL I SECRET SAUCE: VISUAL MASTER NOTES}\\[6pt]
\large High-Density Conceptual Summaries, Comparative Flowcharts \& Mathematical Frameworks\\[4pt]
\normalsize \textit{Complete Topic-by-Topic Synthesis Across All 10 CFA Level I Curriculum Areas}}
\author{\textbf{CFA Exam Space Mastery Engine} \quad | \quad Complete Curriculum Coverage Edition}
\date{Exam Year 2025--2026}
\maketitle

\vspace{-0.3cm}

\begin{corebox}{Document Architecture \& How to Use These Visual Notes}
This reference document compresses the core concepts of the Schweser Secret Sauce book and CFA Level I syllabus into a dense, visual, and highly structured format. Every topic area contains:
\begin{enumerate}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Executive Visual Diagram / Flowchart:} Scaled TikZ process trees, decision pathways, and relationship models that visualize the underlying mechanics.
    \item \textbf{Core Analytical Framework Tables:} High-density comparative tables and formula suites with zero unnecessary filler words.
    \item \textbf{High-Yield Decision Rules \& Common Pitfalls:} Rapid-fire summaries of critical distinctions (e.g., IFRS vs.\ GAAP, American vs.\ European waterfalls, Duration Gap immunization, and SML alpha interpretation).
\end{enumerate}
\end{corebox}

\vspace{-0.2cm}
\tableofcontents
\newpage
"""

print("Preamble ready.")
