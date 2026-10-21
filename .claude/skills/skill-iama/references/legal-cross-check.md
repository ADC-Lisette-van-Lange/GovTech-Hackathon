# Juridische kruistoets — IAMA-uitkomsten tegenover concrete juridische plichten

Een afgeronde IAMA is **noodzakelijk maar niet voldoende**. De IAMA is een afweging over grondrechten en ethische impact; zij garandeert op zichzelf niet dat elke concrete juridische verplichting uit de **EU AI Act**, de **AVG/GDPR** en de **Awb** is afgedekt. Loop deze checklist *samen met* de ontwikkelaar door (en laat compliance / FG verifiëren), en markeer per regel of het onderwerp in de IAMA is besproken **én** of de juridische plicht daadwerkelijk is geborgd. Alles wat niet geborgd is, wordt een open punt met eigenaar en deadline in het dossier.

Dit is een checklist om het gesprek te structureren — geen juridisch advies. Het eindoordeel per regel ligt bij compliance/juridisch.

## Kruistoetstabel

| IAMA-thema | Relevante wet | Concrete verplichting om te bevestigen |
|---|---|---|
| Doelbeperking en noodzaak | AVG art. 5(1)(b) en (c) | Verwerkingsdoel is beschreven; geen verdere verwerking buiten dat doel |
| Rechtsgrond voor verwerking | AVG art. 6 / art. 9 (bijzondere categorieën) | Voor elk datatype is een geldige grondslag vastgesteld |
| Geautomatiseerde besluitvorming | AVG art. 22 | Betekenisvolle menselijke tussenkomst is geregeld, of de uitzondering is onderbouwd |
| Transparantie richting burger | AI Act art. 50 / AVG art. 13–14 | Informatie over het gebruik van AI wordt aan gebruikers verstrekt |
| Menselijk toezicht | AI Act art. 14 (hoog risico) | Een toezichtmechanisme is beschreven en aan iemand toegewezen |
| Logging en auditability | AI Act art. 12 (hoog risico) | Logging van relevante beslissingen is ingericht |
| Non-discriminatie | Awb art. 2:4 / EVRM art. 14 | Bias-check is uitgevoerd; resultaten zijn vastgelegd |
| Rechten van betrokkenen | AVG art. 15–22 | Een procedure voor inzage, correctie en bezwaar bestaat |
| Accountability | AVG art. 5(2) | Verwerkingsregister is bijgewerkt |
| Rechtsbescherming / motivering | Awb afd. 3.7 / art. 3:46–3:50 | Beslissingen zijn voldoende gemotiveerd; bezwaar is mogelijk |

## Het dossier dat dit voedt

De uitkomst van de kruistoets is één onderdeel van het **toetsingsdossier** (zie `templates/toetsingsdossier-outline.md`), dat ten minste moet bevatten:

1. **Classificatiebesluit** — de AI-risicocategorie met onderbouwing.
2. **Uitkomst van de kruistoets** — welke plichten zijn afgedekt, welke staan nog open (met eigenaar en deadline).
3. **DPIA-uitkomst** (indien van toepassing) — samenvatting en restrisico's.
4. **IAMA-rapport** — kernbevindingen en afspraken.
5. **Menselijk toezichtplan** — wie welke output goedkeurt, bij welke drempels.
6. **Registratiebewijs** — extract uit het verwerkingsregister en, waar relevant, de EU AI-database.

Bewaar het dossier minstens zolang het systeem in gebruik is plus vijf jaar; tien jaar voor hoog-risico systemen (AI Act art. 18).

## Hoe je dit in de praktijk gebruikt

- Behandel elke regel als een vraag, niet als een vinkvak. "Is er een bezwaarprocedure?" → als het antwoord is "die voegen we later toe", dan is dat een *open* punt en geen *afgedekt* punt.
- Waar een regel afhangt van de AI Act-risicocategorie (menselijk toezicht, logging), bevestig eerst de categorie — gebruik `ai-act-high-risk`.
- Waar een regel persoonsgegevens betreft, ligt het eigenaarschap van het antwoord bij de FG/DPO; routeer daarheen in plaats van zelf te concluderen.

## Bronnen

- AVG/GDPR — Autoriteit Persoonsgegevens: https://www.autoriteitpersoonsgegevens.nl/
- EU AI Act: https://artificialintelligenceact.eu/
- Algemene wet bestuursrecht (Awb): https://wetten.overheid.nl/BWBR0005537/
- IAMA (BZK): https://www.rijksoverheid.nl/documenten/rapporten/2021/02/25/impact-assessment-mensenrechten-en-algoritmes
