import sqlite3

import pandas as pd
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

from config import DATABASE_FILE, EXCEL_REPORT_FILE, PROCESSED_DATA_DIR


EXPORTS = {
    "executive_kpis": """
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
    """,
    "monthly_trends": "SELECT * FROM vw_monthly_trends ORDER BY month, region, warehouse;",
    "supplier_performance": "SELECT * FROM vw_supplier_performance ORDER BY stockout_rate_pct DESC;",
    "regional_demand": "SELECT * FROM vw_regional_demand ORDER BY sales_value DESC;",
    "reorder_alerts": "SELECT * FROM vw_reorder_alerts ORDER BY date DESC, stockout_flag DESC;",
    "dashboard_fact": "SELECT * FROM vw_inventory_kpis;",
}


def export_reports():
    if not DATABASE_FILE.exists():
        raise FileNotFoundError(
            f"Database not found: {DATABASE_FILE}\n"
            "Run: python scripts/load_database.py"
        )

    EXCEL_REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    outputs = {}
    with sqlite3.connect(DATABASE_FILE) as connection:
        for name, query in EXPORTS.items():
            df = pd.read_sql_query(query, connection)
            outputs[name] = df
            df.to_csv(PROCESSED_DATA_DIR / f"{name}.csv", index=False)

    with pd.ExcelWriter(EXCEL_REPORT_FILE, engine="openpyxl") as writer:
        for sheet_name, df in outputs.items():
            safe_name = sheet_name[:31]
            df.to_excel(writer, sheet_name=safe_name, index=False)
            worksheet = writer.sheets[safe_name]
            worksheet.freeze_panes = "A2"
            for col_num, column in enumerate(df.columns, start=1):
                cell = worksheet.cell(row=1, column=col_num)
                cell.font = Font(bold=True, color="FFFFFF")
                cell.fill = PatternFill("solid", fgColor="1F4E78")
                width = max(12, min(32, len(column) + 3))
                worksheet.column_dimensions[get_column_letter(col_num)].width = width

                if any(token in column for token in ["pct", "rate", "avg", "value"]):
                    number_format = "#,##0.00"
                else:
                    number_format = "#,##0"

                for row in range(2, len(df) + 2):
                    worksheet.cell(row=row, column=col_num).number_format = number_format

    return EXCEL_REPORT_FILE


if __name__ == "__main__":
    report_file = export_reports()
    print(f"Exported Excel report -> {report_file}")
