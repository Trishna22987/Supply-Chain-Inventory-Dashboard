# Supply Chain & Inventory Performance Dashboard

Portfolio recreation of a supply chain and inventory analytics project originally framed for Aug 2025 to Nov 2025. This public version uses a Kaggle supply chain inventory dataset to demonstrate SQL-based data workflows, Python automation, Excel reporting, and Power BI dashboard development.

## Business Problem

Inventory and fulfillment teams need clear visibility into stock shortages, supplier delays, regional demand shifts, and warehouse-level performance. This project builds an analytics workflow that helps monitor inventory risk, supplier performance, and operational KPIs across a simulated supply chain network.

## Tools Used

- SQL
- Python
- Excel
- Power BI
- SQLite

## Dataset

Primary dataset:

[High-Dimensional Supply Chain Inventory Dataset](https://www.kaggle.com/datasets/ziya07/high-dimensional-supply-chain-inventory-dataset)

The dataset includes daily SKU-level supply chain records with inventory levels, sales, supplier lead times, warehouses, regions, reorder points, stockout events, costs, prices, and forecasted demand.

Save the Kaggle CSV as:

```text
data/raw/supply_chain_dataset1.csv
```

Processed dataset profile:

- Rows processed: 91,250
- Date range: 2024-01-01 to 2024-12-30
- SKUs: 50
- Warehouses: 5
- Suppliers: 10
- Total units sold: 1,829,979
- Total sales value: 33,426,337.22
- Reorder alerts: 5,041

Note: the source dataset includes a `Stockout_Flag` field, but the downloaded version used in this project contains no positive stockout events. Low-stock and shortage-risk analysis is therefore driven primarily by reorder alerts, inventory levels, reorder points, and demand variance.

## Project Structure

```text
supply-chain-inventory-dashboard/
  data/
    raw/
    processed/
  database/
  docs/
  powerbi/
  reports/
  scripts/
  sql/
  README.md
  requirements.txt
```

## Analytics Workflow

1. Load the raw Kaggle inventory dataset.
2. Clean and standardize fields using Python.
3. Load processed data into SQLite.
4. Create SQL views for inventory, supplier, regional, and monthly KPI analysis.
5. Export dashboard-ready CSV files and an Excel report.
6. Build Power BI dashboard pages from the processed outputs.

## Key KPIs

- Total units sold
- Sales value
- Inventory value
- Inventory turnover ratio
- Stockout events
- Stockout rate
- Reorder alerts
- Supplier average lead time
- Regional demand variance
- Forecast vs actual demand variance

## Dashboard Pages

## Dashboard Preview

![Supply Chain Inventory Dashboard - Executive Overview](docs/dashboard_screenshots/executive_overview.png)

### Executive Overview

High-level KPI cards and trends for sales value, inventory value, stockouts, reorder alerts, and supplier lead time.

### Inventory Performance

SKU and warehouse-level visibility into stock levels, reorder points, stockout risk, and inventory turnover.

### Supplier Performance

Supplier scorecard showing average lead time, stockout rate, SKU coverage, and sales value supported by supplier.

### Regional Demand

Regional and warehouse demand trends across time, including units sold, sales value, and demand variance.

### Reorder Alerts

Operational view of products requiring replenishment, including current inventory, reorder point, supplier, and lead time.

## How To Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the full pipeline:

```bash
python scripts/run_pipeline.py
```

This creates:

```text
database/supply_chain_inventory.db
reports/inventory_performance_report.xlsx
data/processed/*.csv
```

## Power BI

Import the processed CSV files from `data/processed/` into Power BI and build the dashboard using the page plan in `powerbi/README.md`.

The final Power BI file should be saved as:

```text
powerbi/supply_chain_inventory_dashboard.pbix
```

## Portfolio Note

This repository is a public portfolio version of a supply chain inventory analytics project. The public version uses an open dataset so the workflow, SQL logic, reporting outputs, and dashboard design can be shared on GitHub.
