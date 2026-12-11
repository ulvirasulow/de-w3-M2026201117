WITH counts AS (SELECT person_id,COUNT(*) AS versions FROM dim_person GROUP BY person_id), winner AS (SELECT person_id FROM counts ORDER BY versions DESC,person_id LIMIT 1)
SELECT p.* FROM dim_person p JOIN winner w ON p.person_id=w.person_id ORDER BY p.valid_from;
