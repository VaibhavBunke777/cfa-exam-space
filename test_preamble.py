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

% Color Definitions
\definecolor{NavyBlue}{RGB}{20, 45, 85}
\definecolor{DeepTeal}{RGB}{18, 90, 105}
\definecolor{SlateGrey}{RGB}{70, 80, 95}
\definecolor{DarkCrimson}{RGB}{140, 25, 35}
\definecolor{ForestGreen}{RGB}{25, 110, 45}
\definecolor{GoldAccent}{RGB}{175, 130, 20}
\definecolor{LightBlueBg}{RGB}{242, 246, 252}
\definecolor{LightGreenBg}{RGB}{240, 248, 242}
\definecolor{LightRedBg}{RGB}{253, 242, 242}
\definecolor{LightGreyBg}{RGB}{246, 248, 250}
\definecolor{HeaderBg}{RGB}{230, 238, 248}

% Custom Column Types
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\newcolumntype{R}{>{\raggedleft\arraybackslash}X}

\renewcommand{\arraystretch}{1.2}
\setlength{\tabcolsep}{4.5pt}

% tcolorbox styles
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
\title{\textbf{\LARGE CFA LEVEL I SUPER MASTER REVISION COMPENDIUM}\\[6pt]
\large Complete Exhaustive Topic-by-Topic Synthesis Across All 2,810 Practice Questions \& Schweser Secret Sauce 2025\\[4pt]
\normalsize \textit{Pedagogically Sequenced: Foundational Concepts $\to$ Computational Mechanics $\to$ Deep-Thinking Application}}
\author{\textbf{CFA Exam Space Mastery Engine} \quad | \quad 100\% Question Coverage Verification}
\date{Exam Year 2025--2026}
\maketitle

\tableofcontents
\newpage

\section{Introduction}
Test compile successful.

\end{document}
"""

with open("test_doc.tex", "w") as f:
    f.write(preamble)

print("Test document written. Compiling...")
