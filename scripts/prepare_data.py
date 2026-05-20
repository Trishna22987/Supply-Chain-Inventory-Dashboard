import re

import pandas as pd

from config import PROCESSED_DATA_FILE, RAW_DATA_FILE


REQUIRED_COLUMNS = [
    "date",
    "sku",
    "warehouse",
    "region",
    "units_sold",
    "inventory_level",
    "supplier",
    "supplier_lead_time_days",
    "reorder_point",
    "reorder_quantity",
    "promotion_flag",
    "stockout_flag",
    "unit_cost",
    "unit_price",
    "forecasted_demand",
]


ALIASES = {
    "date": ["date", "day", "transaction_date"],
    "sku": ["sku", "sku_id", "product_id", "product"],
    "warehouse": ["warehouse", "warehouse_id", "warehouse_location"],
    "region": ["region", "market", "sales_region"],
    "units_sold": ["units_sold", "units sold", "sales", "quantity_sold", "demand"],
    "inventory_level": ["inventory_level", "inventory levels", "stock_level", "stock", "current_inventory"],
    "supplier": ["supplier", "supplier_id", "supplier_name", "vendor"],
    "supplier_lead_time_days": ["supplier_lead_time_days", "supplier lead time", "lead_time_days", "lead_time"],
    "reorder_point": ["reorder_point", "reorder point"],
    "reorder_quantity": ["reorder_quantity", "reorder quantity", "order_quantity"],
    "promotion_flag": ["promotion_flag", "promotion", "promotions", "promo"],
    "stockout_flag": ["stockout_flag", "stockout", "stockout_event", "stockout events"],
    "unit_cost": ["unit_cost", "cost", "unit cost"],
    "unit_price": ["unit_price", "price", "selling_price", "unit price"],
    "forecasted_demand": ["forecasted_demand", "forecasted demand", "forecast_demand", "demand_forecast"],
}


def normalize_name(name: str) -> str:
    name = name.strip().lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")


def build_column_map(columns):
    normalized_lookup = {normalize_name(column): column for column in columns}
    column_map = {}

    for target, aliases in ALIASES.items():
        for alias in aliases:
            normalized_alias = normalize_name(alias)
            if normalized_alias in normalized_lookup:
                column_map[normalized_lookup[normalized_alias]] = target
                break

    return column_map


def clean_inventory_data(raw_file=RAW_DATA_FILE, output_file=PROCESSED_DATA_FILE):
    if not raw_file.exists():
        raise FileNotFoundError(
            f"Raw dataset not found: {raw_file}\n"
            "Download the Kaggle CSV and save it as data/raw/supply_chain_dataset1.csv."
        )

    df = pd.read_csv(raw_file)
    df = df.rename(columns=build_column_map(df.columns))

    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        available = ", ".join(df.columns)
        raise ValueError(f"Missing required columns: {missing}\nAvailable columns: {available}")

    df = df[REQUIRED_COLUMNS].copy()
    df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")

    text_columns = ["sku", "warehouse", "region", "supplier"]
    for column in text_columns:
        df[column] = df[column].astype(str).str.strip()

    integer_columns = [
        "units_sold",
        "inventory_level",
        "supplier_lead_time_days",
        "reorder_point",
        "reorder_quantity",
        "promotion_flag",
        "stockout_flag",
    ]
    for column in integer_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce").fillna(0).round().astype(int)

    decimal_columns = ["unit_cost", "unit_price", "forecasted_demand"]
    for column in decimal_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce").fillna(0).astype(float)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)
    return df


if __name__ == "__main__":
    cleaned = clean_inventory_data()
    print(f"Cleaned {len(cleaned):,} rows -> {PROCESSED_DATA_FILE}")
