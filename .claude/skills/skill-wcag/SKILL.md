---
name: wcag-accessibility
description: "Gebruik deze skill wanneer je iets bouwt, stijlt of reviewt dat iemand ziet of bedient als onderdeel van een digitale assistent — een chat- of chatbotinterface, webpagina, webcomponent, formulier, knop, gerenderde e-mail of burgergericht document/PDF — om het conform WCAG (Web Content Accessibility Guidelines) 2.2 niveau AA te maken, de toegankelijkheidsstandaard die vereist is voor (Nederlandse) digitale overheidsdiensten. Triggers zijn onder meer 'accessible', 'accessibility', 'toegankelijk', 'toegankelijkheid', 'WCAG', 'a11y', 'screen reader', 'schermlezer', 'contrast', 'keyboard navigation', 'toetsenbordbediening' of elk stuk werk aan front-end / gebruikersinterfaces, ook als toegankelijkheid niet expliciet is genoemd. Pas de skill vooral toe op gestreamde chatberichten, typing indicators, focusafhandeling, kleurcontrast en formulierfouten. Gebruik deze skill NIET voor puur backend, API, datapijplijn, model/prompt of infrastructuur zonder gebruikersoppervlak — daar valt niets toegankelijk te maken."
---

# WCAG-toegankelijkheid voor gebruikersgerichte assistentinterfaces

Alles wat iemand in een digitale assistent ziet of bedient, moet bruikbaar zijn voor mensen met een beperking — ook voor mensen die via toetsenbord navigeren, een schermlezer gebruiken, vertrouwen op hoog contrast of vergroting, of cognitieve of motorische verschillen hebben. Deze skill maakt de gebruikersgerichte onderdelen die je bouwt conform **WCAG 2.2 niveau AA**. Voor (Nederlandse) overheidsdiensten is die conformiteit bovendien een wettelijke plicht, geen nice-to-have.

## Eerst: is dit hier wel van toepassing?

Gebruik deze skill **alleen** wanneer je werk iets oplevert dat een mens waarneemt of bedient — een chat/chatbotinterface, webpagina of component, formulier, knop, gerenderde e-mail of burgergericht document (HTML/PDF). Dat is de afbakening, en die is bewust.

Besteed **geen** toegankelijkheidsinspanning aan werk zonder gebruikersoppervlak: backendservices, API's, datapijplijnen, model- of prompt-engineering, infrastructuur, batchjobs. WCAG gaat over de waarneembaarheid en bedienbaarheid van een interface; in een cronjob valt niets waarneembaar te maken, en toegankelijkheidskaders op niet-UI-code forceren verspilt tijd en vertroebelt de scope.

Twijfel je of een taak gebruikersgericht is, stel de ontwikkelaar dan één vraag: *"Ziet of bedient een persoon deze output direct?"* Zo niet, sla de skill dan over. Let op het veelvoorkomende grensgeval: een API die tekst retourneert die later aan een gebruiker wordt getoond is op zichzelf **niet** het gebruikersoppervlak — dat is de component die die tekst rendert. Pas de skill daar toe, niet in de API.

## De standaard waar je naartoe bouwt

**Doelstandaard: WCAG 2.2, niveau AA.**

- *Waarom 2.2 en niet 2.1:* WCAG 2.2 is een strikte superset van 2.1 — dezelfde criteria plus enkele extra — dus bouwen naar 2.2 schendt 2.1 nooit. Die extra 2.2-criteria sluiten direct aan op echte chat-UI-problemen: focus die niet achter een sticky header verdwijnt, minimale targetgrootte, toegankelijke authenticatie en een consistent geplaatste hulpoptie. (Eén nuance: succescriterium 4.1.1 "Parsing" is in 2.2 *verwijderd* — negeer dat criterium.)
- *Waarom AA en niet A of AAA:* AA is het conformance-niveau dat overheden vereisen. AAA bevat criteria die niet voor alle content haalbaar zijn; pak AAA mee waar dat goedkoop kan, maar blokkeer oplevering er nooit op.

**Wettelijke ondergrens (NL-overheid): WCAG 2.1 niveau AA**, bindend gemaakt via de Europese norm **EN 301 549** onder het *Besluit digitale toegankelijkheid overheid* (inmiddels onderdeel van de Wet digitale overheid). WCAG 2.2 is nog niet wettelijk verplicht omdat het nog niet in EN 301 549 is opgenomen, maar wordt wel aanbevolen voor nieuwbouw en het Rijk rapporteert er al op. Behandel 2.1 AA dus als de grens waar je nooit onder mag komen, en 2.2 AA als wat je daadwerkelijk oplevert. Een **gepubliceerde toegankelijkheidsverklaring** is ook wettelijk vereist. Lees `references/dutch-legal-context.md` voordat je het werk als af beschouwt.

