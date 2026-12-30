-- How different are clicks and people, for each website?
SELECT
    site,
    COUNT(*)                                             AS clicks,
    COUNT(DISTINCT visitor_id)                           AS people,
    ROUND(1.0 * COUNT(*) / COUNT(DISTINCT visitor_id), 2) AS clicks_per_person
FROM clicks
GROUP BY site
ORDER BY clicks_per_person DESC;
