-- =====================================================================
-- 20_demand.sql · Nachfrage und Kapazität je Station und Gruppe
-- Quellen: reservations_on_books (Buchungskurve), rental_contracts
-- =====================================================================

-- Prognose der Fahrzeugtage im Horizont:
-- heutiger Buchungsstand × (Vorjahr final ÷ Vorjahr bei gleicher Vorlaufzeit)
CREATE VIEW v_demand_forecast AS
SELECT r.station_id, r.group_code,
       SUM(r.on_books_vehicle_days)                                   AS on_books_days,
       SUM(r.ly_on_books_same_lead)                                   AS ly_same_lead_days,
       SUM(r.ly_final_vehicle_days)                                   AS ly_final_days,
       SUM(CASE WHEN r.ly_on_books_same_lead > 0
                THEN r.on_books_vehicle_days * 1.0 * r.ly_final_vehicle_days / r.ly_on_books_same_lead
                ELSE r.ly_final_vehicle_days END)                     AS forecast_days
FROM reservations_on_books r, v_params p
WHERE r.lead_time_days <= p.horizon
GROUP BY r.station_id, r.group_code;

-- Vermietbare Kapazität je Fahrzeug im Horizont (Werkstatttage abgezogen)
CREATE VIEW v_vehicle_capacity AS
SELECT s.vehicle_id, s.station_id, s.group_code,
       MAX(0, (p.horizon - s.workshop_days_next) * p.max_avail) AS capacity_days
FROM v_vehicle_state s, v_params p;

-- Bilanz Nachfrage / Kapazität je Station und Gruppe
CREATE VIEW v_station_balance AS
SELECT c.station_id, c.group_code,
       COUNT(*)                                  AS vehicles,
       SUM(c.capacity_days)                      AS capacity_days,
       COALESCE(d.forecast_days, 0)              AS forecast_days,
       COALESCE(d.forecast_days, 0) / NULLIF(SUM(c.capacity_days), 0) AS coverage_ratio
FROM v_vehicle_capacity c
LEFT JOIN v_demand_forecast d ON d.station_id = c.station_id AND d.group_code = c.group_code
GROUP BY c.station_id, c.group_code;

-- Erzwungene Upgrades der letzten 30 Tage (gebuchte Gruppe ≠ bereitgestellte Gruppe)
CREATE VIEW v_upgrades_30 AS
SELECT r.pickup_station_id AS station_id, r.booked_group AS group_code,
       COUNT(*)              AS rentals_booked,
       SUM(r.upgrade_flag)   AS forced_upgrades,
       1.0 * SUM(r.upgrade_flag) / COUNT(*) AS upgrade_rate
FROM rental_contracts r, v_params p
WHERE r.pickup_date > date(p.cutoff, '-30 day') AND r.pickup_date <= p.cutoff
GROUP BY r.pickup_station_id, r.booked_group;

-- Erwartete Vermiettage je Fahrzeug: Nachfrage der Station anteilig nach Kapazität,
-- begrenzt auf die eigene Kapazität
CREATE VIEW v_expected_days AS
SELECT c.vehicle_id, c.station_id, c.group_code, c.capacity_days,
       b.coverage_ratio,
       MIN(c.capacity_days, COALESCE(b.forecast_days, 0) * c.capacity_days / NULLIF(b.capacity_days, 0)) AS expected_days
FROM v_vehicle_capacity c
JOIN v_station_balance b ON b.station_id = c.station_id AND b.group_code = c.group_code;
