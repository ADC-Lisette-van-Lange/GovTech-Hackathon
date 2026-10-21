# IAMA, DPIA en de AI Act FRIA — hoe ze zich tot elkaar verhouden

Lees dit om aan de ontwikkelaar uit te leggen welke beoordeling wat doet, waar ze overlappen en waarom de ene uitvoeren de andere niet overbodig maakt. Niets hiervan is juridisch advies — het is oriëntatie zodat de ontwikkelaar de juiste mensen de juiste vragen stelt.

## De drie instrumenten

- **DPIA — Data Protection Impact Assessment (AVG art. 35).** Richt zich op **data**: welke persoonsgegevens worden verwerkt, op welke grondslag, met welke privacyrisico's en hoe die worden gemitigeerd. Vereist voor verwerkingen die waarschijnlijk een hoog risico voor betrokkenen opleveren — wat bij AI-systemen met burgerdata vrijwel altijd zo is. Eigendom van de organisatie, met de FG/DPO.
- **IAMA — Impact Assessment Mensenrechten en Algoritmes (BZK).** Een Nederlands deliberatie-instrument gericht op **mensen en grondrechten**: welke rechten het systeem raakt (waardigheid, gelijkheid, privacy, toegang tot rechtsherstel), wie worden geraakt, wat kan misgaan en welke waarborgen gelden. Het is een gestructureerd, multidisciplinair gesprek, geen formulier dat één persoon invult.
- **FRIA — Fundamental Rights Impact Assessment (EU AI Act art. 27).** Een wettelijke plicht voor bepaalde **deployers** van Annex III hoog-risico systemen — met name **publiekrechtelijke lichamen en private partijen die publieke diensten leveren** (plus specifieke private deployers in kredietscoring en levens-/zorgverzekeringsprijsstelling). Deze moet **vóór eerste gebruik** worden uitgevoerd en moet doel, periode en frequentie van gebruik, categorieën getroffen personen, concrete schaderisico's, maatregelen voor menselijk toezicht en mitigaties beschrijven. De deployer moet de uitkomst **melden aan de markttoezichthouder** (de Europese AI Office levert hiervoor een template).

## Hoe dit samenvalt voor een Nederlandse publieke organisatie

- De **FRIA is de wettelijke verplichting**; de **IAMA is het instrument** dat een groot deel daarvan operationaliseert. Een goed uitgevoerde IAMA kan het meeste opleveren wat een FRIA onder artikel 27 vraagt — maar controleer wel of alle verplichte FRIA-punten daadwerkelijk zijn afgedekt.
- De **DPIA en de FRIA overlappen, maar zijn niet identiek.** Artikel 27(6) staat een deployer toe op een bestaande DPIA te steunen, maar alleen voor zover die al de FRIA-elementen dekt; anders moet de FRIA de ontbrekende grondrechtenanalyse toevoegen. Een DPIA die "alle datavakjes afvinkt" kan nog steeds systemische discriminatie- en rechtsbeschermingsrisico's missen die de FRIA juist moet vangen.
- Praktische volgorde voor een Annex III-assistent bij een publieke organisatie: bevestig de **AI Act-classificatie** (`ai-act-high-risk`) → voer de **DPIA** uit of actualiseer die met de FG → voer de **IAMA** uit, zo afgebakend dat ook de **FRIA**-punten worden gedekt → **kruistoets** de uitkomsten tegen de concrete juridische plichten (`references/legal-cross-check.md`) → **meld** de FRIA-uitkomst aan de markttoezichthouder → stel het **dossier** samen.

## Wanneer welk instrument triggert

- **DPIA**: zodra persoonsgegevens worden verwerkt met waarschijnlijk hoog risico (de meeste burgergerichte AI).
- **IAMA**: zodra grondrechten geraakt kunnen worden — breed aanbevolen voor overheidsalgoritmen, en feitelijk nodig om een FRIA goed uit te voeren.
- **FRIA**: wanneer het systeem **Annex III hoog risico** is *en* de deployer een publieke organisatie / publieke dienstverlener is (of een andere gedekte private deployer). Gekoppeld aan de ingangsdatum van de hoog-risico verplichtingen — zie `ai-act-high-risk` voor de huidige, bewegende tijdlijn.

## Hergebruik en actualisatie

Artikel 27 staat toe dat deployers in vergelijkbare gevallen steunen op een eerder uitgevoerde FRIA of een gelijkwaardige beoordeling van de provider — maar deze **moet worden bijgewerkt** zodra onderdelen veranderen of verouderen. Diezelfde discipline geldt voor IAMA en DPIA: open ze opnieuw bij elke materiële wijziging (nieuw doel, nieuwe data, nieuwe modelversie, signalen uit monitoring).

## Bronnen

- IAMA (BZK): https://www.rijksoverheid.nl/documenten/rapporten/2021/02/25/impact-assessment-mensenrechten-en-algoritmes
- EU AI Act art. 27 (FRIA): https://artificialintelligenceact.eu/article/27/
- DPIA — Autoriteit Persoonsgegevens: https://www.autoriteitpersoonsgegevens.nl/themas/algemene-avg/verantwoordingsplicht/data-protection-impact-assessment-dpia
- Algoritmekader (BZK): https://minbzk.github.io/Algoritmekader/
