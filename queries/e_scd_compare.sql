WITH historical AS (
 SELECT p.branch_name,SUM(f.revenue_cents) AS cents FROM fact_event f JOIN dim_person p ON f.person_key=p.person_key GROUP BY p.branch_name
), current_branch AS (
 SELECT c.branch_name,SUM(f.revenue_cents) AS cents FROM fact_event f JOIN dim_person h ON f.person_key=h.person_key JOIN dim_person c ON h.person_id=c.person_id AND c.is_current=TRUE GROUP BY c.branch_name
)
SELECT b.branch_name,COALESCE(h.cents,0)/100.0 AS scd2_revenue,COALESCE(c.cents,0)/100.0 AS scd1_revenue,(COALESCE(c.cents,0)-COALESCE(h.cents,0))/100.0 AS difference FROM dim_branch b LEFT JOIN historical h ON b.branch_name=h.branch_name LEFT JOIN current_branch c ON b.branch_name=c.branch_name ORDER BY b.branch_name;
