-- =====================================================================
-- 40_decision.sql · Transferprüfung, Regeln, Ampel, Empfehlung, Wochenliste
-- Quellen: v_haltewert, v_station_balance, transfer_costs, decision_log
-- =====================================================================

-- Bester Transfer innerhalb der Region (gleiche Gruppe, andere Station)
CREATE VIEW v_transfer_options AS
SELECT h.vehicle_id, b.station_id AS to_station, t.transfer_cost_eur, t.road_km,
       MIN(h.capacity_days, b.forecast_days * h.capacity_days / (b.capacity_days + h.capacity_days)) AS target_days,
       (MIN(h.capacity_days, b.forecast_days * h.capacity_days / (b.capacity_days + h.capacity_days)) - h.expected_days)
         * (h.rev_day - h.cost_day) - t.transfer_cost_eur AS transfer_gain
FROM v_haltewert h
JOIN v_station_balance b ON b.group_code = h.group_code AND b.station_id <> h.station_id
JOIN transfer_costs t    ON t.from_station = h.station_id AND t.to_station = b.station_id;

CREATE VIEW v_best_transfer AS
SELECT o.* FROM v_transfer_options o
JOIN (SELECT vehicle_id, MAX(transfer_gain) AS g FROM v_transfer_options GROUP BY vehicle_id) m
  ON m.vehicle_id = o.vehicle_id AND m.g = o.transfer_gain;

-- Transferplan: je Zielstation nur so viele Fahrzeuge, wie dort Kapazität fehlt
CREATE VIEW v_transfer_plan AS
WITH c AS (
  SELECT bt.*, h.haltewert, b.forecast_days, b.capacity_days AS target_capacity,
         ROW_NUMBER() OVER (PARTITION BY bt.to_station, h.group_code ORDER BY bt.transfer_gain DESC) AS rn
  FROM v_best_transfer bt
  JOIN v_haltewert h ON h.vehicle_id = bt.vehicle_id
  JOIN v_station_balance b ON b.station_id = bt.to_station AND b.group_code = h.group_code
  CROSS JOIN v_params p
  WHERE bt.transfer_gain >= p.transfer_min AND h.haltewert < p.green_thr AND h.contract_type <> 'Leasing')
SELECT c.*,
       MAX(0, CAST((c.forecast_days - c.target_capacity) / ((SELECT horizon * max_avail FROM v_params)) AS INTEGER)) AS target_gap_vehicles,
       CASE WHEN c.rn <= MAX(0, CAST((c.forecast_days - c.target_capacity) / ((SELECT horizon * max_avail FROM v_params)) AS INTEGER))
            THEN 1 ELSE 0 END AS approved
FROM c;

-- Ampel, Regel und Empfehlung
CREATE VIEW v_recommendation AS
WITH x AS (
  SELECT h.*, p.red_thr, p.green_thr, p.transfer_min, p.return_alert,
         bt.to_station, bt.transfer_gain, bt.target_days, bt.transfer_cost_eur,
         julianday(h.return_window_end) - julianday(h.cutoff) AS days_to_window_end,
         julianday(h.return_window_start) - julianday(h.cutoff) AS days_to_window_start,
         julianday(h.lease_end) - julianday(h.cutoff) AS days_to_lease_end,
         dl.ampel AS ampel_prev
  FROM v_haltewert h
  CROSS JOIN v_params p
  LEFT JOIN (SELECT * FROM v_transfer_plan WHERE approved = 1) bt ON bt.vehicle_id = h.vehicle_id
  LEFT JOIN decision_log dl    ON dl.vehicle_id = h.vehicle_id),
y AS (
  SELECT x.*,
    CASE
      WHEN contract_type = 'Buyback' AND days_to_window_end <= return_alert THEN 'R1'
      WHEN contract_type = 'Leasing' AND days_to_lease_end <= return_alert  THEN 'R2'
      WHEN contract_type = 'Buyback' AND km_next > bb_km_limit AND days_to_window_start <= 0 THEN 'R3'
      WHEN contract_type = 'Buyback' AND km_next > bb_km_limit THEN 'W1'
      WHEN contract_type = 'Leasing' AND km_next > lease_km_limit THEN 'W2'
      WHEN contract_type = 'At-risk' AND odometer_km <= threshold_km AND km_next > threshold_km THEN 'W3'
      ELSE NULL END AS rule_code
  FROM x),
z AS (
  SELECT y.*,
    CASE
      WHEN rule_code IN ('R1','R2','R3') THEN 'rot'
      WHEN haltewert < red_thr AND COALESCE(transfer_gain, 0) >= transfer_min
           AND haltewert + transfer_gain >= 0 THEN 'gelb'
      WHEN haltewert < red_thr THEN 'rot'
      WHEN rule_code IN ('W1','W2','W3') THEN 'gelb'
      WHEN COALESCE(transfer_gain, 0) >= transfer_min AND haltewert + transfer_gain > green_thr AND haltewert < green_thr THEN 'gelb'
      WHEN haltewert >= green_thr THEN 'grün'
      ELSE 'gelb' END AS ampel
  FROM y)
