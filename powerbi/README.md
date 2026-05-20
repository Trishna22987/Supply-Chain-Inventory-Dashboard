# Power BI Dashboard Build Notes

Power BI file to create:

- `powerbi/supply_chain_inventory_dashboard.pbix`

Recommended import files:

- `data/processed/dashboard_fact.csv`
- `data/processed/monthly_trends.csv`
- `data/processed/supplier_performance.csv`
- `data/processed/regional_demand.csv`
- `data/processed/reorder_alerts.csv`

Recommended dashboard pages:

1. Executive Overview
2. Inventory Performance
3. Supplier Performance
4. Regional Demand
5. Reorder Alerts

Suggested measures:

```DAX
Total Units Sold = SUM(dashboard_fact[units_sold])
Sales Value = SUM(dashboard_fact[sales_value])
Inventory Value = SUM(dashboard_fact[inventory_value])
Stockout Events = SUM(dashboard_fact[stockout_flag])
Reorder Alerts = SUM(dashboard_fact[reorder_required])
Stockout Rate % = DIVIDE([Stockout Events], COUNTROWS(dashboard_fact))
Average Lead Time = AVERAGE(dashboard_fact[supplier_lead_time_days])
Average Inventory Turnover = AVERAGE(dashboard_fact[inventory_turnover_ratio])
```
