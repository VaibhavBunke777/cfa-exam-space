import os
import subprocess
import re

import compendium_sections.sec00_frontmatter as s00
import compendium_sections.sec01_ethics as s01
import compendium_sections.sec02_quant as s02
import compendium_sections.sec03_economics as s03
import compendium_sections.sec04_fsa as s04
import compendium_sections.sec05_corpfin as s05
import compendium_sections.sec06_equities as s06
import compendium_sections.sec07_fixedincome as s07
import compendium_sections.sec08_derivatives as s08
import compendium_sections.sec09_alts as s09
import compendium_sections.sec10_portfolio as s10
import compendium_sections.sec11_crossref_matrix as s11

preamble = r"""\documentclass[10pt,a4paper,oneside]{article}
\usepackage[a4paper, left=0.6in, right=0.6in, top=0.65in, bottom=0.65in]{geometry}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{booktabs,tabularx,array,colortbl,multirow}
\usepackage[table]{xcolor}
\usepackage{tikz}
\usetikzlibrary{shapes.geometric,arrows.meta,positioning,calc,fit}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{fancyhdr}
\usepackage{microtype}
\usepackage{titlesec}
\usepackage{tocloft}
\usepackage{enumitem}
\usepackage[colorlinks=true, linkcolor=NavyBlue, urlcolor=DeepTeal, citecolor=NavyBlue]{hyperref}

% Precise Color Palette
\definecolor{NavyBlue}{RGB}{18, 42, 82}
\definecolor{DeepTeal}{RGB}{16, 85, 100}
\definecolor{SlateGrey}{RGB}{65, 75, 90}
\definecolor{DarkCrimson}{RGB}{135, 22, 32}
\definecolor{ForestGreen}{RGB}{22, 105, 42}
\definecolor{GoldAccent}{RGB}{170, 125, 18}
\definecolor{LightBlueBg}{RGB}{242, 246, 252}
\definecolor{LightGreenBg}{RGB}{240, 248, 242}
\definecolor{LightRedBg}{RGB}{253, 242, 242}
\definecolor{LightGreyBg}{RGB}{246, 248, 250}
\definecolor{HeaderBg}{RGB}{228, 237, 248}
\definecolor{SubHeaderBg}{RGB}{238, 243, 250}

% Responsive, Non-Overflowing Column Types
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\newcolumntype{R}{>{\raggedleft\arraybackslash}X}
\newcolumntype{P}[1]{>{\raggedright\arraybackslash}p{#1}}
\newcolumntype{M}[1]{>{\centering\arraybackslash}p{#1}}

\renewcommand{\arraystretch}{1.22}
\setlength{\tabcolsep}{4.5pt}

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

\newtcolorbox{tierbox}[2][]{
  basebox,
  colback=LightBlueBg,
  colframe=NavyBlue,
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

\newtcolorbox{tipbox}[2][]{
  basebox,
  colback=LightGreenBg,
  colframe=ForestGreen,
  coltitle=white,
  title={#2},
  #1
}

\newtcolorbox{calcbox}[2][]{
  basebox,
  colback=LightGreyBg,
  colframe=SlateGrey,
  coltitle=white,
  title={#2},
  #1
}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\bfseries\color{NavyBlue} CFA Level I Super Master Revision Compendium}
\fancyhead[R]{\small\color{SlateGrey} 2,810 Question Bank Synthesis}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0.5pt}

\titleformat{\section}{\large\bfseries\color{NavyBlue}}{\thesection}{1em}{}[\titlerule]
\titleformat{\subsection}{\normalsize\bfseries\color{DeepTeal}}{\thesubsection}{1em}{}
\titleformat{\subsubsection}{\small\bfseries\color{SlateGrey}}{\thesubsubsection}{1em}{}

\begin{document}
"""

doc_parts = [
    preamble,
    s00.get_frontmatter(),
    s01.get_ethics(),
    s02.get_quant(),
    s03.get_economics(),
    s04.get_fsa(),
    s05.get_corpfin(),
    s06.get_equities(),
    s07.get_fixedincome(),
    s08.get_derivatives(),
    s09.get_alts(),
    s10.get_portfolio(),
    s11.get_crossref(),
]

full_tex = "\n".join(doc_parts)
target_tex = "CFA_Level_1_Super_Master_Revision_Compendium.tex"

with open(target_tex, "w") as f:
    f.write(full_tex)

print(f"Generated {target_tex} with {len(full_tex.splitlines())} lines.")

print("Running pdflatex (Pass 1)...")
res1 = subprocess.run(["/Library/TeX/texbin/pdflatex", "-interaction=nonstopmode", target_tex], capture_output=True, text=True)
if res1.returncode != 0:
    print("Pass 1 FAILED! Errors:")
    for line in res1.stdout.splitlines():
        if "!" in line or "Error" in line:
            print("  ", line)
    sys.exit(1)

print("Running pdflatex (Pass 2 for TOC resolution)...")
res2 = subprocess.run(["/Library/TeX/texbin/pdflatex", "-interaction=nonstopmode", target_tex], capture_output=True, text=True)
print("Pass 2 completed with return code:", res2.returncode)

log_file = "CFA_Level_1_Super_Master_Revision_Compendium.log"
with open(log_file, "r") as f:
    log_text = f.read()

overfulls = re.findall(r"Overfull \\hbox \(([0-9.]+pt too wide\)[^\n]+)", log_text)
print(f"\nTotal Overfull \\hbox warnings: {len(overfulls)}")
for of in overfulls:
    print("  WARNING:", of)

