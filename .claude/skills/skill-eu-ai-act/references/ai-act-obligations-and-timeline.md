# EU AI Act — verplichtingen en tijdlijn

Lees dit om te bepalen waaraan hoog-risico en beperkt-risico systemen moeten voldoen, en vanaf wanneer. Alleen ter oriëntatie — controleer altijd de actuele EUR-Lex-tekst, want de verordening is in 2026 gewijzigd (Digital Omnibus) en data kunnen opnieuw verschuiven.

## Hoog-risico eisen (het systeem) — artikelen 9–15

- **Art. 9 — Risicobeheersysteem.** Een continu proces om risico's gedurende de hele levenscyclus te identificeren, beoordelen en mitigeren.
- **Art. 10 — Data en datagovernance.** Trainings-, validatie- en testdata die relevant, representatief en zo foutvrij mogelijk zijn; bias wordt onderzocht en aangepakt.
- **Art. 11 — Technische documentatie.** Opgesteld vóór ingebruikname en actueel gehouden (inhoud volgens Annex IV).
- **Art. 12 en 19 — Logging / automatische logs.** Het systeem logt gebeurtenissen die traceerbaarheid mogelijk maken; logs worden bewaard.
- **Art. 13 — Transparantie richting deployers.** Gebruiksinstructies die deployers in staat stellen het systeem goed te begrijpen en te bedienen.
- **Art. 14 — Menselijk toezicht.** Ontworpen zodat mensen effectief toezicht kunnen houden — grenzen begrijpen, ingrijpen en overrulen. Toezicht moet echt zijn, niet alleen formeel.
- **Art. 15 — Nauwkeurigheid, robuustheid en cybersecurity.** Passende niveaus worden vastgesteld en behouden.

## Verplichtingen voor actoren — artikelen 16–27 (selectie)

- **Art. 16–18 — Providers.** Borgen de eisen uit art. 9–15; onderhouden een **kwaliteitsmanagementsysteem** (art. 17) en **technische documentatie** (art. 18); doorlopen een **conformiteitsbeoordeling** en brengen **CE-markering** aan.
- **Art. 26 — Deployers.** Gebruiken het systeem volgens instructies; borgen menselijk toezicht in de praktijk; monitoren de werking; bewaren logs; schorten gebruik op en melden risico's of ernstige incidenten; werken samen met toezichthouders.
- **Art. 27 — Grondrechteneffectbeoordeling (FRIA).** **Deployers in de publieke sector** (en private partijen die publieke diensten leveren, plus bepaalde deployers in krediet en verzekeringen) moeten **vóór eerste gebruik** een FRIA uitvoeren en de uitkomst **melden aan de markttoezichthouder**. → afhandeling via `skill-iama`.
- **Art. 49 — Registratie.** Providers registreren hoog-risico systemen in de **EU-database**; publieke deployers registreren ook hun gebruik.

## Transparantie bij beperkt risico — artikel 50

- Gebruikers moeten **geïnformeerd worden dat zij met een AI-systeem interageren** (tenzij dat evident is).
- **Door AI gegenereerde of gemanipuleerde content** (publieke informatieve tekst, beeld, audio, video / deepfakes) moet **zichtbaar worden gelabeld**.
- Providers van generatieve systemen moeten synthetische output op een **machineleesbare** manier markeren.

Voor een gebruikersgerichte assistent is de melding uit art. 50 ook een UI-vraagstuk — stem af met `wcag-accessibility` en `organisatie-huisstijl` zodat de melding aanwezig, leesbaar en in huisstijl is.

## Altijd van kracht — artikel 4 (AI-geletterdheid)

Providers en deployers moeten zorgen dat medewerkers die met het systeem werken **voldoende AI-geletterdheid** hebben. Dit is afdwingbaar sinds **2 februari 2025**, onafhankelijk van de risicocategorie. Behandel dit als een doorlopende verplichting, niet als een eenmalige livegangstaak.

## Ingangstijdlijn (beweegt — controleer vóór je op een datum vertrouwt)

| Bepaling | Oorspronkelijke datum | Status medio 2026 |
|---|---|---|
| Verboden praktijken (art. 5) | 2 feb 2025 | Van kracht |
| AI-geletterdheid (art. 4) | 2 feb 2025 | Van kracht |
| GPAI- / general-purpose modelverplichtingen | 2 aug 2025 | Van kracht |
| Meeste transparantieverplichtingen uit art. 50 | 2 aug 2026 | Geldt (kort uitstel voor markering van bestaande generatieve output, ~2 dec 2026) |
| **Zelfstandige Annex III hoog-risico systemen (incl. art. 27 FRIA)** | **2 aug 2026** | **Voorlopig uitgesteld naar 2 dec 2027 (Digital Omnibus) — nog niet formeel aangenomen; oorspronkelijke datum geldt tot die tijd** |
| Product-ingebedde hoog-risico systemen (Annex I) | 2 aug 2027 | Voorlopig uitgesteld naar 2 aug 2028 |

De **Digital Omnibus on AI** bereikte in mei 2026 een voorlopig politiek akkoord om de hoog-risico deadlines uit te stellen zoals hierboven weergegeven, mede door vertraging in geharmoniseerde standaarden en het aanwijzen van nationale autoriteiten. Tot publicatie in het Publicatieblad geldt de oorspronkelijke tijdlijn. **Bevestig altijd de actuele stand** — en onthoud dat het uitstel bedoeld is als voorbereidingstijd, met de verwachting dat compliancewerk allang loopt.

## Bronnen

- EU AI Act — full text (EUR-Lex): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Implementation timeline: https://artificialintelligenceact.eu/implementation-timeline/
- Art. 50 (transparency): https://artificialintelligenceact.eu/article/50/
- Art. 4 (AI literacy): https://artificialintelligenceact.eu/article/4/
- Digital Omnibus on AI — Council press release (7 May 2026): https://www.consilium.europa.eu/en/press/press-releases/2026/05/07/artificial-intelligence-council-and-parliament-agree-to-simplify-and-streamline-rules/
