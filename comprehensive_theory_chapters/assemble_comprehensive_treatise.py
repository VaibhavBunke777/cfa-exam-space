import os
import sys

# Add directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from chap00_preamble_and_intro import get_preamble_and_intro
from chap01_ethics import get_chapter as get_chap01
from chap02_quant import get_chapter as get_chap02
from chap03_economics import get_chapter as get_chap03
from chap04_fsa import get_chapter as get_chap04
from chap05_corpfin import get_chapter as get_chap05
from chap06_equities import get_chapter as get_chap06
from chap07_fixedincome import get_chapter as get_chap07
from chap08_derivatives import get_chapter as get_chap08
from chap09_alts import get_chapter as get_chap09
from chap10_portfolio import get_chapter as get_chap10

def main():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target_tex = os.path.join(root_dir, "CFA_Level_1_Comprehensive_Theoretical_Treatise.tex")
    
    print(f"Assembling master treatise to {target_tex}...")
    
    parts = [
        get_preamble_and_intro(),
        get_chap01(),
        get_chap02(),
        get_chap03(),
        get_chap04(),
        get_chap05(),
        get_chap06(),
        get_chap07(),
        get_chap08(),
        get_chap09(),
        get_chap10(),
        r"\end{document}"
    ]
    
    full_content = "\n\n".join(parts)
    
    with open(target_tex, "w", encoding="utf-8") as f:
        f.write(full_content)
        
    print(f"Successfully wrote {len(full_content)} characters to {target_tex}.")

if __name__ == "__main__":
    main()
