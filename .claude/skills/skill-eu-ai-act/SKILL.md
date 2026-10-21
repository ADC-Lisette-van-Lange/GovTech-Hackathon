---
name: ai-act-high-risk
description: "Gebruik deze skill wanneer een digitale assistent HOOG RISICO kan zijn onder de EU AI Act. Trigger zodra de assistent beslissingen ondersteunt in een Annex III-domein: publieke uitkeringen en voorzieningen, vergunningen, werk, onderwijs, handhaving, fraudedetectie, migratie, biometrie, kritieke infrastructuur, kredietbeoordeling of verzekeringen — en bij signalen als 'high-risk', 'hoog risico', 'AI Act', 'AI-verordening', 'Annex III', 'bijlage III', 'conformiteitsbeoordeling', 'CE-markering' of 'prohibited AI'. De skill classificeert het systeem (verboden / hoog risico / beperkt risico / minimaal), bepaalt de provider-versus-deployer-rol, zet de verplichtingen bij hoog risico op een rij (risicobeheer, datagovernance, logging, menselijk toezicht, transparantie, registratie, artikel 27 FRIA) en markeert de toepasselijke tijdlijn. Classificatie en conformiteitsbeoordeling zijn de verantwoordelijkheid van de organisatie — deze skill signaleert, structureert en routeert; hij verklaart een systeem niet compliant."
---

# EU AI Act — hoog-risico trigger en verplichtingen

Sommige assistenten vallen onder de **hoog-risico** categorie van de EU AI Act. Daar horen zware en specifieke verplichtingen bij. Deze skill treedt in werking wanneer wat de ontwikkelaar bouwt **op hoog risico lijkt**, dwingt tot een juiste classificatie, maakt de vervolgverplichtingen zichtbaar en routeert het compliancewerk naar de juiste mensen. Het classificeren van een systeem en het certificeren van conformiteit is de verantwoordelijkheid van de organisatie zelf (compliance, juridisch); jouw rol is om te **signaleren, structureren en routeren** — niet om een systeem compliant te verklaren.

## Wanneer deze skill triggert

Gebruik deze skill zodra de assistent iets ondersteunt of automatiseert binnen een **hoog-risico toepassingsgebied (Annex III)** — voor een overheidsorganisatie is dat meestal:

- toegang tot of geschiktheid voor **publieke uitkeringen en diensten** (uitkeringen, toeslagen, schuldhulp, toegang tot voorzieningen);
- **vergunningen** en vergelijkbare beslissingen over rechten of aanspraken;
- **werk** — werving, beoordeling, taaktoewijzing, monitoring;
- **onderwijs** — toelating, toetsbeoordeling, proctoring;
- **handhaving of strafrecht**, en **fraudedetectie** gericht op personen;
- **migratie, asiel en grenscontrole**;
- **biometrie**, **kritieke infrastructuur**, **rechtsbedeling**;
- **kredietwaardigheid / kredietscoring** en prijsstelling in **levens- en zorgverzekeringen**.

Trigger ook op expliciete signalen als "high-risk", "hoog risico", "AI Act", "Annex III" of "conformiteitsbeoordeling". Als een use case *in de buurt komt* van een van deze categorieën, behandel hem dan als mogelijk relevant en classificeer hem, in plaats van hem zonder toetsing door te laten. Puur interne tooling zonder effect op mensen en zonder Annex III-toepassing valt meestal buiten scope.

## Stap 1 — Classificeer (en ga bij twijfel omhoog)

Bepaal de categorie en **leg de redenering vast** (dit dossier telt mee bij audits):

- **Verboden (art. 5)** — bijvoorbeeld social scoring door overheden, manipulatieve of misleidende technieken, het uitbuiten van kwetsbaarheden van specifieke groepen, ongerichte scraping van gezichtsbeelden, bepaalde biometrische categorisatie en realtime identificatie op afstand, en (toegevoegd via de Digital Omnibus) door AI gegenereerde non-consensuele intieme beelden / CSAM. Lijkt het hierop: **stop en escaleer direct naar juridisch — bouw dit niet.**
- **Hoog risico (Annex III + art. 6)** — de hierboven genoemde domeinen. Zware verplichtingen volgen (stap 2).
- **Beperkt risico / transparantie (art. 50)** — de meeste chatbots en generatieve assistenten: gebruikers moeten weten dat ze met AI interageren; AI-gegenereerde of gemanipuleerde content moet gelabeld worden; synthetische output moet machineleesbaar gemarkeerd zijn.
- **Minimaal risico** — geen specifieke verplichtingen, maar leg de classificatie wel vast.

Praktische vuistregel: **twijfel tussen categorieën werkt naar boven toe** — de bewijslast voor een *lagere* classificatie ligt bij de organisatie.

