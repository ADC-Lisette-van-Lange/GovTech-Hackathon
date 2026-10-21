# Building Skills voor een Digitale Assistent in publieke organisaties

---

## Over dit project

Dit project ondersteunt overheidsteams bij het verantwoord ontwikkelen van digitale assistenten. Het bevat **Claude Code skills** voor gestructureerde begeleiding tijdens de ontwikkeling van een digitale assistent. 

---

## Skills

De skills in `.claude/skills/` begeleiden ontwikkelaars stap voor stap langs relevante eisen en aandachtspunten:

| Skill | Omschrijving |
|---|---|
| `master-skill` | Analyseert de use case en bepaalt welke skills in welke volgorde relevant zijn |
| `skill-eu-ai-act` | Classificeert de assistent onder de EU AI Act en brengt de bijbehorende verplichtingen in beeld |
| `skill-Algoritmeregister` | Begeleidt publicatie in het Algoritmeregister: categorie bepalen, velden verzamelen, teksten opstellen |
| `skill-privacy-anonymisation` | Stelt de AVG-grondslag vast, scheidt persoonlijke en inzichtenlaag en bepaalt wanneer een DPIA nodig is |
| `skill-human-in-the-loop` | Kiest het juiste toezichtsmodel en bouwt override- en escalatiepaden in architectuur en UI |
| `skill-iama` | Bepaalt of een IAMA, DPIA of FRIA nodig is en routeert naar de juiste functionarissen |
| `skill-rag-pijplijn` | Begeleidt de bouw van een RAG-pipeline: bronkwaliteit, chunking, hybride retrieval en bronvermelding |
| `skill-rag-evaluatie` | Maakt RAG-kwaliteit meetbaar met een golden dataset, RAGAS-metrics en een LLM-judge als CI-gate |
| `skill-kleinste-model` | Splitst de assistent op in taken en kiest per taak het kleinste model dat volstaat |
| `skill-llmops-monitoring` | Richt observability in voor productie: kwaliteitsmeting, kostenmonitoring, logging en feedbackloop |
| `skill-ui-huisstijl` | Vertaalt de huisstijl van de organisatie naar NL Design System design tokens |
| `skill-wcag` | Toetst de gebruikersinterface aan WCAG 2.2 AA: contrast, toetsenbord, schermlezer en focusbeheer |

---


## Installatie

### Claude Code (CLI of Code-tabblad in de desktop-app)

Installeer alle skills in één keer als plugin:

```
/plugin marketplace add ADC-Consulting/Skills-Framework
/plugin install plugin-skills@adc-consulting
```

Bijwerken na nieuwe wijzigingen: `/plugin marketplace update adc-consulting`, daarna `/reload-plugins` of een nieuwe sessie.

Werk je in deze repository zelf, dan worden de skills uit `.claude/skills/` al automatisch geladen; de plugin is dan niet nodig.

### Claude-chat (desktop-app of claude.ai)

Upload elke skillmap als zip via **Instellingen → Mogelijkheden → Skills** en zet *Code execution* aan. De zip moet de skillmap bevatten met `SKILL.md` erin.

> Claude gebruikt de `name` uit de `SKILL.md`, niet de mapnaam — `skill-eu-ai-act` heet bijvoorbeeld `ai-act-high-risk`.
