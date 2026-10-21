# De huisstijl van een organisatie vinden

Lees dit wanneer je de huisstijl van een Nederlandse organisatie moet vinden en extraheren, of wanneer je moet bepalen wat je vraagt als er niets is gepubliceerd. Het werkt ook het voorbeeld van Gemeente Amsterdam van begin tot eind uit.

## Waar Nederlandse overheids-huisstijlen te vinden zijn

Zoek ongeveer in deze volgorde:

1. **Een bestaand NLDS-thema** — NL Design System Themes Storybook, de repository `nl-design-system/themes` en (voor het Rijk) de Rijkshuisstijl Community. Een officieel thema is de meest gezaghebbende en minst foutgevoelige bron. Zie `references/nl-design-system.md`.
2. **De eigen brandpagina's van de organisatie** — zoek op `<organisatie> huisstijl`, `<organisatie> stijlgids`, `<organisatie> merkbeleid`, `<organisatie> design system` of `<organisatie> brand guidelines`. Grotere gemeenten en ministeries publiceren vaak een levende stijlgids.
3. **developer.overheid.nl** — bevat soms links naar front-end- of design system-bronnen van een organisatie.

Geef de voorkeur aan officiële, actuele bronnen. Een Pinterest-bord, een oud logo op een derde site of een marketingcase van een bureau is **geen** gezaghebbende bron — benoem dat onderscheid expliciet wanneer je rapporteert wat je vond.

## Wat je moet extraheren

- **Kleuren** — primair, secundair/accent en een neutraal palet (achtergrond, surface, border, tekst). Leg exacte hexwaarden vast en, waar vermeld, welke kleur waarvoor bedoeld is (ga er niet vanuit dat de felste kleur de tekstkleur is).
- **Typografie** — fontfamilies voor koppen en body, gewichten, en vooral **hoe je het font legaal verkrijgt** (veel overheidsfonts zijn gelicentieerd en alleen op aanvraag voor leveranciers beschikbaar). Leg ook een zinnige fallback stack vast.
- **Logo** — het officiële asset (bij voorkeur SVG), plus gebruiksregels: clear space, minimale grootte, toegestane varianten en wat je er *niet* mee mag doen.
- **Spacing / vorm** — border-radius- en spacingconventies als die zijn gespecificeerd; ze dragen veel van het "gevoel".
- **Varianten** — eventuele dark-mode- of high-contrast-versies.

## Uitgewerkt voorbeeld: Gemeente Amsterdam

- **Levende stijlgids:** Stijlweb — https://www.amsterdam.nl/stijlweb/ (de ene, onderhouden bron voor de Amsterdamse huisstijl).
- **Online merkbeleid:** https://www.amsterdam.nl/digitalservices/online-beleid/merkbeleid/ — legt vast dat alle onderdelen hetzelfde logo en dezelfde huisstijl gebruiken en dat de gemeente via één website communiceert (Amsterdam.nl). De design-systemregels voor online media staan hier.
- **Handboek Huisstijl:** https://www.amsterdam.nl/handboekhuisstijl/ — gedetailleerde layout- en ontwerpregels (logobalk, plaatsingsgrid op basis van de kruisen, enzovoort).
- **Lettertype:** **Amsterdam Sans** — een maatwerkfont van Bold Monday met Thonik, opvolger van Avenir en geoptimaliseerd voor digitaal gebruik. Leveranciers downloaden het via de lettertypepagina op Stijlweb (gelicentieerd — host het niet zelf zonder het recht daartoe).
- **Kernkleuren:** **Amsterdam rood** en **zwart** (het rood plus de drie Andreaskruisen uit het stadswapen vormen de kern van de identiteit).
- **Logo:** de drie Andreaskruisen met woordmerk; het handboek specificeert de exacte variant en het plaatsingsgrid. Gebruik het officiële asset; maak het nooit na.
- **NLDS:** Amsterdam is een van de organisaties waarvoor actief NLDS-componenten worden gebouwd, dus controleer eerst of er al een Amsterdams thema/tokenset bestaat voordat je zelf iets afleidt.

Let erop hoe het voorbeeld de regels onderstreept: kleuren en kruisen zijn beschermde identiteit, het font is gelicentieerd (download via de officiële pagina, maak het niet na) en de gezaghebbende bron is één onderhouden stijlgids — niet wat een zoekmachine als eerste toont.

## Als er niets is gepubliceerd

Vraag de ontwikkelaar om de checklist uit `SKILL.md` ("Wat je vraagt als er niets is gepubliceerd"): logobestanden, primaire/secundaire kleuren, neutraal palet, fonts voor koppen/body (en waar die te verkrijgen zijn), spacing/radiusgevoel en eventuele dark/high-contrast-variant. Is de organisatie klein, heeft zij echt geen huisstijl en is zij niet gebonden aan een overheidshuisstijl, dan mag je een neutrale toegankelijke default voorstellen — maar zeg er expliciet bij dat dit een voorstel is en niet het officiële merk van de organisatie.

## Discipline rond bevestigen

Wat je ook vindt, leg het terug vóór toepassing: de bron-URL, de kleuren, het font, het logo. Vraag expliciet akkoord. Merkwaarden van het web zijn vaak verouderd of onofficieel, en een overheidsinterface met de verkeerde identiteit is een vertrouwensprobleem. Fabriqueer nooit waarden om een gat te vullen — vraag liever door.

## Bronnen

- Gemeente Amsterdam — Stijlweb: https://www.amsterdam.nl/stijlweb/
- Gemeente Amsterdam — online merkbeleid: https://www.amsterdam.nl/digitalservices/online-beleid/merkbeleid/
- Gemeente Amsterdam — Handboek Huisstijl: https://www.amsterdam.nl/handboekhuisstijl/
- NL Design System: https://nldesignsystem.nl/
- NLDS themes: https://github.com/nl-design-system/themes
