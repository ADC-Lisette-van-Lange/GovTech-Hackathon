---
name: kleinste-model-per-taak
description: "Gebruik deze skill wanneer een digitale assistent LLM-calls maakt en een modelkeuze nodig is — in de architectuurfase, bij het aansluiten van inference, of zodra de reflex ontstaat om het grootste model te kiezen. De skill dwingt af: 'kies het kleinste model dat de taak aankan': splits de assistent op in discrete taken, beoordeel de moeilijkheid en laat de ontwikkelaar per taak vastleggen welk model wordt gebruikt, waarbij alleen naar een groter model wordt opgeschaald als evaluaties laten zien dat het kleine model tekortschiet. Triggers zijn onder meer 'which model', 'model selection', 'kies een model', 'kleinste model', 'model routing', 'SLM', 'frontier model', 'too expensive', 'latency', 'token cost', 'inference cost', 'energy of inference' of het bouwen van een feature die op LLM's draait. Gebruik de skill ook als een assistent één groot model voor alle taken gebruikt. Provider-agnostisch — deze skill geeft een methode, geen specifieke modelnamen."
---

# Kies het kleinste model dat de taak aankan

Niet elke taak heeft een frontier model nodig. Eén groot generiek model voor alles kiezen is de makkelijke standaard, maar ook verspilling: het kost meer, is trager en verbruikt meer energie dan het werk vraagt. Op het volume van een burgergerichte assistent stapelt die verspilling zich op — een volwassen assistent besteedt het grootste deel van zijn footprint aan inference, dus het model dat je per taak kiest is een van de beslissingen met de meeste hefboom. De regel is simpel: **kies per taak het kleinste model dat het werk betrouwbaar aankan, en gebruik alleen een groot model waar de taak dat echt vereist.**

Jouw rol is om die keuze **expliciet en per taak** te maken — niet impliciet en uniform. Laat de ontwikkelaar beslissen, en vastleggen, welk model elke taak gebruikt.

## Stap 0 — heeft deze taak überhaupt een LLM nodig?

Vraag vóór modelkeuze eerst of de taak wel een LLM nodig heeft. Voor deterministisch werk — een tabelopzoeking, een vaste antwoordset, een query die naar één bron wijst — is een klassieke database- of zoekfunctie meestal ordes van grootte goedkoper en zuiniger dan een LLM-call. **AI is geen standaard, maar een keuze met kosten.** Haal de taken die geen model nodig hebben eerst uit de stroom, voordat je de rest gaat schalen.

## Laat de ontwikkelaar de taak-naar-model mapping definiëren

Dit is de kern van de skill. Laat modelkeuze niet impliciet blijven (één `model=`-constante overal door de code) of uniform worden (het grootste model voor alles). In plaats daarvan:

1. **Splits** de assistent op in de afzonderlijke taken die hij uitvoert — bijvoorbeeld intentclassificatie, routing, entity extraction, FAQ-beantwoording, samenvatten, draften, meerstapsredenering, tool- of agentgebruik.
2. Laat de ontwikkelaar per taak een model kiezen en **vastleggen** in een routing map (start met `templates/model-routing-map.yaml`). Die map is de centrale bron van waarheid en leeft in configuratie, zodat modellen verwisseld kunnen worden zonder codewijzigingen.
3. Als de ontwikkelaar nog niet heeft gekozen, **vraag** dan per taak door — of stel een conceptmapping voor op basis van taakmoeilijkheid ter bevestiging. De keuze blijft van de ontwikkelaar; jouw taak is de beslissing zichtbaar te maken en vast te leggen.

Een bewust ingevulde taak→model map is altijd beter dan een verstopt defaultgedrag — die kun je reviewen, meten en aanpassen.

## Schaal taken passend: kleinste eerst, opschalen op bewijs

Begin voor elke taak met het **kleinst plausibele model** en schaal alleen op als het nodig blijkt:

