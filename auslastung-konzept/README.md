# Flottenauslastung steuern – Konzept (vom Fahrzeugtag bis Deutschland)

Concept page prepared for Jorge's Europcar R2 interview (09.12.2026), topic 4 (utilisation) from a systems perspective. **Neutral concept, fictional example data unless marked as a public source; no third-party branding; not a description of any company's existing systems.**

Live: https://jorgeaguilarsalas.github.io/case-interactives/auslastung-konzept/

## Sections
1. **Fahrzeugtag** – one status per vehicle and day (vermietet, verfügbar, Aufbereitung, Transfer, Werkstatt/Schaden); interactive 304-day example with steppers and presets; status sum check; financial (228 ÷ 304 = 75.0 %) vs operational utilisation (228 ÷ 272 = 83.8 %) and the main lever.
2. **Ebenen** – vehicle, station, pool, region, Germany: question, KPIs, decision, rhythm; weighted aggregation (pool 60 ÷ 72 = 83.3 %, not the 85.2 % simple average).
3. **Fahrzeuggruppe** – station 84 % overall hides Kompakt 98 % with turndowns and SUV 60 %.
4. **Pool Hamburg** – Friday, compact group; transfer slider Stadt West → Flughafen; optimum 8 cars: +744 € contribution − 280 € transfer = +464 € (assumptions: 3-day rentals, 31 €/rental day, 35 € per transfer; return transfer not included, otherwise +184 €); buying cars only pays from ≈ 16 rental days per car and month.
5. **Nachfrage** – funnel: 420 requests, 46 turndowns, 374 reservations, 42 cancellations/no-shows, 332 rentals, 18 upgrades.
6. **Ausnahmemeldungen** – example exception rules with owners (data quality, vehicle, station, pool, region).
7. **Aufbau** – five steps and an example vehicle-day data model.
8. **Definitionen** – KPI definitions, public reference (group financial utilisation 76.6 % in 2025, Management Report), open questions.

## v2 (6 Dec 2026) — executive audit applied
Arithmetic confirmed (presets, slider 0–11, funnel, public figure). Changes are about definitions, scope of assumptions and presentation:
- Vehicle-day stated as a simplified planning unit; real rental days derive from rental transactions, intra-day status changes resolved by fixed rules.
- "vermietbereit, nicht vermietet" replaces "verfügbar (frei oder reserviert)"; reserved = extra booking information, ready ≠ bookable; days before infleet / after defleet outside the denominator; statuses still to define (blocked for remarketing, stolen, infleet in preparation).
- Status check renamed "Modellbilanz: 304 von 304 Tagen verteilt" with a note that it is a model rule, not a data-quality test; the data-quality alert labelled as an external example; zero-denominator case shows "—".
- Levels presented as a target picture; examples are independent, not aggregated from one dataset; IDs/timestamps against double counting.
- Pool: "Modelloptimum: 8 Fahrzeuge – nur unter den gezeigten Annahmen"; best-case assumptions spelled out (3-day rentals materialise, no new bottlenecks, no follow-up bookings or opportunity cost); break-even worded as "rechnerischer Break-even … tatsächlich nachgefragte Vermiettage".
- Demand: funnel rebuilt (420 → 374 → 332 with turndowns and cancellations as side exits, upgrades as subset); utilisation based on rental days of the 332 rentals; only involuntary upgrades signal shortage; cancellations/no-shows affect expected demand and capacity; turndown rate defined (qualified, unique, capacity-driven).
- Structure from 8 to 5 sections plus a folded reference; workshop colour changed to slate (not warning amber); ready segment with outline/hatch for ≥ 3:1 distinction.
