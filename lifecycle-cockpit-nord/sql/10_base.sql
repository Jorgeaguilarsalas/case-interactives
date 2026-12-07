-- =====================================================================
-- 10_base.sql · Basis: Parameter, Fahrzeugzustand, Auslastung
-- Quellen: parameters, fleet_master, telematics_odometer, book_values,
--          workshop_orders, rental_contracts, vehicle_groups
-- =====================================================================

-- Parameter aus dem Controlling-Export als eine Zeile
CREATE VIEW v_params AS
SELECT
  (SELECT value FROM parameters WHERE parameter = 'data_cutoff_date')                     AS cutoff,
  CAST((SELECT value FROM parameters WHERE parameter = 'financing_rate_pa') AS REAL)       AS fin_rate,
  CAST((SELECT value FROM parameters WHERE parameter = 'horizon_days') AS REAL)            AS horizon,
  CAST((SELECT value FROM parameters WHERE parameter = 'max_availability') AS REAL)        AS max_avail,
  CAST((SELECT value FROM parameters WHERE parameter = 'remarketing_capacity_week') AS INTEGER) AS rm_capacity,
  CAST((SELECT value FROM parameters WHERE parameter = 'red_threshold_eur') AS REAL)       AS red_thr,
  CAST((SELECT value FROM parameters WHERE parameter = 'green_threshold_eur') AS REAL)     AS green_thr,
  CAST((SELECT value FROM parameters WHERE parameter = 'transfer_min_gain_eur') AS REAL)   AS transfer_min,
  CAST((SELECT value FROM parameters WHERE parameter = 'buyback_return_alert_days') AS REAL) AS return_alert;

-- Letzter Kilometerstand je Fahrzeug (Telematik, täglich)
CREATE VIEW v_odometer_latest AS
SELECT t.vehicle_id, t.reading_date, t.odometer_km
FROM telematics_odometer t
JOIN (SELECT vehicle_id, MAX(reading_date) AS d FROM telematics_odometer GROUP BY vehicle_id) m
  ON m.vehicle_id = t.vehicle_id AND m.d = t.reading_date;

-- Kilometer der letzten 7 Tage (für die Wochenansicht)
CREATE VIEW v_km_last7 AS
SELECT a.vehicle_id, a.odometer_km - b.odometer_km AS km_last7
FROM v_odometer_latest a
JOIN telematics_odometer b
  ON b.vehicle_id = a.vehicle_id AND b.reading_date = date(a.reading_date, '-7 day');

-- Offene Werkstattaufträge: nicht verfügbare Tage im Horizont
CREATE VIEW v_workshop_open AS
SELECT w.vehicle_id,
       MAX(w.planned_ready_date) AS planned_ready_date,
       MAX(0, MIN(p.horizon, julianday(MAX(w.planned_ready_date)) - julianday(p.cutoff))) AS workshop_days_next,
       GROUP_CONCAT(w.reason, ', ') AS workshop_reason
FROM workshop_orders w, v_params p
WHERE w.status = 'Offen'
GROUP BY w.vehicle_id;

-- Laufende Vermietung am Stichtag
CREATE VIEW v_rental_current AS
SELECT r.vehicle_id, MAX(r.return_date) AS rented_until
FROM rental_contracts r, v_params p
WHERE r.pickup_date <= p.cutoff AND r.return_date > p.cutoff
GROUP BY r.vehicle_id;

-- Fahrzeugzustand am Stichtag
CREATE VIEW v_vehicle_state AS
SELECT f.vehicle_id, f.model_key, m.model_description, m.manufacturer, f.group_code, g.group_name,
       f.home_station_id AS station_id, f.contract_type, f.infleet_date, f.purchase_price_eur,
       CAST((julianday(p.cutoff) - julianday(f.infleet_date)) / 30.4375 AS INTEGER) AS age_months,
       o.odometer_km, o.reading_date AS odometer_date,
       b.book_value_eur, b.monthly_depreciation_eur,
       COALESCE(wo.workshop_days_next, 0) AS workshop_days_next,
       wo.planned_ready_date, wo.workshop_reason,
       rc.rented_until,
       CASE WHEN wo.vehicle_id IS NOT NULL THEN 'Werkstatt'
            WHEN rc.vehicle_id IS NOT NULL THEN 'Vermietet'
            ELSE 'Verfügbar' END AS status_today
FROM fleet_master f
CROSS JOIN v_params p
JOIN models m             ON m.model_key = f.model_key
JOIN vehicle_groups g     ON g.group_code = f.group_code
LEFT JOIN v_odometer_latest o ON o.vehicle_id = f.vehicle_id
LEFT JOIN book_values b   ON b.vehicle_id = f.vehicle_id
LEFT JOIN v_workshop_open wo ON wo.vehicle_id = f.vehicle_id
LEFT JOIN v_rental_current rc ON rc.vehicle_id = f.vehicle_id
WHERE f.fleet_status = 'Aktiv';

-- Vermiettage der letzten 30 Tage je Fahrzeug (finanzielle Auslastung)
CREATE VIEW v_util_30 AS
SELECT s.vehicle_id,
       COALESCE(SUM(MAX(0, MIN(julianday(r.return_date), julianday(p.cutoff))
                        - MAX(julianday(r.pickup_date), julianday(p.cutoff) - 30))), 0) AS rental_days_30
FROM v_vehicle_state s
CROSS JOIN v_params p
LEFT JOIN rental_contracts r
  ON r.vehicle_id = s.vehicle_id
 AND r.return_date > date(p.cutoff, '-30 day') AND r.pickup_date < p.cutoff
GROUP BY s.vehicle_id;
