# MMPE_6I: Návrh a analýza experimentov (DoE) – Sústruženie ocele 60CrMoV18-5

Tento repozitár obsahuje projekt pre predmet **Matematické modely a plánovanie experimentov (MMPE_6I)** na STU MTF Trnava. Zameriava sa na plánovanie experimentov (DoE) pomocou centrálneho kompozitného plánu (**CCD - Central Composite Design**) pri sústružení konštrukčnej ocele **60CrMoV18-5** čerpanej z vedeckej štúdie:
> **Fountas et al.** (2024). *Turning of 60CrMoV18-5 Steel*. MDPI Metals, 12(11), 772. [DOI / URL](https://www.mdpi.com/2075-1702/12/11/772).

---

## 📂 Štruktúra projektu
- `doe_matrix.ods` / `doe_matrix.csv` – Experimentálna matica (20 behov: 8 faktorových, 6 osových, 6 centrových bodov) obsahujúca namerané hodnoty pre reznú silu $F_z$ a drsnosť povrchu $R_a$ (`Hárok2`).
- `generate_ccd.py` – Skript na generovanie matice CCD pre 3 faktory ($v_c, f, a_p$).
- `analyze_doe.py` – Hlavný skript na kódovanie premenných, výpočet plného kvadratického modelu, ANOVA analýzu ($F_z$ aj $R_a$) a redukciu modelov.
- `analyze_doe_results.log` – Uložený kompletný výstup z posledného behu `analyze_doe.py`.
- `README_DoE.md` – Metodický návod a aktuálny postup spracovania v Google Sheets / LibreOffice Calc.
- `requirements.txt` – Zoznam knižníc a závislostí Python prostredia.

---

## 📦 Vysvetlenie `requirements.txt`
Súbor `requirements.txt` definuje všetky potrebné knižnice v Pythone na spustenie štatistickej analýzy:
* `pandas` – Spracovanie tabuľkových údajov a matíc experimentu.
* `numpy` – Numerické výpočty a manipulácia s polami.
* `scipy` – Vedecké a štatistické výpočty.
* `statsmodels` – Tvorba lineárnych a OLS regresných modelov (`smf.ols`) a ANOVA tabuliek (`anova_lm`).
* `odfpy` – Podpora pre čítanie a zápis formátu OpenDocument Spreadsheet (`.ods`).
* `formulaic` – Vyhodnocovanie štatistických vzorcov pre `statsmodels`.

---

## 📊 Dosiahnuté výsledky (Zhrnutie pre obhajobu)

### 1. Kódovanie premenných
* Reálne hodnoty faktorov ($v_c, f, a_p$) boli prepočítané na bezrozmerné kódované premenné podľa reálnych stredov a krokov z experimentu Fountas et al. (2-blokový ortogonálny CCD, $\alpha = \sqrt{8/3} \approx 1{,}633$):
  * $v_c$: stred $164{,}85\text{ m/min}$, $\Delta = 23{,}55\text{ m/min}$
  * $f$: stred $0{,}125\text{ mm/rev}$, $\Delta = 0{,}075\text{ mm/rev}$
  * $a_p$: stred $1{,}00\text{ mm}$, $\Delta = 0{,}50\text{ mm}$

### 2. Rezná sila ($F_z$) – Redukovaný model
* **Kódovaná rovnica:** $F_z = 268{,}07 + 82{,}91\,x_f + 64{,}99\,x_a - 48{,}95\,x_a^2 + 32{,}13\,x_f x_a$
* **Presnosť modelu:** $R^2 = 0,876$ (Adjusted $R^2 = 0,843$, $F = 26{,}54$, $p = 1,19 \times 10^{-6}$).
* **Významné vplyvy (ANOVA):**
  * Posuv ($f$) a hĺbka rezu ($a$) spolu s jej kvadratickým členom ($a^2$) majú dominantný vplyv na reznú silu ($p < 0,005$).
  * Interakcia medzi posuvom a hĺbkou rezu ($f:a$) je štatisticky významná ($p = 0,046$).
  * Rezná rýchlosť ($v_c$) v skúmanom intervale nevykazuje štatisticky významný vplyv na silu $F_z$ ($p > 0,05$).

### 3. Drsnosť povrchu ($R_a$) – Redukovaný model
* **Kódovaná rovnica:** $R_a = 1{,}56 + 1{,}70\,x_f + 1{,}24\,x_f^2$
* **Presnosť modelu:** $R^2 = 0,940$ (Adjusted $R^2 = 0,933$, $F = 133{,}1$, $p = 4,14 \times 10^{-11}$).
* **Významné vplyvy (ANOVA):**
  * Posuv ($f$) a jeho kvadratický člen ($f^2$) riadia drsnosť povrchu s vysokou presnosťom ($p < 0,001$).
  * Fyzikálne to presne zodpovedá teórii obrábania, kde geometrický vplyv posuvu na drsnosť výrazne prevažuje nad ostatnými parametrami.

---

## 🚀 Inštalácia a spolupráca s kolegom

1. **Klonovanie repozitára:**
   ```bash
   git clone https://github.com/Tacitus719/MMPE_6I-DoE.git
   cd MMPE_6I-DoE
   ```

2. **Vytvorenie a aktivácia virtuálneho prostredia:**
   ```bash
   python3 -m venv mmpe_venv
   source mmpe_venv/bin/activate
   ```

3. **Inštalácia závislostí:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Spustenie analýzy:**
   ```bash
   python3 analyze_doe.py
   ```
