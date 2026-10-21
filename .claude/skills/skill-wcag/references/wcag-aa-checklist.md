# WCAG 2.2 niveau A + AA checklist (voor assistentinterfaces)

Gebruik dit als criterialijst tijdens de eindreview. De opbouw is zo gekozen dat je eerst aandacht besteedt aan de punten die het meest wegen voor conversationele/chatinterfaces, en daarna de rest bevestigt.

Deze lijst **parafraseert** de bedoeling van elk succescriterium en voegt een korte noot toe over wat dat betekent in een chat-UI — het is een werkhulp, geen vervanging van de normatieve tekst. Gebruik voor de gezaghebbende formulering en technieken de W3C Quick Reference: https://www.w3.org/WAI/WCAG22/quickref/ (filter op niveau A en AA).

Criteria met **[nieuw in 2.2]** bestonden niet in WCAG 2.1. Succescriterium 4.1.1 "Parsing" is in 2.2 **verwijderd** en ontbreekt hier daarom bewust.

## Inhoud

- [Deel A — De criteria die het hardst bijten in chat-UI's](#part-a)
- [Deel B — Volledige A + AA-lijst, beknopt (volgens POUR)](#part-b)
  - [Waarneembaar](#perceivable)
  - [Bedienbaar](#operable)
  - [Begrijpelijk](#understandable)
  - [Robuust](#robust)

---

<a id="part-a"></a>
## Deel A — De criteria die het hardst bijten in chat-UI's

Krijg deze goed en je hebt het grootste deel aangepakt van wat specifiek in assistentinterfaces misgaat.

1. **1.4.3 Contrast (Minimum) — AA.** Gewone tekst heeft ≥ 4,5:1 contrast nodig; grote tekst ≥ 3:1 ten opzichte van de achtergrond. Gebruik `scripts/check_contrast.py`. Veelvoorkomende fouten: lichtgrijze tijdstempels, placeholdertekst en knoppen in merkkleuren.

2. **1.4.11 Non-text Contrast — AA.** UI-componenten en betekenisvolle graphics (icon-only knoppen, inputranden, focusindicatoren, verzendpijl) hebben ≥ 3:1 contrast nodig tegen aangrenzende kleuren. Een focusring die je niet kunt zien, faalt hierop.

3. **2.1.1 Keyboard / 2.1.2 No Keyboard Trap — A.** Alles moet met het toetsenbord bedienbaar zijn; focus moet altijd weer weg kunnen. Test: verstuur een bericht, open en sluit elk menu/paneel, en bereik elke quick reply — zonder muis.

4. **2.4.7 Focus Visible — AA**, en **2.4.11 Focus Not Obscured (Minimum) — AA [nieuw in 2.2].** Elk focusbaar element heeft een zichtbare focusindicator, en dat gefocuste element mag niet verborgen raken achter een sticky header, sticky composer bar of zwevende widget. Chatlayouts met vaste boven- of onderbalken schenden 2.4.11 vaak.

5. **4.1.3 Status Messages — AA.** Statuswijzigingen die de focus niet verplaatsen moeten via een ARIA live region worden aangekondigd. Dit criterium zit achter het **aankondigen van gestreamde assistentantwoorden en de status "typt…"**. Gebruik `aria-live="polite"` (vaak met `role="log"` op het transcript); kondig per afgerond bericht aan, niet per token.

6. **4.1.2 Name, Role, Value — A.** Elke control moet een correcte naam, rol en status aan hulptechnologie doorgeven. Het invoerveld voor berichten heeft een programmatisch label nodig; custom chips/toggles hebben correcte rollen en pressed/expanded-state nodig. Geef de voorkeur aan native elementen, dan krijg je dit grotendeels cadeau.

7. **1.3.1 Info and Relationships — A.** Structuur die visueel wordt overgebracht moet ook programmatisch beschikbaar zijn: het transcript als lijst, berichten als lijstitems, koppen in logische volgorde, inputs gekoppeld aan labels. Fake structuur niet met gestylede `<div>`'s.

8. **1.1.1 Non-text Content — A.** Beschrijvende `alt` voor betekenisvolle afbeeldingen; `alt=""` voor decoratieve afbeeldingen. Avatars, inline afbeeldingen die de assistent terugstuurt en icon-only knoppen hebben allemaal toegankelijke namen nodig.

9. **1.4.1 Use of Color — A.** Onderscheid gebruiker en assistent, of fout en succes, niet alleen met kleur — voeg een label, icoon of tekst toe.

10. **2.2.1 Timing Adjustable — A.** Kan een sessie of gesprek verlopen, waarschuw de gebruiker dan en laat verlengen toe; laat ingevoerde tekst niet stil verdwijnen. Dit speelt vaak in geauthenticeerde overheidsflows.

11. **2.5.8 Target Size (Minimum) — AA [nieuw in 2.2].** Interactieve targets zijn minstens 24×24 CSS px groot (met uitzonderingen voor spacing). Quick-reply chips, icon-only knoppen en de verzendknop zijn bekende probleemgevallen.

12. **3.3.1 Error Identification / 3.3.2 Labels or Instructions / 3.3.3 Error Suggestion — A/A/AA.** Inputs hebben zichtbare labels en instructies; fouten worden in tekst benoemd en aan het veld gekoppeld (`aria-describedby`); waar mogelijk wordt een correctie voorgesteld.

13. **3.3.8 Accessible Authentication (Minimum) — AA [nieuw in 2.2].** Zit de assistent achter een login, eis dan geen cognitieve puzzel (zoals vervormde tekst overtypen of hoofdrekenen). Laat passwordmanagers, copy-paste en passkeys toe.

14. **2.3.3 Animation from Interactions — AAA (streef ernaar) + `prefers-reduced-motion`.** Typing-dot-animaties, message slide-ins en auto-scroll moeten voorkeuren voor minder beweging respecteren. (2.3.3 is AAA, maar de reduced-motion-instelling van het OS respecteren is goedkoop en mag worden verwacht.)

---

<a id="part-b"></a>
## Deel B — Volledige A + AA-lijst, beknopt (volgens POUR)

Bevestig elk van deze punten. Items die al in Deel A zijn uitgewerkt, zijn gemarkeerd met → A#.

<a id="perceivable"></a>
### Waarneembaar

- **1.1.1 Non-text Content (A)** — tekstalternatieven voor niet-tekstuele content. → A8
- **1.2.1 Audio-only / Video-only (Prerecorded) (A)** — transcript for audio-only; transcript or audio track for video-only. Relevant if the assistant returns media.
- **1.2.2 Captions (Prerecorded) (A)** — captions for prerecorded video with audio.
- **1.2.3 Audio Description or Media Alternative (Prerecorded) (A)** — describe important visual info in prerecorded video.
- **1.2.4 Captions (Live) (AA)** — captions for live audio content.
- **1.2.5 Audio Description (Prerecorded) (AA)** — audio description for prerecorded video.
- **1.3.1 Info and Relationships (A)** — structure/relationships available programmatically. → A7
- **1.3.2 Meaningful Sequence (A)** — reading/navigation order makes sense (e.g. messages in chronological DOM order).
- **1.3.3 Sensory Characteristics (A)** — instructions don't rely solely on shape, size, or position ("press the button on the right").
- **1.3.4 Orientation (AA)** — works in both portrait and landscape; don't lock orientation.
- **1.3.5 Identify Input Purpose (AA)** — set `autocomplete` on inputs collecting user info (name, email) so they can be autofilled.
- **1.4.1 Use of Color (A)** — colour isn't the only means of conveying meaning. → A9
- **1.4.2 Audio Control (A)** — if audio plays automatically for >3s, provide a way to pause/stop it.
- **1.4.3 Contrast (Minimum) (AA)** — text contrast 4.5:1 / 3:1 large. → A1
- **1.4.4 Resize Text (AA)** — text scalable to 200% without loss of content/function; use relative units, don't disable zoom.
- **1.4.5 Images of Text (AA)** — use real text, not images of text (logos excepted).
- **1.4.10 Reflow (AA)** — content reflows to a 320px-wide viewport without two-dimensional scrolling. Chat windows and side panels must reflow on mobile/zoom.
- **1.4.11 Non-text Contrast (AA)** — UI components and graphics ≥ 3:1. → A2
- **1.4.12 Text Spacing (AA)** — no loss of content when users override line height / letter / word / paragraph spacing.
- **1.4.13 Content on Hover or Focus (AA)** — tooltips/popovers triggered on hover/focus are dismissable, hoverable, and persistent. Affects chat tooltips and "info" popovers.

<a id="operable"></a>
### Bedienbaar

- **2.1.1 Keyboard (A)** — all functionality via keyboard. → A3
- **2.1.2 No Keyboard Trap (A)** — focus can always leave a component. → A3
- **2.1.4 Character Key Shortcuts (A)** — single-character shortcuts can be turned off or remapped (don't trap "/" or "j/k" for screen-reader users).
- **2.2.1 Timing Adjustable (A)** — time limits adjustable/extendable. → A10
- **2.2.2 Pause, Stop, Hide (A)** — moving/auto-updating content can be paused/stopped/hidden (auto-scrolling transcript, carousels).
- **2.3.1 Three Flashes or Below Threshold (A)** — nothing flashes more than 3×/second.
- **2.4.1 Bypass Blocks (A)** — a way to skip repeated blocks (skip link to main/composer).
- **2.4.2 Page Titled (A)** — pages have descriptive `<title>`.
- **2.4.3 Focus Order (A)** — focus order preserves meaning and operability.
- **2.4.4 Link Purpose (In Context) (A)** — link purpose clear from text or context (avoid bare "click here").
- **2.4.5 Multiple Ways (AA)** — more than one way to find pages (search + nav). N/A for a single-screen widget.
- **2.4.6 Headings and Labels (AA)** — headings and labels are descriptive.
- **2.4.7 Focus Visible (AA)** — visible focus indicator. → A4
- **2.4.11 Focus Not Obscured (Minimum) (AA) [new in 2.2]** — focused element not fully hidden by other content. → A4
- **2.5.1 Pointer Gestures (A)** — multipoint/path-based gestures have a single-pointer alternative.
- **2.5.2 Pointer Cancellation (A)** — actions trigger on up-event, not down; allow abort.
- **2.5.3 Label in Name (A)** — a control's accessible name contains its visible label text (critical for voice control).
- **2.5.4 Motion Actuation (A)** — functionality triggered by device motion has a UI alternative and can be disabled.
- **2.5.7 Dragging Movements (AA) [new in 2.2]** — any drag operation has a single-tap/click alternative.
- **2.5.8 Target Size (Minimum) (AA) [new in 2.2]** — targets ≥ 24×24px (with spacing exceptions). → A11

<a id="understandable"></a>
### Begrijpelijk

- **3.1.1 Language of Page (A)** — page language set (`<html lang="nl">` / `"en"`).
- **3.1.2 Language of Parts (AA)** — mark inline language changes (e.g. an English phrase inside Dutch content) with `lang`.
- **3.2.1 On Focus (A)** — receiving focus doesn't trigger an unexpected change of context.
- **3.2.2 On Input (A)** — changing a setting doesn't auto-trigger an unexpected context change unless the user is warned.
- **3.2.3 Consistent Navigation (AA)** — navigation is consistent across pages.
- **3.2.4 Consistent Identification (AA)** — components with the same function are identified consistently.
- **3.2.6 Consistent Help (A) [new in 2.2]** — if a help mechanism exists (contact, FAQ, human handoff), it appears in a consistent location across pages. Directly relevant to an assistant's "talk to a human" / fallback option.
- **3.3.1 Error Identification (A)** — input errors identified in text. → A12
- **3.3.2 Labels or Instructions (A)** — labels/instructions provided for inputs. → A12
- **3.3.3 Error Suggestion (AA)** — suggest a correction when known. → A12
- **3.3.4 Error Prevention (Legal, Financial, Data) (AA)** — for legal/financial/data submissions, make actions reversible, checked, or confirmed. Applies when the assistant submits a government request, application, or payment.
- **3.3.7 Redundant Entry (A) [new in 2.2]** — don't make users re-enter info they already provided in the same session (auto-populate or let them reuse it).
- **3.3.8 Accessible Authentication (Minimum) (AA) [new in 2.2]** — no cognitive-function test required to log in. → A13

<a id="robust"></a>
### Robuust

- **4.1.2 Name, Role, Value (A)** — correct name/role/value/state for all UI components. → A6
- **4.1.3 Status Messages (AA)** — status messages exposed to assistive tech without moving focus. → A5
- *(4.1.1 Parsing — removed in WCAG 2.2; do not test against it.)*

---

### Korte herinnering over verificatie

Deze lijst doorlopen is een handmatige review. Combineer die met: het contrastscript (`scripts/check_contrast.py`), een geautomatiseerde scan (axe-core / pa11y / Lighthouse), een toetsenbord-only pass en een schermlezersmoke test. Geautomatiseerde tooling vangt maar een deel van deze criteria — veel punten (focusvolgorde, betekenisvolle volgorde, foutsuggesties, label-in-name) vragen menselijk oordeel.
