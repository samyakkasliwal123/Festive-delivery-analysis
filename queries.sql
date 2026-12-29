-- SQLite. Run through analyze.py, which loads the CSV files first.
-- Late rate = delivered after the promised date / delivered orders.

-- name: delivered
CREATE TEMP VIEW delivered AS
SELECT o.*, c.city, c.tier, c.segment,
       CASE WHEN o.delivery_date > o.promised_date THEN 1 ELSE 0 END AS is_late,
       CASE WHEN t.order_id IS NULL THEN 0 ELSE 1 END AS has_complaint
FROM orders o
JOIN customers c USING (customer_id)
LEFT JOIN complaints t USING (order_id)
WHERE o.status = 'Delivered';

-- name: funnel
SELECT (SELECT COUNT(*) FROM orders) AS orders,
       COUNT(*) AS delivered,
       SUM(is_late) AS late,
       SUM(is_late * has_complaint) AS late_with_complaint
FROM delivered;

-- name: by_courier
SELECT courier, COUNT(*) AS delivered, SUM(is_late) AS late, SUM(has_complaint) AS complaints,
       ROUND(100.0 * AVG(is_late), 1) AS late_pct,
       ROUND(100.0 * AVG(has_complaint), 1) AS complaint_pct
FROM delivered GROUP BY courier ORDER BY late_pct DESC;

-- name: by_tier_courier
SELECT tier, courier, COUNT(*) AS delivered,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY tier), 1) AS share_of_tier_pct,
       ROUND(100.0 * AVG(is_late), 1) AS late_pct
FROM delivered GROUP BY tier, courier ORDER BY tier, late_pct DESC;

-- name: by_month
SELECT STRFTIME('%m', order_date) AS month, COUNT(*) AS delivered,
       ROUND(100.0 * AVG(is_late), 1) AS late_pct,
       ROUND(100.0 * AVG(has_complaint), 1) AS complaint_pct
FROM delivered GROUP BY month ORDER BY month;

-- name: by_month_courier
SELECT STRFTIME('%m', order_date) AS month, courier, COUNT(*) AS delivered,
       ROUND(100.0 * AVG(is_late), 1) AS late_pct
FROM delivered GROUP BY month, courier ORDER BY courier, month;

-- name: by_segment
SELECT d.segment, COUNT(*) AS delivered, ROUND(100.0 * AVG(is_late), 1) AS late_pct,
       ROUND(100.0 * (SUM(score >= 9) - SUM(score <= 6)) / COUNT(score), 1) AS nps
FROM delivered d LEFT JOIN nps USING (order_id) GROUP BY d.segment;

-- name: complaint_reasons
SELECT reason, COUNT(*) AS complaints,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct
FROM complaints GROUP BY reason ORDER BY complaints DESC;

-- name: complaints_by_late
SELECT is_late, COUNT(*) AS delivered, SUM(has_complaint) AS complaints,
       ROUND(100.0 * AVG(has_complaint), 1) AS complaint_pct
FROM delivered GROUP BY is_late;

-- name: nps
SELECT is_late, COUNT(*) AS responses,
       ROUND(100.0 * (SUM(score >= 9) - SUM(score <= 6)) / COUNT(*), 1) AS nps
FROM delivered JOIN nps USING (order_id) GROUP BY is_late
UNION ALL
SELECT 'All', COUNT(*), ROUND(100.0 * (SUM(score >= 9) - SUM(score <= 6)) / COUNT(*), 1)
FROM delivered JOIN nps USING (order_id);

-- name: repeat_after_first_order
-- First order placed by 15 Nov, so every customer has at least 45 days to come back.
WITH ranked AS (
  SELECT customer_id, order_id, order_date,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS n,
         LEAD(order_date) OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS next_date
  FROM orders)
SELECT d.is_late, COUNT(*) AS customers,
       SUM(COALESCE(JULIANDAY(r.next_date) - JULIANDAY(r.order_date) <= 45, 0)) AS returned,
       ROUND(100.0 * AVG(COALESCE(JULIANDAY(r.next_date) - JULIANDAY(r.order_date) <= 45, 0)), 1) AS returned_pct
FROM ranked r JOIN delivered d USING (order_id)
WHERE r.n = 1 AND r.order_date <= '2025-11-15'
GROUP BY d.is_late;

-- name: what_if
-- If Courier B matched the late rate of the other two couriers in the same tier.
WITH peers AS (
  SELECT tier, AVG(is_late) AS rate FROM delivered WHERE courier <> 'Courier B' GROUP BY tier)
SELECT SUM(d.is_late) AS late_now,
       ROUND(SUM(CASE WHEN d.courier = 'Courier B' THEN p.rate ELSE d.is_late END)) AS late_if_matched
FROM delivered d JOIN peers p USING (tier);
