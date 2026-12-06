# Europcar Lernpfad (study page for the second interview)

Interactive study page for Jorge's second interview for **Head of Fleet Planning & Lifecycle Management** at Europcar Mobility Group (Hamburg, 9 Dec 2026, with Michael Knippel, Managing Director Germany, and Stefan Honsberg, Director HR).

- Live page: https://jorgeaguilarsalas.github.io/case-interactives/europcar-lernpfad/
- **Status:** DRAFT. It grows one topic at a time. Each topic is first explained in chat, then added here.
- **Purpose:** learning and rehearsal for Jorge. It is not interview material to show Europcar.
- **Language:** explanations are in Spanish; interview phrases and technical terms are in German.
- **Design:** same palette and step logic as `europcar-praesentation/` (step pills, ← / → keys).
- Single self-contained file (`index.html`), with no external scripts except Google Fonts.
- Official record: Google Drive, folder "Europcar". Drive keeps the HTML copies as `Europcar — Lernpfad R2 (interaktiv) — DRAFT vN.html`; older copies are marked SUPERSEDED.

## Structure

| Step | Content |
|---|---|
| 0 · Übersicht | The 23 topics of the preparation plan in five blocks (A economics, B decisions, C own experience, D answers and presentation, E logistics), with their status: ✅ seen, 🔄 in progress, ⬜ pending. Topics that have a view link to it. |
| 1 · Tema 1 · Lebenszyklus | One car, five **involved areas** (not strictly sequential stages), the vocabulary used in the interview deck v1.2 and in the presentation's Europcar mode: Fleet Einkauf → Operations, Instandhaltung, Schadenmanagement → Remarketing. |
| 2 · Tema 2 · Vertragsarten | Contract simulator: the same car under buyback, at-risk or leasing, two scenarios side by side (see below). |
| 3 · Tema 3 · Kosten je Monat | Monthly cost and cost per rental day (see below). |
| 4 · Glosar | German terms. |

### Topic 1 in detail

1. **Route of the five areas,** grouped as *1 · Entra / 2 · Trabaja / 3 · Sale*.
   - Clicking an area shows what happens there, which data it provides, which cost block it belongs to, and Stefan Honsberg's wording from round 1 (Flotteneinkauf, Repair = Instandhaltung, Recovery = Schadenmanagement).
2. **Scenario button:** "good utilisation, but damage and late return". It marks two things and switches the numeric example below.
   - Where money is lost: Schadenmanagement and Remarketing.
   - Which areas supply the data: Operations (who had the car), Instandhaltung (workshop cost and days), Fleet Einkauf (contract terms).
3. **The two cost blocks:** public group figures from the Europcar Mobility Group Management Report 2025 (group level, **not Germany**).
   - Fleet holding costs: €1,079 M.
   - Fleet operating costs: €1,138 M.
   - The point is that both blocks are of similar size. Loss of value is one of the two big blocks, not "the largest cost".
4. **Numeric example, illustrative.** One car, buyback contract, 10 months, shown as a waterfall with one colour per area.

| Area | Line | Base case | Scenario |
|---|---|---|---|
| Operations | Mieterlöse (rental revenue) | +10,260 € (228 rental days × 45 €, 75 % utilisation) | +11,610 € (258 days, 85 %) |
| Operations | Betriebskosten (cleaning, transfers, commissions) | −1,800 € | −2,000 € |
| Operations | Versicherung (insurance) | −500 € | −500 € |
| Instandhaltung | Wartung und Reparaturen | −900 € | −1,100 € |
| Schadenmanagement | Schäden netto (damage minus recharged) | −500 € (1,200 − 700) | −2,300 € (3,000 − 700) |
| Fleet Einkauf | Einflottung (registration, preparation) | −300 € | −300 € |
| Fleet Einkauf | Finanzierung (financing) | −600 € | −600 € |
| Remarketing | Wertverlust (loss of value) | −4,000 € (25,000 → buyback 21,000) | −5,100 € (4,000 + 800 return-damage deduction + 300 late return) |
| **Total** | **Deckungsbeitrag je Fahrzeug** (contribution per vehicle) | **+1,660 €** | **−290 €** |

**Waterfall structure (since v4).** The area lines are followed by a subtotal *Fahrzeugergebnis vor Finanzierung* (base +2,260 €, scenario +310 €). Then comes the financing line (−600 €), shown as **Finance / Controlling**, not Fleet Einkauf. The total is called **Vereinfachtes Fahrzeugergebnis (10 Monate)**: because it includes financing, it is not an official Deckungsbeitrag of Europcar.

