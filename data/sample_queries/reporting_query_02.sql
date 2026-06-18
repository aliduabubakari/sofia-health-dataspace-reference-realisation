SELECT
  m.district,
  m.enrollment_month AS reporting_month,
  SUM(m.child_count) AS child_count,
  ROUND(AVG(a.avg_value), 2) AS avg_pollutant
FROM municipality_reporting_asset m
JOIN aq_reporting_asset a
  ON a.district = m.district
 AND a.reporting_month = m.enrollment_month
WHERE a.pollutant = 'PM10'
GROUP BY 1, 2
ORDER BY child_count DESC, avg_pollutant DESC;
