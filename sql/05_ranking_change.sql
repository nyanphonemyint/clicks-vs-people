-- Does the "best website" change when we count real enquiries instead of clicks?
WITH c AS (
    SELECT site, COUNT(*) AS clicks FROM clicks GROUP BY site
),
i AS (
    SELECT site, COUNT(*) AS real_enquiries FROM inbox WHERE status = 'real' GROUP BY site
)
SELECT c.site,
       RANK() OVER (ORDER BY c.clicks DESC)         AS rank_by_clicks,
       RANK() OVER (ORDER BY i.real_enquiries DESC) AS rank_by_real_enquiries
FROM c
JOIN i ON i.site = c.site
ORDER BY rank_by_real_enquiries;
