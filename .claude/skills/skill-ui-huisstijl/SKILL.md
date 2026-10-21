---
name: organisatie-huisstijl
description: "Gebruik deze skill wanneer je een gebruikersgerichte interface van een digitale assistent bouwt of stijlt en de huisstijl / corporate identity van een organisatie moet toepassen — kleuren, typografie en logo. De skill zoekt de officiële huisstijl van de organisatie op (bij voorkeur een bestaand NL Design System-thema, daarna de brand/style guide) en drukt die uit als design tokens. Triggers zijn onder meer 'huisstijl', 'house style', 'corporate identity', 'branding', 'brand', 'logo', 'kleuren', 'colours', 'lettertype', 'font', 'design tokens', 'NL Design System', 'NLDS', 'make it look like [organisation]', 'in de stijl van [gemeente/organisatie]' of elk UI-werk gekoppeld aan een genoemde overheidsorganisatie of andere organisatie, ook als styling niet expliciet is gevraagd. Gebruik deze skill NIET voor backend, API, data, model of infrastructuur zonder gebruikersoppervlak."
---

# Organisatiehuisstijl voor assistentinterfaces

Een digitale assistent voor een publieke organisatie moet eruitzien en aanvoelen als die organisatie zelf — burgers vertrouwen een interface die zichtbaar bij hun gemeente of uitvoeringsorganisatie hoort, en een off-brand interface oogt al snel onbetrouwbaar of zelfs nep. Deze skill past de **huisstijl** van een organisatie toe: kleuren, typografie, logo en spacing. Voor de Nederlandse overheid is het juiste voertuig het **NL Design System (NLDS)**: white-label componenten die op toegankelijkheid zijn getest en die je per organisatie thematiseert met **design tokens**. Deze skill vindt de huisstijl van de organisatie (of vraagt ernaar) en vertaalt die naar zulke tokens, waarna de interface ze gebruikt.

## Eerst: is dit van toepassing, en voor welke organisatie?

Gebruik deze skill alleen wanneer je werk een gebruikersgericht oppervlak oplevert (chat/chatbot-UI, webapp, webpagina, formulier, gerenderde e-mail, burgergericht document). Is er geen UI — backend, API, datapijplijn, model/prompt, infrastructuur — dan is er niets om te branden; sla de skill dan over.

Je moet ook weten **voor welke** organisatie de assistent bedoeld is. Is de interface gebruikersgericht maar wordt er geen organisatie genoemd, stel dan eerst één vraag: *"Voor welke organisatie is deze assistent? Dan stem ik de huisstijl daarop af."* Ga niet gokken, en pas ook niet stilzwijgend een generieke stijl toe — de verkeerde gemeentelijke identiteit op een overheidsdienst is erger dan even doorvragen.

## Geef de voorkeur aan het NL Design System

Restyle componenten niet met de hand. NLDS-componenten zijn **white-label en al getest op toegankelijkheid**, en nemen de identiteit van een organisatie puur over via een drielaags tokenmodel — **Brand → Common → Component**. Je levert de *Brand*-tokens van de organisatie aan (de ruwe kleuren en lettertypes), koppelt die aan de *Common* (semantische) tokens, en de hele interface — knoppen, formulieren, navigatie — past zich automatisch aan. Bouwen op NLDS neemt het toegankelijkheidswerk mee en verwijdert hele klassen aan maatwerk-stylingbugs (daarom beveelt ook de `wcag-accessibility` skill NLDS aan). Lees `references/nl-design-system.md` voor het tokenmodel, waar thema's leven, hoe je er een bouwt en welke licentieregels gelden.

## Vind de huisstijl — een ladder, beste bron eerst

Werk van boven naar beneden en stop op de eerste trede die een **gezaghebbend** resultaat oplevert. Welke trede je ook gebruikt, bevestig die altijd vóór toepassing (zie hieronder).

1. **Een bestaand NLDS-thema voor deze organisatie.** Controleer de NL Design System Themes Storybook en de repository `nl-design-system/themes` — en voor het Rijk de Rijkshuisstijl Community. Bestaat er een officieel thema, gebruik dan direct de design tokens daarvan: dat is gezaghebbend, onderhouden en al toegankelijkheidsbewust. Dit is de beste uitkomst — herontwerp geen thema dat al bestaat.
2. **De eigen brand- of stijlgids van de organisatie.** Zoek de officiële *huisstijl* / *stijlgids* / *merkbeleid* en haal daaruit: primaire en secundaire kleuren (in hex), typografie (fontfamilies en hoe je ze legaal verkrijgt), het officiële logo (asset plus gebruiksregels), en eventuele spacing- of border-radiusconventies. (Voorbeeld: de levende stijlgids van Gemeente Amsterdam is **Stijlweb**; het lettertype is **Amsterdam Sans** en de kernkleuren zijn **Amsterdam rood en zwart**. Zie `references/finding-house-styles.md`.)
3. **Vraag het de ontwikkelaar.** Levert geen van beide een betrouwbare bron op, vraag dan om die aan te leveren — gebruik daarvoor de concrete checklist hieronder.

