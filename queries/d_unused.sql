SELECT i.item_id,i.title FROM dim_item i WHERE NOT EXISTS (SELECT 1 FROM fact_event f WHERE f.item_key=i.item_key) ORDER BY i.item_id;