**Assumptions:**
- **Days:** 304 days = 10 months of financially available days; 75 % and 85 % utilisation on that basis.
- **Revenue and costs:** 45 € per rental day net of VAT; commissions are included in the running operating costs. Insurance is a fleet operating cost; which area administers it depends on the organisation.
- **Kilometres:** the 30,000 km limit is respected in both cases.
- **Return deductions:** the 800 € concern items other than the damage already counted in net damage costs (e.g. wear, missing equipment), so nothing is counted twice.
- **Late return:** 300 € is an isolated contractual charge, with no extra holding days.
- **Financing:** assumed 3 % a year × about 23,000 € average capital × 10/12 ≈ 575 €, rounded to 600 €. Europcar's actual rate is unknown.
- **Buyback price:** 21,000 € applies to a return that meets the contract (vertragsgerechte Rückgabe).

**Changes after the external audit of 5 Dec 2026 (v4):**
- **Topic 1 framing:**
  - German intro "Ein Fahrzeug – fünf beteiligte Bereiche": not every car passes through every area in the same order.
  - Instandhaltung and Schadenmanagement are shown as support during use.
  - Stefan's terms are marked "R1, sinngemäß" (approximate).
  - The area card says "Categoría de coste" and explains that areas supply data while Controlling decides the cost classification.
- **Public-figures card:** now headed "Kostenkategorien, nicht Abteilungsgrenzen", with definitions and a source link. It states that Holding Costs is the block and loss of value is one component of it.
- **Terminology:** Netto-Schadenkosten; laufende Fahrzeugbetriebskosten.
- **Learning checks:** the assumptions are listed on the page, and a second check question was added: "¿por qué no basta con mirar la utilización?".
- **Accessibility:**
  - topic list entries are real buttons;
  - aria-pressed and aria-current are set;
  - focus is restored after re-render;
  - German text is marked lang="de";
  - multi-digit step hashes work;
  - arrow keys are ignored while focus is in input elements.

### Topic 2 in detail: contract simulator (since v5; audit 5 applied in v6)

Sequence on the page: **1 · Entender** (German intro + five prepared comparisons) → **2 · Cambiar y comparar** (simulator) → **3 · Explicar** (German interview phrase + comprehension check).

- **Two panels, A and B.** Each chooses a contract (Buyback / At-risk / Leasing) and a few levers:
  - Buyback: Abzüge vom Rückkaufpreis wegen Rückgabeabweichungen −800 €, Mehrkilometerkosten −450 € (3,000 km × 0.15 €), Gebühr wegen verspäteter Rückgabe −300 €, and a stress scenario "Rückkaufpartner erfüllt die Verpflichtung nicht" (market sale at 19,000 € + 400 € marketing costs; no claim recovery and no delay costs modelled).
  - At-risk: sale price slider 17,000–24,000 € (presets 19,000 / 21,000 / 22,500 € = unfavourable / central / favourable; sensitivity scenarios without probabilities).
  - Leasing: monthly rate slider 400–560 € (default 480 €), Mehrkilometerkosten −450 €, Minderwertausgleich −800 €.
- **Per panel:** waterfall on a shared scale (area colours from topic 1; common base +6,260 € shown as one line), subtotal "Zwischenergebnis nach Vertragskosten, vor zusätzlich modellierter Finanzierung" (with a leasing footnote), "zusätzlich modellierte Finanzierung" (600 € for buyback/at-risk, 0 € extra for leasing), result, and "Piezas del contrato" (fixed / variable / residual value / data the team monitors).
- **Delta table A vs B** line by line, with an automatic sentence naming which lines explain the difference (or noting that equal results can hide different risks).
- **Risk panel "Was ist nicht im Ergebnis enthalten?"**: Kapitalbindung, Flexibilität, Vertragsrisiko, Restwertrisiko, Liquidität for the chosen contracts, German panel note, Fahrzeugwert ≠ Finanzierungsbedarf ≠ Eigenkapitalbindung, and the Management Report 2025 statement that buyback supports seasonal fleet flexibility.
- **Collapsibles:** simulator assumptions (incl. IFRS 16 note) and "Weitere Vertragsbedingungen" (dimensions, not facts about Europcar contracts).
- **Challenges (active):** "Preparar simulación" sets B to 21,000 € or 480 € and focuses the slider; the learner moves it until B − A = 0 €; answers are collapsed. At-risk break-even vs clean buyback = **21,400 €**; leasing = **460 €/month**; with 800 € buyback deductions the at-risk break-even falls to **20,600 €**. Valid only for these assumptions.
- **Reference results:** buyback +1,660 €; at-risk +2,760 / +1,260 / −740 €; leasing +1,460 €; buyback with deductions (−800, −300) +560 €; with all three charges +110 €; leasing with both charges +210 €; counterparty stress scenario −740 €.
- **Audit 5 (5 Dec 2026, simulator) applied in v6:**
  - Arithmetic validated (11 combinations); no formula changes.
  - Visible notes: not an IFRS result or liquidity statement; model assumptions, not statements about Europcar Germany contracts, purchase terms or margins; identical 10-month holding period only for comparability; lower at-risk price may also lengthen marketing time (not modelled); IFRS 16 depends on lease term and short-term exemptions; return charges ≠ net damage costs (no double counting).
  - Delta table lists each return charge separately; "Rückkaufpartner (Hersteller oder Händler)" instead of "manufacturer".
  - Accessibility: arrow keys change steps only when focus is on the page body or the step navigation; role="status" announces A, B and B − A; challenge buttons move focus to the slider; h3 section headings; scope on table headers; keyboard-focusable scroll regions.
  - New EV comprehension answer and two German phrases (central idea, counterparty).
  - Not applied: the audit's average contract durations (10/19/30 months, June 2025) are unverified and not shown as figures.
