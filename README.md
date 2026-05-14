# arnulf-arnason-stsr-pipeline

Replikasjons-arkiv for:

> Arnulf, J. K. og Arnason, T. (2026). *Å stå på skuldrene til dverger:
> Forskning på ledelse i et team av kunstig intelligente forskere.*
> MAGMA, 03/2026.

Arkivet inneholder data, kode, prompts, chat-logger og en orkestrerende
*leder-forsker-agent*. Formålet er todelt: (1) å gjøre den empiriske
analysen reproduserbar for andre forskerteam, og (2) å gjøre artikkelens
prinsipp om *asymmetrisk styring av det epistemiske valget* konkret
etterprøvbart i kjørbar form.

## Innhold

| Mappe | Innhold |
|---|---|
| `data/` | MLQ-datasett (1823 anonymiserte responser), lookup-tabell, semantiske verdier |
| `analysis/` | Quarto-rapporter på norsk som produserer artikkelens figurer |
| `prompts/` | De viktigste promptene brukt i hver rolle, som klartekst |
| `orchestrator/` | Leder-forsker-agenten — Python, Anthropic SDK med tool use |
| `chat_logs/` | Fullstendige originale chat-økter (Claude og Copilot) |
| `revision_history/` | Steg-for-steg-logg fra revisjonen etter fagfellevurdering |
| `docs/` | Appendiks A (modellversjoner), replikasjons-veiledning |

## To replikasjonsnivåer

### Nivå 1 — empirisk replikasjon

Reproduser artikkelens tall og figurer deterministisk, uten LLM-er i sløyfen.

```bash
cd analysis
quarto render 03_individual_congruence.qmd
quarto render 04_aggregation_curve.qmd
quarto render 05_scale_outcome.qmd
```

Krever: R 4.3+, Quarto 1.4+, R-pakker (`tidyverse`, `readxl`, `corrr`,
`knitr`, `kableExtra`, `ggrepel`, `patchwork`).

### Nivå 2 — agent-replikasjon

Verifiser at den asymmetriske styringen fungerer i praksis. Agenten gjør
embedding-uttrekk, kjører Quarto-rapportene, samler kritikk fra en sekundær
LLM, og stopper ved hvert av de seks epistemiske valgpunktene for
menneskelig godkjenning.

```bash
cd orchestrator
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...
export OPENAI_API_KEY=...
export VOYAGE_API_KEY=...
export GEMINI_API_KEY=...   # valgfri

python leder_forsker_agent.py \
  --goal "Replikér MLQ-STSR-analysen på vårt datasett" \
  --data ../data/MLQ_raw_scores_all_by_source.xlsx \
  --out runs/2026_replikasjon
```

Se `orchestrator/README.md` for arkitektur og oppsett.

## Lisens

- Kode: MIT (se `LICENSE`)
- Data: CC BY 4.0 (se `LICENSE-DATA`)

## Sitering

Se `CITATION.cff` eller sit slik:

> Arnulf, J. K. og Arnason, T. (2026). Å stå på skuldrene til dverger.
> *MAGMA*, 03/2026. Repository: https://github.com/YetiKetil/arnulf-arnason-stsr-pipeline

## Kontakt

Jan Ketil Arnulf — jan.k.arnulf@bi.no — BI Norwegian Business School
