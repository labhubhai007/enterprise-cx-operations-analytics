CREATE OR REPLACE VIEW vw_tickets_clean AS
WITH deduplicated AS (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY ticket_id ORDER BY created_date) AS rn
    FROM tickets_raw
),
queue_avg AS (
    SELECT queue_id, AVG(resolution_mins) AS avg_res
    FROM deduplicated
    WHERE rn = 1 AND resolution_mins IS NOT NULL
    GROUP BY queue_id
)
SELECT
    d.ticket_id,
    d.created_date,
    d.customer_id,
    d.agent_id,
    d.queue_id,
    UPPER(TRIM(d.channel_id)) AS channel_id,
    ROUND(COALESCE(d.resolution_mins, qa.avg_res), 1) AS resolution_mins,
    d.aht_secs,
    d.fcr_flag,
    d.csat_score,
    CASE
        WHEN COALESCE(d.resolution_mins, qa.avg_res) <= q.sla_target_mins THEN 'Met'
        ELSE 'Breached'
    END AS sla_status
FROM deduplicated d
JOIN queues q ON d.queue_id = q.queue_id
JOIN queue_avg qa ON d.queue_id = qa.queue_id
WHERE d.rn = 1;
