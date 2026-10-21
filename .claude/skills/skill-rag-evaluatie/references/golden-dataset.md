# De RAG golden dataset

Lees dit om de dataset te bouwen waar al het andere op steunt. Een golden dataset is een samengestelde verzameling vragen met hun "ideale antwoorden" — en voor RAG de **verwachte bronnen** per vraag — waartegen je elke wijziging in prompts, modellen of de pijplijn test. Zo'n set groeit mee met de werkelijkheid, of veroudert binnen enkele maanden.

## Wat maakt dit een *RAG* golden dataset

Een algemene golden set heeft vragen en ideale antwoorden. Een RAG golden set voegt daar **per vraag de documenten/chunks aan toe die opgehaald zouden moeten worden**. Die extra kolom maakt het mogelijk retrieval apart te beoordelen — "vond het systeem de juiste bronnen?" — los van de vraag "was het uiteindelijke antwoord goed?". Zonder verwachte bronnen kun je alleen het eindantwoord beoordelen en weet je niet of een fout in retrieval of in generatie zit.

## Opbouwen

- **Begin met wat er al is.** Vervangt de assistent een handmatig proces, gebruik dan bestaande Q&A-paren, gecureerde casussen of historische e-mailantwoorden als startset. Begin niet vanaf nul.
- **Dek zowel het voor de hand liggende *als* de randgevallen af.** Laat domeinexperts beide schrijven. Een set met alleen gemiddelde vragen meet alleen het makkelijke deel; uitzonderingen, gevoelige situaties en juridische randgevallen zijn waar de assistent breekt en waar de dataset zijn waarde bewijst.
- **Breid uit met AI onder menselijke review.** Een LLM kan varianten genereren — parafrases, kleine taalvariatie, misvormde formuleringen — maar elk gegenereerd sample moet door een mens worden gevalideerd voordat het in de set komt. Een ongereviewde gegenereerde set test het model dat hem maakte, niet de werkelijkheid.
- **Bouw met diverse stakeholders.** Engineers kunnen dit niet alleen; domeinexperts, productmanagers en gebruikers moeten vroeg betrokken zijn bij labelcuratie en ground truth. Een dataset zonder gebruikersperspectief mist precies de signalen die ertoe doen.

## Onderhouden

- **Behandel het als een levend document.** Voer echte randgevallen en ontdekte bugs terug naar domeinexperts voor validatie, en voeg ze daarna toe aan de set.
- **Versioneer het als code.** Houd het in een repository met PR-review op nieuwe samples en versielabels op runs — anders weet je niet waar een "beter" resultaat tegen wordt afgezet.
- **Houd het buiten trainingsdata.** Als je fine-tunet, mag de evaluatieset niet in de trainingsset zitten, anders test je op data die het model al heeft gezien — een veelgemaakte en gevaarlijke fout.
- **Leg eigenaarschap vast in een RACI-matrix.** Wie definieert "goed", wie bouwt de set, wie cureert die, wie draait evaluaties? Zonder expliciete splitsing valt dit werk tussen wal en schip en droogt de dataset op.

## Vorm van de records

Zie `templates/rag-golden-dataset.example.yaml`. Elke entry moet minimaal bevatten: een id, de vraag, het ideale antwoord, de verwachte bron(nen)/chunk(s), tags (bijvoorbeeld edge_case, sensitive, legal) en een datum van laatste validatie. Tags maken het mogelijk kwaliteit per slice te rapporteren (bijvoorbeeld faithfulness specifiek op gevoelige gevallen).

## Bronnen

- Overheidsbrede handreiking Generatieve AI (BZK): https://www.rijksoverheid.nl/documenten/rapporten/2025/04/16/overheidsbrede-handreiking-generatieve-ai
- RAGAS (uses question / answer / contexts / ground-truth structure): https://docs.ragas.io/
