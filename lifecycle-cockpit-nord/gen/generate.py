"""
Synthetic source data for the Lifecycle Cockpit Nord demo.

All data is fictional. Each CSV imitates an export from a typical source system
of a car-rental company (fleet master, telematics, reservations, rental contracts,
workshop, damage management, residual-value provider / remarketing, fixed-asset
accounting, controlling parameters). Deterministic (fixed seed).

Usage: python3 generate.py <out_dir>
"""
import csv, math, os, random, sys
from datetime import date, timedelta

OUT = sys.argv[1] if len(sys.argv) > 1 else "../app/data"
os.makedirs(OUT, exist_ok=True)
rnd = random.Random(20261207)
D0 = date(2026, 12, 7)          # data cut-off (Datenstichtag)
N_VEH = 1200


def w(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(header)
        wr.writerows(rows)
    print(f"{name:32s} {len(rows):6d} rows")


def months_between(a, b):
    return (b.year - a.year) * 12 + (b.month - a.month) - (1 if b.day < a.day else 0)


def add_months(d, m):
    y = d.year + (d.month - 1 + m) // 12
    mo = (d.month - 1 + m) % 12 + 1
    return date(y, mo, min(d.day, 28))


# ---------------------------------------------------------------- stations
STATIONS = [
    # id, name, city, lat, lon, weight, airport
    ("HAM-FLH", "Hamburg Flughafen", "Hamburg", 53.630, 9.991, 0.17, 1),
    ("HAM-HBF", "Hamburg Hauptbahnhof", "Hamburg", 53.553, 10.006, 0.12, 0),
    ("HAM-ALT", "Hamburg-Altona", "Hamburg", 53.552, 9.935, 0.07, 0),
    ("BRE-FLH", "Bremen Flughafen", "Bremen", 53.047, 8.787, 0.09, 1),
    ("BRE-HBF", "Bremen Hauptbahnhof", "Bremen", 53.083, 8.813, 0.07, 0),
    ("HAJ-FLH", "Hannover Flughafen", "Hannover", 52.461, 9.685, 0.12, 1),
    ("HAN-HBF", "Hannover Hauptbahnhof", "Hannover", 52.377, 9.741, 0.10, 0),
    ("KIE-HBF", "Kiel Hauptbahnhof", "Kiel", 54.315, 10.132, 0.07, 0),
    ("LUB-ZEN", "Lübeck Zentrum", "Lübeck", 53.866, 10.687, 0.05, 0),
    ("OSN-HBF", "Osnabrück Hauptbahnhof", "Osnabrück", 52.273, 8.062, 0.04, 0),
]
SID = [s[0] for s in STATIONS]
w("stations.csv", ["station_id", "station_name", "city", "lat", "lon", "is_airport"],
  [(s[0], s[1], s[2], s[3], s[4], s[6]) for s in STATIONS])


def dist_km(a, b):
    sa = next(s for s in STATIONS if s[0] == a); sb = next(s for s in STATIONS if s[0] == b)
    dy = (sa[3] - sb[3]) * 111.0
    dx = (sa[4] - sb[4]) * 111.0 * math.cos(math.radians((sa[3] + sb[3]) / 2))
    return math.hypot(dx, dy) * 1.25  # road factor


tr = []
for a in SID:
    for b in SID:
        if a != b:
            km = dist_km(a, b)
            tr.append((a, b, round(km), round(25 + 0.55 * km)))
w("transfer_costs.csv", ["from_station", "to_station", "road_km", "transfer_cost_eur"], tr)

# ---------------------------------------------------------------- groups & models
GROUPS = [
    # group, name, gearbox, fuel, avg_price_day, usage_cost_day, km_per_rental_day, share
    ("A", "Mini", "Schaltung", "Benzin", 32, 11, 65, 0.10),
    ("B", "Kompakt", "Schaltung", "Benzin", 45, 14, 80, 0.27),
    ("C", "Kompakt Automatik", "Automatik", "Benzin", 52, 15, 85, 0.17),
    ("D", "Mittelklasse", "Automatik", "Diesel", 68, 18, 105, 0.16),
    ("E", "SUV / Kombi", "Automatik", "Hybrid", 78, 20, 110, 0.12),
    ("F", "Van 9-Sitzer", "Schaltung", "Diesel", 95, 24, 120, 0.06),
    ("G", "Elektro Kompakt", "Automatik", "Elektro", 55, 12, 75, 0.12),
]
GINFO = {g[0]: g for g in GROUPS}
w("vehicle_groups.csv",
  ["group_code", "group_name", "gearbox", "fuel", "avg_revenue_per_day_eur", "usage_cost_per_day_eur",
   "avg_km_per_rental_day", "upgrade_to"],
  [(g[0], g[1], g[2], g[3], g[4], g[5], g[6], {"A": "B", "B": "C", "C": "D", "D": "E", "E": "", "F": "", "G": "C"}[g[0]])
   for g in GROUPS])

MODELS = [
    # model_key, group, description, manufacturer, list_price, base_drop_pct (first month), monthly_drop_pct, eur_per_km, threshold_km, threshold_drop
    ("A1", "A", "Mini 3-Türer Benzin", "Hersteller A", 16500, 0.09, 0.0105, 0.045, 30000, 450),
    ("A2", "A", "Mini 5-Türer Benzin", "Hersteller C", 17400, 0.10, 0.0110, 0.045, 30000, 450),
    ("B1", "B", "Kompakt 5-Türer Benzin", "Hersteller A", 25000, 0.10, 0.0120, 0.050, 30000, 600),
    ("B2", "B", "Kompakt 5-Türer Benzin", "Hersteller B", 23800, 0.11, 0.0125, 0.050, 30000, 600),
    ("C1", "C", "Kompakt 5-Türer Automatik", "Hersteller A", 28200, 0.10, 0.0118, 0.055, 30000, 650),
    ("C2", "C", "Kompakt Limousine Automatik", "Hersteller C", 27600, 0.11, 0.0120, 0.055, 30000, 650),
    ("D1", "D", "Mittelklasse Kombi Automatik", "Hersteller B", 38500, 0.11, 0.0125, 0.070, 40000, 900),
    ("D2", "D", "Mittelklasse Limousine Automatik", "Hersteller A", 39900, 0.12, 0.0130, 0.070, 40000, 900),
    ("E1", "E", "SUV Hybrid Automatik", "Hersteller C", 44500, 0.10, 0.0115, 0.075, 40000, 1000),
    ("E2", "E", "Kombi Hybrid Automatik", "Hersteller B", 46200, 0.11, 0.0120, 0.075, 40000, 1000),
    ("F1", "F", "Van 9-Sitzer Diesel", "Hersteller B", 47800, 0.09, 0.0100, 0.060, 50000, 1100),
    ("G1", "G", "Elektro Kompakt 58 kWh", "Hersteller C", 36900, 0.15, 0.0165, 0.060, 30000, 800),
    ("G2", "G", "Elektro Kompakt 77 kWh", "Hersteller A", 41200, 0.16, 0.0170, 0.060, 30000, 850),
]
MINFO = {m[0]: m for m in MODELS}
REF_KM_PER_MONTH = 2500
rows = []
for m in MODELS:
    for age in range(0, 25):
        v = m[4] * (1 - (m[5] if age > 0 else 0) - m[6] * age)
        rows.append((m[0], age, round(v), age * REF_KM_PER_MONTH, m[7], m[8], m[9]))
w("residual_curves.csv",
  ["model_key", "age_months", "value_at_ref_km_eur", "ref_km", "adj_eur_per_km_above_ref", "threshold_km", "threshold_drop_eur"],
  rows)
w("models.csv", ["model_key", "group_code", "model_description", "manufacturer", "list_price_eur"],
  [(m[0], m[1], m[2], m[3], m[4]) for m in MODELS])

# ---------------------------------------------------------------- fleet master
# station-specific skews to create realistic imbalances
SKEW = {
    ("HAN-HBF", "D"): 1.9,   # too many D in Hannover Hbf
    ("HAM-FLH", "B"): 0.55,  # too few B at Hamburg airport -> forced upgrades
    ("KIE-HBF", "G"): 1.8,   # too many EVs in Kiel
    ("BRE-FLH", "E"): 1.5,
    ("OSN-HBF", "F"): 1.6,
}


def pick_station_group():
    while True:
        s = rnd.choices(STATIONS, weights=[x[5] for x in STATIONS])[0][0]
        g = rnd.choices(GROUPS, weights=[x[7] for x in GROUPS])[0][0]
        if rnd.random() < min(1.0, SKEW.get((s, g), 1.0) / 1.9):
            return s, g


fleet, contracts, leases, books = [], [], [], []
veh = []
for i in range(N_VEH):
    vid = f"FZ-{1000 + i}"
    st, g = pick_station_group()
    mk = rnd.choice([m[0] for m in MODELS if m[1] == g])
    m = MINFO[mk]
    # infleet: 2-17 months ago, more in spring (seasonal build-up)
    age = rnd.choices(range(2, 18), weights=[3, 3, 4, 5, 9, 11, 12, 11, 8, 6, 5, 4, 4, 3, 3, 3])[0]
    infleet = add_months(D0, -age) + timedelta(days=rnd.randint(-12, 12))
    if infleet > D0 - timedelta(days=40):
        infleet = D0 - timedelta(days=40 + rnd.randint(0, 20))
    age_m = max(1, months_between(infleet, D0))
    contract = rnd.choices(["Buyback", "At-risk", "Leasing"], weights=[55, 35, 10])[0]
    if g == "G" and rnd.random() < 0.4:
        contract = "Leasing"
    km_per_month = rnd.gauss(2550, 420) * (1.15 if st.endswith("FLH") else 1.0) * (1.25 if g == "F" else 1.0)
    odo = int(max(800, age_m * km_per_month + rnd.gauss(0, 600)))
    price = int(m[4] * rnd.uniform(0.84, 0.90))  # fleet discount
    status = "Aktiv"
    veh.append(dict(vid=vid, st=st, g=g, mk=mk, infleet=infleet, age=age_m, contract=contract,
                    odo=odo, kpm=km_per_month, price=price))
    fleet.append((vid, mk, g, st, infleet.isoformat(), contract, price, status))
    if contract == "Buyback":
        hold = rnd.choice([8, 9, 10, 10, 11, 12])
        if age_m >= hold:
            hold = age_m + rnd.choice([0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 5])
        wstart = add_months(infleet, hold - 1)
        wend = add_months(infleet, hold) + timedelta(days=14)
        if wend < D0 + timedelta(days=3):
            wend = D0 + timedelta(days=rnd.randint(3, 20))
            wstart = wend - timedelta(days=45)
        bb = int(price * (1 - 0.0125 * hold - 0.03))
        kml = 35000 if g in "ABCG" else 45000
        if g == "F":
            kml = 55000
        contracts.append((f"RK-{5000 + i}", vid, m[3], bb, wstart.isoformat(), wend.isoformat(), kml, 0.12, 250))
        mdep = round((price - bb) / hold, 2)
        acc = round(min(price - bb, mdep * age_m), 2)
        books.append((vid, "Buyback", price, acc, round(price - acc, 2), mdep))
    elif contract == "At-risk":
        plan_hold = rnd.choice([10, 12, 12, 14])
        if age_m >= plan_hold:
            plan_hold = age_m + 2
        planned_res = int(m[4] * (1 - m[5] - m[6] * plan_hold) * rnd.uniform(0.96, 1.01) * 0.98)
        mdep = round((price - planned_res) / plan_hold, 2)
        acc = round(mdep * age_m, 2)
        books.append((vid, "At-risk", price, acc, round(price - acc, 2), mdep))
    else:
        term = rnd.choice([6, 9, 12])
        if age_m >= term:
            term = age_m + rnd.choice([0, 1, 1, 2, 2, 3, 4])
        lend = add_months(infleet, term)
        if lend < D0 + timedelta(days=2):
            lend = D0 + timedelta(days=rnd.randint(2, 25))
        rate = int(price * 0.0175 + rnd.randint(-20, 20))
        kml = 2500 * term
        leases.append((f"LV-{7000 + i}", vid, "Leasinggesellschaft Nord (fiktiv)", rate, infleet.isoformat(), lend.isoformat(), kml, 0.10))
        rou = rate * term
        acc = round(rou / term * age_m, 2)
        books.append((vid, "Leasing (Nutzungsrecht)", rou, acc, round(rou - acc, 2), round(rou / term, 2)))

# ---------------------------------------------------------------- planted showcase vehicles
# FZ-1042 mirrors the learning example: at-risk compact, 10 months, 27,400 km, Hamburg centre
v = veh[42]
v.update(st="HAM-ALT", g="B", mk="B1", contract="At-risk", age=10, odo=27400, price=25000,
         infleet=date(2026, 2, 1), kpm=2740)
fleet[42] = (v["vid"], "B1", "B", "HAM-ALT", "2026-02-01", "At-risk", 25000, "Aktiv")
contracts[:] = [c for c in contracts if c[1] != v["vid"]]
leases[:] = [l for l in leases if l[1] != v["vid"]]
books[:] = [b for b in books if b[0] != v["vid"]]
books.append((v["vid"], "At-risk", 25000, 4000, 21000, 400))

w("fleet_master.csv",
  ["vehicle_id", "model_key", "group_code", "home_station_id", "infleet_date", "contract_type", "purchase_price_eur", "fleet_status"],
  fleet)
w("buyback_contracts.csv",
  ["contract_id", "vehicle_id", "manufacturer", "buyback_price_eur", "return_window_start", "return_window_end",
   "km_limit", "excess_km_fee_eur", "late_return_penalty_eur_per_week"],
  contracts)
w("lease_contracts.csv",
  ["lease_id", "vehicle_id", "lessor", "monthly_rate_eur", "lease_start", "lease_end", "km_limit", "excess_km_fee_eur"],
  leases)
w("book_values.csv",
  ["vehicle_id", "asset_class", "acquisition_value_eur", "accumulated_depreciation_eur", "book_value_eur", "monthly_depreciation_eur"],
  books)

# ---------------------------------------------------------------- rentals (last 90 days) & telematics
START = D0 - timedelta(days=90)
UTIL = {"A": 0.70, "B": 0.80, "C": 0.76, "D": 0.66, "E": 0.70, "F": 0.58, "G": 0.62}
STU = {("HAM-ALT", "B"): 0.50, ("HAN-HBF", "D"): 0.47, ("KIE-HBF", "G"): 0.42, ("OSN-HBF", "F"): 0.44, ("HAM-FLH", "B"): 0.93,
       ("BRE-FLH", "E"): 0.55}
rentals, odo_rows = [], []
ws_open = {}
rid = 300000
for v in veh:
    u = STU.get((v["st"], v["g"]), UTIL[v["g"]]) * rnd.uniform(0.88, 1.08)
    if v["vid"] == "FZ-1042":
        u = 0.62
    d = START
    km_now = v["odo"]
    km_track = []
    events = []
    while d < D0:
        if rnd.random() < u * 0.55:
            dur = max(1, min(14, int(rnd.expovariate(1 / 3.6)) + 1))
            if d + timedelta(days=dur) > D0 + timedelta(days=6):
                dur = max(1, (D0 - d).days + rnd.randint(0, 5))
            events.append((d, dur))
            d += timedelta(days=dur + rnd.choice([0, 0, 1, 1, 2]))
        else:
            d += timedelta(days=1)
    for (d1, dur) in events:
        rid += 1
        booked = v["g"]
        upgrade = 0
        if v["g"] in "CDE" and rnd.random() < (0.22 if v["st"] == "HAM-FLH" else 0.07):
            booked = {"C": "B", "D": "C", "E": "D"}[v["g"]]
            upgrade = 1
        km = int(dur * GINFO[v["g"]][6] * rnd.uniform(0.7, 1.35))
        ret_station = v["st"] if rnd.random() < 0.88 else rnd.choice(SID)
        price_day = GINFO[booked][4] * rnd.uniform(0.85, 1.2)
        rentals.append((f"MV-{rid}", v["vid"], booked, v["g"], upgrade, v["st"], ret_station,
                        d1.isoformat(), (d1 + timedelta(days=dur)).isoformat(), dur, km, round(price_day * dur, 2)))
        km_track.append((d1, dur, km))
    # odometer back-cast for last 28 days (daily snapshots)
    day_km = {}
    for (d1, dur, km) in km_track:
        for k in range(dur):
            dd = d1 + timedelta(days=k)
            day_km[dd] = day_km.get(dd, 0) + km / dur
    o = km_now
    for k in range(0, 28):
        dd = D0 - timedelta(days=k)
        odo_rows.append((v["vid"], dd.isoformat(), int(o)))
        o -= day_km.get(dd - timedelta(days=0), 0)
w("rental_contracts.csv",
  ["rental_id", "vehicle_id", "booked_group", "assigned_group", "upgrade_flag", "pickup_station_id", "return_station_id",
   "pickup_date", "return_date", "rental_days", "km_driven", "net_revenue_eur"],
  rentals)
w("telematics_odometer.csv", ["vehicle_id", "reading_date", "odometer_km"], odo_rows)

# ---------------------------------------------------------------- reservations / booking curve (next 35 days)
res = []
cnt = {}
for v in veh:
    cnt[(v["st"], v["g"])] = cnt.get((v["st"], v["g"]), 0) + 1
DEM = {("HAM-ALT", "B"): 0.40, ("HAN-HBF", "D"): 0.42, ("KIE-HBF", "G"): 0.38, ("OSN-HBF", "F"): 0.40, ("HAM-FLH", "B"): 1.05,
       ("BRE-FLH", "E"): 0.50}
for (s, g), n in sorted(cnt.items()):
    base = DEM.get((s, g), UTIL[g] * 0.86) * n
    airport = s.endswith("FLH")
    for k in range(1, 36):
        dd = D0 + timedelta(days=k)
        xmas = date(2026, 12, 19) <= dd <= date(2027, 1, 3)
        season = 1.0 + (0.30 if xmas and airport else 0.12 if xmas else 0) - (0.18 if date(2027, 1, 5) <= dd else 0)
        wk = 1.08 if dd.weekday() in (4, 5) else 1.0
        ly_final = max(0, round(base * season * wk * rnd.uniform(0.92, 1.08)))
        lead = k
        share = min(0.95, 0.30 + 0.65 * math.exp(-lead / 11))  # share of final booked at this lead time
        trend = rnd.uniform(0.95, 1.12) if s != "HAM-HBF" else rnd.uniform(1.10, 1.20)
        ly_same = round(ly_final * share)
        on_books = round(ly_same * trend)
        res.append((s, g, dd.isoformat(), lead, on_books, ly_same, ly_final))
w("reservations_on_books.csv",
  ["station_id", "group_code", "rental_date", "lead_time_days", "on_books_vehicle_days", "ly_on_books_same_lead",
   "ly_final_vehicle_days"],
  res)

# ---------------------------------------------------------------- workshop orders (last 180 days + open)
wo = []
won = 900000
for v in veh:
    n = rnd.choices([0, 1, 2, 3], weights=[45, 35, 15, 5])[0] + (1 if v["age"] > 11 else 0)
    for _ in range(n):
        won += 1
        opened = D0 - timedelta(days=rnd.randint(1, 180))
        reason = rnd.choices(["Wartung", "Verschleiß", "Unfallschaden", "Garantie", "Rückruf"], weights=[40, 25, 22, 9, 4])[0]
        diag, appr, parts, rep, qc = 1, rnd.choice([0, 1, 1, 2, 3]), rnd.choice([0, 0, 1, 3, 6, 9]), rnd.choice([1, 1, 2, 3]), 1
        total = diag + appr + parts + rep + qc
        closed = opened + timedelta(days=total)
        status = "Abgeschlossen" if closed <= D0 else "Offen"
        cost = {"Wartung": 180, "Verschleiß": 420, "Unfallschaden": 1300, "Garantie": 0, "Rückruf": 0}[reason]
        cost = round(cost * rnd.uniform(0.6, 1.6) * (1 + 0.04 * v["age"]), 2)
        wo.append((f"WA-{won}", v["vid"], reason, opened.isoformat(), diag, appr, parts, rep, qc,
                   closed.isoformat(), status, cost))
# ensure some vehicles are currently in workshop
for v in rnd.sample(veh, 55):
    won += 1
    opened = D0 - timedelta(days=rnd.randint(1, 8))
    parts = rnd.choice([2, 4, 6, 9])
    wo.append((f"WA-{won}", v["vid"], rnd.choice(["Unfallschaden", "Verschleiß", "Wartung"]), opened.isoformat(), 1, 1, parts, 2, 1,
               (opened + timedelta(days=5 + parts)).isoformat(), "Offen", round(rnd.uniform(300, 1800), 2)))
w("workshop_orders.csv",
  ["order_id", "vehicle_id", "reason", "opened_date", "days_diagnosis", "days_approval", "days_parts", "days_repair",
   "days_quality_check", "planned_ready_date", "status", "cost_eur"],
  wo)

# ---------------------------------------------------------------- damage cases (last 180 days)
dc = []
dcn = 400000
for r in rentals:
    if rnd.random() < 0.045:
        dcn += 1
        amount = round(rnd.choice([250, 400, 650, 900, 1400, 2200]) * rnd.uniform(0.8, 1.3), 2)
        recovered = round(amount * rnd.choice([0, 0.4, 0.6, 0.8, 1.0]), 2)
        dc.append((f"SF-{dcn}", r[1], r[0], r[8], amount, recovered,
                   rnd.choice(["Abgeschlossen", "Abgeschlossen", "In Bearbeitung"])))
w("damage_cases.csv",
  ["case_id", "vehicle_id", "rental_id", "reported_date", "damage_amount_eur", "recovered_eur", "status"], dc)

# ---------------------------------------------------------------- remarketing auction results (last 8 weeks)
ar = []
MKT = {"A": 1.00, "B": 0.965, "C": 0.985, "D": 0.95, "E": 1.01, "F": 1.02, "G": 0.90}
for k in range(220):
    m = rnd.choice(MODELS)
    age = rnd.randint(6, 16)
    km = int(age * rnd.gauss(2600, 400))
    curve = m[4] * (1 - m[5] - m[6] * age) - max(0, km - age * REF_KM_PER_MONTH) * m[7] - (m[9] if km > m[8] else 0)
    price = round(curve * MKT[m[1]] * rnd.uniform(0.96, 1.04), -1)
    ar.append((f"AU-{60000 + k}", m[0], (D0 - timedelta(days=rnd.randint(1, 56))).isoformat(), age, km, int(price),
               rnd.choice(["Online-Auktion", "Händlerverkauf", "Online-Auktion"])))
w("remarketing_sales.csv", ["sale_id", "model_key", "sale_date", "age_months", "odometer_km", "net_price_eur", "channel"], ar)

# ---------------------------------------------------------------- controlling parameters
w("parameters.csv", ["parameter", "value", "unit", "owner", "description"], [
    ("data_cutoff_date", D0.isoformat(), "Datum", "Data Engineering", "Datenstichtag der Exporte"),
    ("financing_rate_pa", 0.03, "Anteil p. a.", "Fleet Controlling", "Zinssatz Flottenfinanzierung"),
    ("horizon_days", 30, "Tage", "Fleet Planning", "Betrachtungshorizont Haltewert"),
    ("max_availability", 0.92, "Anteil", "Fleet Planning", "Maximal vermietbare Tage je Fahrzeug (Reinigung, Übergabe)"),
    ("remarketing_capacity_week", 15, "Fahrzeuge", "Remarketing", "Verkaufskapazität je Woche ohne Preisdruck"),
    ("red_threshold_eur", -50, "EUR", "Fleet Planning", "Haltewert unter diesem Wert = rot"),
    ("green_threshold_eur", 50, "EUR", "Fleet Planning", "Haltewert über diesem Wert = grün"),
    ("transfer_min_gain_eur", 100, "EUR", "Fleet Planning", "Mindestvorteil für eine Transferempfehlung"),
    ("buyback_return_alert_days", 21, "Tage", "Fleet Planning", "Vorlauf Rückgabe vor Ende Rückgabefenster"),
    ("confirm_weeks", 2, "Wochen", "Fleet Planning", "Rot in Folge, bevor ausgesteuert wird (Bestätigungsregel)"),
])
print("done")