Bepaal ook de **rol**: een overheidsorganisatie die een systeem van een leverancier gebruikt, is meestal **deployer**, niet provider. Providers en deployers hebben verschillende plichten, dus dit bepaalt welke verplichtingen bij jou horen. Zie `references/ai-act-risk-classification.md`.

## Stap 2 — Maak de verplichtingen zichtbaar

Als het systeem **hoog risico** is, bevestig dan met compliance welke verplichtingen bij de provider horen en welke bij de deployer. In hoofdlijnen:

- **Systeemeisen (provider-gedreven):** risicobeheersysteem (art. 9), data en datagovernance (art. 10), technische documentatie (art. 11), logging en bewaarplicht (art. 12 en 19), transparantie richting deployers (art. 13), **menselijk toezicht (art. 14)** en nauwkeurigheid/robuustheid/cybersecurity (art. 15); plus een kwaliteitsmanagementsysteem (art. 17), **conformiteitsbeoordeling en CE-markering**, en **registratie in de EU-database** (art. 49).
- **Plichten van deployers (art. 26):** het systeem gebruiken volgens instructies, menselijk toezicht in de praktijk borgen, monitoren, logs bewaren en provider/toezichthouder informeren over risico's of ernstige incidenten.
- **Deployers in de publieke sector — de FRIA van artikel 27:** een **grondrechteneffectbeoordeling vóór eerste ingebruikname**, met melding aan de markttoezichthouder. → gebruik de `skill-iama`; in Nederland dekt de IAMA veel van dit werk. Publieke autoriteiten registreren hun gebruik ook in de EU-database.
- **Al van kracht ongeacht de categorie:** **AI-geletterdheid (art. 4)** — medewerkers moeten voldoende AI-competentie hebben — en, voor elke gebruikersgerichte assistent, de transparantieverplichting van **art. 50**.

Als het systeem **beperkt risico** heeft, is de kernverplichting de transparantiemelding uit art. 50 plus contentlabeling. Zie `references/ai-act-obligations-and-timeline.md`.

## Stap 3 — Tijdlijn (dit beweegt, controleer de actuele stand)

De categorieën en verplichtingen hierboven zijn stabiel; de **ingangsdata zijn dat niet.** In de oorspronkelijke verordening golden de zelfstandige Annex III-verplichtingen voor hoog-risico systemen (en de FRIA van art. 27) vanaf **2 augustus 2026**. De **Digital Omnibus on AI** (voorlopig politiek akkoord, mei 2026) zou die datum verschuiven naar **2 december 2027**, en voor product-ingebedde hoog-risico systemen (Annex I) naar **2 augustus 2028** — maar dit is **nog niet formeel aangenomen**, dus totdat dat gebeurt, blijft de oorspronkelijke datum van 2 augustus 2026 gelden. **Verboden praktijken (art. 5)** en **AI-geletterdheid (art. 4)** gelden al sinds **2 februari 2025**, en de meeste transparantieverplichtingen uit **art. 50** vanaf **2 augustus 2026** (met een korte uitstelregeling voor het markeren van al bestaande generatieve AI-output).

**Controleer de actuele status in een gezaghebbende bron** (EUR-Lex, of de Europese Commissie / EU AI Act-site) voordat je op een datum vertrouwt — dit domein veranderde in 2026 en kan opnieuw veranderen. Let ook op de framing van de EU zelf: uitstel is, áls het wordt aangenomen, **voorbereidingstijd en geen vrijbrief om te wachten**. Hoog-risico verplichtingen zijn omvangrijk en hebben een lange doorlooptijd, dus voorbereiding moet al gestart zijn.

## Stap 4 — Routeer naar mensen en leg het besluit vast

Classificatie en conformiteit zijn niet aan jou om te certificeren. Leg de classificatie vast in een kort dossier (template: `templates/risicoclassificatie.md`) met onderbouwing, en routeer daarna naar de **compliance officer / juridische afdeling** voor akkoord, de **privacy officer (FG/DPO)** voor de DPIA en — als het om hoog risico gaat en je een publieke organisatie bent — activeer de **`skill-iama`** voor de FRIA. Registreer het systeem waar dat moet, en onthoud dat voor gebruikersgerichte interfaces de transparantiemelding uit art. 50 ook een UI-vraagstuk is.

## Bronnen

- EU AI Act (Regulation (EU) 2024/1689) — full text: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- EU AI Act explorer (articles & annexes): https://artificialintelligenceact.eu/
- Digital Omnibus on AI — Council press release (May 2026): https://www.consilium.europa.eu/en/press/press-releases/2026/05/07/artificial-intelligence-council-and-parliament-agree-to-simplify-and-streamline-rules/
- Overheidsbrede handreiking Generatieve AI (BZK): https://www.rijksoverheid.nl/documenten/rapporten/2025/04/16/overheidsbrede-handreiking-generatieve-ai
