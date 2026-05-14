# Notat om oversettelsen til norsk

Tre Quarto-filer er oversatt for å produsere norsk output, fordi de er filene
som direkte produserer figurene i MAGMA-artikkelen:

| Norsk fil | Original fil | Produserer |
|---|---|---|
| `03_individual_congruence.qmd` | `MLQ_step1b_revised.qmd` | Figur 2 (individuell semantisk kongruens) |
| `04_aggregation_curve.qmd` | `MLQ_step4_aggregation_curve.qmd` | Figur 3 (bootstrap-aggregeringskurve) |
| `05_scale_outcome.qmd` | `MLQ_step5_scale_outcome.qmd` | Figur 1 (skala-utfall) |

## Mønster for oversettelse

Følgende elementer er oversatt:

- Tittel og undertittel i YAML-headeren
- Alle overskrifter (## Oversikt, ## Steg 1: ...)
- All narrativ tekst i markdown-blokker
- Alle plot-elementer i `labs(...)`: `title`, `subtitle`, `x`, `y`, `colour`,
  `fill`, `shape`, `caption`
- Alle tabell-overskrifter (`caption = ...` i `kable(...)`)
- Alle kolonneoverskrifter i tabeller
- `cat()`-meldinger til konsoll
- Visningsetiketter for skalaer (`scale_labels`)
- Etiketter for kildegrupper (`source_labels`)

Følgende elementer er bevart på engelsk:

- Variabelnavn i R (`congr_B`, `mean_cos_signed` osv.) — endring ville bryte koden
- Konstrukt-koder i lookup-tabellen (`Idealized_Influence_Attributions` osv.)
  — disse er datafil-identifikatorer, ikke visningstekst
- API-modellnavn (`OpenAIlarge`, `voyage-3` osv.) — disse er teknisk
  identifikatorer hentet fra eksterne tjenester

## Mønster for de gjenværende filene

De resterende filene (step 1, step 1 unsigned, step 2, step 3 attitude
strength, step 3 final, step 3 revised) kan oversettes ved å følge samme
mønster. Det er ikke gjort her fordi de er mellomliggende analyseskritt som
ikke direkte produserer artikkelens figurer.

Hvis du ønsker også disse oversatt, gjenta mønsteret over: les originalen,
bytt all norsk-relevant brukervendt tekst, behold R-kodens identifikatorer.
