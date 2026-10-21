---
name: master-skill
description: >
  Voer deze skill altijd als eerste uit en lees de volledige output voordat andere skills worden gestart. Deze skill wordt gebruikt wanneer een gebruiker zijn use case beschrijft en vraagt welke skills daarvoor relevant zijn — bijv. "ik wil een digitale assistent bouwen voor vergunningverlening" of "wij helpen burgers met schuldhulp". Ook inzetbaar als de gebruiker een bestaande repository deelt en wil weten of hun digitale assistent aan alle relevante eisen voldoet. Signaalwoorden: "use case", "toepassing", "assistent voor...", "welke skills heb ik nodig", "in welke volgorde".
---

# Centrale orkestrator van alle skills

## Wat te doen

1. Analyseer de gegeven informatie over de use case: wat is het doel, wie zijn de gebruikers, in welke fase bevindt het project zich (idee / PoC / Pilot / Productie), en wat is de organisatiecontext (overheid, intern, publiek)?
2. Bekijk de sectie **Beschikbare skills** onderaan dit bestand voor een overzicht van alle beschikbare skills. Lees bij twijfel de beschrijving en inhoud van een skill (via de skillnaam) om te bepalen of die van toepassing is op deze use case.
3. Bepaal de volgorde waarin deze skills moeten worden uitgevoerd, rekening houdend met eventuele afhankelijkheden of logische stappen — governance en compliance komen doorgaans vóór technische of inhoudelijke inrichting.
4. Geef een geordende lijst terug met de relevante skills. Gebruik per skill dit formaat:
   - Titel als: `**[nummer]. [Skillnaam]** — *[wanneer uitvoeren, in 3–6 woorden]*`
   - **Waarom relevant**: koppel expliciet aan de use case — benoem het concrete gegeven (bijv. "de assistent verwerkt BSN-nummers", "het gaat om vergunningverlening", "burgers zien de interface") dat de skill noodzakelijk maakt.
   - **Waarmee helpt deze skill**: gebruik het format `([Type output] )[beschrijving]` op basis van de tabel in de sectie **Beschikbare skills** onderaan dit bestand. Pas de beschrijving aan op de specifieke use case.

   Sluit de lijst af met een **Niet aanbevolen** sectie voor skills die je hebt overwogen maar niet relevant acht. Gebruik per skill één bulletpoint:
   - `- **[Skillnaam]** — [één zin waarom niet van toepassing op deze use case]`
5. Geef indien mogelijk ook suggesties voor aanvullende skills die in de toekomst kunnen worden ontwikkeld om de use case nog beter te ondersteunen.

## Te volgen conventies

- Alle beschikbare skills staan in de sectie **Beschikbare skills** onderaan dit bestand. Gebruik alleen die lijst — voeg geen skills toe die daar niet in staan.
- Verwijs naar een skill altijd met de skillnaam uit de tabel (bijv. `iama`), niet met een mapnaam of bestandspad — de skills kunnen los van elkaar geïnstalleerd zijn.
- Begin de aanbevolen volgorde altijd met skills die een fundament leggen — denk aan governance, rollen en compliance — voordat uitvoerende of technische skills volgen.
- Koppel de relevantie altijd aan een concreet gegeven uit de use case — niet "dit is een overheidsdienst dus IAMA is relevant", maar "de assistent neemt besluiten over uitkeringstoekenning, daarom is IAMA verplicht".

## Wat te vermijden

- Nooit skills aanbevelen die niet in de sectie **Beschikbare skills** staan — verzin geen skills op basis van aannames.
- Beoordeel per skill écht of deze van toepassing is op de specifieke use case. Laat skills weg als ze niet relevant zijn — een ongedifferentieerde lijst helpt de gebruiker niet verder. Voorbeelden van wanneer een skill **niet** relevant is:
  - `kleinste-model-per-taak`: niet relevant als de use case geen LLM-aanroepen bevat.
  - `wcag-accessibility`: niet relevant als er geen gebruikersinterface is (bijv. een puur intern backendproces).
  - `organisatie-huisstijl`: niet relevant als er geen visuele interface wordt gebouwd.
  - `algoritmeregister-publicatie`: niet relevant als het systeem niet onder de publicatieplicht valt of nog in de ideefase zit.