## Begin met toegankelijke bouwblokken

De goedkoopste toegankelijkheid is de bug die je nooit schrijft. Geef de voorkeur aan componenten uit het **NL Design System (NLDS)**: die zijn white-label, al op toegankelijkheid getest, en je past er de huisstijl van de organisatie op toe via design tokens (dat is precies wat de companion skill `organisatie-huisstijl` oplevert; een communityskill `nl-design-system` behandelt de componenten zelf verder). Bouwen op gevalideerde componenten voorkomt al vroeg hele klassen van contrast-, focus- en semantiekbugs. Zelf een custom dropdown, modal of tabsysteem op basis van `<div>`'s bouwen is precies waar toegankelijkheid vaak sneuvelt — moet het toch, reserveer dan echte tijd voor toetsenbord- en schermlezerondersteuning.

## Deze punten moeten altijd goed zijn

Dit zijn de onderdelen met de meeste hefboom. De volledige lijst met A + AA-criteria, inclusief toelichting op wat elk criterium betekent voor een chat-UI, staat in `references/wcag-aa-checklist.md` — loop die door vóór de eindreview.

- **Kleurcontrast.** Gewone tekst heeft ≥ 4,5:1 contrast nodig ten opzichte van de achtergrond; grote tekst (≈ 24px, of 18,66px vet) en betekenisvolle UI-elementen/iconen ≥ 3:1. Schat dit niet op het oog in — draai `scripts/check_contrast.py <foreground> <background>` op elk tekst- en UI-tokenpaar. Kleuren uit merkpaletten falen hier vaak; dat is het belangrijkste spanningspunt met huisstijl (zie *Hoe dit samenhangt met huisstijl* hieronder). (1.4.3, 1.4.11)
- **Toetsenbord, volledig.** Elke handeling moet alleen met het toetsenbord bereikbaar en bedienbaar zijn (Tab / Shift+Tab / Enter / Space / Esc / pijltjes), in een logische volgorde, met een **duidelijk zichtbare focusindicator**, en zonder vallen. Veel gebruikers raken nooit een aanwijsapparaat aan. Verifieer dit door zonder muis te navigeren. (2.1.1, 2.1.2, 2.4.3, 2.4.7)
- **Echte semantiek en namen.** Gebruik echte elementen — `<button>`, `<nav>`, `<main>`, koppen in logische volgorde, `<label>` gekoppeld aan elk inputveld. Elke control heeft een toegankelijke naam nodig. Schermlezers halen structuur uit semantiek; een gestylede `<div>` communiceert niets. (1.3.1, 2.4.6, 4.1.2)
- **Tekstalternatieven.** Betekenisvolle afbeeldingen krijgen een beschrijvende `alt`; puur decoratieve afbeeldingen krijgen lege `alt=""` zodat ze worden overgeslagen. Iconen met betekenis hebben een toegankelijk label nodig. (1.1.1)
- **Never rely on colour or shape alone** to carry meaning — pair it with text or an icon. A red border with no message is invisible to a colour-blind user. (1.4.1, 1.3.3)
- **Fouten die helpen.** Koppel elke validatiemelding programmatisch aan het veld (`aria-describedby`), benoem het probleem in gewone taal en stel een oplossing voor. (3.3.1–3.3.3)

## Gespreksinterfaces hebben hun eigen valkuilen

Hier wijken assistentinterfaces af van gewone webpagina's, en hier houdt generiek toegankelijkheidsadvies vaak op. Behandel deze punten expliciet — ze zijn makkelijk te missen en raken juist de gebruikers die er het meest van afhankelijk zijn:

