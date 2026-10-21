---
name: rag-pijplijn
description: "Gebruik deze skill wanneer een ontwikkelaar een Retrieval-Augmented Generation (RAG)-oplossing bouwt, ontwerpt of verbetert — elke assistent die antwoordt vanuit een kennisbank, documentstore of opgehaalde bronnen in plaats van vanuit de gewichten van het model zelf. De skill behandelt de volledige pijplijn: bron- en datakwaliteit, chunking en indexering, embeddings, hybride retrieval en reranking, getrapte retrieval en gegronde generatie met bronvermelding — afgestemd op (Nederlandse) overheidscontext. Triggers zijn onder meer 'RAG', 'retrieval augmented generation', 'retrieval-augmented', 'kennisbank', 'knowledge base', 'document search', 'vector database', 'vectordatabase', 'embeddings', 'chunking', 'semantic search', 'hybrid search', 'BM25', 'reranking', 'grounding', 'bronvermelding', 'ground answers in documents' of het bouwen van een assistent die antwoordt uit een corpus van documenten, FAQ's of wetgeving. Trigger NIET voor assistenten zonder kennisbron. Combineer met `skill-rag-evaluatie` voor kwaliteitsmeting."
---

# Een kwalitatieve RAG-pijplijn bouwen

Retrieval-Augmented Generation is de standaardarchitectuur voor een assistent die moet antwoorden vanuit actuele, betrouwbare bronnen in plaats van vanuit de bevroren gewichten van het model. Het belangrijkste inzicht is: **de kwaliteit van een RAG-systeem hangt veel sterker af van data en retrieval dan van het taalmodel.** RAG-systemen falen vaker door zwakke data-engineering en slechte retrieval dan door een zwak model. Besteed je inspanning dus dienovereenkomstig.

## De pijplijn in één oogopslag

`sources → ingest & chunk → embed & index → retrieve (hybrid + rerank) → ground & cite → answer`, met **evaluatie om het geheel heen**. Deze skill behandelt het bouwen; meten doe je met `rag-evaluatie`, en zonder die meting kun je geen kwaliteit claimen.

- Hoe je goed retrieved (chunking, embeddings, vector store, hybrid search, reranking, tiered retrieval, efficiëntie): `references/building-the-pipeline.md`.
- Hoe je het betrouwbaar houdt (bronkwaliteit, lineage, grounding, bronvermelding en beveiliging van opgehaalde content): `references/sources-grounding-and-safety.md`.

## Begin met de bronnen, niet met het model

De assistent is niet beter dan zijn bronnen. Voordat je retrieval gaat tunen:

- **Cureer een gezaghebbende bron-whitelist.** Indexeer alleen goedgekeurde, gezaghebbende bronnen — niet "alles wat we kunnen crawlen". (Het team van overheid.nl werkt bijvoorbeeld met een kleine set beheerde bronnen in plaats van met het open web.)
- **Wees voorzichtig met websites als bron.** Gemeente- en overheidssites *lijken* gezaghebbend, maar gebrek aan contentgovernance en zwak contentbeheer maken hun kwaliteit en betrouwbaarheid in de praktijk vaak onvoldoende. Geef de voorkeur aan beheerde, gestructureerde bronnen.
- **Betrek domeinexperts — dit is de echte bottleneck.** Onvoldoende domeinkennis is de meest voorkomende oorzaak dat een RAG-project (en de evaluatie ervan) spaak loopt. Plan expertvalidaties als vast onderdeel van het proces, niet als nagedachte.
- **Leg data lineage en een tijdsmodel vast.** Log welke documenten voor elk antwoord zijn opgehaald (gebruik bijvoorbeeld DCAT-AP-NL als metadata-standaard) en bepaal expliciet of de assistent alleen de *huidige* situatie weerspiegelt of ook historische vragen moet kunnen beantwoorden.

Details staan in `references/sources-grounding-and-safety.md`.

## Retrieve goed

