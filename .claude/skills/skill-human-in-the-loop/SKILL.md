---
name: menselijke-controle
description: "Gebruik deze skill wanneer je een digitale assistent ontwerpt of bouwt en wilt borgen dat een mens de controle houdt. Elke oplossing moet een human-in-the-loop OPTIE hebben — een echte manier om te beoordelen, in te grijpen, te overrulen of over te nemen — en HOOG-RISICO oplossingen moeten VERPLICHT, niet-omzeilbaar toezicht hebben voordat beslissingen effect krijgen. De skill helpt het juiste toezichtmodel te kiezen (human in / on / above / before the loop), maakt dat toezicht betekenisvol in plaats van een papieren vinkje, en bouwt override- en escalatiepaden in architectuur en UI. Triggers zijn onder meer 'human in the loop', 'HITL', 'menselijke controle', 'menselijk toezicht', 'human oversight', 'escalation', 'override', 'stop button', 'approval step', 'automated decision', 'geautomatiseerde besluitvorming', 'AVG art. 22', 'AI Act article 14', of het afronden van een assistent die beslissingen over mensen ondersteunt. Rond niets af zonder menselijk controlepad — standaard optioneel, verplicht bij hoog risico."
---

# Menselijke controle over de assistent

Een digitale assistent mag werk ondersteunen, maar mag nooit volledig autonoom beslissingen nemen die burgers direct raken. Twee wettelijke kaders onderbouwen dat: **AVG art. 22** (mensen hebben het recht niet uitsluitend aan geautomatiseerde besluitvorming met ingrijpende gevolgen te worden onderworpen) en **EU AI Act art. 14** (hoog-risico systemen moeten effectief menselijk toezicht mogelijk maken). Deze skill zorgt ervoor dat een mens daadwerkelijk de controle kan houden over de oplossing die je bouwt — en dat die controle echt is, niet slechts een formaliteit.

## De twee regels die deze skill afdwingt

1. **Elke oplossing krijgt een human-in-the-loop *optie*.** Wat je met deze skill bouwt moet een echte manier bevatten voor een mens om te beoordelen, in te grijpen, te overrulen of over te nemen — een escalatiepad naar een mens, een override-/stopbediening en de mogelijkheid om de output van de assistent terzijde te leggen. Dit geldt ook voor laag-risico assistenten: een menselijke fallback moet bestaan en bereikbaar zijn.
2. **Hoog-risico oplossingen krijgen *verplicht*, niet-omzeilbaar menselijk toezicht.** Als de oplossing hoog risico is, moet een mens in de lus zitten **voordat een beslissing effect krijgt**, en die stap mag niet stilzwijgend worden uitgeschakeld of overgeslagen. Haal de risicoclassificatie op via de **`ai-act-high-risk`** skill; als het hoog risico is (of beslissingen over mensen ondersteunt in de zin van AVG art. 22), is human-in-the-loop verplicht en niet optioneel. Leg dit vast in het toezichtplan en, voor publieke organisaties, ook in de FRIA (zie de `skill-iama`).

Kun je niet vaststellen of de oplossing hoog risico is, behandel het toezicht dan als verplicht totdat de classificatie iets anders uitwijst.

## Kies het toezichtmodel per use case

Pas niet blind één patroon toe — kies bewust, gestuurd door risico, systeemtype en levenscyclusfase (definities in `references/oversight-models-and-meaningfulness.md`):

- **Human in the loop** — een mens beoordeelt elke relevante output *voordat* een beslissing wordt genomen. De standaard voor hoog risico en voor beslissingen over individuen.
- **Human on the loop** — een mens monitort en kan ingrijpen. Alleen acceptabel met concrete interventiedrempels (zie de waarschuwing voor schijn-toezicht hieronder).
- **Human above the loop** — een mens stuurt op strategisch en ethisch niveau.
- **Human before the loop** — ethische en juridische randvoorwaarden worden vooraf in het systeem ingebouwd.

Bij hoog volume verschuift toezicht van de individuele beslissing naar het **beslissysteem als geheel** — doelen, normen, data, uitzonderingen, foutpercentages, escalaties, audits en stopknoppen. Ontwerp daarvoor, niet alleen voor één beoordelaar die op "goedkeuren" klikt.

## Maak het toezicht betekenisvol, geen afvinkhandeling

Hier gaat menselijke controle meestal mis. Houd daarom deze lijnen vast:

