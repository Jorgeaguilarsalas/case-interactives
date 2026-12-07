# Audit-Snapshot (generated from the same SQL with Python sqlite3)

Use this if the page cannot be rendered (it needs JavaScript). Values must match the page.

- Headline "Übersicht": Diese Woche: 15 Verkäufe, 39 Rückgaben und 7 Transfers vorgeschlagen
- SQL files (run in this order): sql/10_base.sql, sql/20_demand.sql, sql/30_value.sql, sql/40_decision.sql
- Region KPIs: vehicles 1200, rented today 494, workshop today 105, traffic light green/yellow/red 924/129/147, book value total 25,489,471 EUR, at-risk market minus book -90,589 EUR, Haltewert total 30 days 519,392 EUR
- Weekly list (channel, slot, count): [('Rückgabe', 'Diese Woche', 39), ('Rückgabe', 'Nächste 2 Wochen', 73), ('Verkauf', 'Diese Woche', 15), ('Verkauf', 'Warteschlange', 7)]

## FZ-1042 (v_recommendation)

| field | value |
|---|---|
| vehicle_id | FZ-1042 |
| station_id | HAM-ALT |
| contract_type | At-risk |
| age_months | 10 |
| odometer_km | 27400.0 |
| expected_days | 12.9 |
| rev_day | 45.0 |
| cost_day | 14.0 |
| contribution | 400.0 |
| market_index | 0.9648 |
| value_now | 18692.86 |
| value_next | 18476.81 |
| value_loss | 216.04 |
| exp_costs | 146.18 |
| capital_cost | 46.73 |
| haltewert | -8.95 |
| ampel | gelb |
| action | Transfer nach HAM-FLH |
| reason | Am Standort HAM-FLH ca. 27 statt 13 Miettage; Vorteil 396 € nach Transferkosten. |
| km_next | 28432.0 |

How to reproduce: `cd gen && python3 run_pipeline.py ..` (rebuilds decision_log.csv from the current run with a fixed seed and prints checks), or open the SQL console on the page and run the example "Herleitung FZ-1042".