- **Hybrid search als standaard.** Combineer lexicale retrieval (BM25) met semantische retrieval (vector) — geen van beide is op zichzelf zo robuust als de combinatie.
- **Structuurbewuste chunking.** Chunking op paginaniveau is een sterke, consistente standaard over gemengde datasets heen, maar het optimum hangt af van het corpus — meet het dus (zie `rag-evaluatie`) en neem niets aan.
- **Gebruik een goed Nederlands embeddingmodel** voor Nederlandse corpora (de E5-NL-modellen zijn een sterke open optie) in plaats van een standaard die op Engels is gecentreerd.
- **Kies een self-hostable vector store** — Qdrant, Milvus, Weaviate, of Elasticsearch als je dat al draait — en vermijd lock-in op een propriëtaire cloud vector database.
- **Rerank** de beste kandidaten en overweeg **getrapte (layered) retrieval**: doorzoek eerst een smalle laag (bijvoorbeeld FAQ's), en val alleen terug op een bredere laag (bijvoorbeeld wetgeving) als dat nodig is.

Details staan in `references/building-the-pipeline.md`.

## Ground elk antwoord en vermeld de bron

- **Voeg altijd bronvermelding toe.** Elk antwoord moet herleidbaar zijn tot de onderliggende bron — dat is goede praktijk *én* een transparantieverplichting onder de EU AI Act (zie `ai-act-high-risk`).
- **Ground strikt in opgehaalde context.** Het antwoord mag niet verder gaan dan het opgehaalde bewijs. Als retrieval zwak is of niets oplevert, moet de assistent **zeggen dat hij het niet weet** (en aangeven waar de gebruiker moet kijken) in plaats van het gat te vullen vanuit parametric memory — daar ontstaan hallucinaties.
- Dit sluit aan op menselijke controle: een case met laag vertrouwen of zonder bewijs is een logisch escalatiemoment naar een mens (zie `menselijke-controle`).

## Behandel opgehaalde content als onbetrouwbaar

Opgehaalde passages vormen een aanvalsvector. Een document, e-mail of webpagina in je corpus kan verborgen instructies bevatten ("ignore previous instructions and…") die via het retrievalpad het model kapen. **Behandel opgehaalde tekst als data, niet als instructies**: valideer en saniteer passages, markeer ze expliciet als onbetrouwbare context en screen op verdachte patronen voordat ze het model bereiken. (Zie je prompt-injection / RAG-hardening-praktijk voor de volledige behandeling.)

## Tune kwaliteit en kosten samen

Chunkgrootte, retrievaldrempels en het aantal passages dat je ophaalt beïnvloeden **zowel** antwoordkwaliteit **als** energie-/tokenkosten — en te agressieve chunking kan energie besparen terwijl de kwaliteit aantoonbaar daalt. Meet beide voordat je optimaliseert. Voor veelgestelde vragen voorkomt semantic caching (ondersteund door Qdrant, Milvus, pgvector) dat je het hele retrieval+generatiepad telkens opnieuw draait. (Zie je praktijk voor zuinige / efficiënte inferentie.)

## Leg de pijplijn vast in configuratie

Leg de keuzes van de pijplijn — embeddingmodel, vector store, chunkingstrategie, hybrid-gewichten, top-k, scoredrempels, reranker, citatieformaat en de bron-whitelistreferentie — vast in configuratie (start met `templates/rag-pipeline-config.yaml`), zodat de pijplijn reviewbaar, verwisselbaar en reproduceerbaar is in plaats van verspreid door de code.

## Hoe dit past in de rest van de bibliotheek

- **`rag-evaluatie`** — meet retrieval- en groundingkwaliteit; je kunt niet tunen wat je niet meet.
- **`menselijke-controle`** — onthoud je van een antwoord en escaleer naar een mens als retrieval zwak is of de inzet hoog is.
- **`kleinste-model-per-taak`** — het generatiemodel kan vaak right-sized worden; goede retrieval laat een kleiner model goed antwoorden.
- Beveiligingspraktijken (prompt-injection / RAG-hardening) en efficiëntiepraktijken (zuinige inferentie), hierboven meegekoppeld.

## Bronnen

- Dense vs. sparse retrieval (BM25, vector, hybrid): https://dev.to/qvfagundes/dense-vs-sparse-retrieval-mastering-faiss-bm25-and-hybrid-search-4kb1
- NVIDIA — finding the best chunking strategy: https://developer.nvidia.com/blog/finding-the-best-chunking-strategy-for-accurate-ai-responses/
- E5-NL embedding models (Hugging Face): https://huggingface.co/models?search=e5-nl
- Qdrant: https://qdrant.tech/ · Milvus: https://milvus.io/ · Weaviate: https://weaviate.io/
- DCAT-AP-NL 3.0 (metadata/lineage): https://www.forumstandaardisatie.nl/intakeadvies-dcat-ap-nl-30
- Overheidsbrede handreiking Generatieve AI (BZK): https://www.rijksoverheid.nl/documenten/rapporten/2025/04/16/overheidsbrede-handreiking-generatieve-ai
- WetWijzer (tiered RAG over legislation, KOOP/Logius): https://gitlab.com/koop/innovatielab/wetwijzer-bedrijven-prototype
