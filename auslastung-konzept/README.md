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
