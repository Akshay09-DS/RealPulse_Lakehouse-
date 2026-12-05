from src.generator import generate_raw_orders
from src.cleaner import clean_orders
from src.warehouse import build_star_schema
from src.analytics import run_analytics
from src.visualizer import generate_reports

RAW_PATH = "RealPulse_Lakehouse/data/raw_orders.csv"
WAREHOUSE_DIR = "RealPulse_Lakehouse/warehouse"
REPORTS_DIR = "RealPulse_Lakehouse/reports"


def main():
    print("1. Generating raw e-commerce events ...")
    generate_raw_orders(RAW_PATH, n=100_000)

    print("2. Cleaning & quarantining bad records ...")
    clean_df = clean_orders(RAW_PATH)
    print(f"   Clean rows ready: {len(clean_df):,}")

    print("3. Building Star Schema Parquet warehouse...")
    build_star_schema(clean_df, WAREHOUSE_DIR)

    print("4. Running DuckDB SQL analytics ...")
    results = run_analytics(WAREHOUSE_DIR)
    for name, df in results.items():
        print(f"\n--- {name} ---")
        print(df.head(6))

    print("\n5. Generating Executive Dashboards...")
    generate_reports(results, clean_df, REPORTS_DIR)
    print(f"\nPipeline complete! Charts saved to {REPORTS_DIR}/")


if __name__ == "__main__":
    main()




















