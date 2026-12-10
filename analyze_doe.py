"""
Analýza plánu experimentu (DoE - Central Composite Design) pre sústruženie 60CrMoV18-5 (Fountas et al.)
Predmet: MMPE_6I
Autor: Bc. Marek Loj (STU MTF) mailto: xloj@stuba.sk
Popis: Tento skript demonštruje:
  1. Načítanie nameraných údajov (vstupné parametre v_c, f, a_p a odozvy F_z, R_a).
  2. Kódovanie premenných do bezrozmerného intervalu [-alpha, +alpha] (kde alpha = sqrt(8/3) ≈ 1.633 pre 2-blokový CCD).
  3. Výpočet plného kvadratického regresného modelu (OLS).
  4. ANOVA (Analýzu rozptylu) na určenie štatisticky významných vplyvov.
  5. Redukciu modelu (spätnú elimináciu nevýznamných členov).
"""

import pandas as pd
import numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

def main():
    print("=== 1. Načítanie údajov z matice experimentu (Hárok2) == \n")
    import os
    path = 'doe_matrix.ods' if os.path.exists('doe_matrix.ods') else 'MMPE_6I/DoE/doe_matrix.ods'
    df = pd.read_excel(path, sheet_name='Hárok2', engine='odf', usecols='A:F', nrows=20)
    
    # Premenujeme stĺpce pre jednoduchšiu prácu v skripte a vzorcoch
    # Stĺpce v Hárok2: No., Vc (m/min), f (mm/rev), a (mm), Fz (N), Ra (μm)
    df.columns = ['Run', 'Vc', 'f', 'a', 'Fz', 'Ra']
    print(df.head())
    print(f"\nCelkový počet meraní (behov): {len(df)}\n")

    print("=== 2. Kódovanie premenných (Coded Variables) ===")
    # Stredové hodnoty (Center) a kroky (Delta) z reálneho plánu CCD (Fountas et al., 3 faktory):
    # v_c: stred = 164.85, krok delta = 23.55 (faktorové -1/+1 = 141.3 / 188.4; osové = 126.4 / 203.3)
    # f:   stred = 0.125,  krok delta = 0.075 (faktorové -1/+1 = 0.050 / 0.200; osové = 0.025 / 0.250)
    # a_p: stred = 1.000,  krok delta = 0.500 (faktorové -1/+1 = 0.50  / 1.50;  osové = 0.18  / 1.82)
    # 2-blokový ortogonálny CCD: axiálna vzdialenosť alpha = sqrt(8/3) ≈ 1.633
    
    vc_0, delta_vc = 164.85, 23.55
    f_0, delta_f = 0.125, 0.075
    a_0, delta_a = 1.000, 0.500
    
    df['x_vc'] = (df['Vc'] - vc_0) / delta_vc
    df['x_f']  = (df['f'] - f_0) / delta_f
    df['x_a']  = (df['a'] - a_0) / delta_a
    
    print("Ukážka kódovaných premenných (x_vc, x_f, x_a):")
    print(df[['Run', 'Vc', 'x_vc', 'f', 'x_f', 'a', 'x_a']].to_string(index=False))
    print("\n")

    print("=== 3. Plný kvadratický model a ANOVA pre reznú silu (Fz) ===")
    # Použijeme explicitný vzorec s kódovanými premennými:
    formula_Fz = 'Fz ~ x_vc + x_f + x_a + I(x_vc**2) + I(x_f**2) + I(x_a**2) + x_vc:x_f + x_vc:x_a + x_f:x_a'
    fit_Fz_full = smf.ols(formula_Fz, data=df).fit()
    
    print("ANOVA tabuľka pre Fz (Plný model):")
    print(anova_lm(fit_Fz_full, typ=2))
    
    print("\n=== 4. Redukovaný model pre Fz (po odstránení p > 0.05) ===")
    # Podľa ANOVA sú pre Fz významné x_f, x_a, I(x_a**2) a interakcia x_f:x_a
    formula_Fz_red = 'Fz ~ x_f + x_a + I(x_a**2) + x_f:x_a'
    fit_Fz_red = smf.ols(formula_Fz_red, data=df).fit()
    print(fit_Fz_red.summary())

    print("\n=== 5. Plný kvadratický model a ANOVA pre drsnosť povrchu (Ra) ===")
    formula_Ra = 'Ra ~ x_vc + x_f + x_a + I(x_vc**2) + I(x_f**2) + I(x_a**2) + x_vc:x_f + x_vc:x_a + x_f:x_a'
    fit_Ra_full = smf.ols(formula_Ra, data=df).fit()
    print("ANOVA tabuľka pre Ra (Plný model):")
    print(anova_lm(fit_Ra_full, typ=2))

    print("\n=== 6. Redukovaný model pre drsnosť Ra ===")
    # Pre Ra sú podľa ANOVA významné x_f a I(x_f**2)
    formula_Ra_red = 'Ra ~ x_f + I(x_f**2)'
    fit_Ra_red = smf.ols(formula_Ra_red, data=df).fit()
    print(fit_Ra_red.summary())

if __name__ == '__main__':
    main()
