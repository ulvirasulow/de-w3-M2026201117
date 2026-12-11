WITH monthly AS (
 SELECT b.branch_name,d.month_label,SUM(f.revenue_cents) AS cents FROM fact_event f
 JOIN dim_branch b ON f.branch_key=b.branch_key JOIN dim_date d ON f.date_key=d.date_key GROUP BY b.branch_name,d.month_label
), previous AS (
 SELECT *,LAG(cents) OVER(PARTITION BY branch_name ORDER BY month_label) AS prev_cents FROM monthly
)
SELECT branch_name,month_label,cents/100.0 AS revenue,prev_cents/100.0 AS previous_revenue,ROUND(100.0*(cents-prev_cents)/NULLIF(prev_cents,0),2) AS growth_pct FROM previous ORDER BY branch_name,month_label;
