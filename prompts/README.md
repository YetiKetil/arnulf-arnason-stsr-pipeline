# Prompts

Hver fil her er en ren-tekst-versjon av en prompt som er brukt i prosjektet.
De er nummerert etter rekkefølgen de dukket opp i den faktiske arbeidsflyten.

| Fil | Mottaker | Funksjon |
|---|---|---|
| `00_innledende_problemformulering.md` | Claude | Etablerte oppgaven (problem_scope) |
| `01_polaritet_strategi_diskusjon.md`  | Claude | Polaritetsbehandling (polarity_handling) |
| `02_M1_M2_M3_modellprogresjon.md`     | Claude | Modellsekvens (model_sequence) |
| `03_individniva_kongruens.md`         | Claude | Nivåskifte (level_shift) |
| `04_bootstrap_aggregering.md`         | Claude | Aggregeringskurve |
| `05_kontrafaktisk_dialog.md`          | Copilot | Den kontrafaktiske demonstrasjonen i diskusjonen |

## Hvordan promptene relaterer seg til pipelinen

Hver prompt er knyttet til ett av de seks epistemiske valgpunktene som er
definert i `orchestrator/checkpoints/checkpoints.yaml`. Når
leder-forsker-agenten kjøres på et nytt datasett, kaller den
`request_human_approval` på det relevante valgpunktet, og kan vise denne
prompten som mal for hva slags innspill det forventer fra mennesket.

For full kontekst — hva som ble svart, hva modellen foreslo, hvilke valg
mennesket gjorde — se den fullstendige chat-loggen i `../chat_logs/`.
