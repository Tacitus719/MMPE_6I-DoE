# Metodický návod: DoE analýza v Google Sheets / Exceli

Tento dokument slúži ako podrobný návod pre jednotlivé kroky spracovania DoE (Central Composite Design) pre sústruženie 60CrMoV18-5.

---

### Krok 1: Definícia experimentu a matice (CCD) ✅
- 2-blokový ortogonálny CCD pre 3 faktory ($v_c, f, a_p$) zo štúdie Fountas et al. ($\alpha = \sqrt{8/3} \approx 1{,}633$).
- Kódovanie podľa reálnych stredov a krokov z `Hárok2`:
  - $v_c$: stred $164{,}85$, $\Delta = 23{,}55$
  - $f$: stred $0{,}125$, $\Delta = 0{,}075$
  - $a_p$: stred $1{,}00$, $\Delta = 0{,}50$

### Krok 2: Zber / Príprava dát a pomocné stĺpce ✅
- Matica s 20 meraniami (`Hárok2`, `A1:F21`).
- Pomocné stĺpce pre redukovaný model $F_z$: `G` (`x_f`), `H` (`x_a`), `I` (`x_a^2`), `J` (`x_f · x_a`).

### Krok 3: Výpočet pomocou funkcie LINEST ✅
- Blok `M1:Q5` pre $F_z$: `=LINEST(E2:E21, G2:J21, TRUE, TRUE)` (v LibreOffice Calc s `;` a `Ctrl+Shift+Enter`).
- 100 % zhoda medzi Pythonom (`analyze_doe.py` v `mmpe_venv`), Google Sheets aj LibreOffice Calc.

### Krok 4A: ANOVA tabuľka pre reznú silu ($F_z$) ✅ (v Google Sheets)
- Doplnená v `L7:Q12` (`F = 26,5386`, `p = 1,19E-06`, `Adjusted R² = 0,8432`).
- *Drobnosti na doladenie:* opraviť popis v `L5` na `SSR / SSE`, skontrolovať vzorce v `O10` (`=N10/M10`) a `N11` (`=N9+N10`) a preniesť `L7:Q12` aj do `doe_matrix.ods`.

---

### Krok 4B: LINEST + ANOVA pre drsnosť povrchu ($R_a$) (ULOŽENÉ NA ZAJTRA)
1. **Pomocné stĺpce (`S1:T21`):** `S2` = `=G2` (`x_f`), `T2` = `=G2^2` (`x_f^2`), potiahnuť po riadok 21.
2. **LINEST (`M15:O19`):**
   - Google Sheets: `=LINEST(F2:F21, S2:T21, TRUE, TRUE)`
   - LibreOffice Calc: `=LINEST(F2:F21; S2:T21; 1; 1)` + `Ctrl+Shift+Enter`
   - Kontrolné hodnoty: koeficienty `1,2406` ($x_f^2$), `1,7002` ($x_f$), `1,5613` (Intercept); $R^2 = 0{,}9400$, $s_e = 0{,}4821$, $F = 133{,}07$, $df = 17$, $SSR = 61{,}8476$, $SSE = 3{,}9507$.
3. **ANOVA tabuľka pre $R_a$ (`L21:Q26`):**
   - Riadok 23 (`Model`): `df = 2`, `SS = =M19`, `MS = =N23/M23`, `F = =O23/O24`, `p = =F.DIST.RT(P23, M23, M24)` → `p = 4,14E-11`.
   - Riadok 24 (`Chyba`): `df = =N18` (`17`), `SS = =N19`, `MS = =N24/M24`.
   - Riadok 25 (`Celkovo`): `df = =M23+M24` (`19`), `SS = =N23+N24` (`65,7983`).
   - Riadok 26 (`Adjusted R²`): `=1-(1-M17)*(M25/M24)` → `0,9329`.

---

### Krok 5: Vizualizácia, diagnostika rezíduí a GitHub pre spolužiaka (ULOŽENÉ NA ZAJTRA)
- Grafy v Pythone a tabuľke (hlavné efekty, interakcia $f \times a$, plochy odozvy, diagnostika rezíduí).
- Aktualizovať `README.md`, pridať `.~lock.*` do `.gitignore` a pushnúť čistú verziu na GitHub (`Tacitus719/MMPE_6I-DoE`).