**Laat altijd zien wat je hebt gevonden en vraag expliciete bevestiging voordat je het toepast** — de bron-URL, de kleuren, het lettertype, het logo. Gescrapete of afgeleide brandwaarden zijn vaak fout, verouderd of afkomstig van een onofficiële pagina, en ze stil toepassen kan leiden tot de verkeerde merkidentiteit of schending van brandbeleid. Kun je in deze omgeving niet browsen, sla dan direct over op het vragen aan de ontwikkelaar; fabriceer nooit brandwaarden om een gat op te vullen.

## Wat je vraagt als er niets is gepubliceerd

Als er geen bruikbare gepubliceerde huisstijl is, vraag de ontwikkelaar dan om:

- het **logo** als officiële bestanden (bij voorkeur SVG), inclusief clear-space- en gebruiksregels;
- de **primaire** en **secundaire/accent**-kleuren in hex;
- een **neutrale / achtergrond**-palette (surfaces, borders, tekst);
- de **font family** voor koppen en bodytekst — en waar die legaal te verkrijgen is (veel overheidsfonts zijn gelicentieerd en alleen voor leveranciersdownload beschikbaar);
- het gevoel van **border-radius / spacing** (strak en formeel, of juist zacht en afgerond);
- eventuele **dark mode**- of **high-contrast**-varianten die nodig zijn.

Bouw daarna het thema op basis van die waarden.

## Druk dit uit als design tokens, nooit als hardcoded waarden

Maak een tokenbestand aan (start met `templates/theme-tokens.css.template`): zet de ruwe waarden van de organisatie in Brand-tokens, en koppel die vervolgens aan de NLDS Common-tokens zodat elke component ze oppikt. Tokens houden de merkidentiteit verwisselbaar, consistent over de hele interface en themeable (light / dark / high-contrast); `#EC0000` op vijftig plekken hardcoden is onhoudbaar en loopt uit sync. Na het genereren van de tokens moet je de interface ze ook **echt laten gebruiken** — laat geen tokenbestand achter dat componenten nooit uitlezen.

Verwijs naar het echte logo en lettertype vanuit de officiële bron; maak ze niet na en benader ze ook niet in code (zie IP hieronder).

## Respecteer intellectueel eigendom en merkbeleid

Dit is een juridische en reputatiekwestie, geen smaakdiscussie:

- **Hergebruik het thema, de tokens of gestylede componenten van een andere organisatie niet één-op-één** voor een andere organisatie — daarvoor heb je toestemming van de maker nodig (bijvoorbeeld: het design system van Utrecht is auteursrechtelijk beschermd, en een component in Amsterdam-stijl laat je site eruitzien als Amsterdam). Bouw het eigen thema van de *doelorganisatie*.
- **Logo's en maatwerkfonts zijn beschermd en gelicentieerd.** Embed geen logo en host geen gelicenseerd font zelf (zoals Amsterdam Sans) tenzij de ontwikkelaar bevestigt dat dat mag; verwijs anders naar de officiële bron (voor Amsterdam: de lettertypepagina op Stijlweb).
- **Maak een logo nooit opnieuw in code en genereer geen look-alike.** Gebruik alleen het officiële asset.
- De NLDS-componenten zelf zijn open source (EUPL 1.2); de *huisstijl die erop wordt toegepast* is intellectueel eigendom van de organisatie.

## Toegankelijkheid gaat vóór merknauwkeurigheid

Een merkkleur moet nog steeds leesbaar zijn. Draai een contrastcheck op elk merk-foreground/background-paar en elk UI-paar — de companion skill `wcag-accessibility` bevat daar `scripts/check_contrast.py` voor. Faalt een merkpaar op WCAG AA, dan **wint toegankelijkheid**: kies een toegankelijk token uit het palet van de organisatie, of leid een toegankelijke variant van de merkkleur af, en meld die aanpassing expliciet aan de ontwikkelaar. Een knop die perfect in merkstijl is maar die niemand kan lezen, is geen merkzege maar een mislukking. Zie de `wcag-accessibility` skill voor de volledige standaard.

## Bronnen

- NL Design System: https://nldesignsystem.nl/
- NL Design System — design tokens (handbook): https://nldesignsystem.nl/handboek/huisstijl/design-tokens/
- NLDS themes (existing organisation themes): https://github.com/nl-design-system/themes
- Rijkshuisstijl Community (central government): https://github.com/nl-design-system/rijkshuisstijl-community
- NL Design System on developer.overheid.nl: https://developer.overheid.nl/kennisbank/front-end/nl-design-system/
- Gemeente Amsterdam — Stijlweb (living style guide): https://www.amsterdam.nl/stijlweb/