- Content follows the chat explanation with external audit 4 (5 Dec 2026) applied: leasing is not "zero capital", at-risk is not "without conditions", leasing residual risk depends on the contract, the 200 € leasing gap is not attributed to lessor margin, Einflottung = entry only and Remarketingkosten = exit only.

**UX audit (audit 6, 5 Dec 2026) applied in v7 — progressive disclosure, calculations unchanged:**
- First view answers three questions without scrolling: what distinguishes the contracts (three short cards), which scenario is better and by how much (sticky bar with A, B and B − A, plus an automatic sentence), and which key risk is not in the figure (Restwertrisiko and Flexibilität; all five dimensions under "Alle Risiken vergleichen").
- Neutral start: B = at-risk at 21,000 € (difference −400 € = remarketing costs).
- Prepared comparisons grouped in three levels (understand two contracts → change conditions → extreme risk).
- Per-scenario waterfall and contract building blocks folded under "Ver cálculo detallado · Berechnung anzeigen"; one visible comparison table.
- "Interviewtraining" section: three break-even challenges, EV question, three German phrases with Spanish cue and reveal.
- "Referencia" groups assumptions, IFRS 16, panel note and further contract conditions.
- Notes ≥ 14 px, small controls 44 px; sticky result bar also on mobile.

### Topic 3 in detail: cost per month and per rental day (since v8; audit 8 applied in v9)

