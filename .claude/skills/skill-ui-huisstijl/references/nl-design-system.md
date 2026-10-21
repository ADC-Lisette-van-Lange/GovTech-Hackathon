# NL Design System (NLDS) — hoe theming werkt

Lees dit wanneer je een huisstijl via NLDS toepast: het legt het tokenmodel uit, waar je bestaande thema's vindt, hoe je er zelf een bouwt en welke licentieregels je moet respecteren.

## Wat NLDS is

NLDS is geen enkel, vast design system — het is een **architectuur en community**: een set standaarden, processen en gedeelde bouwblokken die elke overheidsorganisatie kan adopteren en thematiseren naar de eigen huisstijl. De componenten zijn **white-label**: ze worden geleverd zonder eigen huisstijl, en je past de identiteit van een organisatie toe via **design tokens** (CSS custom properties die ontwerpkeuzes zoals kleuren, fonts en spacing vastleggen). De opbrengst daarvan is dat dezelfde componentcode herbruikbaar wordt tussen organisaties, terwijl een organisatie de eigen huisstijl kan toepassen met weinig of geen componentontwikkeling — vaak alleen via een CSS-tokenbestand.

NLDS geeft je drie dingen:
1. **Een methode om huisstijl toe te passen** — design tokens.
2. **Infrastructuur om werk te testen, delen en uit te rollen** — een voorbeeldrepository met Storybook en visual-regression-tests.
3. **Een stijlgids** om de huisstijl van de organisatie consequent te gebruiken.

## Het tokenmodel met drie lagen: Brand → Common → Component

Een design token is een `name` met een `value` (bijvoorbeeld `link.color` → een blauwtint). De naam blijft gelijk tussen organisaties; de waarde verandert per thema. NLDS ordent tokens in drie lagen:

- **Brand tokens** — de *ruwe* waarden van de organisatie: specifieke kleuren, fontfamilies, border radii. Naamgeving is hier vrij; dit zijn de enige waarden die per organisatie verschillen. Elke huisstijl is in feite een kleurenpalet plus één of meer lettertypes — NLDS noemt deze *brand identity design tokens*, meestal verkort tot "brand tokens".
- **Common tokens** — de *semantische*, gedeelde ontwerpbeslissingen met gestandaardiseerde, voorspelbare namen waar NLDS-componenten echt naar verwijzen (zodat componenten herbruikbaar blijven over alle thema's heen). Hun waarde komt uit de Brand-laag.
- **Component tokens** — alles wat één component nodig heeft (bijvoorbeeld de achtergrond van een knop of de foutborder van een tekstveld). Die waarden komen uit de Common-laag, en soms direct uit Brand.

De kernbeweging bij theming: **definieer de Brand-tokens van de organisatie en koppel ze aan de Common-tokens.** Omdat componenten Common-tokens lezen, past de hele interface — knoppen, formulieren, navigatie — zich daarna automatisch aan de huisstijl aan.

## Waar je bestaande thema's vindt (probeer dit vóór je zelf iets bouwt)

- **NL Design System Themes Storybook** — dé plek om te zien welke organisatiethema's al bestaan.
- **`nl-design-system/themes`** (https://github.com/nl-design-system/themes) — design tokens en thema's voor organisaties zonder eigen Storybook; `proprietary/example-design-tokens/` bevat een template en Nederlandstalige instructies om een nieuw thema toe te voegen.
- **Rijkshuisstijl Community** (https://github.com/nl-design-system/rijkshuisstijl-community) — een open-source implementatie van de Rijkshuisstijl als NLDS-componenten. (Door de community onderhouden; niet formeel bekrachtigd door Algemene Zaken.)

Bestaat er al een officieel thema voor de doelorganisatie, hergebruik dan die tokens in plaats van ze opnieuw af te leiden.

## Hoe je een thema bouwt als er nog geen bestaat

1. Start met de repository met het **example template** op GitHub (daarin zitten structuur, Storybook en tokenbestanden al klaar om in te vullen).
2. Vul de **Brand-tokens** van de organisatie met de echte kleuren en fonts (uit de stijlgids, of uit waarden die de ontwikkelaar aanlevert).
3. **Koppel** de Brand-tokens aan de Common-tokens die componenten verwachten.
4. Laad het resulterende CSS-tokenbestand in de applicatie; de NLDS-componenten nemen de huisstijl dan over zonder per-component restyling.

`templates/theme-tokens.css.template` in deze skill geeft hiervoor een startskelet.

## Componentvolwassenheid (Estafettemodel)

NLDS volgt de volwassenheid van componenten met het *Estafettemodel*. De hoogste status ("Hall of Fame") betekent dat een component stabiel en definitief is, **aantoonbaar toegankelijk en herbruikbaar**, en in productie draait bij **minstens twee organisaties met verschillende huisstijlen**. Geef de voorkeur aan volwassen componenten; behandel vroege stadia als voorlopig.

## Licenties en intellectueel eigendom

- De NLDS-**componenten** zijn open source onder **EUPL 1.2**.
- De **huisstijl die erop wordt toegepast** is intellectueel eigendom van de organisatie. Je mag NLDS zonder eigen thema alleen gebruiken met **toestemming van de maker van het thema** — bijvoorbeeld: het design system van Gemeente Utrecht is auteursrechtelijk beschermd. Een component of thema van een andere organisatie gebruiken laat je interface er bovendien uitzien als *die* organisatie, en dat is meestal niet de bedoeling.
- **Logo's en maatwerkfonts zijn apart beschermd / gelicentieerd** (zoals Amsterdam Sans). Verwijs naar officiële assets vanuit de officiële bron; host of herschep ze niet zonder het recht daartoe.

Dus: bouw het eigen thema van de *doelorganisatie*; til dat van een ander niet over.

## Waarom dit ook toegankelijkheid helpt

Een belangrijke reden om NLDS te verkiezen is dat de componenten gebouwd zijn met toegankelijkheid in gedachten, en dat volwassen componenten daarop zijn geverifieerd. Van daaruit starten voorkomt veel WCAG-fouten voordat ze ontstaan — maar het ontslaat je **niet** van het controleren van de huisstijlkeuzes zelf (vooral kleurcontrast). Zie `wcag-accessibility`.

## Bronnen

- NL Design System: https://nldesignsystem.nl/
- Design tokens (handbook): https://nldesignsystem.nl/handboek/huisstijl/design-tokens/
- Design tokens (meedoen / contributor docs): https://nldesignsystem.nl/meedoen/design-tokens/
- Developer handbook — architecture: https://nldesignsystem.nl/handboek/developer/architectuur/
- NLDS on developer.overheid.nl: https://developer.overheid.nl/kennisbank/front-end/nl-design-system/
- Themes repo: https://github.com/nl-design-system/themes
- Rijkshuisstijl Community: https://github.com/nl-design-system/rijkshuisstijl-community
