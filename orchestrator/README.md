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
agent-definisjon: den kan ikke endre arbeidets tilstand på et nytt nivå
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

python leder_forsker_agent.py \
  --goal "Replikér MLQ-STSR-analysen på vårt datasett" \
  --data ../data/MLQ_raw_scores_all_by_source.xlsx \
  --out runs/2026_replikasjon
```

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

## Viktig

Agenten er en *demonstrasjon* av asymmetrisk styring, ikke et produksjonssystem.
Den er bevisst minimal i sitt eget initiativ: den utforsker, kjører kode og
sammenstiller, men flytter aldri arbeidets tilstand uten menneskelig samtykke.
Det er denne minimaliteten som artikkelens argument hviler på.
