# MLQ — om lisens og om hvordan kjøre pipelinen

## Hva er MLQ?

Multifactor Leadership Questionnaire (MLQ) er et velkjent ledelses-spørreskjema
med 45 elementer som måler transformasjonsledelse, transaksjonsledelse, passiv
ledelse og tre utfallsskalaer. Det er utviklet av Bruce Avolio, Bernard Bass og
Dong Jung (1995), og er kommersielt lisensiert av **Mind Garden, Inc.**

## Hvorfor inneholder repoet ikke spørsmålsteksten?

Spørsmålsteksten i MLQ er opphavsrettsbeskyttet og lisensiert. Forskere som
bruker MLQ har vanligvis tilgang til spørsmålsteksten gjennom en
forskningslisens fra Mind Garden, men denne lisensen tillater normalt
*ikke* republisering av teksten i åpne kodearkiv eller publikasjoner uten
eksplisitt tillatelse.

For å holde repoet i samsvar med lisensbetingelsene har vi derfor strippet
ItemText-kolonnen fra `data/MLQ_lookup_table.xlsx`. Den offentlige lookup-
tabellen inneholder kun:

| Kolonne | Innhold |
|---|---|
| `ItemScaleID` | Original-ID brukt i datafilen (f.eks. `IdInflAttrib1`) |
| `ItemNumber` | Anonymisert ID brukt i embedding-filene (`Item1` til `Item45`) |
| `Construct` | Hvilken delskala spørsmålet tilhører |

Den anonymiserte responsdataen, embeddings (cosinus-likheter for alle 990 par)
og hele R-pipelinen ligger derimot åpent — fordi det ikke utgjør MLQ-tekstens
opphavsrettsbeskyttede innhold.

## Hvordan kjøre pipelinen med dine egne MLQ-spørsmål

Hvis du har en gyldig MLQ-lisens og vil kjøre embedding-uttrekk på nytt:

1. Skaff de 45 spørsmålstekstene fra ditt lisensierte MLQ-eksemplar.

2. Lag en CSV-fil (f.eks. `mine_mlq_items.csv`) med to kolonner:

   ```
   ItemNumber,ItemText
   Item1,<spørsmålstekst for Item 1>
   Item2,<spørsmålstekst for Item 2>
   ...
   Item45,<spørsmålstekst for Item 45>
   ```

3. Kjør:

   ```
   python scripts/add_mlq_items.py mine_mlq_items.csv
   ```

   Dette produserer `data/MLQ_lookup_table_full.xlsx` med ItemText fylt inn.
   Den filen er allerede listet i `.gitignore`, slik at du ikke kan commitea
   den ved et uhell.

4. Pipelinen i `analysis/` og `orchestrator/` bruker `MLQ_lookup_table_full.xlsx`
   automatisk hvis den finnes, og faller tilbake til den strippede versjonen
   hvis ikke. Embedding-API-kallene trenger ItemText for å fungere.

## Hvis du ikke har MLQ-lisens

Du kan likevel reprodusere de fleste analysene som artikkelen viser, fordi
embedding-cosinusene allerede er forhåndsberegnet og lagret i
`data/MLQ_semantic_values.xlsx`. Det vil si: trinnene som tar utgangspunkt i
cosinusene (M1/M2/M3-modellene, individnivå-kongruens, aggregeringskurven,
skala-utfall-tabellen) kan kjøres slik de står.

Det du ikke kan gjøre uten lisens, er å hente nye embeddings fra OpenAI eller
Voyage med oppdaterte modellversjoner. Det krever ItemText.

## Anskaffelse av lisens

Mind Garden tilbyr lisenser via [mindgarden.com](https://www.mindgarden.com/).
Akademiske rabatter finnes. Ta kontakt med dem direkte for vilkår.

## Etiske og juridiske spørsmål

Hvis du er usikker på om din planlagte bruk er innenfor lisensvilkårene,
ta kontakt med Mind Garden direkte før du går videre. Forfatterne av denne
artikkelen kan ikke gi juridisk rådgivning om bruk av tredjeparts-instrumenter.
