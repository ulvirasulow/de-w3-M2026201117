WITH totals AS (
 SELECT d.month_label,i.item_id,i.title,SUM(f.revenue_cents) AS cents
 FROM fact_event f JOIN dim_date d ON f.date_key=d.date_key JOIN dim_item i ON f.item_key=i.item_key
 GROUP BY d.month_label,i.item_id,i.title
), ranked AS (
 SELECT *,DENSE_RANK() OVER(PARTITION BY month_label ORDER BY cents DESC) AS revenue_rank FROM totals
)
SELECT month_label,item_id,title,cents/100.0 AS revenue,revenue_rank FROM ranked WHERE revenue_rank<=3 ORDER BY month_label,revenue_rank,item_id;
