# MMPE_6I: Návrh a analýza experimentov (DoE) – Sústruženie ocele 60CrMoV18-5

Tento repozitár obsahuje projekt pre predmet **Matematické modely a plánovanie experimentov (MMPE_6I)** na STU MTF Trnava. Zameriava sa na plánovanie experimentov (DoE) pomocou centrálneho kompozitného plánu (**CCD - Central Composite Design**) pri sústružení konštrukčnej ocele **60CrMoV18-5** čerpanej z vedeckej štúdie:
> **Fountas et al.** (2024). *Turning of 60CrMoV18-5 Steel*. MDPI Metals, 12(11), 772. [DOI / URL](https://www.mdpi.com/2075-1702/12/11/772).

---

## 📂 Štruktúra projektu
- `doe_matrix.ods` / `doe_matrix.csv` – Experimentálna matica (20 behov: 8 faktorových, 6 osových, 6 centrových bodov) obsahujúca namerané hodnoty pre reznú silu $F_z$ a drsnosť povrchu $R_a$ (`Hárok2`).
- `generate_ccd.py` – Skript na generovanie matice CCD pre 3 faktory ($v_c, f, a_p$).
- `analyze_doe.py` – Hlavný skript na kódovanie premenných, výpočet plného kvadratického modelu, ANOVA analýzu a redukciu modelov.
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
* Reálne hodnoty faktorov ($v_c, f, a_p$) boli prepočítané na bezrozmerné kódované premenné $x \in [-\alpha, +\alpha]$ (kde $\alpha = 1.682$ pre 3 faktory v CCD), čím sa zabezpečila rovnaká váha a ortogonalita v modeli.

### 2. Rezná sila ($F_z$) – Redukovaný model
* **Presnosť modelu:** $R^2 = 0,876$ (Adjusted $R^2 = 0,843$, $p = 1,19 \times 10^{-6}$).
* **Významné vplyvy (ANOVA):**
  * Hĺbka rezu ($a$) a jej kvadratický člen ($a^2$) majú dominantný nelineárny vplyv na reznú silu ($p < 0,005$).
  * Interakcia medzi posuvom a hĺbkou rezu ($f:a$) je štatisticky významná ($p = 0,046$).
  * Rezná rýchlosť ($v_c$) v skúmanom intervale nevykazuje štatisticky významný vplyv na silu $F_z$ ($p > 0,05$).

### 3. Drsnosť povrchu ($R_a$) – Redukovaný model
* **Presnosť modelu:** $R^2 = 0,940$ (Adjusted $R^2 = 0,933$, $p = 4,14 \times 10^{-11}$).
* **Významné vplyvy (ANOVA):**
  * Posuv ($f$) a jeho kvadratický člen ($f^2$) riadia drsnosť povrchu s vysokou presnosťom ($p < 0,001$).
  * Fyzikálne to presne zodpovedá teórii obrábania, kde geometrický vplyv posuvu na drsnosť výrazne prevažuje nad ostatnými parametrami.

---

## 🚀 Inštalácia a spolupráca s kolegom

1. **Klonovanie repozitára:**
   ```bash
   git clone https://github.com/Tacitus719/MMPE_6I-DoE.git
   cd MMPE_6I-DoE/MMPE_6I/DoE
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
