-- The full comparison: clicks, people, and real messages in the inbox.
WITH c AS (
    SELECT site, COUNT(*) AS clicks, COUNT(DISTINCT visitor_id) AS people
    FROM clicks
    GROUP BY site
),
i AS (
    SELECT site,
           SUM(CASE WHEN status = 'real' THEN 1 ELSE 0 END) AS real_enquiries,
           SUM(CASE WHEN status = 'spam' THEN 1 ELSE 0 END) AS spam,
           SUM(CASE WHEN status = 'test' THEN 1 ELSE 0 END) AS tests
    FROM inbox
    GROUP BY site
)
SELECT c.site, c.clicks, c.people, i.real_enquiries, i.spam, i.tests,
       ROUND(100.0 * i.real_enquiries / c.clicks, 0) AS real_per_100_clicks,
       ROUND(100.0 * i.real_enquiries / c.people, 0) AS real_per_100_people
FROM c
JOIN i ON i.site = c.site
ORDER BY c.clicks DESC;
