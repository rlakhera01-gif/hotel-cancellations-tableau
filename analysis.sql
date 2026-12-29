-- Weight each group by its booking count. Averaging group rates would give small groups too much influence.
WITH populations AS (
    SELECT 1 AS n, 'All bookings' AS label, bookings, canceled
    FROM bookings
    UNION ALL
    SELECT 2, 'City Hotel / Groups / 91+ days', bookings, canceled
    FROM bookings
    WHERE hotel = 'City Hotel' AND segment = 'Groups' AND lead_time = '91+'
)
SELECT label, SUM(bookings), SUM(canceled),
       ROUND(100.0 * SUM(canceled) / NULLIF(SUM(bookings), 0), 1) AS cancellation_pct
FROM populations
GROUP BY n, label
ORDER BY n;
