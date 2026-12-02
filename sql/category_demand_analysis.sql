-- Analytical queries for a normalized daily_category_demand table.
-- Expected columns: date, category, demand_units, unique_orders.
-- Adapt schema/table names to the database used for the project.

-- 1. Category demand totals and share of observed order-item volume.
WITH category_totals AS (
    SELECT
        category,
        SUM(demand_units) AS total_units,
        SUM(unique_orders) AS category_order_days
    FROM daily_category_demand
    GROUP BY category
)
SELECT
    category,
    total_units,
    category_order_days,
    ROUND(100.0 * total_units / NULLIF(SUM(total_units) OVER (), 0), 2) AS unit_share_pct
FROM category_totals
ORDER BY total_units DESC;

-- 2. Weekly demand trend by category.
SELECT
    DATE_TRUNC('week', date)::date AS week_start,
    category,
    SUM(demand_units) AS weekly_units
FROM daily_category_demand
GROUP BY 1, 2
ORDER BY 1, 2;

-- 3. Rank categories by demand within each month.
WITH monthly AS (
    SELECT
        DATE_TRUNC('month', date)::date AS month_start,
        category,
        SUM(demand_units) AS monthly_units
    FROM daily_category_demand
    GROUP BY 1, 2
)
SELECT
    month_start,
    category,
    monthly_units,
    DENSE_RANK() OVER (PARTITION BY month_start ORDER BY monthly_units DESC) AS category_rank
FROM monthly
ORDER BY month_start, category_rank;

-- 4. Identify category-days with zero recorded demand inside each category's
-- observed date span. Generate a date spine before using this query; absence
-- of a row in a sparse aggregate is not itself evidence of zero demand.