- **Kondig gestreamde antwoorden aan.** Een schermlezergebruiker "ziet" niet hoe een antwoord token voor token verschijnt. Zet het transcript (of een aparte statusregio) in een ARIA live region — `aria-live="polite"`, vaak met `role="log"` op de berichtenlijst — zodat een nieuw assistentbericht wordt aangekondigd *na* de huidige activiteit van de gebruiker in plaats van die te onderbreken. Kondig **per afgerond bericht aan, niet per token**, anders overlaad je de gebruiker met ruis. Gebruik `aria-live="assertive"` nooit voor gewone antwoorden.
- **Maak "de assistent typt" waarneembaar.** Een animatie met stuiterende puntjes is onzichtbaar voor een schermlezer en problematisch voor gebruikers met voorkeur voor minder beweging. Maak typing-/loadingstatus zichtbaar als tekst in een statusregio en respecteer `prefers-reduced-motion`. (4.1.3, 2.3.3)
- **Beheer focus bewust.** Als een antwoord binnenkomt, trek de focus dan in het algemeen *niet* weg van het invoerveld — dat is desoriënterend tijdens het typen — maar zorg wel dat de nieuwe content bereikbaar is en bied een manier om naar het nieuwste bericht te springen. Open je een paneel of dialoog, verplaats de focus daar dan naartoe en geef hem na sluiten terug aan de trigger.
- **Onderscheid sprekers zonder alleen kleur te gebruiken.** Maak gebruikers- en assistentberichten onderscheidbaar via labels, positie en structuur, niet alleen via kleurverschil; geef avatars waar nodig een tekstalternatief. (1.4.1)
- **Sessies en time-outs.** Kan een gesprek of formulier verlopen, waarschuw dan eerst en laat de gebruiker verlengen — gooi input niet stilzwijgend weg. (2.2.1)
- **Quick-reply chips en knoppen** moeten focusbaar zijn met het toetsenbord, een label hebben en minimaal ongeveer 24×24px aan targetgrootte bieden, en hun focusring mag niet verborgen raken achter een sticky chatheader of footer. (2.5.8, 2.4.11 — beide nieuw in 2.2)
- **Als de assistent achter een login zit**, zet daar dan geen cognitieve puzzel voor (zoals vervormde tekst overtikken); laat passwordmanagers en passkeys toe. (3.3.8 — nieuw in 2.2)

## Verifieer voordat je het af noemt

Toegankelijkheid verifieer je; je claimt het niet alleen. Voer deze controle uit en los op wat eruit komt:

1. **Contrast** — draai `scripts/check_contrast.py` op elk foreground/background- en UI-tokenpaar. Leid elk falend paar opnieuw af of vervang het.
2. **Geautomatiseerde scan** — draai een automatische checker op de gerenderde UI (bijvoorbeeld `axe-core` via Playwright of `@axe-core/cli`, `pa11y` of Lighthouse). Zie een pass als ondergrens, niet als finishlijn: geautomatiseerde tools vangen maar ongeveer 30–50% van de problemen, dus ze zijn nodig maar niet voldoende.
3. **Toetsenbordpass** — tab door alles heen: logische volgorde, focus altijd zichtbaar, geen vallen, elke actie bereikbaar.
4. **Schermlezersmoke test** — bevestig dat nieuwe berichten worden aangekondigd, controls goed benoemd zijn en de typing indicator waarneembaar is.
5. **Checklist** — loop `references/wcag-aa-checklist.md` door voor de criteria die hierboven niet zijn afgevangen.
6. **Verklaring** — zorg dat er een toegankelijkheidsverklaring gepland of gepubliceerd is; die is wettelijk vereist voor overheidsdiensten. Zie `references/dutch-legal-context.md`.

## Hoe dit samenhangt met huisstijl

De companion skill `organisatie-huisstijl` kiest de kleuren, typografie en het logo van de organisatie en levert die als design tokens op. Toegankelijkheid begrenst die keuzes. Faalt een merk-foreground/background-paar op AA-contrast, dan **wint toegankelijkheid** — kies een toegankelijk paar uit het palet van de organisatie, of leid een toegankelijke variant van de merkkleur af, in plaats van tekst op te leveren die niemand kan lezen. Maak dit conflict expliciet aan de ontwikkelaar duidelijk, in plaats van stilzwijgend merk of contrast af te zwakken.

## Als je echt niet volledig kunt voldoen

Als iets binnen de beschikbare tijd niet volledig conform kan worden gemaakt, wees daar dan eerlijk over. Markeer het voor de ontwikkelaar en leg het in de toegankelijkheidsverklaring vast als bekende beperking met een herstelplan — verklaringen staan expliciet *gedeeltelijke* conformiteit toe. Een benoemd gat is auditbaar en wordt gerepareerd; een verborgen gat komt later terug als klacht van de mensen die er het minst omheen kunnen werken.

## Bronnen

- Web Content Accessibility Guidelines (WCAG) 2.2 — W3C Recommendation: https://www.w3.org/TR/WCAG22/
- How to Meet WCAG 2.2 (Quick Reference): https://www.w3.org/WAI/WCAG22/quickref/
- DigiToegankelijk — wetgeving en richtlijnen (NL): https://www.digitoegankelijk.nl/
- Toegankelijkheidsverklaring (invulassistent): https://www.toegankelijkheidsverklaring.nl/
- EN 301 549 (waarnaar het Besluit digitale toegankelijkheid overheid verwijst)
- NL Design System: https://nldesignsystem.nl/
