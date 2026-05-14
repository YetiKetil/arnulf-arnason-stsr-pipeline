# Data

Datasettet består av 1823 anonymiserte MLQ-responser samlet inn før 2018 i to
globale konsern. Lookup-tabell og semantiske verdier ligger her:

- `MLQ_raw_scores_all_by_source.xlsx` — 1823 × 47 (Respondent, Source, 45 items)
- `MLQ_lookup_table.xlsx` — kobling mellom ItemScaleID, ItemNumber, ItemText, Construct
- `MLQ_semantic_values.xlsx` — 990 × 6 lang-format med fire embedding-modellers cosinus

NB: Filene legges inn ved første publisering av repo. For nå refererer
orchestrator/leder_forsker_agent.py til de eksisterende lokale filene i
`MLQ respondent analysis MAGMA/`.

Etiske forhold: Respondentene ble informert om anonymitet og samtykke etter
de regler som gjaldt for forskning på den tiden. All informasjon er
anonymisert. Datasettet er tidligere brukt i Arnulf et al. (2014) og Arnulf
et al. (2018) til andre formål.