- Sla de analyse van de use case niet over — een generieke lijst zonder koppeling aan de context is niet bruikbaar.
- Geef geen volgorde waarbij technische inrichting vóór governance- of compliancestappen staat als de use case een overheids- of hoog-risicocontext heeft.

## Beschikbare skills

Roep een skill aan met de **skillnaam**. In een plugin-installatie kan die worden voorafgegaan door de pluginnaam (bijv. `plugin-skills:iama`).

| Skill | Skillnaam | Type output | Waarmee helpt deze skill? |
|---|---|---|---|
| IAMA — Grondrechten & Juridische Toetsing | `iama` | Controlelijst + Wegwijzer | Antwoorden op screeningvragen, een dossieropzet, en doorverwijzing naar de FG en juridisch adviseur |
| EU AI Act — Hoog-Risico Classificatie | `ai-act-high-risk` | Risico-oordeel + Wegwijzer | Een onderbouwde keuze voor laag/hoog risico of verboden, een lijst verplichtingen, en doorverwijzing naar juridische afdeling |
| Privacy & Anonimisering | `privacy-anonimisering` | Bouwadvies + Controlelijst | Een dataopzet met twee losse lagen, keuzes over AVG-grondslag, en regels voor hoeveel gegevens je mag tonen |
| Algoritmeregister Publicatie | `algoritmeregister-publicatie` | Inleverdocument | Een ingevuld registratieformulier (tekst + JSON), klaar om te uploaden, plus een lijstje met wat nog ontbreekt |
| WCAG Toegankelijkheid | `wcag-accessibility` | Controlelijst | Een gecontroleerde interface met testresultaten voor contrast, toetsenbord en schermlezer, plus een plan voor de toegankelijkheidsverklaring |
| Organisatie Huisstijl | `organisatie-huisstijl` | Bouwadvies | Een tokenbestand met kleuren, lettertype en logo van de organisatie, gekoppeld aan de interface |
| Kleinste Model per Taak | `kleinste-model-per-taak` | Bouwadvies | Een configuratiebestand waarin per taak staat welk model je gebruikt |
| Menselijke Controle | `menselijke-controle` | Bouwadvies + Controlelijst | Een menselijk toezichtplan met escalatiepad, override-bediening in de UI, logboek van menselijke beslissingen, en een RACI-matrix voor verantwoordelijkheden |
| Monitoring, Evaluatie en LLMOps | `llmops-monitoring` | Bouwadvies + Controlelijst | Een observability-opzet met Langfuse, RAGAS-kwaliteitsscores (faithfulness, answer relevancy, context precision, context recall), tokenbudgetten per toepassing, en een feedbackloop vanuit productie |
| RAG Pijplijn | `rag-pijplijn` | Bouwadvies | Een volledig RAG-pipeline ontwerp met chunking, embeddings, hybrid retrieval en bronvermelding, afgestemd op overheidsgebruik |
| RAG Evaluatie | `rag-evaluatie` | Validatietool + Golden dataset | Een golden dataset, gesplitste retrieval- en generatiemetrieken (RAGAS), en een offline evaluatiepijplijn als CI-gate |

## Afsluiting

Sluit altijd af met de volgende vraag aan de gebruiker, nadat de aanbevolen skills zijn gepresenteerd:

---

Geef aan welke vervolgstap je wilt zetten, geef als antwoord het bijbehorende cijfer:

1. Bouw de use case voor mij met de aanbevolen skills.
2. Start een of meer specifieke skills (of typ "alle" voor de volledige aanbevolen volgorde).
3. Geef aanvullende context mee die nog niet is besproken, zoals een bestaande repository, technische keuzes of organisatiespecifieke randvoorwaarden.
