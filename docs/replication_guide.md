# Replikasjons-veiledning

## To replikasjonsnivåer

**Nivå 1 — empirisk replikasjon.** Mål: reprodusere artikkelens tall og
figurer. Krever R og Quarto, ingen LLM-er. Kjør Quarto-filene i `analysis/`
i nummerert rekkefølge.

**Nivå 2 — agent-replikasjon.** Mål: verifisere at den asymmetriske styringen
fungerer i praksis. Krever Python-miljø + API-nøkler. Kjør orkestrator-agenten
i `orchestrator/`. Du vil bli stoppet ved seks valgpunkter og må selv ta
beslutningene som forfatterne tok.

## Hvordan vurdere om asymmetrien er reell

Sammenlign agentens egne forslag (oppsummert ved hvert stopp-punkt) med dine
egne beslutninger. Hvis agentens forslag konsekvent er det du selv ville valgt,
har den asymmetriske styringen kanskje mindre å si enn artikkelen påstår — da
er det interessant å reflektere over hvorfor. Hvis agentens forslag ofte
divergerer fra dine valg, er asymmetrien reell, og artikkelens argument styrkes
ved replikasjon.

Begge utfall er informative.
