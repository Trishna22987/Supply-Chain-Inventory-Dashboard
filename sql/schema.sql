DROP TABLE IF EXISTS inventory_fact;

CREATE TABLE inventory_fact (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    sku TEXT NOT NULL,
    warehouse TEXT NOT NULL,
    region TEXT NOT NULL,
    units_sold INTEGER NOT NULL,
    inventory_level INTEGER NOT NULL,
    supplier TEXT NOT NULL,
    supplier_lead_time_days INTEGER NOT NULL,
    reorder_point INTEGER NOT NULL,
    reorder_quantity INTEGER NOT NULL,
    promotion_flag INTEGER NOT NULL,
    stockout_flag INTEGER NOT NULL,
    unit_cost REAL NOT NULL,
    unit_price REAL NOT NULL,
    forecasted_demand REAL NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_inventory_date
ON inventory_fact(date);

CREATE INDEX IF NOT EXISTS idx_inventory_sku
ON inventory_fact(sku);

CREATE INDEX IF NOT EXISTS idx_inventory_region
ON inventory_fact(region);

CREATE INDEX IF NOT EXISTS idx_inventory_supplier
ON inventory_fact(supplier);
