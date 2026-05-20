# Data

Datasettet består av 1823 anonymiserte responser på Multifactor Leadership
Questionnaire (MLQ) samlet inn før 2018 i to globale konsern.

## Filer

| Fil | Innhold |
|---|---|
| `MLQ_raw_scores_all_by_source.xlsx` | 1823 respondenter × 47 kolonner (Respondent, Source, 45 anonymiserte spørsmål med ID `Item1`..`Item45`) |
| `MLQ_lookup_table.xlsx` | Mapping mellom intern ID (`ItemScaleID`), anonymisert ID (`ItemNumber`) og delskala (`Construct`) — **uten** ItemText, se lisensnotat under |
| `MLQ_semantic_values.xlsx` | 990 × 6 lang-format med fire embedding-modellers cosinus-likhet mellom alle item-par |

## MLQ-lisens — viktig

Selve MLQ-spørsmålsteksten er copyright Mind Garden, Inc., og kan ikke
distribueres i et offentlig repo. Lookup-tabellen er derfor strippet for
ItemText.

For å kjøre embedding-uttrekk på nytt må du ha en gyldig MLQ-lisens og selv
fylle inn spørsmålsteksten via `scripts/add_mlq_items.py`. Se
`docs/mlq_licensing.md` for fullstendig anvisning.

For analyser som *bare bruker* de forhåndsberegnede embeddingsene (M1/M2/M3,
individnivå-kongruens, aggregeringskurven, skala-utfall) er ingen ny tekst
nødvendig.

## Etikk

Respondentene ble informert om anonymitet og samtykke etter de regler som
gjaldt for forskning på den tiden. Datasettet inneholder ingen personlig
identifiserbar informasjon. Det er tidligere brukt i Arnulf et al. (2014) og
Arnulf et al. (2018) til andre formål.
