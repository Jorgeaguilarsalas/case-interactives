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
| 2 · Glosar | German terms. |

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

## Rules for content

- **Illustrative figures.** All example numbers are invented to explain the mechanism. They are not Europcar, Nexio Fleet or customer data.
- **Public figures** are quoted at group level with their source and are never presented as figures for Germany.
- No unverified claims, in particular two that the external audit of 5 Dec 2026 removed:
  - "at-risk cars are normally bought cheaper";
  - "leasing has no surprises".

## Pending

- **Topic 2: decisions from the audit before building it.**
  - Homogeneous comparison: same horizon, revenue and operating costs, with the differences made explicit (acquisition or lease rate, financing, exit price, remarketing costs).
  - The at-risk sale prices are shown explicitly.
  - The leasing rate is assumed to exclude maintenance and insurance.
  - The same 300 € Einflottung in all three types is a deliberate assumption.
  - A panel *Was ist nicht im Ergebnis enthalten?* covers capital, flexibility, contract risk and residual risk.
  - The goal is to explain risk, not to recommend a contract type.

- **Topic 2 (contract types: buyback, at-risk, leasing):** explained in chat on 5 Dec 2026, not yet in the page.
  - Planned: a selector that switches the same waterfall between the three contract types; for at-risk, also by used-car market.
  - Illustrative results already discussed: buyback +1,660 €; at-risk +2,760 / +1,260 / −740 € (good, expected or bad market, with −400 € selling costs); leasing +1,460 € (rate 480 € × 10).
- Topics 3–23 of the plan.

## Decisions

- **Learning progress (5 Dec 2026, Jorge):** no saved progress or stored answers in the page. The status icons in the overview (✅ / 🔄 / ⬜) are updated by hand with each version.

## Source

Europcar Mobility Group, Management Report for the year ended 31 Dec 2025: https://www.europcar-mobility-group.com/financial/documents/69f37c88e6219712096522.pdf
