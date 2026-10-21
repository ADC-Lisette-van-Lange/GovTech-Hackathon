# Menselijk toezichtplan — <naam assistent / oplossing>

> Vul dit in voor de oplossing. Het bepaalt hoe een mens de controle houdt, en of
> die controle optioneel is (laag risico) of verplicht (hoog risico). Dit is de
> uitgewerkte versie van sectie 5 ("Menselijk toezichtplan") uit het
> toetsingsdossier van `skill-iama` — koppel die twee aan elkaar.

## 0. Risico en verplichting
- **Risicoclassificatie** (uit `ai-act-high-risk`): ☐ Minimaal ☐ Beperkt ☐ Hoog risico ☐ Verboden
- **Is menselijk toezicht hier VERPLICHT?** ☐ Ja (hoog risico / beslissing onder AVG art. 22) ☐ Nee (optioneel maar wel aanwezig)
- **Juridische grond als het verplicht is:** ☐ AI Act art. 14 ☐ AVG art. 22 ☐ FRIA (art. 27)
- Indien verplicht is het toezicht **niet omzeilbaar** en vindt het plaats **voordat de beslissing effect krijgt**.

## 1. Toezichtmodel
- **Gekozen model:** ☐ Human in the loop ☐ Human on the loop ☐ Human above the loop ☐ Human before the loop (mag gecombineerd worden)
- **Waarom dit model** (risico, systeemtype, volume, levenscyclusfase):

## 2. De grens — wat het systeem nooit alleen mag beslissen
- Beslissingen die altijd door een mens worden genomen, ook wanneer de assistent adviseert:
- Hoe deze grens in de praktijk wordt afgedwongen (niet alleen op papier):

## 3. Interventiedrempels (wanneer een mens MOET ingrijpen)
| Voorwaarde (bijv. confidence < X, casustype, gemarkeerd risico) | Actie | Wie |
|---|---|---|
| … | | |

## 4. De toezichthouder
- **Wie beoordeelt / kan ingrijpen** (rol):
- **RACI/VERI** — verantwoordelijk per fase / accountable voor afwijkend gedrag / contact voor operationele signalen:
- **Kunnen zij echt handelen?** Technisch in staat om te stoppen / terzijde te leggen / terug te draaien: ☐  | Organisatorisch vrij om tegen het systeem in te gaan (niet benadeeld): ☐

## 5. Mechanismen ingebouwd in de oplossing
- **Escalatie / overdracht naar een mens** (hoe dit triggert en bereikbaar is):
- **Override- / stopbediening** (waar in de UI; toegankelijk conform `wcag-accessibility`):
- **Routing** van laagvertrouwen- / hoog-stakes cases naar een persoon:
- **Logging** van menselijke beslissingen (wie, wat wijzigde, wanneer):

## 6. Bescherming tegen schijn-toezicht
- **Monitoring van afwijkingen** — hoe je bijhoudt of beoordelaars echt afwijken (bijna nul = alarmteken):
- **Maatregelen tegen automation bias** (bijv. onzekerheid tonen, suggestie pas tonen nadat de mens zelf een beeld heeft gevormd):
- **AP-check op vier dimensies** — sterk op alle vier? ☐ Mens ☐ Technologie & ontwerp ☐ Proces ☐ Governance

## 7. Review
- Laatst beoordeeld (datum / door):
- Opnieuw beoordelen bij materiële wijziging (nieuw doel, modelversie, volume, signalen uit monitoring).
