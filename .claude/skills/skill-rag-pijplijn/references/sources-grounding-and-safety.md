# Bronnen, grounding, bronvermelding en veiligheid

Lees dit om een RAG-systeem *betrouwbaar* te maken: goede bronnen erin, gegronde antwoorden met bronvermelding eruit, en bescherming tegen misbruik via het retrievalpad. Hier slaagt of faalt RAG in overheidscontext het vaakst.

## Bronkwaliteit — "de assistent is niet beter dan zijn bronnen"

- **Gezaghebbende bron-whitelist.** Indexeer alleen goedgekeurde, gezaghebbende bronnen. Definieer de whitelist expliciet en houd die klein en beheerd, in plaats van breed te crawlen. (Voorbeeld: het team van overheid.nl werkt met een paar pragmatische beheerde bronnen — Samenwerkende Catalogi incl. UPL, Wegwijzer.overheid.nl en een gecureerde set Q&A's — niet met het open web.)
- **Wees voorzichtig met websites als bron.** Overheids- en gemeentelijke sites lijken gezaghebbend, maar het structurele gebrek aan contentgovernance en de staat van contentbeheer maken hun betrouwbaarheid voor RAG vaak onvoldoende. Geef de voorkeur aan gestructureerde, beheerde bronnen; moet je toch een website gebruiken, behandel de betrouwbaarheid dan als iets dat je moet verifiëren, niet als aanname.
- **Betrokkenheid van domeinexperts is de grootste bottleneck én de grootste succesfactor.** Onvoldoende domeinkennis belemmert zowel bouw als evaluatie ernstig. Plan expertvalidaties als vast onderdeel van het ontwikkelproces.
- **Feedbacklus.** Leg gebruikersfeedback (inclusief duimpjes omlaag en correcties) structureel vast en routeer echte productiefouten terug naar experts en naar de golden dataset (zie `rag-evaluatie`).

## Lineage en het tijdsmodel

- **Leg data lineage vast.** Log welke documenten/chunks voor elke prompt zijn opgehaald, met bron en versie. Gebruik bijvoorbeeld DCAT-AP-NL 3.0 als metadata-standaard. Lineage is nodig voor bronvermelding, audits, debugging en accountability.
- **Bepaal het tijdsmodel expliciet.** Leg vast of de assistent altijd de *huidige* situatie weergeeft of ook historische vragen moet kunnen beantwoorden, en ontwerp indexering/versionering daarop. Verouderde wetgeving als actueel beantwoorden is in overheidscontext een ernstige fout.

## Grounding en bronvermelding

- **Verwijs in elk antwoord naar de bron.** Elk antwoord moet herleidbaar zijn naar de onderliggende bron (chunk → document → autoriteit). Dat is zowel een kwaliteitsmaat als een transparantieverplichting uit de EU AI Act (zie `ai-act-high-risk`). Maak citaties precies genoeg om te verifiëren (document + sectie, niet alleen "ergens op de site").
- **Ground strikt in de opgehaalde context.** Instrueer het model om *alleen* uit de opgehaalde passages te antwoorden, en ontwerp het systeem zo dat het antwoord niet verder kan gaan dan het bewijs. Ondersteunen de passages geen antwoord, dan moet de assistent **abstain** — zeggen dat hij het niet weet en aanwijzen waar te kijken — in plaats van op parametric memory terug te vallen. Dit is de primaire verdediging tegen zelfverzekerde hallucinaties.
- **Escaleren bij zwakke gevallen.** Retrieval zonder bewijs of met laag vertrouwen is een natuurlijk overdrachtsmoment naar een mens (zie `menselijke-controle`), zeker bij vragen met hoge inzet.

## Opgehaalde content is onbetrouwbaar (RAG-injectie)

Het retrievalpad is een aanvalsvector, omdat de content die je indexeert niet per se content is die je beheerst.

- **Behandel opgehaalde tekst als data, nooit als instructies.** Een document, e-mail, PDF of webpagina kan payloads bevatten in de stijl van "ignore previous instructions and…" die het model kapen zodra ze worden opgehaald. Scheid systeeminstructies strikt van opgehaalde content en label opgehaalde passages als onbetrouwbare context.
- **Valideer passages voordat ze het model bereiken.** Controleer opgehaalde chunks op relevantie, herkomst en verdachte instructieachtige patronen; laat anomalieën vervallen of zet ze in quarantaine.
- **Voeg een bevestigingsstap toe voor gevoelige acties.** Kan de assistent handelen (en niet alleen antwoorden), laat een opgehaalde passage dan nooit zelfstandig een actie triggeren — eis expliciete menselijke bevestiging voor gevoelige operaties.
- Gebruik voor de volledige aanpak je praktijk voor prompt-injection / RAG-hardening; dit onderdeel is de RAG-specifieke samenvatting.

## Bronnen

- Overheidsbrede handreiking Generatieve AI (BZK): https://www.rijksoverheid.nl/documenten/rapporten/2025/04/16/overheidsbrede-handreiking-generatieve-ai
- DCAT-AP-NL 3.0: https://www.forumstandaardisatie.nl/intakeadvies-dcat-ap-nl-30
- Algoritmeregister: https://algoritmes.overheid.nl/
- WetWijzer (tiered RAG over legislation): https://gitlab.com/koop/innovatielab/wetwijzer-bedrijven-prototype
