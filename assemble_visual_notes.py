import os
import subprocess
import re
import sys

import visual_sections.sec01_ethics as s01
import visual_sections.sec02_quant as s02
import visual_sections.sec03_economics as s03
import visual_sections.sec04_fsa as s04
import visual_sections.sec05_corpfin as s05
import visual_sections.sec06_equities as s06
import visual_sections.sec07_fixedincome as s07
import visual_sections.sec08_derivatives as s08
import visual_sections.sec09_alts as s09
import visual_sections.sec10_portfolio as s10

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
\normalsize \textit{Complete Topic-by-Topic Visual Synthesis Across All 10 CFA Level I Curriculum Areas}}
\author{\textbf{CFA Exam Space Mastery Engine} \quad | \quad Complete Curriculum Coverage Edition}
\date{Exam Year 2025--2026}
\maketitle

\vspace{-0.3cm}

\begin{corebox}{Document Architecture \& How to Use These Visual Notes}
This reference document compresses the entirety of the Schweser Secret Sauce book into an ultra-dense, visual, and highly structured format covering all 10 Level I topic areas:
\begin{enumerate}[leftmargin=1.5em, itemsep=2pt]
    \item \textbf{Visual Flowcharts \& Decision Trees:} Scaled process maps and decision trees covering Mosaic Theory, Hypothesis Testing, Financial Statement Interlinkages, Capital Allocation, and Option Payoffs.
    \item \textbf{Comparative Framework Matrices:} Dense multi-column tables contrasting Market Structures, GAAP vs.\ IFRS, LIFO vs.\ FIFO, Spread Hierarchies, and Private Equity Waterfalls.
    \item \textbf{Schweser Secret Sauce Spectrum Tables:} Complete reproduction of \textbf{Figure 1} (Issuer Credit/Maturity Spectrum), \textbf{Figure 2} (Investor Positioning in Credit/Maturity Spectrum), and \textbf{Figure 11} (Characteristics of Institutional Investors).
\end{enumerate}
\end{corebox}

\vspace{-0.2cm}
\tableofcontents
\newpage
"""

doc_parts = [
    preamble,
    s01.get_ethics(),
    s02.get_quant(),
    s03.get_economics(),
    s04.get_fsa(),
    s05.get_corpfin(),
    s06.get_equities(),
    s07.get_fixedincome(),
    s08.get_derivatives(),
    s09.get_alts(),
    s10.get_portfolio()
]

full_tex = "\n".join(doc_parts)
target_tex = "CFA_Level_1_Secret_Sauce_Visual_Master_Notes.tex"

with open(target_tex, "w") as f:
    f.write(full_tex)

print(f"Generated {target_tex} ({len(full_tex.splitlines())} lines).")

print("Compiling with pdflatex (Pass 1)...")
res1 = subprocess.run(["/Library/TeX/texbin/pdflatex", "-interaction=nonstopmode", target_tex], capture_output=True, text=True)
if res1.returncode != 0:
    print("Pass 1 FAILED! Errors:")
    for line in res1.stdout.splitlines():
        if "!" in line or "Error" in line:
            print("  ", line)
    sys.exit(1)

print("Compiling with pdflatex (Pass 2 for TOC resolution)...")
res2 = subprocess.run(["/Library/TeX/texbin/pdflatex", "-interaction=nonstopmode", target_tex], capture_output=True, text=True)
print("Pass 2 completed with return code:", res2.returncode)

log_file = "CFA_Level_1_Secret_Sauce_Visual_Master_Notes.log"
with open(log_file, "r") as f:
    log_text = f.read()

overfulls = re.findall(r"Overfull \\hbox \(([0-9.]+pt too wide\)[^\n]+)", log_text)
print(f"\nTotal Overfull \\hbox warnings: {len(overfulls)}")
for of in overfulls:
    print("  WARNING:", of)

