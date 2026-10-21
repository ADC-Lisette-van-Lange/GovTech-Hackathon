---
name: rag-evaluatie
description: "Gebruik deze skill wanneer een ontwikkelaar een Retrieval-Augmented Generation (RAG)-oplossing bouwt, test, afstemt of wil kunnen vertrouwen, en moet weten of die echt werkt — door te scheiden tussen de vraag of retrieval de juiste bronnen vindt en de vraag of het gegenereerde antwoord correct en gegrond is. De skill behandelt het opbouwen van een RAG golden dataset (vragen met ideale antwoorden EN verwachte bronnen), retrievalmetrics versus generatie- en faithfulness-metrics, LLM-judges (eenvoudig gehouden en gekalibreerd op mensen) en offline validatie als CI-gate voor productie. Triggers zijn onder meer 'evaluate RAG', 'RAG evaluation', 'RAGAS', 'faithfulness', 'groundedness', 'hallucination', 'retrieval recall', 'retrieval precision', 'golden dataset', 'LLM judge', 'offline evaluation', 'context precision', 'context recall' of elk werk dat de kwaliteit van een retrieval-augmented assistent meet of verbetert. Combineer deze skill met `skill-rag-pijplijn`, die de pijplijn bouwt die hier gemeten wordt."
---

# Een RAG-oplossing evalueren

Je kunt niet beweren dat een RAG-systeem goed is zonder het te meten, en een demo die werkt bewijst bijna niets — één promptwijziging kan stilletjes tien andere vragen breken. Deze skill maakt RAG-kwaliteit meetbaar. Het centrale principe: **evalueer retrieval en generatie afzonderlijk.** "Haalt het systeem de juiste bronnen op?" en "is het gegenereerde antwoord correct en daarop gegrond?" zijn verschillende vragen met verschillende faalmodi — een goed antwoord uit de verkeerde bron en een fout antwoord ondanks de juiste bron moeten allebei worden onderschept, en alleen een gesplitste evaluatie laat dat zien.

## De golden dataset is de basis

Alles rust hier op een samengestelde **golden dataset**: vragen met hun ideale antwoorden — en, specifiek voor RAG, de **verwachte bronnen/chunks per vraag**, zodat je retrieval apart kunt scoren. Belangrijke werkwijzen (uitgewerkt in `references/golden-dataset.md`):

- **Begin met wat er al is.** Vervangt de assistent een handmatig proces, start dan met historische Q&A-paren, gecureerde casussen of eerdere e-mailantwoorden — begin niet vanaf nul.
- **Laat experts de edge cases schrijven.** Een set met alleen gemiddelde vragen meet alleen het makkelijke deel; uitzonderingen, gevoelige situaties en juridische randen laten zien waar de assistent breekt.
- **Breid uit met AI, maar laat elk sample door een mens valideren.** Een LLM kan parafrases en varianten genereren, maar een ongereviewde gegenereerde set test het model dat hem maakte, niet de werkelijkheid.
- **Voeg de verwachte bronnen per vraag toe.** Leg vast welke documenten/chunks *zouden moeten* worden opgehaald voor elke input — dat maakt het mogelijk retrieval los van het eindantwoord te evalueren.
- **Behandel de dataset als een levend document, geversioneerd als code.** Voer productiefouten terug in; versioneer de set via PR-review zodat je altijd weet waarmee je vergelijkt. Leg eigenaarschap vast in een RACI-matrix en bouw de set met diverse stakeholders (engineers kunnen dit niet alleen).

Start met `templates/rag-golden-dataset.example.yaml`.

## Twee lagen metrics

Scoor beide helften apart (definities en tooling in `references/metrics-and-judges.md`):

- **Retrieval** — haalde het de juiste chunks op? Recall@k en precision@k tegen de verwachte bronnen, plus rankingmaten (MRR, nDCG) en context precision/recall. Dit staat los van het taalmodel.
- **Generatie** — gegeven de opgehaalde context, is het antwoord **faithful/gegrond** (geen claims buiten het bewijs), **relevant** en **correct**? Faithfulness/groundedness is de directe maat voor hallucinatie.