- **Grijp op het juiste moment in.** Controle *nadat* het systeem al heeft gehandeld, controleert niets. Bij hoog risico handelt de mens vóórdat de beslissing effect krijgt.
- **Stel concrete interventiedrempels vast.** "Er kijkt een mens mee" is schijn-toezicht als dat neerkomt op vluchtig dashboards bekijken. Definieer de precieze condities (vertrouwen onder X, bepaalde casustypen, gemarkeerde risico's) waarbij een mens *moet* ingrijpen.
- **De beoordelaar moet kunnen ingrijpen — en daartoe vrij zijn.** Toezicht is alleen echt als iemand het systeem technisch en organisatorisch kan stoppen, output terzijde kan leggen of een beslissing kan terugdraaien. Bouw een werkende stop/override en zorg dat beoordelaars niet worden benadeeld als zij tegen het systeem ingaan.
- **Let op afstempelgedrag.** Als beoordelaars bijna nooit afwijken van de output van de assistent, is dat een signaal dat er feitelijk geen menselijke interventie is — monitor de afwijkingsgraad en pas het proces aan als die bijna nul is. Ontwerp tegen automation bias (toon onzekerheid, houd suggesties achter totdat de mens zelf een eerste oordeel heeft gevormd, enzovoort).
- **Toets alle vier dimensies.** De Autoriteit Persoonsgegevens benadert betekenisvolle tussenkomst via **mens, technologie & ontwerp, proces en governance**. Een controlepunt dat sterk is op één dimensie maar faalt op een andere, is niet betekenisvol — verifieer alle vier.

## Bepaal wat het systeem nooit alleen mag beslissen

Leg per use case vast welke beslissingen **altijd** door een mens worden genomen, ook als de assistent adviseert — en zorg dat die grens in de praktijk standhoudt. Formele documentatie is niet genoeg als beoordelaars structureel de output overnemen zonder zelfstandig oordeel.

## Bouw dit in de oplossing in

Het controlepad is onderdeel van de oplevering, geen beleidsvoetnoot:

- een bereikbaar **escalatie- / overdrachtspad naar een mens** (gekoppeld aan je foutafhandeling: overdracht na moeilijkheden, niet pas als de gebruiker erom vraagt);
- een **override- / stopbediening** die de toezichthouder echt kan gebruiken, zichtbaar in de UI (stem af met de skills `wcag-accessibility` en `organisatie-huisstijl` zodat dit toegankelijk en in huisstijl is);
- **routeringsdrempels** die laagvertrouwen- of hoog-stakes cases naar een mens sturen (dit past bij een select-then-route / model-routing-opzet);
- **logging van menselijke beslissingen** (wie beoordeelde, wat wijzigde, wanneer) voor auditability;
- heldere **verantwoordelijkheden** — nooit één persoon voor de volledige controle. Leg in een RACI/VERI-matrix vast wie per fase verantwoordelijk is, wie eindverantwoordelijk is voor afwijkend gedrag en wie signalen uit operatie oppakt. Schuif procesverantwoordelijkheid niet af op de individuele beoordelaar.

Leg dit alles vast in `templates/human-oversight-plan.md` (dit voedt ook sectie 5 van het toetsingsdossier uit `skill-iama`).

## Noem het niet af zonder controlepad

Voordat je de oplossing als afgerond beschouwt, bevestig je dat het menselijke controlepad bestaat en werkt: optioneel voor laag risico, verplicht en niet-omzeilbaar voor hoog risico. Ontbreekt het, bouw het dan; en als het om hoog risico gaat en toezicht kan worden overgeslagen, dan is dat een blocker, geen nice-to-have.

## Bronnen

- Algoritmekader — Menselijke controle over algoritmes: https://minbzk.github.io/Algoritmekader/onderwerpen/menselijke-controle/
- Algoritmekader — Betekenisvolle menselijke tussenkomst (maatregel): https://minbzk.github.io/Algoritmekader/voldoen-aan-wetten-en-regels/maatregelen/6-imp-03-menselijke-tussenkomst/index.html
- Autoriteit Persoonsgegevens — Betekenisvolle menselijke tussenkomst: https://www.autoriteitpersoonsgegevens.nl/actueel/betekenisvolle-menselijke-tussenkomst-bij-algoritmische-besluitvorming
- EU AI Act art. 14 (human oversight): https://artificialintelligenceact.eu/article/14/
- AVG/GDPR art. 22 (automated individual decision-making): https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679
