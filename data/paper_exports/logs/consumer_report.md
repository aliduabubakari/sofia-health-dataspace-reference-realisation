# Consumer Reporting Demo

Question: Generate a district-level PM2.5 reporting summary for February 2025

## Generated SQL
```sql
SELECT
      m.district,
      m.enrollment_month AS reporting_month,
      SUM(m.child_count) AS child_count,
      ROUND(AVG(a.avg_value), 2) AS avg_pollutant
    FROM municipality_reporting_asset m
    JOIN aq_reporting_asset a
      ON a.district = m.district
     AND a.reporting_month = m.enrollment_month
    WHERE a.pollutant = 'PM25'
    GROUP BY 1, 2
    ORDER BY avg_pollutant DESC, child_count DESC
```

## Result Summary
- Krasno Selo (2025-02): child_count=2.0, avg_pollutant=9.2
- Mladost (2025-02): child_count=2.0, avg_pollutant=7.79
- Pancharevo (2025-02): child_count=2.0, avg_pollutant=3.91