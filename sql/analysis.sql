-- analysis.sql — Core ITSM analytical queries.
-- Demonstrates aggregation, CASE logic, date functions, and window functions.

-- 1. Headline KPIs: volume, MTTR, SLA breach rate
SELECT
    COUNT(*)                                   AS total_incidents,
    ROUND(AVG(resolution_time_hours), 2)       AS mttr_hours,
    ROUND(AVG(CASE WHEN sla_breached THEN 1.0 ELSE 0 END), 3) AS sla_breach_rate,
    ROUND(AVG(CASE WHEN reopened THEN 1.0 ELSE 0 END), 3)     AS reopen_rate
FROM incidents;

-- 2. SLA breach rate by priority
SELECT priority,
       COUNT(*)                                AS volume,
       ROUND(AVG(resolution_time_hours), 2)    AS mttr_hours,
       ROUND(AVG(CASE WHEN sla_breached THEN 1.0 ELSE 0 END), 3) AS breach_rate
FROM incidents
GROUP BY priority
ORDER BY priority;

-- 3. Worst-performing assignment groups (SLA breach)
SELECT assignment_group,
       COUNT(*)                                AS volume,
       ROUND(AVG(CASE WHEN sla_breached THEN 1.0 ELSE 0 END), 3) AS breach_rate,
       ROUND(AVG(resolution_time_hours), 2)    AS mttr_hours
FROM incidents
GROUP BY assignment_group
ORDER BY breach_rate DESC;

-- 4. Monthly incident volume + breach trend
SELECT strftime('%Y-%m', opened_at)            AS month,   -- Postgres: TO_CHAR(opened_at,'YYYY-MM')
       COUNT(*)                                AS volume,
       ROUND(AVG(CASE WHEN sla_breached THEN 1.0 ELSE 0 END), 3) AS breach_rate
FROM incidents
GROUP BY month
ORDER BY month;

-- 5. Top categories by volume, with share of total (window function)
SELECT category,
       COUNT(*)                                AS volume,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_total
FROM incidents
GROUP BY category
ORDER BY volume DESC;

-- 6. Reopened vs first-time-fixed resolution speed
SELECT reopened,
       COUNT(*)                                AS volume,
       ROUND(AVG(resolution_time_hours), 2)    AS mttr_hours
FROM incidents
GROUP BY reopened;
