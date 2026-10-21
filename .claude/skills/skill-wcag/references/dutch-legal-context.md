# Nederlandse juridische context voor digitale toegankelijkheid

Lees dit wanneer de assistent wordt gebouwd voor een Nederlandse overheidsorganisatie (Rijk, provincie, gemeente, waterschap of publiekrechtelijke instelling), of wanneer de ontwikkelaar vraagt welke toegankelijkheid juridisch vereist is. Het legt de ondergrens uit die je moet halen en de verplichtingen die verder gaan dan alleen de code.

## Wat de wet vereist

- Toegankelijkheid is **verplicht** voor alle websites, intranetten, extranetten, cloudapplicaties, mobiele apps en de content daarop van Nederlandse overheidsorganisaties. Die verplichting staat in het **Besluit digitale toegankelijkheid overheid**, dat sinds juli 2023 onderdeel is van de **Wet digitale overheid (Wdo)**. (Het woord "Tijdelijk" is vervallen; het besluit zelf blijft van kracht.)
- Het besluit vereist conformiteit door toepassing van de Europese norm **EN 301 549**, waarin **WCAG 2.1 niveau A en AA** zijn opgenomen. Dat is de bindende ondergrens.
- Voor elke website en app moet een geldige **toegankelijkheidsverklaring** worden gepubliceerd — dit is een afzonderlijke wettelijke plicht naast de technische conformiteit van de code.

## WCAG 2.1 versus 2.2 — waar je naartoe bouwt

- **Wettelijke ondergrens:** WCAG **2.1 AA** (via EN 301 549). Daar mag je nooit onder zakken.
- **Bouwdoel:** WCAG **2.2 AA**. WCAG 2.2 is in oktober 2023 door W3C gepubliceerd, maar is **nog niet wettelijk verplicht** voor overheidsorganisaties omdat het nog niet in EN 301 549 is opgenomen en er nog geen vaste datum voor ligt. Tegelijk wordt 2.2 aanbevolen voor nieuwbouw, rapporteert het Rijk er al op, en voldoet bouwen naar 2.2 automatisch aan de juridische ondergrens omdat 2.2 een superset van 2.1 is. Dus: lever 2.2 AA op, en behandel 2.1 AA als het niet-onderhandelbare minimum.

## De toegankelijkheidsverklaring

Dit is het onderdeel dat teams het vaakst vergeten, en het is wettelijk verplicht.

- Publiceer voor elke website/app een verklaring, conventioneel gelinkt vanaf `www.<domein>.nl/toegankelijkheid`.
- Maak die met de officiële *invulassistent* op https://www.toegankelijkheidsverklaring.nl/ — die loopt een vast model door.
- De verklaring vermeldt een conformance-status: **volledig** conform, **gedeeltelijk** conform (met bekende issues en een herstelplan) of **niet** conform. Gedeeltelijke conformiteit is expliciet toegestaan — dus een bekende en gedocumenteerde tekortkoming mét plan is acceptabel, een verzwegen tekortkoming niet.
- Conformiteit moet onderbouwd worden met een geldige toegankelijkheidsaudit, en websites horen periodiek opnieuw getest te worden (gebruikelijke frequentie: minimaal elke drie jaar / 36 maanden).
- Praktisch betekent dit: ook als je niet alles voor livegang kunt oplossen, moet de verklaring er wel zijn en de waarheid vertellen over wat wel en niet werkt.

## Inkoophoek (relevant voor leveranciers)

Overheidsorganisaties moeten toegankelijke producten en diensten inkopen. Wordt de assistent gebouwd of geleverd door een externe leverancier, dan moet die leverancier kunnen aantonen hoe toegankelijk het product is. Toegankelijkheid is dus ook een contract- en aanbestedingseis, niet alleen een build concern.

## Buiten de overheid: de EAA

De **European Accessibility Act (EAA)**, zoals omgezet in Nederlands recht, geldt vanaf **28 juni 2025** en breidt toegankelijkheidseisen uit naar veel **private** digitale diensten (bijvoorbeeld bankieren, e-commerce, vervoer, telecom). Is de assistent voor een private organisatie in plaats van een overheidsorganisatie, dan kan toegankelijkheid dus nog steeds juridisch verplicht zijn onder de EAA — bevestig de scope met de ontwikkelaar in plaats van vrijstelling aan te nemen.

## Wie verantwoordelijk is

Toegankelijkheid is niet iets dat het webteam alleen kan leveren. Het raakt management (mandaat en budget), inkoop (toegankelijke aanbestedingen), juridisch/privacy, ontwerpers (huisstijl en contrast), contentredacteuren (alt-tekst, duidelijke taal, documenttoegankelijkheid), ontwikkelaars en testers. Als je toegankelijkheidswerk signaleert, signaleer het dan als organisatiebrede verantwoordelijkheid, niet als los front-end-ticket.

## Bronnen

- DigiToegankelijk — wetgeving en richtlijnen: https://www.digitoegankelijk.nl/wetgeving/wat-is-verplicht
- Digitale Overheid — beleid digitale toegankelijkheid: https://www.digitaleoverheid.nl/overzicht-van-alle-onderwerpen/digitale-inclusie/digitaal-toegankelijk/beleid/
- Toegankelijkheidsverklaring (invulassistent): https://www.toegankelijkheidsverklaring.nl/
- CommunicatieRijk — verplichte richtlijnen digitale toegankelijkheid: https://www.communicatierijk.nl/vakkennis/rijkswebsites/verplichte-richtlijnen/digitale-toegankelijkheid
- WCAG 2.2 — W3C: https://www.w3.org/TR/WCAG22/
