# De pijplijn bouwen — ingestie, indexering, retrieval

Lees dit om de retrievalhelft van een RAG-systeem goed te bouwen. Het is een methode met verstandige defaults; verifieer de keuzes op je eigen corpus met `rag-evaluatie` — het optimum is corpusafhankelijk.

## 1. Ingestie en chunking

- **Chunk met oog voor structuur.** Splits op documentstructuur (secties, pagina's, koppen) in plaats van op blinde vensters met vaste grootte die zinnen halveren. **Chunking op paginaniveau** is een sterke, consistente default voor gemengde datasets; het optimum verschilt nog steeds per corpus, dus gebruik het als meetbaar startpunt, niet als vaste waarheid.
- **Bewaar metadata per chunk.** Neem bron-id, titel, sectie, datum/versie en access level mee op elke chunk — nodig voor citaties, filtering, lineage en het tijdsmodel.
- **Let op de trade-off tussen grootte en kwaliteit.** Kleinere chunks verbeteren precision maar kunnen context verliezen; grotere chunks houden context vast maar verdunnen relevantie en kosten meer tokens. Te agressieve chunking kan energie besparen terwijl de antwoordkwaliteit aantoonbaar daalt — meet beide.

## 2. Embeddings

- **Laat taal en model aansluiten.** Gebruik voor Nederlandse corpora een sterk Nederlands embeddingmodel (de open E5-NL-modellen zijn een goede optie) in plaats van een Engels-gecentreerde default — embeddingkwaliteit stuurt retrievalkwaliteit.
- **Versioneer je embeddingmodel.** Een wijziging in embeddingmodel maakt de index ongeldig; re-embed en evalueer opnieuw wanneer je wisselt.
- **Overweeg fine-tuned / domeinembeddings** voor smalle domeinen als generieke embeddings slecht retrieven.

## 3. Vector store

- **Geef de voorkeur aan self-hostable, open opties** — Qdrant, Milvus of Weaviate — of Elasticsearch als je organisatie dat al draait. Vermijd lock-in op een propriëtaire cloud vector database; dataresidentie en exitstrategieën tellen ook in overheidscontext (zie praktijken rond digitale soevereiniteit).
- **Gebruik metadatafiltering** (access level, bron, datum) tijdens querytime, zodat retrieval autorisatie en actualiteit respecteert.
- Veel van deze stores ondersteunen ook **semantic caching** voor herhaalde queries — nuttig voor veelgestelde FAQ's.

## 4. Retrieval

- **Hybrid search als standaard.** Combineer **BM25** (lexicaal, sterk op exacte termen, namen, codes) met **vectorsimilariteit** (semantisch, sterk op parafrases). Fuseer de resultaten (bijv. weighted of reciprocal-rank fusion). Geen van beide is los zo robuust als de combinatie, zeker niet bij overheidsteksten vol specifieke termen en referentienummers.
- **Rerank de beste kandidaten.** Haal een bredere set op en herschik die daarna met een cross-encoder/reranker voordat je de beste paar naar het model stuurt. Dit verhoogt precision meestal meer dan eindeloos sleutelen aan de basisretriever.
- **Stel een relevantiedrempel in.** Als niets de lat haalt, retourneer dan "geen bron met voldoende vertrouwen gevonden" — dat voedt abstain-/escalatiegedrag, in plaats van een zwak antwoord af te dwingen.
- **Tune top-k bewust.** Meer passages kunnen recall helpen, maar voegen tokens, latency en ruis toe; zoek de kleinste k die je kwaliteitslat haalt.

## 5. Getrapte (layered) retrieval

Doorzoek eerst een smalle laag met hoge precision (bijvoorbeeld gecureerde FAQ's), en val pas terug op een bredere laag met lagere precision (bijvoorbeeld volledige wetgeving) als de eerste laag geen goed antwoord oplevert. Zo blijven veelvoorkomende vragen snel en goedkoop en bewaar je zware retrieval voor de moeilijke gevallen — het project WetWijzer zag goede resultaten met dit patroon.

## 6. Efficiëntie (tune mét kwaliteit, niet ertegenin)

Chunkgrootte, thresholds en passageaantallen beïnvloeden allemaal zowel kwaliteit als energie/kosten. Optimaliseer het ene niet blind ten koste van het andere: meet antwoordkwaliteit naast tokens/latency en gebruik semantic caching voor herhaalde vragen. (Zie de praktijk voor efficiënte inferentie; en `kleinste-model-per-taak` voor right-sizing van het generatiemodel — sterke retrieval laat vaak een kleiner model goed antwoorden.)

## Bronnen

- Dense vs. sparse retrieval: https://dev.to/qvfagundes/dense-vs-sparse-retrieval-mastering-faiss-bm25-and-hybrid-search-4kb1
- NVIDIA — chunking strategy: https://developer.nvidia.com/blog/finding-the-best-chunking-strategy-for-accurate-ai-responses/
- E5-NL embeddings: https://huggingface.co/models?search=e5-nl
- Qdrant: https://qdrant.tech/ · Milvus: https://milvus.io/ · Weaviate: https://weaviate.io/
