from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_DIR = PROJECT_ROOT / "database"
REPORTS_DIR = PROJECT_ROOT / "reports"
SQL_DIR = PROJECT_ROOT / "sql"

RAW_DATA_FILE = RAW_DATA_DIR / "supply_chain_dataset1.csv"
PROCESSED_DATA_FILE = PROCESSED_DATA_DIR / "inventory_clean.csv"
DATABASE_FILE = DATABASE_DIR / "supply_chain_inventory.db"
EXCEL_REPORT_FILE = REPORTS_DIR / "inventory_performance_report.xlsx"
