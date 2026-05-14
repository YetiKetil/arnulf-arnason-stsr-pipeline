# Appendiks A — modellversjoner og kjøredatoer

Denne tabellen oppsummerer hvilke modeller, versjoner og perioder som ble
brukt i hver rolle i forskningsprosessen. Den må fylles inn av forfatterne
før artikkelen sendes inn.

## Embedding-modeller (semantisk-verdi-produsent)

| Modell-ID | Provider | Tilgang | Brukt fra | Brukt til |
|---|---|---|---|---|
| text-embedding-3-large | OpenAI | API via Xcode-verktøy | 01.02.2026 | 14.05.2026 |
| text-embedding-3-small | OpenAI | API via Xcode-verktøy |  01.02.2026 | 14.05.2026 |
| voyage-3 | Voyage.ai | API via Xcode-verktøy |  01.02.2026 | 14.05.2026 |
| Apple Natural Language | Apple | Lokalt på macOS | 01.02.2026 | 14.05.2026 |

## Generative LLM-er (de tre andre rollene + kontrafaktisk rolle)

| Rolle | Modell | Eksakt versjon | Tilgangsmåte | Periode |
|---|---|---|---|---|
| Statistisk analytiker | Anthropic Claude Sonnet | Sonnet 4.5 | claude.ai web-grensesnittet | 23. feb – 2. mars 2026 |
| Kritisk fagfelle | Google Gemini | Google Gemini 3 Pro | https://gemini.google.com/| 23. feb – 2. mars 2026 |
| Teknisk skribent | Google NotebookLM | Google NotebookLM (Pro tier) | https://notebooklm.google.com/ | 23. feb – 2. mars 2026 |
| Kontrafaktisk rolle | Microsoft Copilot | Microsoft 365 Copilot (M365 Copilot), basert på GPT‑5 chat‑modell | Copilot Desktop App| 23. feb – 2. mars 2026  |

## Hvorfor dette appendikset er nødvendig

Eksterne fagfeller har bedt eksplisitt om presisering av hvilke LLM-konfigurasjoner
og versjoner som produserte resultatene. For Anthropic Claude er versjonsnummeret
spesielt viktig fordi Sonnet-serien har gjennomgått flere versjoner i 2025–2026,
og atferd, kode-kvalitet og argumentasjon kan variere mellom dem.

For modeller hvor eksakt versjon ikke er tilgjengelig fra brukergrensesnittet
(typisk Copilot, NotebookLM), oppgi modellfamilie og dato — det er tilstrekkelig
for fagfellevurderingens formål.
