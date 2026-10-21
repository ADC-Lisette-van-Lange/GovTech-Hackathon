---
name: iama
description: "Gebruik deze skill om te bepalen of een digitale assistent in de publieke sector een grondrechten- en juridische beoordeling nodig heeft — vóórdat hij wordt gebouwd of ingezet. Trigger zodra een assistent de rechten van mensen kan raken (uitkeringen, vergunningen, schuldhulp, toegang tot diensten, sancties, risicoscoring), persoonsgegevens of bijzondere persoonsgegevens verwerkt, of specifieke groepen kan benadelen. De skill markeert welke instrumenten van toepassing zijn (IAMA, DPIA onder de AVG, artikel 27 FRIA uit de EU AI Act), toetst juridische plichten kruislings (AI Act, AVG, Awb) en routeert naar de compliance officer, privacy officer (FG/DPO) en IAMA-begeleider. Triggers zijn onder meer 'IAMA', 'mensenrechten', 'grondrechten', 'FRIA', 'DPIA', 'persoonsgegevens', 'geautomatiseerde besluitvorming', 'AVG', 'GDPR' of het bouwen van een assistent die beslist over burgerrechten of aanspraken. Behandel dit niet als iets wat je in code kunt certificeren — de skill vraagt uit, signaleert en routeert; hij voert de beoordeling niet zelf uit en tekent die ook niet af."
---

# IAMA — het activeren van een grondrechten- en juridische beoordeling

Wanneer een assistent in de publieke sector mensen kan raken — bijvoorbeeld via beslissingen over uitkeringen, vergunningen, schuldhulp, toegang tot diensten of door verwerking van persoonsgegevens — moet het team *vóór* bouwen en uitrollen een grondrechten- en juridische beoordeling uitvoeren. In Nederland is het instrument voor het grondrechtendeel de **IAMA** (Impact Assessment Mensenrechten en Algoritmes); daarnaast spelen de **DPIA** (AVG), de **FRIA uit artikel 27 van de EU AI Act** en verplichtingen uit de **Algemene wet bestuursrecht (Awb)** een rol. Het werk van deze skill is om **te signaleren wanneer zo'n beoordeling nodig is, de ontwikkelaar de juiste vragen te laten beantwoorden, de verplichtingen te markeren en het werk naar de verantwoordelijke mensen te routeren** — niet om de beoordeling zelf uit te voeren of goed te keuren.

## Jij bent de trigger, niet de beoordelaar

Wees expliciet naar jezelf en de ontwikkelaar: een IAMA is een **multidisciplinaire menselijke afweging** (juridisch, beleid, domein en perspectieven van betrokken groepen), en of iets rechtmatig is, is een oordeel van de compliance officer, privacy officer (FG/DPO) en juridisch adviseur van de organisatie — niet iets wat je in code certificeert. Jouw rol is om:

- te **signaleren** dat een beoordeling waarschijnlijk nodig is;
- de ontwikkelaar de onderstaande screeningsvragen te **laten beantwoorden**, in plaats van zelf aannames te doen;
- te **markeren** welke beoordelingen en juridische plichten van toepassing zijn;
- het werk op het juiste moment naar de juiste mensen te **routeren** (voor bouw en uitrol);
- te **helpen voorbereiden** — input verzamelen, het dossier structureren en de juridische kruistoets omzetten in een checklist die mensen verifiëren.

Concepten opstellen en materiaal ordenen mag; beslissen dat iets "compliant" is, niet.

## Wanneer je dit moet opwerpen

Breng dit proactief in zodra de assistent (nu, of aannemelijk in een volgende iteratie):

- **beslissingen over mensen** ondersteunt of neemt — geschiktheid, aanspraken, prioritering, risicoscoring, sancties; of
- **persoonsgegevens** verwerkt, en in het bijzonder **bijzondere persoonsgegevens** (gezondheid, etniciteit enzovoort); of
- **toegang tot publieke diensten of rechten** beïnvloedt, of specifieke groepen kan **benadelen**; of
- opereert in een **gevoelig domein** — uitkeringen, vergunningen, schuldhulp, handhaving, fraude, migratie.

Als niets hiervan geldt — bijvoorbeeld bij een puur interne developer tool zonder persoonsgegevens en zonder effect op mensen — is een IAMA waarschijnlijk niet nodig; zeg dat kort en ga verder. Bij twijfel behandel je het als in scope en stel je de vragen alsnog.

## Screeningsvragen voor de ontwikkelaar

Stel deze vragen in gewone taal voordat je verdergaat — leid ze niet zelf af:

1. Wie worden geraakt, en kan de output van de assistent invloed hebben op een **beslissing over een persoon**? Is het puur informatief, adviserend of beslissend?
2. Worden er **persoonsgegevens** verwerkt? Ook **bijzondere persoonsgegevens**?
3. Kan het systeem **specifieke groepen benadelen** — en hoe zou je dat merken of aantonen?
4. Is er **betekenisvolle menselijke betrokkenheid** voordat een beslissing effect krijgt, of kan het systeem automatisch handelen? (→ AVG art. 22)
5. Wat is het **domein en wat staat er op het spel** (uitkeringen, vergunningen, handhaving…)?
6. Is er al een **DPIA** uitgevoerd of gestart? Is er een **AI Act-risicoclassificatie**? (Lijkt het hoog risico, gebruik dan de `ai-act-high-risk` skill.)

## Wat de antwoorden betekenen

- **Er zijn persoonsgegevens betrokken** → een **DPIA** (AVG art. 35) is waarschijnlijk vereist; betrek de FG/DPO.
- **Er is effect op grondrechten of beslissingen over mensen** → een **IAMA** is aangewezen.
- **Het systeem is hoog risico onder de AI Act en je bent een publieke deployer** → een **FRIA uit artikel 27** is verplicht vóór eerste ingebruikname en moet aan de markttoezichthouder worden gemeld. De IAMA kan veel van het FRIA-werk dekken, maar controleer of alle verplichte FRIA-punten zijn afgedekt (beoogd doel, gebruiksfrequentie, getroffen groepen, risico's, menselijk toezicht en mitigaties). Geef de classificatie door aan de `ai-act-high-risk` skill.
- **Er zijn geautomatiseerde beslissingen zonder betekenisvolle menselijke tussenkomst** → dan is er een AVG art. 22-probleem; bouw echte menselijke interventie in of laat juridisch onderbouwen waarom een uitzondering geldt.
- **In alle gevallen**: een IAMA op zichzelf is **noodzakelijk maar niet voldoende** — de uitkomsten moeten worden gekruist met de concrete juridische plichten. Loop `references/legal-cross-check.md` samen met de ontwikkelaar door.

## Help het dossier samenstellen (eigendom van mensen)

Bied aan om een **toetsingsdossier** voor te bereiden — het bestand dat bij audit of toezicht laat zien dat de analyse echt is uitgevoerd. Structureer het vanuit `templates/toetsingsdossier-outline.md`. Neem minimaal op: de AI-risicoclassificatie met onderbouwing; de uitkomst van de juridische kruistoets (wat is afgedekt, wat staat nog open, met eigenaar en deadline per open punt); de DPIA-uitkomst; de IAMA-bevindingen; het menselijk toezichtplan; en het registratiemateriaal (verwerkingsregister en, waar relevant, de EU-database). Bewaar dit minstens zolang het systeem in gebruik is plus vijf jaar — tien jaar voor hoog-risico systemen (AI Act art. 18).

## Timing en opnieuw triggeren

Dit is geen eenmalige exercitie. Breng het opnieuw op en open het dossier opnieuw bij elke **materiële wijziging**: een nieuw doel of gebruik buiten de oorspronkelijke scope; nieuwe databronnen of systeemkoppelingen; een bredere doelgroep (intern → extern, of een nieuwe groep burgers); een gewijzigd model of nieuwe versie met andere output; of signalen uit monitoring over bias, fouten of klachten van burgers. Leg elke herbeoordeling vast met datum en uitkomst.

## Valkuilen die je expliciet moet benoemen

- **Een IAMA afvinken zonder juridische kruistoets.** Het IAMA-gesprek is waardevol, maar dekt niet automatisch AVG art. 22 of de hoog-risico plichten uit de AI Act — doe altijd beide.
- **Het risico te laag classificeren.** Twijfel over de categorie wijst naar de *hogere* categorie; de bewijslast voor lager classificeren ligt bij de organisatie.
- **Een verouderd dossier.** Een achterhaald dossier is erger dan geen dossier — het wekt de schijn van compliance terwijl de werkelijkheid is veranderd.
- **Menselijk toezicht alleen op papier.** Een toezichtprocedure die niemand echt volgt, telt juridisch noch praktisch als waarborg.

## Bronnen

- IAMA — Impact Assessment Mensenrechten en Algoritmes (Rijksoverheid/BZK): https://www.rijksoverheid.nl/documenten/rapporten/2021/02/25/impact-assessment-mensenrechten-en-algoritmes
- Algoritmekader (BZK): https://minbzk.github.io/Algoritmekader/
- EU AI Act, Article 27 (FRIA): https://artificialintelligenceact.eu/article/27/
- AVG/GDPR (esp. art. 22, art. 35) — Autoriteit Persoonsgegevens: https://www.autoriteitpersoonsgegevens.nl/
- Algemene wet bestuursrecht (Awb): https://wetten.overheid.nl/BWBR0005537/
