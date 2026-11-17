# 1. Fix sec05_corpfin.py
with open("compendium_sections/sec05_corpfin.py", "r") as f:
    text = f.read()
old_cf = r"""    \begin{align*}
        \text{\textbf{Operating Cycle}} &= \text{Days Inventory Outstanding (DIO)} + \text{Days Sales Outstanding (DSO)} \\[3pt]
        \text{\textbf{Cash Conversion Cycle (CCC)}} &= \text{Operating Cycle} - \text{Days Payables Outstanding (DPO)} = \text{DIO} + \text{DSO} - \text{DPO}
    \end{align*}"""
new_cf = r"""    \begin{align*}
        \text{\textbf{Operating Cycle}} &= \text{DIO} + \text{DSO} \\[3pt]
        \text{\textbf{Cash Conversion Cycle (CCC)}} &= \text{Operating Cycle} - \text{DPO} = \text{DIO} + \text{DSO} - \text{DPO}
    \end{align*}"""
text = text.replace(old_cf, new_cf)
with open("compendium_sections/sec05_corpfin.py", "w") as f:
    f.write(text)

# 2. Fix sec06_equities.py
with open("compendium_sections/sec06_equities.py", "r") as f:
    text = f.read()
old_eq = r"""\begin{align*}
    \text{\textbf{Gordon Growth Model (GGM):}} \quad V_0 &= \frac{D_0 (1 + g)}{r - g} = \frac{D_1}{r - g}, \qquad \text{where } g = b \times \text{ROE} = (1 - \text{Payout Ratio}) \times \text{ROE} \\[4pt]
    \text{\textbf{Two-Stage DDM:}} \quad V_0 &= \sum_{t=1}^n \frac{D_t}{(1 + r)^t} + \frac{P_n}{(1 + r)^n}, \qquad \text{where } P_n = \frac{D_{n+1}}{r - g_L} \\[4pt]
    \text{\textbf{Enterprise Value (EV):}} \quad \text{EV} &= \text{Market Cap} + \text{Market Debt} + \text{Preferred Stock} + \text{Minority Interest} - \text{Cash}
\end{align*}"""
new_eq = r"""\begin{align*}
    \text{\textbf{Gordon Growth Model (GGM):}} \quad V_0 &= \frac{D_0 (1 + g)}{r - g} = \frac{D_1}{r - g} \\[4pt]
    \text{\textbf{Sustainable Growth Rate:}} \quad g &= b \times \text{ROE} = (1 - \text{Payout Ratio}) \times \text{ROE} \\[4pt]
    \text{\textbf{Two-Stage DDM:}} \quad V_0 &= \sum_{t=1}^n \frac{D_t}{(1 + r)^t} + \frac{P_n}{(1 + r)^n}, \quad P_n = \frac{D_{n+1}}{r - g_L} \\[4pt]
    \text{\textbf{Enterprise Value (EV):}} \quad \text{EV} &= \text{Market Cap} + \text{Debt} + \text{Pref} + \text{Minority Int} - \text{Cash}
\end{align*}"""
text = text.replace(old_eq, new_eq)
with open("compendium_sections/sec06_equities.py", "w") as f:
    f.write(text)

# 3. Fix sec07_fixedincome.py
with open("compendium_sections/sec07_fixedincome.py", "r") as f:
    text = f.read()
old_fi = r"""\begin{align*}
    \text{\textbf{Modified Duration:}} \quad \text{ModDur} &= \frac{\text{MacDur}}{1 + \frac{y}{m}} \approx \frac{PV_- - PV_+}{2 \times PV_0 \times \Delta y} \\[4pt]
    \text{\textbf{Effective Duration:}} \quad \text{EffDur} &= \frac{PV_- - PV_+}{2 \times PV_0 \times \Delta\text{Curve}} \quad \text{(Mandatory for bonds with embedded options)} \\[4pt]
    \text{\textbf{Money Duration:}} \quad \text{MoneyDur} &= \text{ModDur} \times PV_{\text{Full}}, \qquad \text{\textbf{PVBP (DV01):}} \quad \text{PVBP} = \frac{PV_- - PV_+}{2} \approx \text{MoneyDur} \times 0.0001 \\[4pt]
    \text{\textbf{Total Price Change:}} \quad \%\Delta PV &\approx \underbrace{-\text{ModDur} \times \Delta y}_{\text{Linear Duration Effect}} + \underbrace{\frac{1}{2} \text{Convexity} \times (\Delta y)^2}_{\text{Convexity Curvature Correction}}
\end{align*}"""
new_fi = r"""\begin{align*}
    \text{\textbf{Modified Duration:}} \quad \text{ModDur} &= \frac{\text{MacDur}}{1 + \frac{y}{m}} \approx \frac{PV_- - PV_+}{2 \times PV_0 \times \Delta y} \\[4pt]
    \text{\textbf{Effective Duration:}} \quad \text{EffDur} &= \frac{PV_- - PV_+}{2 \times PV_0 \times \Delta\text{Curve}} \quad \text{\footnotesize (Bonds with embedded options)} \\[4pt]
    \text{\textbf{Money Duration:}} \quad \text{MoneyDur} &= \text{ModDur} \times PV_{\text{Full}} \\[4pt]
    \text{\textbf{PVBP (DV01):}} \quad \text{PVBP} &= \frac{PV_- - PV_+}{2} \approx \text{MoneyDur} \times 0.0001 \\[4pt]
    \text{\textbf{Total Price Change:}} \quad \%\Delta PV &\approx -\text{ModDur} \times \Delta y + \frac{1}{2} \text{Convexity} \times (\Delta y)^2
\end{align*}"""
text = text.replace(old_fi, new_fi)
with open("compendium_sections/sec07_fixedincome.py", "w") as f:
    f.write(text)

# 4. Fix sec10_portfolio.py
with open("compendium_sections/sec10_portfolio.py", "r") as f:
    text = f.read()
old_port = r"""\begin{align*}
    \text{\textbf{Portfolio Variance:}} \quad \sigma_p^2 &= w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \text{Cov}_{1,2} = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \rho_{1,2} \sigma_1 \sigma_2 \\[4pt]
    \text{\textbf{Capital Allocation Line (CAL):}} \quad E(R_c) &= R_f + \left[\frac{E(R_p) - R_f}{\sigma_p}\right] \sigma_c, \qquad \text{where slope is the \textbf{Sharpe Ratio}} \\[4pt]
    \text{\textbf{Capital Market Line (CML):}} \quad E(R_p) &= R_f + \left[\frac{E(R_m) - R_f}{\sigma_m}\right] \sigma_p \quad \text{(Only for \textbf{Efficient Portfolios}; total risk $\sigma_p$ on x-axis)}
\end{align*}"""
new_port = r"""\begin{align*}
    \text{\textbf{Portfolio Variance:}} \quad \sigma_p^2 &= w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \text{Cov}_{1,2} = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \rho_{1,2} \sigma_1 \sigma_2 \\[4pt]
    \text{\textbf{Capital Allocation Line:}} \quad E(R_c) &= R_f + \left[\frac{E(R_p) - R_f}{\sigma_p}\right] \sigma_c \quad \text{\footnotesize (Slope is the Sharpe Ratio)} \\[4pt]
    \text{\textbf{Capital Market Line:}} \quad E(R_p) &= R_f + \left[\frac{E(R_m) - R_f}{\sigma_m}\right] \sigma_p \quad \text{\footnotesize (Efficient portfolios only)}
\end{align*}"""
text = text.replace(old_port, new_port)
with open("compendium_sections/sec10_portfolio.py", "w") as f:
    f.write(text)

print("Replacement script finished.")
