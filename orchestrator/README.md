# Leder-forsker-agenten

Dette er den orkestrerte agenten som artikkelen viser til. Den binder sammen
embedding-uttrekk, Quarto-pipeline og en sekundær LLM-kritiker, og stopper for
menneskelig godkjenning ved hvert av de seks epistemiske valgpunktene.

## Slik fungerer den

```
                ┌──────────────────────────────────────────────────┐
                │   leder_forsker_agent.py                         │
                │   (Anthropic Claude som orkestrator)             │
                └─────┬────────────┬────────────┬────────────┬─────┘
                      │            │            │            │
              ┌───────▼──┐  ┌──────▼─────┐  ┌───▼───────┐ ┌──▼──────────┐
              │ embedding│  │ run_quarto │  │ critique  │ │ request_hu- │
              │ _tool    │  │ (R/Quarto) │  │ (Gemini)  │ │ man_approval│
              └───┬──────┘  └─────┬──────┘  └─────┬─────┘ └──┬──────────┘
                  │               │               │           │
                  ▼               ▼               ▼           ▼
            OpenAI/Voyage    analysis/*.qmd   sekundær LLM  ████ STOPP ████
                                                              vent på menneske
```

Agentens frihet er begrenset av kriterium *(v)* i spesialnummerets
agent-definisjon: den kan ikke endre arbeidets veivalg på et nytt nivå
(velge polaritetsbehandling, gå fra aggregat til individnivå, godkjenne en
fortolkning) uten først å kalle `request_human_approval` på det relevante
valgpunktet.

## Oppsett

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

export ANTHROPIC_API_KEY=...
export OPENAI_API_KEY=...
export VOYAGE_API_KEY=...
export GEMINI_API_KEY=...   # valgfri — uten denne hopper kritikk-rollen over
```

### MLQ-lookup må bygges lokalt

Repoet inneholder ikke MLQ-spørsmålsteksten (av lisenshensyn, se
`../docs/mlq_licensing.md`). Hvis du har en gyldig MLQ-lisens og vil kjøre
embedding-uttrekk på nytt, bygg en lokal full lookup først:

```bash
python ../scripts/add_mlq_items.py mine_mlq_items.csv
# Produserer ../data/MLQ_lookup_table_full.xlsx
```

Den utfylte lookupen er listet i `.gitignore` og forsvinner ikke ved et uhell
inn i Git.

### Kjør agenten

```bash
python leder_forsker_agent.py \
  --goal "Replikér MLQ-STSR-analysen på vårt datasett" \
  --data ../data/MLQ_lookup_table_full.xlsx \
  --out runs/2026_replikasjon
```

Hvis du ikke har MLQ-lisens, kan du fortsatt kjøre analyse-pipelinen
(`../analysis/*.qmd`) direkte fordi embedding-cosinusene allerede er beregnet
og lagret i `../data/MLQ_semantic_values.xlsx`. Agenten trenger imidlertid
ItemText for å kunne hente nye embeddings.

## Modellversjoner

Som dokumentert i artikkelens appendiks A:

| Rolle | Modell | API-identifikator |
|---|---|---|
| Orkestrator | Claude Sonnet 4.5 | `claude-sonnet-4-5` |
| Embedding-modeller | OpenAI text-embedding-3-large / -3-small, Voyage voyage-3, Apple NL | (se `tools/embedding_tool.py`) |
| Kritisk fagfelle | Gemini 3 Pro | `gemini-3-pro` |
| Teknisk skribent | NotebookLM | (web-grensesnitt, ikke automatisert) |

Disse strengene er definert sentralt i `leder_forsker_agent.py` (linje 47) og
`tools/critic_tool.py` (linje 16), slik at en versjonsoppgradering bare
krever én linje-endring per rolle.

## Hva agenten gjør (eksempel-kjøring)

1. Leser data-fil-banen, identifiserer at dette er et MLQ-datasett
2. Kaller `request_human_approval(checkpoint_id="problem_scope", ...)` for å
   bekrefte at den skal gå videre med STSR-tilnærmingen
3. Etter godkjenning: kaller `compute_embeddings` for OpenAI Large
4. Kaller `request_human_approval(checkpoint_id="polarity_handling", ...)`
5. Etter godkjenning: kaller `run_quarto` på relevante .qmd-filer
6. Kaller `request_human_approval(checkpoint_id="model_sequence", ...)`
7. Etter godkjenning: kjører M1/M2/M3 og produserer figurer
8. Kaller `request_human_approval(checkpoint_id="level_shift", ...)`
9. Etter godkjenning: kjører individnivå- og bootstrap-rapportene
10. Kaller `critique` på fortolkningsutkastet
11. Kaller `request_human_approval(checkpoint_id="interpretation", ...)`
12. Etter godkjenning: ber om verifisering
13. Kaller `request_human_approval(checkpoint_id="verification", ...)`
14. Skriver `agent_summary.md` med full beskrivelse av kjøringen

Hele dialogen logges i `runs/<navn>/agent_log.jsonl`. Mennesket-beslutningene
ved valgpunktene er identifiserbare i loggen og kan revideres ved senere
fagfellevurdering.

## Viktig — dette er en demonstrasjon

Agenten er en *demonstrasjon* av asymmetrisk styring, ikke et fullstendig
produksjonssystem. Den er bevisst minimal i sitt eget initiativ: den
utforsker, kjører kode og sammenstiller, men flytter aldri arbeidets veivalg
uten menneskelig samtykke. Det er denne minimaliteten som artikkelens
argument hviler på.

Implementasjonen vil sannsynligvis kreve mindre justeringer for å fungere
sømløst med nye versjoner av Anthropic-, OpenAI-, Voyage- og Gemini-SDK-ene.
Hovedflyten er likevel stabil: tool definitions → orkestreringsløkke →
stopp-punkter → oppsummering.
