DROP VIEW IF EXISTS vw_inventory_kpis;
DROP VIEW IF EXISTS vw_supplier_performance;
DROP VIEW IF EXISTS vw_regional_demand;
DROP VIEW IF EXISTS vw_reorder_alerts;
DROP VIEW IF EXISTS vw_monthly_trends;

CREATE VIEW vw_inventory_kpis AS
SELECT
    date,
    sku,
    warehouse,
    region,
    supplier,
    units_sold,
    inventory_level,
    reorder_point,
    reorder_quantity,
    supplier_lead_time_days,
    stockout_flag,
    unit_cost,
    unit_price,
    forecasted_demand,
    units_sold * unit_price AS sales_value,
    inventory_level * unit_cost AS inventory_value,
    CASE
        WHEN inventory_level <= reorder_point THEN 1
        ELSE 0
    END AS reorder_required,
    CASE
        WHEN inventory_level = 0 THEN NULL
        ELSE ROUND(CAST(units_sold AS REAL) / inventory_level, 3)
    END AS inventory_turnover_ratio,
    units_sold - forecasted_demand AS demand_variance
FROM inventory_fact;

CREATE VIEW vw_supplier_performance AS
SELECT
    supplier,
    COUNT(*) AS records,
    COUNT(DISTINCT sku) AS sku_count,
    ROUND(AVG(supplier_lead_time_days), 2) AS avg_lead_time_days,
    SUM(stockout_flag) AS stockout_events,
    ROUND(100.0 * SUM(stockout_flag) / COUNT(*), 2) AS stockout_rate_pct,
    SUM(CASE WHEN inventory_level <= reorder_point THEN 1 ELSE 0 END) AS reorder_alerts,
    ROUND(SUM(units_sold * unit_price), 2) AS sales_value
FROM inventory_fact
GROUP BY supplier;

CREATE VIEW vw_regional_demand AS
SELECT
    region,
    warehouse,
    COUNT(DISTINCT sku) AS sku_count,
    SUM(units_sold) AS units_sold,
    ROUND(SUM(units_sold * unit_price), 2) AS sales_value,
    ROUND(AVG(inventory_level), 2) AS avg_inventory_level,
    SUM(stockout_flag) AS stockout_events,
    ROUND(AVG(units_sold - forecasted_demand), 2) AS avg_demand_variance
FROM inventory_fact
GROUP BY region, warehouse;

CREATE VIEW vw_reorder_alerts AS
SELECT
    date,
    sku,
    warehouse,
    region,
    supplier,
    inventory_level,
    reorder_point,
    reorder_quantity,
    units_sold,
    stockout_flag,
    supplier_lead_time_days,
    CASE
        WHEN stockout_flag = 1 THEN 'Stockout'
        WHEN inventory_level <= reorder_point THEN 'Reorder Required'
        ELSE 'Healthy'
    END AS inventory_status
FROM inventory_fact
WHERE inventory_level <= reorder_point OR stockout_flag = 1;

CREATE VIEW vw_monthly_trends AS
SELECT
    substr(date, 1, 7) AS month,
    region,
    warehouse,
    SUM(units_sold) AS units_sold,
    ROUND(SUM(units_sold * unit_price), 2) AS sales_value,
    ROUND(AVG(inventory_level), 2) AS avg_inventory_level,
    SUM(stockout_flag) AS stockout_events,
    SUM(CASE WHEN inventory_level <= reorder_point THEN 1 ELSE 0 END) AS reorder_alerts,
    ROUND(AVG(supplier_lead_time_days), 2) AS avg_supplier_lead_time_days
FROM inventory_fact
GROUP BY substr(date, 1, 7), region, warehouse;
