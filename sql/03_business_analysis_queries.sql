-- QUERY 1: Queue-Level SLA Compliance, FCR %, AHT & "Total Support Cost"
SELECT
    q.queue_name,
    q.sla_target_mins,
    COUNT(*) AS total_tickets,
    ROUND(100.0 * SUM(CASE WHEN t.sla_status = 'Met' THEN 1 ELSE 0 END) / COUNT(*), 2) AS sla_compliance_pct,
    ROUND(100.0 * SUM(CASE WHEN t.fcr_flag = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS fcr_pct,
    ROUND(AVG(t.aht_secs) / 60.0, 2) AS avg_aht_mins,
    ROUND(AVG(t.csat_score), 2) AS avg_csat,
    ROUND(SUM(q.cost_per_ticket), 2) AS total_support_cost
FROM vw_tickets_clean t
JOIN queues q ON t.queue_id = q.queue_id
GROUP BY q.queue_name, q.sla_target_mins
ORDER BY sla_compliance_pct ASC;

-- QUERY 2: Hub & Shift Performance + Ranking Bottom Agents for Coaching
WITH agent_perf AS (
    SELECT a.hub_city, a.shift, a.agent_name, a.tenure_months,
           COUNT(*) AS tickets_handled,
           ROUND(100.0 * SUM(CASE WHEN t.sla_status = 'Met' THEN 1 ELSE 0 END) / COUNT(*), 2) AS sla_pct,
           ROUND(AVG(t.aht_secs), 0) AS avg_aht_secs
    FROM vw_tickets_clean t
    JOIN agents a ON t.agent_id = a.agent_id
    GROUP BY a.hub_city, a.shift, a.agent_name, a.tenure_months
),
ranked AS (
    SELECT *,
           RANK() OVER (PARTITION BY hub_city ORDER BY sla_pct ASC) AS bottom_sla_rank
    FROM agent_perf
    WHERE tickets_handled >= 50
)
SELECT * FROM ranked
WHERE bottom_sla_rank <= 3
ORDER BY hub_city, bottom_sla_rank;

-- QUERY 3: Monthly Volume & Month-over-Month Growth %
WITH monthly_vol AS (
    SELECT
        DATE_TRUNC('month', created_date)::DATE AS month_start,
        COUNT(*) AS monthly_tickets,
        ROUND(100.0 * SUM(CASE WHEN sla_status = 'Met' THEN 1 ELSE 0 END) / COUNT(*), 2) AS monthly_sla_pct
    FROM vw_tickets_clean
    GROUP BY DATE_TRUNC('month', created_date)
)
SELECT
    month_start,
    monthly_tickets,
    LAG(monthly_tickets) OVER (ORDER BY month_start) AS prev_month_tickets,
    ROUND(100.0 * (monthly_tickets - LAG(monthly_tickets) OVER (ORDER BY month_start))
          / NULLIF(LAG(monthly_tickets) OVER (ORDER BY month_start), 0), 2) AS mom_growth_pct,
    monthly_sla_pct
FROM monthly_vol
ORDER BY month_start;
