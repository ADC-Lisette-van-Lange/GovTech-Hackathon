# Right-sizing-methode — moeilijkheid, tiers, routing en verificatie

Lees dit om taken daadwerkelijk op het juiste niveau te schalen en de routing in te richten. Dit is een methode, geen modellenlijst — vul je eigen modellen in, provider-agnostisch.

## 1. Beoordeel de moeilijkheid van elke taak

Beoordeel per taak de signalen die bepalen hoeveel modelcapaciteit nodig is:

- **Inputcomplexiteit** — kort en netjes geformuleerd, of lang, rommelig en multi-document?
- **Redeneerdiepte** — patroonmatchen / classificeren / extraheren (ondiep), of meerstapsinferentie en synthese (diep)?
- **Outputstructuur** — een label of korte span (makkelijk te controleren), of open generatie?
- **Inzet / risico** — raakt een fout iemands rechten, geld of toegang tot een dienst? Hogere inzet verhoogt de kwaliteitslat (en kan `skill-iama` / `ai-act-high-risk` activeren).
- **Fouttolerantie** — kan een fout goedkoop worden onderschept en gecorrigeerd, of gaat het antwoord direct naar een burger?
- **Latentiegevoeligheid** — zit dit in een interactief pad waar snelheid UX is, of in een achtergrondtaak?
- **Volume / frequentie** — bij hoog volume loont right-sizing het meest; zeldzame taken rechtvaardigen zelden veel tuning.

Ondiep + gestructureerd + lage inzet + hoog volume → sterke kandidaat voor de kleinste tier. Diep + open + hoge inzet → daar verdient een groot model zijn kosten eerder terug.

## 2. Definieer modeltiers (abstract, en vul daarna in)

Definieer een klein aantal tiers en plaats daar je concrete modellen in (de routing map legt dit vast):

- **Tier S — klein / snel / goedkoop.** Classificatie, routing, extractie, korte FAQ-antwoorden; vaak een SLM, eventueel fijn-afgesteld op je domein.
- **Tier M — middelmatige capaciteit.** Samenvatten, rechttoe rechtaan draften, gematigde redeneertaak.
- **Tier L — hoogste capaciteit.** Zware meerstapsredenering, ambiguë of hoog-stakes taken, complex tool-/agentgebruik.
- **Niet-modelroutes.** Vergeet niet: een deterministische **database-/zoekroute** (voor lookups) en een **menselijke** route (voor hoog risico of laag vertrouwen). De goedkoopste en groenste LLM-call is de call die je niet doet.

Houd tiers provider-agnostisch: benoem ze op rol, niet op vendor, zodat een modelwissel een configuratiewijziging blijft.

## 3. Kleinste eerst, opschalen op bewijs

Dit is de discipline die "kleinste model" concreet maakt:

1. Bepaal voor een taak eerst de **eval-lat** — de kwaliteitsdrempel op je golden dataset die de taak moet halen (plus eventueel een latencybudget).
2. Probeer **Tier S**. Draai die op de golden dataset; meet **kwaliteit** en **kosten** (tokens, latency, energie).
3. **Haalt** het model de lat, dan ben je klaar — dat is het kleinste model dat de taak aankan.
4. **Haalt** het model de lat niet, schaal dan één tier op en herhaal. Schaal op bij gemeten tekort, nooit uit voorzorg.
5. Leg de gekozen tier, de lat en de meetdatum vast in de routing map.

"Vergelijk per taak, niet per leaderboard": een model dat bovenaan een algemene ranking staat kan overkill zijn (of juist slecht passen) voor jouw specifieke taak. Energie- en efficiëntiebronnen per taak (AI Energy Score, ML.Energy Leaderboard) zijn relevanter dan headline-ranglijsten.

## 4. Routeringspatronen

Twee complementaire manieren om op moeilijkheid te routeren:

- **Select-then-route.** Een lichte eerste stap classificeert het binnenkomende verzoek — via regels of een kleine/goedkope LLM-call — en stuurt het naar de passende route (search, Tier S, Tier M/L of mens) op basis van type, risico, latency en kosten. Bouw dit als een kleine centrale routerservice; een orchestration framework (bijv. LangChain, Semantic Kernel) helpt bij het beheren van routes, prompts en tools.
- **Cascade / fallback.** Probeer eerst het kleine model; als het vertrouwen (of een goedkope validator) onder de drempel zit, val terug op een groter model. Handig als classificatie zelf lastig is.

Houd per route model, endpoint, timeout, tokenlimiet en beleid in **config** (YAML/JSON/env), zodat routes verwisseld en uitgebreid kunnen worden. Stuur route-, model-, latency- en foutmetrics naar je observability-stack zodat de routeringsstrategie meetbaar en tuneable blijft.

## 5. Herbeoordelen

Herhaal de vergelijking per taak minimaal jaarlijks, en telkens wanneer een taak verandert, een model wordt toegevoegd of uitgefaseerd, of het volume materieel groeit. Werk de routing map bij met het nieuwe besluit en de datum. Behandel die map als een levend document, niet als een eenmalige setup.

## Bronnen

- AI Energy Score (Hugging Face): https://huggingface.github.io/AIEnergyScore/
- ML.Energy Leaderboard: https://ml.energy/leaderboard
- Model routing, selection & cascades (Brenndoerfer): https://mbrenndoerfer.com/writing/model-routing-selection-ab-testing-cascades-strategies
- Multi-LLM routing strategies on AWS: https://aws.amazon.com/blogs/machine-learning/multi-llm-routing-strategies-for-generative-ai-applications-on-aws/
- UNESCO — Greening AI: https://courier.unesco.org/en/articles/greening-ai-smarter-smaller-stronger
