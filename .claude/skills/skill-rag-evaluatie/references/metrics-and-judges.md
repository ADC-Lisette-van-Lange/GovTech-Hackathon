# RAG-metrics en LLM-judges

Lees dit om te kiezen wat je meet en hoe je dat betrouwbaar scoort. De rode draad: meet **retrieval** en **generatie** apart, score met **eenvoudige, gekalibreerde** judges en draai dit als geautomatiseerde gate.

## Retrievalmetrics (haalde het de juiste bronnen op?)

Gescoord tegen de verwachte bronnen in de golden dataset — onafhankelijk van het taalmodel.

- **Recall@k** — van de documenten die *opgehaald hadden moeten worden*, hoeveel zaten in de top k? Dit is de kernmetric: als de juiste bron niet wordt opgehaald, kan het model er ook niet op gronden.
- **Precision@k** — van de top k opgehaalde resultaten, hoeveel waren echt relevant? Hoge precision houdt ruis (en tokens) laag.
- **MRR / nDCG** — rankingkwaliteit: staat de juiste bron bovenaan, of alleen ergens diep in de lijst?
- **Context precision / context recall** (RAGAS-benadering) — hoeveel van de opgehaalde context is relevant, en hoeveel van de benodigde context is daadwerkelijk opgehaald.

Zwakke retrievalmetrics wijzen je terug naar de knoppen van `rag-pijplijn`: chunking, embeddingmodel, hybrid-gewichten, reranking, top-k en thresholds.

## Generatiemetrics (is het antwoord goed, gegeven de context?)

- **Faithfulness / groundedness** — volgt elke claim in het antwoord uit de opgehaalde context, zonder verzinsels? Dit is de directe maat voor hallucinatie, en meestal de belangrijkste metric in overheidscontext.
- **Answer relevancy** — beantwoordt het antwoord de vraag daadwerkelijk?
- **Answer correctness** — komt het overeen met het ideale antwoord (waar je dat hebt)?
- **Citation correctness** — ondersteunen de aangehaalde bronnen de uitspraken echt?

Goede retrieval maar zwakke faithfulness → verbeter de grounding-prompt of het generatiemodel, niet de retriever.

## LLM-judges, eerlijk gehouden

- **Standaard binair scoren** (goed / niet goed) met een heldere definitie per score. Numerieke schalen lijken precies, maar kalibreren slechter.
- **Eén judge, één dimensie.** Aparte judges voor faithfulness, relevantie, toon en compliance — één alles-in-één judge-prompt is inconsistent en niet uitlegbaar.
- **Kalibreer tegen mensen.** Laat een QA-analist en de judge dezelfde steekproef van ~100 cases scoren; stel de judge-prompt bij totdat ze convergeren. Controleer dit periodiek opnieuw.
- **Aggegreer** meerdere runs of meerdere modellen om stochastische ruis te verminderen.
- **Haal twijfelgevallen omhoog, beslis niet alleen.** Gebruik judges om snel twijfelgevallen te markeren en laat daarna een mens die beoordelen — zo blijft menselijke review beheersbaar in plaats van vervangen.
- **Versioneer judge-prompts als code.** Het zijn meetinstrumenten; een wijziging verschuift alle historische cijfers, dus die hoort in Git met PR-review, niet in een vendor-UI.

## Frameworks (bouw niet meteen je eigen)

- **RAGAS** — faithfulness, answer relevancy, context precision en context recall out of the box.
- **DeepEval** — "Pytest voor LLM's"; integreert in CI/CD als gate.
- **Langfuse / LangWatch** — tracing met geïntegreerde judges, bruikbaar voor zowel offline als online evaluatie.

## Offline versus online, en de CI-gate

- **Offline** = een vaste vraagset die *vóór* productie wordt gedraaid. Begin met 20–50 representatieve vragen; automatiseer dit; draai het op elke prompt-, model- of indexwijziging. Dit is de minimale CI voor een LLM-systeem.
- **Online** = meten met echte gebruikers in productie (feedback, afwijkingsgraden, escalaties). Dat wordt het continue kompas zodra het systeem live is.
- Beide tegelijk in een PoC is overkill; alleen online in productie is onverantwoord. In productie blijft offline een gate en draait online continu mee.
- Vang productiefouten (duimpje omlaag, afgewezen acties) op, label ze en voer ze terug in de golden dataset en de judge-prompts.

## Bronnen

- RAGAS: https://docs.ragas.io/
- DeepEval: https://deepeval.com/
