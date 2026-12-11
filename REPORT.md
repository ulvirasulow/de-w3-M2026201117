# Həftə 3 — Ulduz sxemi və analitik SQL
Ülvi Rəsulov | M2026201117 | Generator: 2026201117

## Domen
Kinoteatr tamaşaçılara filmlər üçün bilet təqdim edir. Hər əməliyyat tamaşaçı, film, hadisə filialı, tarix və bilet miqdarını göstərir. Gəlir film qiyməti ilə bilet miqdarının hasilidir. Tamaşaçı filialı və planı zamanla dəyişə bilər.
**Dənəvərlik:** bir fakt sətri bir event_id ilə müəyyən edilən bilet əməliyyatıdır.

## Fərdi data və cədvəllər
Filiallar: Binəqədi, Nərimanov, Xətai. Tarix: 2026-01-01 – 2026-11-28.

| Cədvəl | Sətir |
|---|---:|
| dim_date | 332 |
| dim_branch | 3 |
| dim_item | 300 |
| dim_person | 842 |
| fact_event | 25000 |

800 tamaşaçı, 47 dəyişiklik sətri, 42 əlavə SCD versiyası. Ən çox versiyası olan tamaşaçı 654 (3 versiya). İstifadə olunmayan film: 0. Ümumi gəlir: 1 309 088.04.

## SCD müqayisəsi
| Filial | Tarixi | Cari | Cari − tarixi |
|---|---:|---:|---:|
| Binəqədi | 428621.44 | 423714.49 | -4906.95 |
| Nərimanov | 447937.43 | 454818.75 | 6881.32 |
| Xətai | 432529.17 | 430554.80 | -1974.37 |

DENSE_RANK bərabər gəlirlərə eyni sıra verir. LAG ilk ay üçün əvvəlki ay olmadığına görə NULL qaytarır. Tarixi və cari filial üzrə ümumi gəlir dəyişmir, bölgü dəyişir.

## Əlavə alətlər
Mermaid ER sxemi (schema.mmd) açar əlaqələrini kodla göstərir. perf_counter ilə sorğuların icra vaxtı ölçülür; indeksin real təsiri EXPLAIN ANALYZE ilə yerli DuckDB-də yoxlanmalıdır.

## Test vəziyyəti
İlkin rəqəmlər generatorun fərdi datası və SQLite üzərində SQLAlchemy uyğunluq testi ilə əldə edilib. DuckDB mühitdə mövcud olmayıb. Yerli DuckDB icrasından sonra `python src/report.py` nəticə nümunələrini və indeks planlarını əlavə edir. Aşağıdakı ilkin nəticələri yerli icra yeniləməlidir. Əl ilə sxem və screenshot tələbə tərəfindən əlavə edilməlidir.

## Yerli icra nəticələri

### a_monthly
```text
branch_name | month_label | event_count | revenue
Binəqədi | 2026-01 | 735 | 39133.73
Binəqədi | 2026-02 | 809 | 40496.07
Binəqədi | 2026-03 | 734 | 38549.57
Binəqədi | 2026-04 | 766 | 41458.53
Binəqədi | 2026-05 | 763 | 40547.79
```
Nəticə sayı: 33

### b_top3
```text
month_label | item_id | title | revenue | revenue_rank
2026-01 | 282 | film_282 | 1674.12 | 1
2026-01 | 43 | film_43 | 1332.12 | 2
2026-01 | 186 | film_186 | 1268.2 | 3
2026-02 | 3 | film_3 | 1547.13 | 1
2026-02 | 183 | film_183 | 1370.48 | 2
```
Nəticə sayı: 33

### c_growth
```text
branch_name | month_label | revenue | previous_revenue | growth_pct
Binəqədi | 2026-01 | 39133.73 |  | 
Binəqədi | 2026-02 | 40496.07 | 39133.73 | 3.48
Binəqədi | 2026-03 | 38549.57 | 40496.07 | -4.81
Binəqədi | 2026-04 | 41458.53 | 38549.57 | 7.55
Binəqədi | 2026-05 | 40547.79 | 41458.53 | -2.2
```
Nəticə sayı: 33

### d_unused
```text
item_id | title
```
Nəticə sayı: 0

### e_scd_compare
```text
branch_name | scd2_revenue | scd1_revenue | difference
Binəqədi | 428621.44 | 423714.49 | -4906.95
Nərimanov | 447937.43 | 454818.75 | 6881.32
Xətai | 432529.17 | 430554.8 | -1974.37
```
Nəticə sayı: 3

