# Simulerad hemtjänstrutt
Python 3.10+. Öppna mappen i VS Code.

```
python model.py
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Data: 15 syntetiska punkter i ett lokalt koordinatsystem (meter), inte geokodade adresser i Bjärred. Start/slut vid (0,0). Tid i minuter från 07:00. Tidigaste/senaste avser besöksstart. Rast 11:30–12:00. Vårdtid och tidsfönster är oförändrade mellan scenarierna. Baseline är CSV-ordningen, inte ett observerat arbetsschema. Restid är fågelvägsavstånd × 1,2 / 200 meter per minut, avrundat uppåt. Ingen verklig routing. Optimeringen testar parvisa byten från 12 startordningar, prioriterar övertid, försening, restid och sluttid i den ordningen. Ingen garanti för globalt optimum. Modellen är förenklad; inga trafikdata, dokumentationstider eller oförutsedda händelser. Rastregeln är konservativ: en hel resa och ett besök flyttas efter rast om besöket annars skulle passera raststart.

## Nästa steg
Verifiera kursens AI-regler innan användning i inlämning. Förstå och testa modellen, ersätt uppskattade restider med verifierad cykelmatris om möjligt, dokumentera antaganden och egen arbetsinsats. Resultaten gäller enbart simuleringen.
