# EU AI Act — risicoclassificatie

Lees dit om een assistent onder de AI Act te classificeren. Het is bedoeld als oriëntatie voor prompting en routing, niet als juridisch advies — de uiteindelijke classificatie moet de organisatie zelf maken en documenteren. Controleer altijd de actuele tekst op EUR-Lex (de verordening is in 2026 gewijzigd via de Digital Omnibus).

## De vier risiconiveaus

1. **Onaanvaardbaar risico — verboden (art. 5).** Mag niet gebouwd of gebruikt worden. Omvat onder meer: social scoring door of voor publieke autoriteiten; manipulatieve of misleidende technieken die gedrag verstoren en schade veroorzaken; het uitbuiten van kwetsbaarheden van specifieke groepen (leeftijd, beperking, sociaaleconomische situatie); ongerichte scraping van gezichtsbeelden voor herkenningsdatabases; biometrische categorisatie die gevoelige kenmerken afleidt; realtime identificatie op afstand in publieke ruimte voor handhaving (met beperkte uitzonderingen); emotieherkenning op de werkvloer en in onderwijs (met beperkte uitzonderingen); predictive policing uitsluitend op basis van profiling; en — toegevoegd via de Digital Omnibus — door AI gegenereerde non-consensuele intieme beelden en CSAM. Lijkt een use case hierop: **stop en escaleer naar juridisch.**

2. **Hoog risico (Annex III + art. 6).** Toegestaan, maar zwaar gereguleerd. Annex III noemt acht domeinen; voor publieke assistenten zijn vooral relevant:
   - **Toegang tot essentiële publieke (en bepaalde private) diensten en voorzieningen** — geschiktheid voor sociale zekerheid, ondersteuning en publieke diensten; prioritering in nooddiensten; **kredietwaardigheid/kredietscoring**; risico-inschatting en prijsstelling in **levens- en zorgverzekeringen**.
   - **Werk en werknemers** — werving, selectie, beoordeling, taaktoewijzing, monitoring, promotie/beëindiging.
   - **Onderwijs en beroepsopleiding** — toelating, beoordeling, toetsing, proctoring.
   - **Handhaving** — individuele risico-inschattingen, bewijswaardering, profiling.
   - **Migratie, asiel en grenscontrole.**
   - **Rechtsbedeling en democratische processen.**
   - **Biometrie** (waar niet verboden) en **veiligheidscomponenten van kritieke infrastructuur.**
   Let op: art. 6 bevat ook een beperkte uitzondering voor "geen significant risico" bij sommige Annex III-gevallen — maar deployer/provider moet die documenteren en rechtvaardigen, en profiling telt altijd als hoog risico. Ga niet uit van deze carve-out; bevestig die met compliance.

3. **Beperkt risico — transparantie (art. 50).** De meeste chatbots en generatieve assistenten. Kernplichten: gebruikers laten weten dat zij met een AI-systeem interageren; door AI gegenereerde of gemanipuleerde content labelen (deepfakes); en synthetische output machineleesbaar markeren.

4. **Minimaal risico.** Alles wat overblijft — geen specifieke verplichtingen, maar leg de classificatie wel vast.

## Twijfel werkt omhoog

Ligt een use case tussen twee niveaus in, behandel hem dan als het **hogere** niveau totdat compliance/juridisch anders beslist. De bewijslast voor een lagere classificatie ligt bij de organisatie, en de kosten van te laag classificeren (een hoog-risico systeem behandelen als beperkt risico) zijn veel hoger dan die van een onnodige extra toets.

## Provider versus deployer — bepaal de rol

- **Provider** — ontwikkelt of laat een AI-systeem ontwikkelen en brengt het onder eigen naam op de markt / in gebruik. Draagt het grootste deel van de hoog-risico *systeemeisen* (art. 9–15), plus kwaliteitsmanagement, conformiteitsbeoordeling, CE-markering en registratie in de EU-database.
- **Deployer** — gebruikt een AI-systeem onder eigen gezag (een overheidsorganisatie die een leverancierssysteem gebruikt valt meestal hier). Draagt de plichten uit art. 26 en, voor publieke organisaties, de **FRIA uit art. 27**.

Een publieke organisatie kan ook *provider* worden — bijvoorbeeld door een eigen systeem te bouwen, of door een derde-partijsysteem ingrijpend te wijzigen of onder eigen naam op de markt te brengen. Maak dit vroeg duidelijk, want het verandert welke verplichtingen gelden.

## De classificatie vastleggen

Leg een korte, gedateerde classificatie vast met onderbouwing (zie `templates/risicoclassificatie.md`): de categorie, het Annex III-domein (indien van toepassing), de provider/deployer-rol, de rechtvaardiging voor de art. 6 carve-out (als die wordt geclaimd), en open opvolgacties. Dit dossierstuk is het eerste onderdeel van het toetsingsdossier (zie `skill-iama`).

## Bronnen

- EU AI Act — full text (EUR-Lex): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Annex III (high-risk use cases): https://artificialintelligenceact.eu/annex/3/
- Art. 5 (prohibited practices): https://artificialintelligenceact.eu/article/5/
- Art. 6 (classification rules): https://artificialintelligenceact.eu/article/6/
