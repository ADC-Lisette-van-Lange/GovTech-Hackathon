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
   - **Wat doet deze skill** *([Type output])*: twee à drie zinnen in gewone taal, gebaseerd op de kolom **Wat doet deze skill?** in de tabel onderaan, maar volledig toegespitst op de use case. Volg dit patroon:
     1. Begin met *"Deze skill gaat na …"* of *"Deze skill checkt of …"* en benoem wat er concreet wordt getoetst voor déze assistent.
     2. Beschrijf daarna het resultaat: *"Het resultaat is …"* (of *"Je krijgt …"*) — het tastbare product dat de gebruiker in handen krijgt en voor wie het bedoeld is.
     3. Gebruik namen en details uit de use case: de naam van de assistent, de organisatie, de doelgroep, de bronnen, de talen, de betrokken functionarissen. Vermijd jargon en vakafkortingen zonder uitleg.
   - **Waarom relevant**: koppel expliciet aan de use case — benoem het concrete gegeven (bijv. "de assistent verwerkt BSN-nummers", "het gaat om vergunningverlening", "burgers zien de interface") dat de skill noodzakelijk maakt.

   Voorbeeld (use case: VacciChat, een meertalige vaccinatiechatbot van GGD Rotterdam-Rijnmond):

   > **1. IAMA** — *vóór de bouw starten*
   >
   > **Wat doet deze skill** *(Controlelijst + Wegwijzer)*: Deze skill gaat na of de chatbot grondrechten van burgers raakt (privacy, non-discriminatie, toegang tot gezondheidszorg). Je beantwoordt screeningvragen en het resultaat is een ingevuld toetsingsdossier voor de FG en juridisch adviseur van de GGD.
   >
   > **Waarom relevant**: …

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

| Skill | Skillnaam | Type output | Wat doet deze skill? |
|---|---|---|---|
| IAMA — Grondrechten & Juridische Toetsing | `iama` | Wegwijzer + Controlelijst | Gaat na of de assistent grondrechten van burgers raakt (bijv. privacy, non-discriminatie, toegang tot dienstverlening). Je beantwoordt screeningvragen; het resultaat is een ingevuld toetsingsdossier voor de FG en juridisch adviseur van de organisatie. |
| EU AI Act — Hoog-Risico Classificatie | `ai-act-high-risk` | Wegwijzer + Risico-oordeel| Checkt of de assistent onder de hoog-risico categorie van de EU AI Act valt. Je krijgt een classificatie met onderbouwing en, als het hoog risico is, een concrete lijst verplichtingen waaraan de organisatie vóór go-live moet voldoen. |
| Privacy & Anonimisering | `privacy-anonimisering` | Bouwadvies + Controlelijst | Gaat na welke persoonsgegevens de assistent verwerkt en of dat AVG-proof is. Concreet advies over welke grondslag van toepassing is, wat er geanonimiseerd moet worden en wat de assistent niet mag bewaren van gebruikerssessies. |
| Menselijke Controle | `menselijke-controle` | Bouwadvies + Controlelijst | Checkt of er een werkend vangnet is als de assistent een fout antwoord geeft. Het resultaat is een escalatieprotocol: wie in de organisatie wordt gewaarschuwd, hoe een medewerker kan ingrijpen en wie verantwoordelijk is voor correcties. |
| RAG Pijplijn | `rag-pijplijn` | Bouwadvies | Gaat na hoe de assistent zijn antwoorden ophaalt uit officiële bronnen. Het resultaat is een blauwdruk voor de technische pipeline: hoe documenten worden opgesplitst en doorzocht, en hoe elk antwoord terugverwijst naar een officiële bron. |
| RAG Evaluatie | `rag-evaluatie` | Validatietool + Golden dataset | Checkt hoe goed de assistent vragen beantwoordt. Je bouwt een testset van echte vragen en meet automatisch of antwoorden kloppen en uit de juiste bron komen — als aantoonbaar bewijs van kwaliteit vóór uitrol. |
| Monitoring, Evaluatie en LLMOps | `llmops-monitoring` | Bouwadvies + Controlelijst | Gaat na of er zicht is op de kwaliteit van de assistent ná uitrol. Het resultaat is een dashboard waarmee de organisatie continu volgt welke antwoorden slecht scoren, waar de assistent vastloopt en hoe dat wordt verbeterd. |
| WCAG Toegankelijkheid | `wcag-accessibility` | Controlelijst | Checkt of de interface bruikbaar is voor mensen met een beperking, lage digitale vaardigheid of afhankelijkheid van een schermlezer. Het resultaat is een toegankelijkheidsverklaring die de organisatie wettelijk verplicht is te publiceren. |
| Organisatie Huisstijl | `organisatie-huisstijl` | Bouwadvies | Gaat na of de assistent visueel herkenbaar is als dienst van de organisatie. Het resultaat is een configuratiebestand met de kleuren, het lettertype en het logo van de organisatie, direct gekoppeld aan de interface. |
| Kleinste Model per Taak | `kleinste-model-per-taak` | Bouwadvies | Checkt of voor elke deeltaak van de assistent het juiste (en niet onnodig dure) AI-model wordt gebruikt. Het resultaat is een configuratiebestand dat per taak het meest passende model toekent. |
| Algoritmeregister Publicatie | `algoritmeregister-publicatie` | Inleverdocument | Gaat na of de assistent correct is geregistreerd in het Algoritmeregister van de Nederlandse overheid. Het resultaat is een ingevuld registratieformulier, klaar om te uploaden op het moment van go-live. |

## Afsluiting

Sluit altijd af met de volgende vraag aan de gebruiker, nadat de aanbevolen skills zijn gepresenteerd:

---

Geef aan welke vervolgstap je wilt zetten, geef als antwoord het bijbehorende cijfer:

1. Bouw de use case voor mij met de aanbevolen skills.
2. Start een of meer specifieke skills (of typ "alle" voor de volledige aanbevolen volgorde).
3. Geef aanvullende context mee die nog niet is besproken, zoals een bestaande repository, technische keuzes of organisatiespecifieke randvoorwaarden.
