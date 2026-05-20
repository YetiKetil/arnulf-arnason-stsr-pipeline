# Quarto-analyse-pipeline

Disse Quarto-filene utfører den deterministiske analysen som artikkelens
figurer hviler på. Filene er på engelsk og bygger på den opprinnelige
analysen som ble utviklet under arbeidet med artikkelen.

## Kjørerekkefølge

Åpne `analysis/`-mappen som arbeidsmappe i RStudio og kjør filene i denne
rekkefølgen:

1. `01_individual_congruence.qmd` — beregner individnivå-kongruens for hver
   av de 1823 respondentene (Op B og Op A). Lagrer
   `MLQ_congruence_STSR.csv` som brukes av filer nedstrøms.
   *Produserer Figur 2 i artikkelen.*

2. `02_aggregate_models.qmd` — kjører M1/M2/M3-progresjonen både på det
   37-spørsmåls positive manifoldet (uten fortegnskorreksjon) og på alle 45
   spørsmål med teoretisk fortegnskorreksjon. Det er den siste analysen som
   produserer tallene 0,30 / 0,73 / ~0,73 / 0,92 referert i artikkelens
   resultatdel.

3. `03_aggregation_curve.qmd` — bootstrap av aggregeringskurven, både samlet
   og per kildegruppe.
   *Produserer Figur 3 i artikkelen.*

4. `04_scale_outcome.qmd` — semantisk prediksjon av skala-utfall-
   sammenhenger.
   *Produserer Figur 1 i artikkelen.*

## Avhengigheter

- R 4.3+
- Quarto 1.4+
- R-pakker: tidyverse, readxl, corrr, knitr, kableExtra, ggrepel, patchwork, broom

Installer mangler med `install.packages(c("tidyverse", "readxl", ...))`.

## Datafiler

Filene leser fra `../data/`. Hvis datafilene mangler, se `../data/README.md`
og `../docs/mlq_licensing.md`.

## Språk

Filene er på engelsk. Artikkelens figurer på norsk lages ved å lokalt endre
plot-etikettene før rendering. Vi har valgt engelsk her av hensyn til
internasjonale brukere som kloner repoet for replikasjon.
