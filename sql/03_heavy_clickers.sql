-- Who is behind the spike? Rank visitors by clicks on each website.
WITH per_person AS (
    SELECT site, visitor_id, contact_type, COUNT(*) AS clicks
    FROM clicks
    GROUP BY site, visitor_id, contact_type
),
ranked AS (
    SELECT *,
           RANK() OVER (PARTITION BY site ORDER BY clicks DESC) AS place,
           ROUND(100.0 * clicks / SUM(clicks) OVER (PARTITION BY site), 1) AS share_of_site
    FROM per_person
)
SELECT site, visitor_id, contact_type, clicks, share_of_site
FROM ranked
WHERE place <= 2 AND clicks >= 10
ORDER BY clicks DESC;
