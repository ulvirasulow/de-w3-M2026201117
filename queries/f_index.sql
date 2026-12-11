CREATE INDEX idx_fact_item ON fact_event(item_key);
CREATE INDEX idx_fact_date ON fact_event(date_key);
CREATE INDEX idx_fact_branch ON fact_event(branch_key);
CREATE INDEX idx_fact_person ON fact_event(person_key);