Door ze te scheiden weet je *waar* je moet repareren: zwakke retrievalmetrics → tune chunking/embeddings/hybrid/rerank (de `rag-pijplijn` skill); goede retrieval maar zwakke faithfulness → tune de grounding-prompt of het generatiemodel.

## LLM-judges op schaal (gekalibreerd, niet blind)

Mensen kunnen niet duizenden antwoorden per dag beoordelen; LLM-judges wel — als je ze eerlijk houdt:

- **Houd scoring eenvoudig — bij voorkeur binair** (goed / niet goed) met een heldere definitie. Vijfpuntsschalen lijken precies, maar meten onbetrouwbaarder.
- **Eén judge, één taak.** Een judge die tegelijk correctheid, toon en compliance moet beoordelen, wordt inconsistent; één judge per dimensie is beter en uitlegbaar.
- **Kalibreer tegen mensen.** Laat een QA-analist en de judge dezelfde steekproef (~100 cases) scoren en pas de judge-prompt aan totdat ze convergeren — een ongekalibreerde judge is een willekeurige meter.
- **Aggegreer runs** (of gebruik meerdere modellen) om stochastische ruis te verminderen.
- **Gebruik judges om twijfelgevallen boven water te halen, niet als enige scheidsrechter** — ze markeren de twijfelgevallen die daarna door een mens worden beoordeeld, zodat menselijke review beheersbaar blijft (sluit aan op de `menselijke-controle` skill).
- **Versioneer judge-prompts als code** (Git, PR-review) — een judge-prompt is meetinstrumentatie; een wijziging verschuift alle historische metrics.
- **Gebruik bestaande frameworks**: RAGAS levert faithfulness, answer relevancy, context precision en context recall out of the box; DeepEval integreert in CI/CD; Langfuse/LangWatch voegen tracing met judges toe. Begin daarmee in plaats van iets eigens te bouwen.

## Offline validatie als CI-gate

- **Begin klein in de PoC** — 20–50 representatieve vragen met ideale antwoorden vangen al regressies af. Wachten op een perfecte dataset is een excuus om niet te beginnen.
- **Automatiseer het en maak er een gate van.** Draai de offline-evals op elke prompt-, model- of indexwijziging *vóór* productie — dit is de minimale CI-pijplijn voor een LLM-systeem; handmatige runs worden op drukke dagen overgeslagen.
- **Houd de evalset buiten alle training- of fine-tuningdata**, anders test je op data die het model al heeft gezien.
- **Offline versus online**: offline domineert in PoC/pilot en blijft een gate in productie; online (echte gebruikerssignalen) wordt in productie het continue kompas. Beide tegelijk in een PoC is overkill; alleen online in productie is onverantwoord.

## Sluit de lus vanuit productie

Vang negatieve signalen op (duimpje omlaag, afgewezen acties, klachten), label ze, voeg ze toe aan de golden dataset en gebruik ze om zowel de pijplijn als de judges aan te scherpen. Een evaluatieset die niet meegroeit met de werkelijkheid is binnen enkele maanden verouderd.

## Hoe dit past in de rest van de bibliotheek

- **`rag-pijplijn`** — de pijplijn die deze skill meet; de metrics wijzen rechtstreeks terug naar de afstelknoppen daarvan.
- **`menselijke-controle`** — judges halen kandidaten omhoog; mensen (en domeinexperts) beslissen; dit is menselijk toezicht toegepast op evaluatie.
- De golden dataset-, offline-validatie- en LLM-judge-praktijken zijn breder toepasbaar dan RAG, maar zijn hier toegespitst op retrieval-augmented assistenten.

## Bronnen

- RAGAS (faithfulness, answer relevancy, context precision/recall): https://docs.ragas.io/
- DeepEval ("Pytest for LLMs"): https://deepeval.com/
- E5-NL embeddings (Dutch retrieval): https://huggingface.co/models?search=e5-nl
- Overheidsbrede handreiking Generatieve AI (BZK): https://www.rijksoverheid.nl/documenten/rapporten/2025/04/16/overheidsbrede-handreiking-generatieve-ai