SELECT z.*,
  CASE
    WHEN rule_code = 'R1' THEN 'Rückgabe an Hersteller einplanen'
    WHEN rule_code = 'R2' THEN 'Leasingrückgabe einplanen'
    WHEN rule_code = 'R3' THEN 'Rückgabe vorziehen (Kilometergrenze)'
    WHEN ampel = 'rot' AND ampel_prev = 'rot' THEN 'Ausflotten (Verkauf)'
    WHEN ampel = 'rot' THEN 'Beobachten – 1. Woche rot'
    WHEN ampel = 'gelb' AND COALESCE(transfer_gain, 0) >= transfer_min THEN 'Transfer nach ' || to_station
    WHEN ampel = 'gelb' AND rule_code = 'W3' THEN 'Ausflottung vor Kilometerschwelle planen'
    WHEN ampel = 'gelb' AND rule_code = 'W1' THEN 'Kilometergrenze Buyback: Einsatz begrenzen'
    WHEN ampel = 'gelb' AND rule_code = 'W2' THEN 'Kilometergrenze Leasing: Einsatz begrenzen'
    WHEN ampel = 'gelb' THEN 'Beobachten'
    ELSE 'Halten' END AS action,
  CASE
    WHEN rule_code = 'R1' THEN 'Rückgabefenster endet am ' || return_window_end || ' (in ' || CAST(days_to_window_end AS INTEGER) || ' Tagen).'
    WHEN rule_code = 'R2' THEN 'Leasingvertrag endet am ' || lease_end || ' (in ' || CAST(days_to_lease_end AS INTEGER) || ' Tagen).'
    WHEN rule_code = 'R3' THEN 'Prognose ' || CAST(km_next AS INTEGER) || ' km > Grenze ' || CAST(bb_km_limit AS INTEGER) || ' km; Rückgabefenster offen.'
    WHEN ampel = 'rot' THEN 'Haltewert ' || CAST(ROUND(haltewert) AS INTEGER) || ' € in 30 Tagen: '
         || CASE WHEN coverage_ratio < 0.6 THEN 'wenig Nachfrage an der Station' ELSE 'Wertverlust und Kosten höher als Deckungsbeitrag' END || '.'
    WHEN COALESCE(transfer_gain, 0) >= transfer_min AND ampel = 'gelb'
         THEN 'Am Standort ' || to_station || ' ca. ' || CAST(ROUND(target_days) AS INTEGER) || ' statt ' || CAST(ROUND(expected_days) AS INTEGER)
              || ' Miettage; Vorteil ' || CAST(ROUND(transfer_gain) AS INTEGER) || ' € nach Transferkosten.'
    WHEN rule_code = 'W3' THEN 'Kilometerschwelle ' || CAST(threshold_km AS INTEGER) || ' km wird in 30 Tagen erreicht (−' || CAST(threshold_drop_eur AS INTEGER) || ' € Marktwert).'
    WHEN rule_code IN ('W1','W2') THEN 'Prognose ' || CAST(km_next AS INTEGER) || ' km über Vertragsgrenze.'
    WHEN ampel = 'gelb' THEN 'Haltewert nahe null (' || CAST(ROUND(haltewert) AS INTEGER) || ' €).'
    ELSE 'Haltewert ' || CAST(ROUND(haltewert) AS INTEGER) || ' € in 30 Tagen.' END AS reason
FROM z;

-- Wochenliste: Verkäufe begrenzt durch Remarketing-Kapazität; Rückgaben nach Fälligkeit
CREATE VIEW v_defleet_list AS
WITH c AS (
  SELECT r.*,
    CASE WHEN action = 'Ausflotten (Verkauf)' THEN 'Verkauf' ELSE 'Rückgabe' END AS channel,
    COALESCE(days_to_window_end, days_to_lease_end) AS due_days,
    ROW_NUMBER() OVER (PARTITION BY CASE WHEN action = 'Ausflotten (Verkauf)' THEN 1 ELSE 2 END
                       ORDER BY CASE WHEN action = 'Ausflotten (Verkauf)' THEN haltewert
                                     ELSE COALESCE(days_to_window_end, days_to_lease_end) END) AS rnk
  FROM v_recommendation r
  WHERE action IN ('Ausflotten (Verkauf)', 'Rückgabe an Hersteller einplanen', 'Leasingrückgabe einplanen',
                   'Rückgabe vorziehen (Kilometergrenze)'))
SELECT c.*,
  CASE WHEN channel = 'Rückgabe' AND (due_days IS NULL OR due_days <= 7 OR action = 'Rückgabe vorziehen (Kilometergrenze)') THEN 'Diese Woche'
       WHEN channel = 'Rückgabe' THEN 'Nächste 2 Wochen'
       WHEN rnk <= (SELECT rm_capacity FROM v_params) THEN 'Diese Woche'
       ELSE 'Warteschlange' END AS slot
FROM c;

-- Kennzahlen der Region
CREATE VIEW v_region_kpi AS
SELECT
  COUNT(*)                                                   AS vehicles,
  SUM(status_today = 'Vermietet')                            AS rented_today,
  SUM(status_today = 'Werkstatt')                            AS workshop_today,
  SUM(ampel = 'grün')                                        AS n_green,
  SUM(ampel = 'gelb')                                        AS n_yellow,
  SUM(ampel = 'rot')                                         AS n_red,
  SUM(book_value_eur)                                        AS book_value_total,
  SUM(CASE WHEN contract_type = 'At-risk' THEN market_value_now - book_value_eur ELSE 0 END) AS atrisk_market_minus_book,
  SUM(haltewert)                                             AS haltewert_total
FROM v_recommendation;