Content follows the chat explanation with external audit 7 (5 Dec 2026) applied.
- **Sticky result bar:** cost per month, cost per rental day (*Fahrzeugkosten je Vermiettag* = costs ÷ rented days), result over 10 months. Four scenarios with an explanation sentence: base 860 € / 37.72 € / +1,660 €; only more days (258) 33.33 € / +3,010 € (optimistic bound); topic-1 scenario 11,900 € ÷ 258 = 46.12 € / −290 €; 10 planned rental days lost to the workshop 39.45 € / +1,210 €.
- **Car calendar:** 304 cells (rented / workshop / available but not rented) and a rented-days slider that changes only the denominator.
- **Monthly bill:** stacked bar with toggle "¿Dónde se contabiliza?" (holding 430 € incl. Einflottung as in Europcar's note 4.2 / operating 370 € / financing 60 €) vs "¿De qué depende?" (time / use / mixed / one-off). Accounting classification ≠ cost behaviour.
- **One rental day:** cost per day (stacked 18.86 + 16.23 + 2.63 €) vs 45 € revenue; (45 − cost) × days = result.
- **Interviewtraining** (workshop question, two German phrases) and **Referencia**: public group figures from the Consolidated Financial Statements 2025 notes 4.2/4.3 (verified) with a marker for the 379.8 € KPI ("not reconcilable"), further cost items, assumptions and terms.

**Audit 8 (5 Dec 2026, content + UX/UI) applied in v9:** aggregated rented / workshop / idle bar first, 304-day grid folded (illustrative positions, workshop as one continuous block); public 379.8 € KPI moved to a separate card (no marker on the ≈ 687 € bar); manual slider states "Ajuste manual activo: volvemos a los costes del caso base"; behaviour labels corrected (Betriebskosten mostly use/booking/revenue-driven; Wartung and Schäden mixed; Rückgabekosten mixed and grouped as holding only in the example); base sentence no longer implies all costs are time-driven; question-style section titles; single live announcement, aria-valuetext on the slider, focus moves to the result section after the challenge; darker amber for AA contrast with white text; central-idea phrase added.

**v10 (6 Dec 2026, readability fix requested by Jorge):** cost group cards simplified — each group has a short Spanish sentence on what it means (e.g. "Corre aunque el coche esté parado"), each line shows name and amount on one row with a short "depende de: …" in Spanish and the area as a coloured dot; detailed German notes moved to the tooltip; behaviour view in a 2 × 2 grid on desktop.

**v11 (6 Dec 2026, requested by Jorge):** German terms added next to the Spanish labels in topic 3 (muted italic, no layout change): result bar (Kosten je Monat, Kosten je Vermiettag, Fahrzeugergebnis), section titles, legend (Vermiettage, ausgefallene Vermiettage, nicht vermietete Fahrzeugtage), slider (Vermiettage), toggle (Kostenart / Kostenverhalten), group headers (Haltekosten, Betriebskosten, Finanzierung, zeitabhängig, nutzungsabhängig, gemischt, einmalig), each line's description and driver, and the day bars (Kosten je Vermiettag, Tageserlös).

**v12 (6 Dec 2026):** topic 3 Interviewtraining gains a card on citing public figures — two caveats (group, not Germany; the 379.8 € KPI is not a simple division of the P&L cost blocks, ≈ 687 €), German answer, a question for the interviewers, a short version and what not to say.

**v13 (6 Dec 2026):** topic 3 shows a "TCO je Fahrzeug" card under the result bar (TCO over the 10-month holding period = holding 4,300 € + operating 3,700 € + financing 600 € = 8,600 € → 860 €/month → 37.72 €/rental day; updates with each scenario, e.g. 11,900 € in the topic-1 scenario), a line separating Haltedauer / Haltekosten / TCO, a note that the TCO scope is agreed with Fleet Controlling, and a German phrase in Interviewtraining.

### Topic 5 in detail: Repair & Recovery (since v14, in audit)

Added because Stefan named "Flotteneinkauf, Repair, Recovery" in R1 and the job ad names "Reparaturkosten, Standzeiten".
- **Sticky bar:** days in workshop (Werkstattstandzeit), Recovery-Quote, effect per car vs base.
- **Repair:** 12-day workshop timeline by step (diagnosis 1, approval 2, parts 6, repair 2, QC 1 → 8 of 12 days are waiting); scenarios parts in stock (8 days, +188 €), approval within 24 h (11 days, +47 €), both (7 days, +235 €); toggle 47 €/day with demand vs 16 €/day without; data points and KPIs per step.
- **Recovery:** waterfall 1,200 € damage → 700 € recovered (58.3 %): no proof −200 €, liability waiver −150 € (already paid by the customer), bad debt −100 €, dispute −50 €; levers time-stamped photos (840 €, 70.0 %, +140 €) and faster collection (890 €, 74.2 %, +190 €); data points and KPIs per step; note on Fahrzeugrückholung.
- Interviewtraining (which three data points first; which data point prevents most "no proof" losses), German phrases and a question for Stefan on the meaning of "Recovery". Effects per 1,000 cars only (German fleet size unknown).
- The overview now lists topic 4 (utilisation) as a separate concept page (`/auslastung-konzept/`) and topic 5 as step 4.

**v16 (6 Dec 2026):** topic 5 audit applied. Shorter workshop time no longer counts the 16 €/day holding cost as a saving: the improvement is +31 € per recovered rental day only with additional demand, 0 € without (parts +124 €, approval +31 €). Effects scaled "per 1,000 comparable cases". Two recovery quotas: gross (58.3 %) and on enforceable claims (66.7 %). Liability reduction described as contractually excluded liability. Added data cells (Gutachten/Versicherungsfreigabe, Werkstattkapazität, Spätschäden bei Remarketing), Werkstattstandzeit/P90 definition, overlap and photo-assumption note, three new German defence cards, hatched wait segments, data tables folded by default.

**v15 (6 Dec 2026):** block B of the overview lists a new pending topic "Modelos predictivos (ML) para la flota" (demand, cancellations, residual value, damage, maintenance); outline in Drive ("Tema B · Modelos predictivos (ML) — DRAFT v0"), not yet built as a page step.

## Rules for content

- **Illustrative figures.** All example numbers are invented to explain the mechanism. They are not Europcar, Nexio Fleet or customer data.
- **Public figures** are quoted at group level with their source and are never presented as figures for Germany.
- No unverified claims, in particular two that the external audit of 5 Dec 2026 removed:
  - "at-risk cars are normally bought cheaper";
  - "leasing has no surprises".

## Pending

- **Topic 3:** Jorge confirms; then mark as seen and continue with topic 4 (utilisation).
- Topics 3–23 of the plan.

## Decisions

- **Learning progress (5 Dec 2026, Jorge):** no saved progress or stored answers in the page. The status icons in the overview (✅ / 🔄 / ⬜) are updated by hand with each version.

## Source

Europcar Mobility Group, Management Report for the year ended 31 Dec 2025: https://www.europcar-mobility-group.com/financial/documents/69f37c88e6219712096522.pdf
