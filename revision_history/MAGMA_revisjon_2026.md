# Revisjonshistorikk — MAGMA 03/2026

Denne loggen dokumenterer arbeidet med å revidere artikkelen etter
fagfellevurdering, gjennomført i en Claude Cowork-sesjon i mai 2026.
Loggen er en del av artikkelens transparens-strategi.

## Utgangspunkt

Tre fagfellevurderinger forelå:

- **Fagfelle 1 (ekstern):** Anbefalte publisering med større endringer (C).
  Hovedinnvendingene gjaldt evidensgrunnlaget for Q2-delen, presisering av
  hva «agent» betyr, skillet mellom embedding-modeller og generative LLM-er,
  og behovet for mekanisme-nivå-refleksjon over feilene i arbeidsflyten.
- **Fagfelle 2 (ekstern, engelsk):** Anbefalte publisering med større
  endringer (C). Hovedinnvendinger om strukturen i innledning og teori
  (STSR sandwich-et inn mellom ikke-teoretiske blokker), behovet for å
  posisjonere artikkelen klart i forhold til survey-forskning, og bedre
  beskrivelse av hvordan KI-agentene faktisk var satt opp.
- **Intern redaksjonell vurdering:** Anbefalte aksepter med mindre
  revisjoner (B). Foreslo å styrke forankringen til human–KI-teamlitteraturen
  rundt «epistemiske valg».

## Strategisk grunnvalg

Det avgjørende valget var å omramme artikkelens hovedpåstand fra
«vi har et team av KI-agenter» til **«det epistemiske valget er det
genuint menneskelige bidraget i hybrid forskning»**. Dette løste
fagfelle 1s hovedinnvending uten å late som om infrastrukturen var
mer agentisk enn den var.

## Stegene

### Steg 1 — Ny innledning

*Kritikk adressert:* fagfelle 2s strukturelle forslag for innledningen,
fagfelle 1s ønske om operasjonell agent-definisjon tidlig, intern fagfelles
ønske om sterkere kobling til epistemiske valg-begrepet.

*Strategisk valg:* Innledningen åpner med spørsmålet «hva må mennesket gjøre
for at KI-bidrag skal bli forskning?», ikke med latente konstrukter. MLQ-caset
plasseres som bevisst valgt demonstrasjon fordi det er kontraintuitivt for
alle parter — inkludert LLM-er.

### Steg 2 — Revidert teoridel

*Kritikk adressert:* fagfelle 2s observasjon om at STSR ble «sandwich-et» mellom
ikke-teoretiske blokker; fagfelle 1s skille mellom embedding-modeller og
generative LLM-er.

*Strategisk valg:* STSR utvikles som selvstendig teori (påstand → testbare
implikasjoner → empirisk grunnlag → forskningsspørsmål), med embedding-teknologi
som separat støttende blokk. De to opprinnelige forskningsspørsmålene Q1 og Q2
reduseres til ett empirisk spørsmål; det metodologiske spørsmålet (hvordan
organisere KI-agentene) behandles eksplisitt i metoden i stedet.

### Steg 3 — Utvidet metodedel

*Kritikk adressert:* fagfelle 1s krav om eksplisitt rollefordeling,
modellversjoner, og operasjonelle agent-kriterier; intern fagfelles ønske om
mer presisering av hvilke konkrete bidrag rollene står for.

*Strategisk valg:* Innføring av et skarpt skille mellom *roller* (de fire
spesialiserte LLM-bidragene i selve forskningen) og *agent* (orkestratoren i
kodearkivet). Eksplisitt mapping mot spesialnummerets fem agentkriterier, der
fire er oppfylt og det femte (tilstandsendringer) holdes av mennesket — det er
nettopp det epistemiske valget. Seks epistemiske valgpunkter identifiseres
eksplisitt.

### Steg 4 — Revidert diskusjon

*Kritikk adressert:* fagfelle 1s ønske om at LLM-transkripsjonene omrammes som
illustrasjoner ikke vitnesbyrd, mekanisme-nivå-refleksjon, og kobling til
jagged frontier / sykofanti-litteraturen.

*Strategisk valg:* Eksplisitt anerkjennelse av spenningen mellom å sitere
modellenes refleksjoner og å avvise intensjonalitet, funksjonelt oppløst.
Kolonnenavn-feilen og polaritets-diskusjonen brukes som konkrete eksempler
på mekanismen. Sykofanti-tendensen brukes til å forklare Copilot-dialogens
siste vending.

### Steg 5 — Orkestrator og kodearkiv

*Kritikk adressert:* fagfelle 1s krav om at det skulle være klart hva slags
agentisk system som faktisk var satt i drift, og fagfelle 2s ønske om
reproduserbarhet av selve KI-arbeidsflyten.

*Strategisk valg:* Bygging av en eksplisitt leder-forsker-agent i Python
(Anthropic SDK + tool use) som orkestrerer embedding-uttrekk, Quarto-rendering
og sekundær LLM-kritikk, men stopper for menneskelig godkjenning ved hvert av
de seks valgpunktene. Dette gjør den asymmetriske styringen kjørbar og
etterprøvbar.

### Steg 6 — Sammendrag og tittel (ikke utført her)

Står igjen som siste steg før innsending.

## Selve revisjonsdialogen

Den fullstendige Cowork-dialogen som produserte denne revisjonen er ikke
inkludert som rå chat-logg i repoet — den finnes hos forfatterne. Denne
korte oppsummeringen er ment å være tilstrekkelig for fagfellevurdering av
revisjonsprosessen.
