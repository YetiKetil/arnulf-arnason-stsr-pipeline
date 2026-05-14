# Quarto-analyse-pipeline

Disse Quarto-filene utfører den deterministiske analysen som artikkelens
figurer hviler på. De kan kjøres direkte (uten orkestrator-agenten) for full
replikasjon på Nivå 1.

Anbefalt kjørerekkefølge:

1. `01_alignment.qmd` — innlesning og kontroll av at responser, lookup og
   embeddings er på linje
2. `02_aggregate_models.qmd` — M1/M2/M3-progresjonen på par-nivå (Figur 1)
3. `03_individual_congruence.qmd` — individuell semantisk kongruens (Figur 2)
4. `04_aggregation_curve.qmd` — bootstrap av aggregeringskurven (Figur 3)
5. `05_scale_outcome.qmd` — skala-utfall, semantisk vs. observert

Krav:
- R 4.3+
- Quarto 1.4+
- R-pakker: tidyverse, readxl, corrr, knitr, kableExtra, ggrepel, patchwork

Disse filene er flyttet hit fra `MLQ respondent analysis MAGMA/`. Innholdet er
det samme; bare narrative tekster, plot-etiketter og overskrifter er oversatt
til norsk slik at output-rapportene er på samme språk som artikkelen.
