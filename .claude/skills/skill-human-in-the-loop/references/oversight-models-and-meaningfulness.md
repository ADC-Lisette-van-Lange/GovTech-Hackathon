# Toezichtmodellen, betekenisvolle tussenkomst en de juridische koppeling

Lees dit om een toezichtmodel te kiezen en om te beoordelen of de ontworpen controle ook echt betekenisvol is. Dit is oriëntatie, geen juridisch advies — de verplichting en de toereikendheid ervan moeten door compliance/juridisch en de FG/DPO worden bevestigd.

## De vier toezichtmodellen

Kies bewust per use case; de juiste keuze hangt af van het systeemtype, het risico en de levenscyclusfase. De modellen sluiten elkaar niet uit — een systeem combineert er vaak meerdere.

- **Human in the loop (HITL).** Een mens beoordeelt elke relevante output *voordat* een beslissing wordt genomen of actie volgt. Hoogste mate van waarborg; de standaard voor hoog-risico systemen en voor beslissingen met significante gevolgen voor individuen.
- **Human on the loop (HOTL).** Een mens monitort de werking en kan ingrijpen, maar het systeem handelt zonder goedkeuring per geval. Alleen acceptabel met **concrete interventiedrempels** en een echte mogelijkheid om het systeem te stoppen — anders vervalt het tot schijn-toezicht.
- **Human above the loop.** Een mens stuurt op strategisch en ethisch niveau — doelen, normen en grenzen — en beoordeelt geaggregeerd gedrag in plaats van individuele outputs.
- **Human before the loop.** Ethische en juridische overwegingen worden vooraf in het systeem ingebouwd (beperkingen, weigeringen, guardrails), zodat bepaalde slechte uitkomsten al constructief worden voorkomen.

### Wanneer is human-in-the-loop verplicht (en niet alleen optioneel)?

- Het systeem is **hoog risico** onder de EU AI Act (Annex III) → **art. 14** vereist effectief menselijk toezicht; voor publieke deployers is dit onderdeel van de **FRIA uit art. 27**. Gebruik `ai-act-high-risk` en `skill-iama`.
- Het systeem produceert een **uitsluitend geautomatiseerde beslissing met juridische of vergelijkbaar significante gevolgen** voor een persoon → **AVG art. 22**: er moet betekenisvolle menselijke tussenkomst zijn, of een erkende uitzondering die juridisch is onderbouwd.
- Bij twijfel behandel je toezicht als verplicht totdat de classificatie anders uitwijst.

Optionele maar aanbevolen HITL blijft elders ook relevant: zelfs een laag-risico assistent heeft een bereikbare menselijke fallback nodig.

## Volume verandert waar toezicht landt

Elke output één voor één beoordelen schaalt niet. Bij hoog volume verschuift het controlepunt van de **individuele beslissing** naar het **beslissysteem als geheel**: doelen, normen, datakwaliteit, gedefinieerde uitzonderingen, foutpercentages, escalatieroutes, audits en stopknoppen. Ontwerp toezicht op dát niveau — met steekproeven, drempels en monitoring — in plaats van te doen alsof iemand alles leest.

## Betekenisvol versus schijn-toezicht

Een controlepunt kan op papier bestaan en in de praktijk niets voorstellen. Toets het aan deze punten:

- **Juiste moment** — interventie vindt plaats vóórdat de beslissing effect krijgt, niet pas als audit achteraf.
- **Concrete drempels** — specifieke, vastgelegde voorwaarden activeren verplichte menselijke actie (laag vertrouwen, casustype, gemarkeerd risico).
- **Echte handelingsmacht** — de beoordelaar kan het systeem technisch en organisatorisch stoppen, output terzijde leggen of een beslissing terugdraaien, en wordt daar niet voor gestraft.
- **Onafhankelijk oordeel** — beoordelaars wijken soms daadwerkelijk af van het systeem. Een afwijkingsgraad dicht bij nul is een alarmsignaal voor afstempelgedrag; monitor dit en pas het proces aan. Ontwerp tegen automation bias (bijvoorbeeld door onzekerheid te tonen of de mens eerst een oordeel te laten vormen).
- **De grens houdt stand** — de beslissingen waarvan je zei dat een mens ze altijd moest nemen, worden in de praktijk ook echt door een mens genomen.

### De vier dimensies van de Autoriteit Persoonsgegevens

De AP benadert betekenisvolle menselijke tussenkomst via vier dimensies. Sterkte op één dimensie compenseert geen tekort op een andere:

1. **Mens** — competentie, bevoegdheid, tijd en bereidheid om in te grijpen.
2. **Technologie & ontwerp** — het systeem toont wat de mens nodig heeft en biedt werkende override-/stopbediening.
3. **Proces** — duidelijke interventiemomenten, drempels en escalatieprocedures.
4. **Governance** — rollen, accountability en monitoring die het toezicht ook op termijn eerlijk houden.

## Verantwoordelijkheden — nooit één persoon alleen

Leg in een RACI- of VERI-matrix vast wie verantwoordelijk is voor menselijke controle **per levenscyclusfase**, wie uiteindelijk accountable is als het systeem onverwacht gedrag vertoont, en wie het aanspreekpunt is voor signalen uit de operatie. Schuif verantwoordelijkheid voor het hele controleproces niet af op de individuele beoordelaar — dat is zowel onrechtvaardig als ineffectief.

## Wat je moet bouwen (ontwerpchecklist)

- Bereikbare escalatie / overdracht naar een mens (proactief, niet alleen op verzoek van de gebruiker).
- Een werkende override- / stopbediening, toegankelijk zichtbaar in de UI.
- Routeringsdrempels die laagvertrouwen- of hoog-stakes cases naar een persoon sturen.
- Logging van menselijke beslissingen (wie, wat wijzigde, wanneer) voor auditability.
- Monitoring van de afwijkingsgraad en of de nooit-alleen-beslissen-grens standhoudt.

## Bronnen

- Algoritmekader — Menselijke controle: https://minbzk.github.io/Algoritmekader/onderwerpen/menselijke-controle/
- Algoritmekader — Betekenisvolle menselijke tussenkomst: https://minbzk.github.io/Algoritmekader/voldoen-aan-wetten-en-regels/maatregelen/6-imp-03-menselijke-tussenkomst/index.html
- Algoritmekader — Rollen en verantwoordelijkheden: https://minbzk.github.io/Algoritmekader/voldoen-aan-wetten-en-regels/maatregelen/2-owp-01-rollen-en-verantwoordelijkheden/
- Autoriteit Persoonsgegevens — Betekenisvolle menselijke tussenkomst: https://www.autoriteitpersoonsgegevens.nl/actueel/betekenisvolle-menselijke-tussenkomst-bij-algoritmische-besluitvorming
- EU AI Act art. 14: https://artificialintelligenceact.eu/article/14/
