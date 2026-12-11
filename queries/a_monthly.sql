WITH monthly AS (
 SELECT b.branch_name, d.month_label, COUNT(*) AS event_count, SUM(f.revenue_cents) AS cents
 FROM fact_event f JOIN dim_branch b ON f.branch_key=b.branch_key JOIN dim_date d ON f.date_key=d.date_key
 GROUP BY b.branch_name,d.month_label
)
SELECT branch_name,month_label,event_count,cents/100.0 AS revenue FROM monthly ORDER BY branch_name,month_label;
