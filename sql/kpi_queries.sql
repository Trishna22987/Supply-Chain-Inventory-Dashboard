-- Executive KPI summary
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT sku) AS sku_count,
    COUNT(DISTINCT warehouse) AS warehouse_count,
    COUNT(DISTINCT supplier) AS supplier_count,
    SUM(units_sold) AS total_units_sold,
    ROUND(SUM(units_sold * unit_price), 2) AS total_sales_value,
    ROUND(SUM(inventory_level * unit_cost), 2) AS inventory_value,
    SUM(stockout_flag) AS stockout_events,
    ROUND(100.0 * SUM(stockout_flag) / COUNT(*), 2) AS stockout_rate_pct,
    SUM(CASE WHEN inventory_level <= reorder_point THEN 1 ELSE 0 END) AS reorder_alerts,
    ROUND(AVG(supplier_lead_time_days), 2) AS avg_supplier_lead_time_days
FROM inventory_fact;

-- Top stockout-risk SKUs
SELECT
    sku,
    supplier,
    region,
    warehouse,
    SUM(stockout_flag) AS stockout_events,
    SUM(CASE WHEN inventory_level <= reorder_point THEN 1 ELSE 0 END) AS reorder_alerts,
    ROUND(AVG(inventory_level), 2) AS avg_inventory_level,
    SUM(units_sold) AS units_sold
FROM inventory_fact
GROUP BY sku, supplier, region, warehouse
ORDER BY stockout_events DESC, reorder_alerts DESC
LIMIT 20;

-- Supplier scorecard
SELECT *
FROM vw_supplier_performance
ORDER BY stockout_rate_pct DESC, avg_lead_time_days DESC;

-- Regional demand trend
SELECT *
FROM vw_monthly_trends
ORDER BY month, region, warehouse;
