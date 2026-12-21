-- Query 1: Overall SLA Compliance & Average Resolution Time by Priority Tier
SELECT 
    priority,
    COUNT(*) AS total_tickets,
    ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours,
    ROUND(AVG(first_response_mins), 1) AS avg_first_response_mins,
    ROUND(100.0 * SUM(CASE WHEN sla_status = 'Met SLA' THEN 1 ELSE 0 END) / COUNT(*), 1) AS sla_compliance_pct
FROM tickets
GROUP BY priority
ORDER BY sla_compliance_pct ASC;

-- Query 2: Which Ticket Category Has the Highest SLA Breach Rate?
SELECT 
    category,
    COUNT(*) AS total_tickets,
    SUM(CASE WHEN sla_status = 'Breached SLA' THEN 1 ELSE 0 END) AS breached_tickets,
    ROUND(100.0 * SUM(CASE WHEN sla_status = 'Breached SLA' THEN 1 ELSE 0 END) / COUNT(*), 1) AS breach_rate_pct,
    ROUND(AVG(csat_score), 2) AS avg_csat
FROM tickets
GROUP BY category
ORDER BY breach_rate_pct DESC;

-- Query 3: Regional Performance & Customer Satisfaction (CSAT) Breakdown
SELECT 
    region,
    COUNT(*) AS total_tickets,
    ROUND(100.0 * SUM(CASE WHEN sla_status = 'Met SLA' THEN 1 ELSE 0 END) / COUNT(*), 1) AS sla_compliance_pct,
    ROUND(AVG(csat_score), 2) AS avg_csat_score
FROM tickets
GROUP BY region
ORDER BY sla_compliance_pct ASC;

-- Query 4: How Strongly Does Meeting the SLA Impact Customer Satisfaction?
SELECT 
    sla_status,
    COUNT(*) AS ticket_count,
    ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours,
    ROUND(AVG(csat_score), 2) AS avg_csat_score
FROM tickets
WHERE csat_score IS NOT NULL
GROUP BY sla_status;
