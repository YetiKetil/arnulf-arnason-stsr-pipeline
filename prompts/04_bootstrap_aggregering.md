# Bootstrap-aggregering — fra individ til gruppe

**Mottaker:** Statistisk analytiker (Anthropic Claude, claude.ai)
**Dato (omtrent):** 2.–3. mars 2026
**Initiert av:** Jan Ketil Arnulf

## Prompt (kort versjon)

> For the initial analysis, I simply want to start computing the
> aggregation curve — drawing random subsamples of increasing size and
> computing the aggregate cosine-to-correlation r for each subsample. Do
> this for the full sample and separately by source group. 80 replications
> per sample size. Plot the curves.

## Funksjon i pipelinen

Bootstrap-prosedyren er det analytiske grepet som binder de tre nivåene
sammen (skala, individ, aggregat). Den viser visuelt hvordan et svakt
individsignal forsterkes til et sterkt aggregert signal. Mennesket
spesifiserte antall replikasjoner, intervall av N, og at gruppene skulle
plottes separat — alt veivalg som ble forbeholdt menneskelig vurdering.
