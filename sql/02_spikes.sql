-- Which days look like a jump in enquiries?
-- A spike is a day with at least 4 times the website's usual daily clicks.
WITH daily AS (
    SELECT site, DATE(clicked_at) AS day,
           COUNT(*) AS clicks,
           COUNT(DISTINCT visitor_id) AS people
    FROM clicks
    GROUP BY site, day
),
usual AS (
    SELECT site, AVG(clicks) AS average_clicks
    FROM daily
    GROUP BY site
)
SELECT d.site, d.day, d.clicks, d.people,
       ROUND(u.average_clicks, 1) AS usual_clicks
FROM daily d
JOIN usual u ON u.site = d.site
WHERE d.clicks >= 4 * u.average_clicks
ORDER BY d.clicks DESC;
