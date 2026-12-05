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
| 1 · Tema 1 · Lebenszyklus | How a car moves through the five **Flottenbereiche**, the vocabulary used in the interview deck v1.2 and in the presentation's Europcar mode: Fleet Einkauf → Operations, Instandhaltung, Schadenmanagement → Remarketing. |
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

**Assumptions:**
- **Financing:** about 3 % a year on about €23,000 average tied-up capital (25,000 at entry, 21,000 at exit) for 10 months ≈ €575, rounded to €600. The rate is assumed; Europcar's actual rate is unknown.
- **Contract:** buyback, purchase price €25,000, buyback price €21,000 fixed, return in month 10, maximum 30,000 km, damage within the return norm.
- **Reading of the scenario:** €1,350 more revenue, but €3,300 more costs (operations +200, repairs +200, damage +1,800, return deductions +1,100). The car that looked best in Operations loses money. No single area sees the full result.

## Rules for content

- **Illustrative figures.** All example numbers are invented to explain the mechanism. They are not Europcar, Nexio Fleet or customer data.
- **Public figures** are quoted at group level with their source and are never presented as figures for Germany.
- No unverified claims, in particular two that the external audit of 5 Dec 2026 removed:
  - "at-risk cars are normally bought cheaper";
  - "leasing has no surprises".

## Pending

- **Topic 2 (contract types: buyback, at-risk, leasing):** explained in chat on 5 Dec 2026, not yet in the page.
  - Planned: a selector that switches the same waterfall between the three contract types; for at-risk, also by used-car market.
  - Illustrative results already discussed: buyback +1,660 €; at-risk +2,760 / +1,260 / −740 € (good, expected or bad market, with −400 € selling costs); leasing +1,460 € (rate 480 € × 10).
- Topics 3–23 of the plan.

## Source

Europcar Mobility Group, Management Report for the year ended 31 Dec 2025: https://www.europcar-mobility-group.com/financial/documents/69f37c88e6219712096522.pdf
