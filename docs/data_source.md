# Data Source

Primary dataset:

- Kaggle: High-Dimensional Supply Chain Inventory Dataset
- Link: https://www.kaggle.com/datasets/ziya07/high-dimensional-supply-chain-inventory-dataset
- File expected by this project: `data/raw/supply_chain_dataset1.csv`
- Dataset type: Public synthetic supply chain inventory dataset

This project uses the dataset as a portfolio-ready simulation of inventory, supplier, warehouse, and regional demand operations.

## Expected Fields

The source dataset is expected to include fields similar to:

- Date
- SKU or product identifier
- Warehouse
- Region
- Units sold
- Inventory level
- Supplier
- Supplier lead time
- Reorder point
- Reorder quantity
- Promotion flag
- Stockout flag
- Unit cost
- Unit price
- Forecasted demand

The Python cleaning script standardizes column names before loading the data into SQLite.