### scd_versions
```text
person_key | person_id | name | branch_name | plan | valid_from | valid_to | is_current
686 | 654 | tamaşaçı_654 | Binəqədi | premium | 2026-01-01 | 2026-07-01 | False
687 | 654 | tamaşaçı_654 | Nərimanov | standart | 2026-07-01 | 2026-11-01 | False
688 | 654 | tamaşaçı_654 | Nərimanov | premium | 2026-11-01 | 9999-12-31 | True
```
Nəticə sayı: 3

### İndeks benchmark
```text
Slowest: b_top3.sql
All baseline seconds: {'a_monthly.sql': 0.011963266685294608, 'b_top3.sql': 0.01825359999202192, 'c_growth.sql': 0.011191133370933434, 'd_unused.sql': 0.0033929333246002593, 'e_scd_compare.sql': 0.014408266676279405}
Before: 0.018254 s
After: 0.014525 s

BEFORE PLAN
┌─────────────────────────────────────┐
│┌───────────────────────────────────┐│
││    Query Profiling Information    ││
│└───────────────────────────────────┘│
└─────────────────────────────────────┘
EXPLAIN ANALYZE WITH totals AS (  SELECT d.month_label,i.item_id,i.title,SUM(f.revenue_cents) AS cents  FROM fact_event f JOIN dim_date d ON f.date_key=d.date_key JOIN dim_item i ON f.item_key=i.item_key  GROUP BY d.month_label,i.item_id,i.title ), ranked AS (  SELECT *,DENSE_RANK() OVER(PARTITION BY month_label ORDER BY cents DESC) AS revenue_rank FROM totals ) SELECT month_label,item_id,title,cents/100.0 AS revenue,revenue_rank FROM ranked WHERE revenue_rank<=3 ORDER BY month_label,revenue_rank,item_id
┌────────────────────────────────────────────────┐
│┌──────────────────────────────────────────────┐│
││              Total Time: 0.0375s             ││
│└──────────────────────────────────────────────┘│
└────────────────────────────────────────────────┘
┌───────────────────────────┐
│           QUERY           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│      EXPLAIN_ANALYZE      │
│    ────────────────────   │
│                           │
│           0 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│__internal_decompress_strin│
│           g(#0)           │
│__internal_decompress_integ│
│     ral_integer(#1, 1)    │
│__internal_decompress_strin│
│           g(#2)           │
│             #3            │
│             #4            │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│          ORDER_BY         │
│    ────────────────────   │
│   ranked.month_label ASC  │
│  ranked.revenue_rank ASC  │
│     ranked.item_id ASC    │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.04s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│__internal_compress_string_│
│        ubigint(#0)        │
│__internal_compress_integra│
│     l_usmallint(#1, 1)    │
│__internal_compress_string_│
│        uhugeint(#2)       │
│             #3            │
│             #4            │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│        month_label        │
│          item_id          │
│           title           │
│          revenue          │
│        revenue_rank       │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│           FILTER          │
│    ────────────────────   │
│    (revenue_rank <= 3)    │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│             #0            │
│             #1            │
│             #2            │
│             #3            │
│             #4            │
│                           │
│                           │
│                           │
│         3,299 rows        │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│           WINDOW          │
│    ────────────────────   │
│        Projections:       │
│     RANK_DENSE() OVER     │
│ (PARTITION BY month_label │
│  ORDER BY cents DESC NULLS│
│            LAST)          │
│                           │
│                           │
│                           │
│         3,299 rows        │
│           0.04s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│__internal_decompress_strin│
│           g(#0)           │
│__internal_decompress_integ│
│     ral_integer(#1, 1)    │
│__internal_decompress_strin│
│           g(#2)           │
│             #3            │
│                           │
│                           │
│                           │
│         3,299 rows        │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│       HASH_GROUP_BY       │
│    ────────────────────   │
│          Groups:          │
│             #0            │
│             #1            │
│             #2            │
│                           │
│    Aggregates: sum(#3)    │
│                           │
│                           │
│                           │
│         3,299 rows        │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│        month_label        │
│          item_id          │
│           title           │
│       revenue_cents       │
│                           │
│                           │
│                           │
│        25,000 rows        │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│             #0            │
│__internal_compress_string_│
│        ubigint(#1)        │
│__internal_compress_integra│
│     l_usmallint(#2, 1)    │
│__internal_compress_string_│
│        uhugeint(#3)       │
│                           │
│                           │
│                           │
│        25,000 rows        │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         HASH_JOIN         │
│    ────────────────────   │
│      Join Type: INNER     │
│                           │
│        Conditions:        │
│    item_key = item_key    ├───────────────────────────────────────────┐
│                           │                                           │
│                           │                                           │
│                           │                                           │
│        25,000 rows        │                                           │
│           0.00s           │                                           │
└─────────────┬─────────────┘                                           │
┌─────────────┴─────────────┐                             ┌─────────────┴─────────────┐
│         HASH_JOIN         │                             │         TABLE_SCAN        │
│    ────────────────────   │                             │    ────────────────────   │
│      Join Type: INNER     │                             │           Table:          │
│                           │                             │  warehouse.main.dim_item  │
│        Conditions:        │                             │                           │
│    date_key = date_key    │                             │   Type: Sequential Scan   │
│                           │                             │                           │
│                           │                             │        Projections:       │
│                           ├──────────────┐              │          item_key         │
│                           │              │              │          item_id          │
│           0.00s           │              │              │           title           │
│                           │              │              │                           │
│                           │              │              │                           │
│                           │              │              │                           │
│        25,000 rows        │              │              │          300 rows         │
│          (0.00s)          │              │              │           0.00s           │
└─────────────┬─────────────┘              │              └───────────────────────────┘
┌─────────────┴─────────────┐┌─────────────┴─────────────┐
│         TABLE_SCAN        ││         TABLE_SCAN        │
│    ────────────────────   ││    ────────────────────   │
│           Table:          ││           Table:          │
│ warehouse.main.fact_event ││  warehouse.main.dim_date  │
│                           ││                           │
│   Type: Sequential Scan   ││   Type: Sequential Scan   │
│                           ││                           │
│        Projections:       ││        Projections:       │
│          date_key         ││          date_key         │
│          item_key         ││        month_label        │
│       revenue_cents       ││                           │
│                           ││                           │
│      Dynamic Filters:     ││                           │
│ optional: date_key>='2026 ││                           │
│ -01-01'::DATE AND optional││           0.00s           │
│ : date_key<='2026-11-28': ││                           │
│           :DATE           ││                           │
│ optional: item_key>=1 AND ││                           │
│   optional: item_key<=300 ││                           │
│                           ││                           │
│                           ││                           │
│                           ││                           │
│        25,000 rows        ││          332 rows         │
│           0.00s           ││          (0.00s)          │
└───────────────────────────┘└───────────────────────────┘

AFTER PLAN
┌─────────────────────────────────────┐
│┌───────────────────────────────────┐│
││    Query Profiling Information    ││
│└───────────────────────────────────┘│
└─────────────────────────────────────┘
EXPLAIN ANALYZE WITH totals AS (  SELECT d.month_label,i.item_id,i.title,SUM(f.revenue_cents) AS cents  FROM fact_event f JOIN dim_date d ON f.date_key=d.date_key JOIN dim_item i ON f.item_key=i.item_key  GROUP BY d.month_label,i.item_id,i.title ), ranked AS (  SELECT *,DENSE_RANK() OVER(PARTITION BY month_label ORDER BY cents DESC) AS revenue_rank FROM totals ) SELECT month_label,item_id,title,cents/100.0 AS revenue,revenue_rank FROM ranked WHERE revenue_rank<=3 ORDER BY month_label,revenue_rank,item_id
┌────────────────────────────────────────────────┐
│┌──────────────────────────────────────────────┐│
││              Total Time: 0.0165s             ││
│└──────────────────────────────────────────────┘│
└────────────────────────────────────────────────┘
┌───────────────────────────┐
│           QUERY           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│      EXPLAIN_ANALYZE      │
│    ────────────────────   │
│                           │
│           0 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│__internal_decompress_strin│
│           g(#0)           │
│__internal_decompress_integ│
│     ral_integer(#1, 1)    │
│__internal_decompress_strin│
│           g(#2)           │
│             #3            │
│             #4            │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│          ORDER_BY         │
│    ────────────────────   │
│   ranked.month_label ASC  │
│  ranked.revenue_rank ASC  │
│     ranked.item_id ASC    │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│__internal_compress_string_│
│        ubigint(#0)        │
│__internal_compress_integra│
│     l_usmallint(#1, 1)    │
│__internal_compress_string_│
│        uhugeint(#2)       │
│             #3            │
│             #4            │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│        month_label        │
│          item_id          │
│           title           │
│          revenue          │
│        revenue_rank       │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│           FILTER          │
│    ────────────────────   │
│    (revenue_rank <= 3)    │
│                           │
│                           │
│                           │
│          33 rows          │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│             #0            │
│             #1            │
│             #2            │
│             #3            │
│             #4            │
│                           │
│                           │
│                           │
│         3,299 rows        │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│           WINDOW          │
│    ────────────────────   │
│        Projections:       │
│     RANK_DENSE() OVER     │
│ (PARTITION BY month_label │
│  ORDER BY cents DESC NULLS│
│            LAST)          │
│                           │
│                           │
│                           │
│         3,299 rows        │
│           0.03s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│__internal_decompress_strin│
│           g(#0)           │
│__internal_decompress_integ│
│     ral_integer(#1, 1)    │
│__internal_decompress_strin│
│           g(#2)           │
│             #3            │
│                           │
│                           │
│                           │
│         3,299 rows        │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│       HASH_GROUP_BY       │
│    ────────────────────   │
│          Groups:          │
│             #0            │
│             #1            │
│             #2            │
│                           │
│    Aggregates: sum(#3)    │
│                           │
│                           │
│                           │
│         3,299 rows        │
│           0.01s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│        month_label        │
│          item_id          │
│           title           │
│       revenue_cents       │
│                           │
│                           │
│                           │
│        25,000 rows        │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         PROJECTION        │
│    ────────────────────   │
│             #0            │
│__internal_compress_string_│
│        ubigint(#1)        │
│__internal_compress_integra│
│     l_usmallint(#2, 1)    │
│__internal_compress_string_│
│        uhugeint(#3)       │
│                           │
│                           │
│                           │
│        25,000 rows        │
│           0.00s           │
└─────────────┬─────────────┘
┌─────────────┴─────────────┐
│         HASH_JOIN         │
│    ────────────────────   │
│      Join Type: INNER     │
│                           │
│        Conditions:        │
│    item_key = item_key    ├───────────────────────────────────────────┐
│                           │                                           │
│                           │                                           │
│                           │                                           │
│        25,000 rows        │                                           │
│           0.00s           │                                           │
└─────────────┬─────────────┘                                           │
┌─────────────┴─────────────┐                             ┌─────────────┴─────────────┐
│         HASH_JOIN         │                             │         TABLE_SCAN        │
│    ────────────────────   │                             │    ────────────────────   │
│      Join Type: INNER     │                             │           Table:          │
│                           │                             │  warehouse.main.dim_item  │
│        Conditions:        │                             │                           │
│    date_key = date_key    │                             │   Type: Sequential Scan   │
│                           │                             │                           │
│                           │                             │        Projections:       │
│                           ├──────────────┐              │          item_key         │
│                           │              │              │          item_id          │
│           0.00s           │              │              │           title           │
│                           │              │              │                           │
│                           │              │              │                           │
│                           │              │              │                           │
│        25,000 rows        │              │              │          300 rows         │
│          (0.00s)          │              │              │           0.00s           │
└─────────────┬─────────────┘              │              └───────────────────────────┘
┌─────────────┴─────────────┐┌─────────────┴─────────────┐
│         TABLE_SCAN        ││         TABLE_SCAN        │
│    ────────────────────   ││    ────────────────────   │
│           Table:          ││           Table:          │
│ warehouse.main.fact_event ││  warehouse.main.dim_date  │
│                           ││                           │
│   Type: Sequential Scan   ││   Type: Sequential Scan   │
│                           ││                           │
│        Projections:       ││        Projections:       │
│          date_key         ││          date_key         │
│          item_key         ││        month_label        │
│       revenue_cents       ││                           │
│                           ││                           │
│      Dynamic Filters:     ││                           │
│ optional: date_key>='2026 ││                           │
│ -01-01'::DATE AND optional││           0.00s           │
│ : date_key<='2026-11-28': ││                           │
│           :DATE           ││                           │
│ optional: item_key>=1 AND ││                           │
│   optional: item_key<=300 ││                           │
│                           ││                           │
│                           ││                           │
│                           ││                           │
│        25,000 rows        ││          332 rows         │
│           0.00s           ││          (0.00s)          │
└───────────────────────────┘└───────────────────────────┘

```
DuckDB analitik sorğularda tam skan seçə bilər; indeks sürət artımına zəmanət vermir.
