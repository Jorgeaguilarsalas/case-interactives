# Lifecycle Cockpit Nord (demo, synthetic data)

Prototype of a fleet lifecycle decision tool for a fictional region "Nord" (10 stations, 1,200 vehicles):
for every vehicle it recommends **halten, verlegen (Pooltransfer) oder ausflotten / zurückgeben** and shows where every number comes from.

Live: https://jorgeaguilarsalas.github.io/case-interactives/lifecycle-cockpit-nord/

**All data is synthetic and fictional.** No company data, no product of any car-rental company, no real brands.

## How it works

1. `data/*.csv` – 17 exports that imitate typical source systems (fleet master, telematics, rental contracts,
   reservations / booking curve, workshop, damage management, buyback and lease contracts, fixed-asset accounting,
   residual-value curves, remarketing sales, controlling parameters, previous-week decision log, master data).
2. The page loads them into SQLite in the browser ([sql.js](https://github.com/sql-js/sql.js), MIT, vendored in `vendor/`).
3. `sql/10_base.sql → 20_demand.sql → 30_value.sql → 40_decision.sql` build the model as views:
   vehicle state → demand vs. capacity per station and group → market value and **Haltewert (30 days)** →
   capacity-limited transfer plan → rules (buyback window, lease end, km limits, km thresholds) → traffic light,
   recommendation and weekly defleet list (limited by remarketing capacity, two-week confirmation rule).
4. Views: overview (schematic region map, coverage heat table), recommendations, weekly list, vehicle file with
   provenance of each figure, data sources (preview, download, **replace a CSV and recompute**), SQL console, method.

**Haltewert** = expected rental days × (revenue − usage cost per day) − value loss (market value for at-risk,
buyback price for buyback, excess km for leasing) − expected workshop and damage cost − capital cost.

## Regenerate the data

```
cd gen
python3 generate.py ../data        # synthetic exports (fixed seed)
python3 run_pipeline.py ..         # runs the same SQL with sqlite3, writes data/decision_log.csv, prints checks
```

## Versions

**v1 (07.12.2026):** first version – 17 sources, 4 SQL layers, 7 views; showcase vehicle FZ-1042 (at-risk compact,
Hamburg-Altona → transfer to Hamburg airport, km threshold in sight).
