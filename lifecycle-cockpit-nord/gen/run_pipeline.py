"""Runs the same SQL pipeline as the web app with Python's sqlite3.
1) loads CSVs (same type inference as the app), 2) builds the previous-week
decision log from the current run with noise (synthetic history), 3) prints checks."""
import csv, glob, os, random, sqlite3, sys

APP = sys.argv[1] if len(sys.argv) > 1 else "../app"
rnd = random.Random(7)


def load(con, path):
    name = os.path.splitext(os.path.basename(path))[0]
    with open(path, encoding="utf-8") as f:
        rows = list(csv.reader(f))
    head, data = rows[0], rows[1:]
    types = []
    for j in range(len(head)):
        vals = [r[j] for r in data if r[j] != ""]
        def isnum(x):
            try:
                float(x); return True
            except ValueError:
                return False
        types.append("REAL" if vals and all(isnum(x) for x in vals) else "TEXT")
    con.execute(f'CREATE TABLE "{name}" (' + ",".join(f'"{h}" {t}' for h, t in zip(head, types)) + ")")
    conv = [(lambda x: float(x) if x != "" else None) if t == "REAL" else (lambda x: x if x != "" else None) for t in types]
    con.executemany(f'INSERT INTO "{name}" VALUES (' + ",".join("?" * len(head)) + ")",
                    [[c(v) for c, v in zip(conv, r)] for r in data])


def build(with_log=True):
    con = sqlite3.connect(":memory:")
    for p in sorted(glob.glob(os.path.join(APP, "data", "*.csv"))):
        if not with_log and p.endswith("decision_log.csv"):
            continue
        load(con, p)
    if not with_log:
        con.execute("CREATE TABLE decision_log (vehicle_id TEXT, run_date TEXT, ampel TEXT, haltewert_eur REAL, action TEXT)")
    for p in sorted(glob.glob(os.path.join(APP, "sql", "*.sql"))):
        con.executescript(open(p, encoding="utf-8").read())
    return con


if __name__ == "__main__":
    con = build(with_log=False)
    cur = con.execute("SELECT vehicle_id, ampel, haltewert, action FROM v_recommendation").fetchall()
    # previous week: mostly the same colour, some noise; FZ-1042 was yellow last week (learning example)
    prev = []
    for vid, amp, hw, act in cur:
        p = amp
        if amp == "rot" and rnd.random() < 0.30:
            p = "gelb"
        elif amp != "rot" and rnd.random() < 0.06:
            p = rnd.choice(["grün", "gelb", "rot"])
        if vid == "FZ-1042":
            p = "gelb"
        prev.append((vid, "2026-11-30", p, round(hw + rnd.gauss(0, 25), 2), "Wochenlauf"))
    with open(os.path.join(APP, "data", "decision_log.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["vehicle_id", "run_date", "ampel", "haltewert_eur", "action"]); w.writerows(prev)
    con = build(with_log=True)
    q = lambda s: con.execute(s).fetchall()
    print("KPI", q("SELECT * FROM v_region_kpi"))
    print("actions", q("SELECT action_grp, COUNT(*) FROM (SELECT CASE WHEN action LIKE 'Transfer%' THEN 'Transfer' ELSE action END action_grp FROM v_recommendation) GROUP BY 1 ORDER BY 2 DESC"))
    print("by contract/ampel", q("SELECT contract_type, ampel, COUNT(*), ROUND(AVG(haltewert)) FROM v_recommendation GROUP BY 1,2"))
    print("defleet slots", q("SELECT channel, slot, COUNT(*) FROM v_defleet_list GROUP BY 1,2"))
    print("balance", q("SELECT station_id, group_code, vehicles, ROUND(forecast_days), ROUND(capacity_days), ROUND(coverage_ratio,2) FROM v_station_balance ORDER BY coverage_ratio LIMIT 6"))
    print("balance hi", q("SELECT station_id, group_code, vehicles, ROUND(coverage_ratio,2) FROM v_station_balance ORDER BY coverage_ratio DESC LIMIT 5"))
    print("mkt", q("SELECT group_code, sales, ROUND(market_index,3) FROM v_market_index"))
    print("cost", q("SELECT group_code, age_band, ROUND(cost_per_month) FROM v_cost_rates ORDER BY 1,2"))
    print("1042", q("SELECT vehicle_id, station_id, age_months, odometer_km, ROUND(expected_days,1), ROUND(contribution), ROUND(value_now), ROUND(value_next), ROUND(value_loss), ROUND(exp_costs), ROUND(capital_cost), ROUND(haltewert), ampel, action, reason FROM v_recommendation WHERE vehicle_id='FZ-1042'"))
    print("sample red", q("SELECT vehicle_id, contract_type, station_id, group_code, ROUND(haltewert), action, reason FROM v_recommendation WHERE ampel='rot' LIMIT 5"))
    print("sample transfer", q("SELECT vehicle_id, station_id, to_station, ROUND(haltewert), ROUND(transfer_gain), reason FROM v_recommendation WHERE action LIKE 'Transfer%' LIMIT 4"))
    print("upgrades", q("SELECT station_id, group_code, rentals_booked, forced_upgrades, ROUND(upgrade_rate,2) FROM v_upgrades_30 ORDER BY upgrade_rate DESC LIMIT 4"))
