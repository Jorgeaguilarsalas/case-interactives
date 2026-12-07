-- =====================================================================
-- 30_value.sql · Marktwert, Kosten und Haltewert der nächsten 30 Tage
-- Quellen: residual_curves, remarketing_sales, buyback_contracts,
--          lease_contracts, workshop_orders, damage_cases, vehicle_groups
-- =====================================================================

-- Marktindex je Gruppe: erzielte Verkaufspreise ÷ Restwertkurve (letzte 8 Wochen)
CREATE VIEW v_market_index AS
SELECT m.group_code,
       COUNT(*) AS sales,
       AVG(1.0 * s.net_price_eur /
           (rc.value_at_ref_km_eur
            - MAX(0, s.odometer_km - rc.ref_km) * rc.adj_eur_per_km_above_ref
            - CASE WHEN s.odometer_km > rc.threshold_km THEN rc.threshold_drop_eur ELSE 0 END)) AS market_index
FROM remarketing_sales s
JOIN models m           ON m.model_key = s.model_key
JOIN residual_curves rc ON rc.model_key = s.model_key AND rc.age_months = s.age_months
GROUP BY m.group_code;

-- Erwartete Werkstatt- und Netto-Schadenkosten je Fahrzeug und Monat,
-- nach Gruppe und Altersband (letzte 180 Tage)
CREATE VIEW v_cost_rates AS
WITH veh AS (
  SELECT vehicle_id, group_code,
         CASE WHEN age_months < 6 THEN '0-5' WHEN age_months < 12 THEN '6-11' ELSE '12+' END AS age_band
  FROM v_vehicle_state),
ws AS (SELECT w.vehicle_id, SUM(w.cost_eur) AS c FROM workshop_orders w, v_params p
       WHERE w.opened_date > date(p.cutoff, '-180 day') GROUP BY w.vehicle_id),
dm AS (SELECT d.vehicle_id, SUM(d.damage_amount_eur - d.recovered_eur) AS c FROM damage_cases d, v_params p
       WHERE d.reported_date > date(p.cutoff, '-180 day') GROUP BY d.vehicle_id)
SELECT v.group_code, v.age_band, COUNT(*) AS vehicles,
       (SUM(COALESCE(ws.c, 0)) + SUM(COALESCE(dm.c, 0))) / COUNT(*) / 6.0 AS cost_per_month
FROM veh v
LEFT JOIN ws ON ws.vehicle_id = v.vehicle_id
LEFT JOIN dm ON dm.vehicle_id = v.vehicle_id
GROUP BY v.group_code, v.age_band;

-- Wertbasis je Fahrzeug heute und in 30 Tagen
CREATE VIEW v_value AS
WITH base AS (
  SELECT s.*, e.expected_days, e.capacity_days, e.coverage_ratio,
         g.avg_revenue_per_day_eur AS rev_day, g.usage_cost_per_day_eur AS cost_day, g.avg_km_per_rental_day AS km_day,
         MIN(s.age_months, 23) AS age_now,
         MIN(s.age_months + 1, 24) AS age_next,
         s.odometer_km + e.expected_days * g.avg_km_per_rental_day AS km_next,
         COALESCE(mi.market_index, 1.0) AS market_index
  FROM v_vehicle_state s
  JOIN v_expected_days e ON e.vehicle_id = s.vehicle_id
  JOIN vehicle_groups g  ON g.group_code = s.group_code
  LEFT JOIN v_market_index mi ON mi.group_code = s.group_code)
SELECT b.*,
       -- Marktwert laut Restwertkurve × Marktindex, Kilometerkorrektur, Schwelle
       r0.value_at_ref_km_eur * b.market_index
         - MAX(0, b.odometer_km - r0.ref_km) * r0.adj_eur_per_km_above_ref
         - CASE WHEN b.odometer_km > r0.threshold_km THEN r0.threshold_drop_eur ELSE 0 END AS market_value_now,
       r1.value_at_ref_km_eur * b.market_index
         - MAX(0, b.km_next - r1.ref_km) * r1.adj_eur_per_km_above_ref
         - CASE WHEN b.km_next > r1.threshold_km THEN r1.threshold_drop_eur ELSE 0 END AS market_value_next,
       r0.threshold_km,
       r0.threshold_drop_eur,
       bc.buyback_price_eur, bc.return_window_start, bc.return_window_end, bc.km_limit AS bb_km_limit,
       bc.excess_km_fee_eur AS bb_fee, bc.late_return_penalty_eur_per_week AS bb_late_penalty,
       lc.monthly_rate_eur, lc.lease_end, lc.km_limit AS lease_km_limit, lc.excess_km_fee_eur AS lease_fee,
       COALESCE(cr.cost_per_month, 0) AS exp_cost_month
FROM base b
JOIN residual_curves r0 ON r0.model_key = b.model_key AND r0.age_months = b.age_now
JOIN residual_curves r1 ON r1.model_key = b.model_key AND r1.age_months = b.age_next
LEFT JOIN buyback_contracts bc ON bc.vehicle_id = b.vehicle_id
LEFT JOIN lease_contracts lc   ON lc.vehicle_id = b.vehicle_id
LEFT JOIN v_cost_rates cr ON cr.group_code = b.group_code
     AND cr.age_band = CASE WHEN b.age_months < 6 THEN '0-5' WHEN b.age_months < 12 THEN '6-11' ELSE '12+' END;

-- Haltewert der nächsten 30 Tage = Deckungsbeitrag − Wertverlust − Werkstatt/Schaden − Kapitalkosten
--   At-risk : Wert = Marktwert (Restwertkurve)
--   Buyback : Wert = Rückkaufpreis − Mehrkilometer − Verspätungsabzug
--   Leasing : Rate ist bis Vertragsende fix (nicht entscheidungsrelevant); nur Mehrkilometer
CREATE VIEW v_haltewert AS
WITH x AS (
  SELECT v.*, p.fin_rate, p.cutoff,
    CASE v.contract_type
      WHEN 'At-risk' THEN v.market_value_now
      WHEN 'Buyback' THEN v.buyback_price_eur - MAX(0, v.odometer_km - v.bb_km_limit) * v.bb_fee
      ELSE 0 END AS value_now,
    CASE v.contract_type
      WHEN 'At-risk' THEN v.market_value_next
      WHEN 'Buyback' THEN v.buyback_price_eur - MAX(0, v.km_next - v.bb_km_limit) * v.bb_fee
           - CASE WHEN julianday(p.cutoff) + 30 > julianday(v.return_window_end)
                  THEN v.bb_late_penalty * CAST((julianday(p.cutoff) + 30 - julianday(v.return_window_end)) / 7 AS INTEGER)
                  ELSE 0 END
      ELSE - (MAX(0, v.km_next - v.lease_km_limit) - MAX(0, v.odometer_km - v.lease_km_limit)) * v.lease_fee END AS value_next
  FROM v_value v, v_params p)
SELECT x.*,
       x.expected_days * (x.rev_day - x.cost_day)                          AS contribution,
       x.value_now - x.value_next                                           AS value_loss,
       x.exp_cost_month                                                     AS exp_costs,
       CASE WHEN x.contract_type = 'Leasing' THEN 0 ELSE x.value_now * x.fin_rate / 12 END AS capital_cost,
       x.expected_days * (x.rev_day - x.cost_day)
         - (x.value_now - x.value_next)
         - x.exp_cost_month
         - CASE WHEN x.contract_type = 'Leasing' THEN 0 ELSE x.value_now * x.fin_rate / 12 END AS haltewert
FROM x;