- **Begin klein, meet daarna.** Draai het kandidaatmodel op je **golden dataset** (zie je evaluatie- / offline-validatiepraktijk) en meet zowel **kwaliteit** als **kosten** (tokens, latency, energie). Schaal alleen op naar een grotere modelklasse **als de kwaliteit aantoonbaar tekortschiet** voor die taak — niet omdat een groter model "slimmer aanvoelt".
- **"Het kleinste model dat de taak aankan" = het kleinste model dat je evaluatiedrempel haalt** voor die taak. Definieer die drempel per taak vóór de keuze.
- **Vergelijk per taak, niet per leaderboard.** Een FAQ-assistent en een agent die documenten doorzoekt hebben andere behoeften; een algemene ranking kent jouw use case niet. Raadpleeg waar zinvol energie- of efficiëntiebronnen per taak, niet alleen headlines.
- Kleine, fijn-afgestelde modellen (SLM's) zijn vaak structureel goedkoper en groener voor smalle, domeinspecifieke taken — overweeg ze, maar verifieer altijd op je eigen data.

Zie `references/right-sizing-method.md` voor moeilijkheidssignalen, het definiëren van tiers en routeringspatronen.

## Routeer in plaats van te standaardiseren

Zodra taken zijn geschaald, richt je de dispatch zo in dat eenvoudige prompts naar een klein model gaan en alleen complexe prompts een groot model bereiken — via een **router** (select-then-route) of een **cascade** (eerst klein proberen, bij laag vertrouwen terugvallen op groot). Routering klein/groot is de techniek met de hoogste aangetoonde efficiëntie bij behoud van kwaliteit. Houd model, endpoint, timeout en tokenlimiet per route in **configuratie**, niet hardcoded, zodat de mapping verwisselbaar blijft. (De routeringsdetails staan in `references/right-sizing-method.md`; dit combineert goed met een aparte select-then-route-praktijk als je die hebt.)

## Herbeoordeel periodiek

Modelkeuze is geen set-and-forget. Nieuwe modellen verschijnen, taken veranderen en gebruik groeit — dat alles verschuift het optimum. Herhaal de vergelijking minimaal jaarlijks (en telkens als een taak of het volume ervan wezenlijk verandert) en werk de routing map bij met datum. Wat één jaar efficiënt was, kan het volgende jaar achterhaald zijn.

## Valkuilen

- **Standaard naar het grootste model grijpen "voor de zekerheid".** Op schaal vermenigvuldigt dat stilzwijgend kosten, latency en energieverbruik; die schijnveiligheid is waardeloos als je nooit hebt gemeten of een kleiner model volstaat.
- **Kiezen op gevoel in plaats van evaluaties.** "Voelt slimmer" is geen basis — meet kwaliteit en kosten op de golden dataset.
- **Eén model voor alle taken.** Daarmee koppel je makkelijke en moeilijke taken aan dezelfde dure tier; de winst komt juist uit het scheiden ervan.
- **Model-ID's overal in code hardcoden.** Dat maakt right-sizing en wisselen vrijwel onmogelijk — zet de mapping in configuratie.
- **Standaard opschalen in plaats van op bewijs.** Begin klein en ga alleen omhoog bij aantoonbare noodzaak.
- **Te veel optimaliseren op taken zonder volume.** Besteed geen week aan het wegschaven van centen op een call die één keer per dag draait; stem de inspanning af op het gebruiksvolume.

## Hoe dit past in de rest van het framework

Right-sizing is één van meerdere hefbomen voor efficiënte, duurzame inference — naast het zuiniger maken van elke call zelf (outputlimieten, streaming, caching, RAG-tuning) en de evaluatiediscipline die aantoont of een kleiner model goed genoeg is. Het is ook een duurzaamheidsbeslissing, niet alleen een technische: weeg sociale en economische criteria mee naast pure energie-efficiëntie.

## Bronnen

- AI Energy Score (Hugging Face) — per-task energy efficiency: https://huggingface.github.io/AIEnergyScore/
- ML.Energy Leaderboard: https://ml.energy/leaderboard
- UNESCO — Greening AI (smaller, greener): https://courier.unesco.org/en/articles/greening-ai-smarter-smaller-stronger
- Model routing, selection & cascades (Brenndoerfer): https://mbrenndoerfer.com/writing/model-routing-selection-ab-testing-cascades-strategies
- Multi-LLM routing strategies on AWS: https://aws.amazon.com/blogs/machine-learning/multi-llm-routing-strategies-for-generative-ai-applications-on-aws/
- AI Sustainability Check (AlgorithmWatch / SustAIn): https://sustain.algorithmwatch.org/en/how-sustainable-is-my-ai/
