  Ako si prejdeme projekt krok za krokom od začiatku:

   1. Krok 1: Definícia experimentu a matice (CCD)
      - Vysvetlíme si, prečo sa zvolil CCD (faktorové body + hviezdičkové/osové body + centrové body).
      - Ukážeme si kódovanie premenných (-α, -1, 0, +1, +α).
   2. Krok 2: Zber / Príprava dát a deskriptívna štatistika
      - Vytvoríme si tabuľku (v Pythone alebo Google Sheets / Exceli) so všetkými 20 meraniami (v_c, f, aₚ → F_z, Rₐ).
   3. Krok 3: Výpočet efektov a ANOVA (Analýza rozptylu)
      - Zistíme, ktoré faktory a interakcie sú štatisticky významné ($p < 0,05$).
      - Porovnáme vplyv posuvu na Rₐ vs. vplyv hĺbky rezu na F_z.
   4. Krok 4: Regresné modely a validácia
      - Zostavíme druhostupňové (kvadratické) rovnice pre Rₐ a F_z.
      - Overíme kvalitu modelu (R², adjustované R²) a rezíduá.
   5. Krok 5: Vizualizácia a závery
      - Vygenerujeme povrchové grafy (Response Surface 3D / kontúrové grafy) v Pythone alebo tabuľkovom procesore.

