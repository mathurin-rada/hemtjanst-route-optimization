# Simulerad hemtjänstrutt
Python 3.10+. Öppna mappen i VS Code.

```
python model.py
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Data: 15 syntetiska punkter i ett lokalt koordinatsystem (meter), inte geokodade adresser i Bjärred. Start/slut vid (0,0). Tid i minuter från 07:00. Tidigaste/senaste avser besöksstart. Rast 11:30–12:00. Vårdtid och tidsfönster är oförändrade mellan scenarierna. Baseline är CSV-ordningen, inte ett observerat arbetsschema. Restid är fågelvägsavstånd × 1,2 / 200 meter per minut, avrundat uppåt. Ingen verklig routing. Optimeringen testar parvisa byten från 12 startordningar, prioriterar övertid, försening, restid och sluttid i den ordningen. Ingen garanti för globalt optimum. Modellen är förenklad; inga trafikdata, dokumentationstider eller oförutsedda händelser. Rastregeln är konservativ: en hel resa och ett besök flyttas efter rast om besöket annars skulle passera raststart.

## Vidareutveckling

Nästa steg är att använda verkliga cykelvägar och mer realistiska restider genom ett routing-API. Modellen kan även utvecklas för att hantera flera medarbetare och olika typer av arbetspass.

Resultaten gäller endast den simulerade fallstudien.

## Användning av AI

ChatGPT har använts som stöd vid val av metod, kodutveckling och felsökning.
