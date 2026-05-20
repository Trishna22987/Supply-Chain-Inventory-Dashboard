from export_reports import export_reports
from load_database import load_database
from prepare_data import clean_inventory_data


def main():
    cleaned = clean_inventory_data()
    loaded_rows = load_database()
    report_file = export_reports()

    print(f"Prepared rows: {len(cleaned):,}")
    print(f"Loaded rows: {loaded_rows:,}")
    print(f"Report: {report_file}")


if __name__ == "__main__":
    main()
