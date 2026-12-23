import pandas as pd
import numpy as np

np.random.seed(42)
catalog = pd.DataFrame({
    "prod_name": ["Laptop", "Phone", "Headphones", "Desk", "Chair",
                  "Notebook", "Pen"],
    "category":  ["Electronics", "Electronics", "Electronics", "Furniture", "Furniture",
                  "Stationery", "Stationery"],
    "price":     [55000, 30000, 2500, 8000, 4500, 60, 10],
})
def generate_raw_orders(filepath, n=50000):
    customer_ids = np.array([f"C{i}" for i in range(1, 501)])
    customer_names = np.random.choice(
        ["Aarav", "Priya", "Rohan", "Ananya", "Kabir", "Ishita"],
        size=len(customer_ids),
    )
    customer_cities = np.random.choice(
        ["Mumbai", "mumbai", "Mumbai", "Delhi", "Bangalore", "Pune"],
        size=len(customer_ids),
    ).astype(object)
    missing_city_indices = np.random.choice(
        len(customer_ids), size=int(len(customer_ids) * 0.02), replace=False
    )
    customer_cities[missing_city_indices] = np.nan

    customer_indices = np.random.randint(0, len(customer_ids), size=n)
    product_indices = np.random.randint(0, len(catalog), size=n)
    product_ids = np.array([f"P{i}" for i in range(1, len(catalog) + 1)])

    columns =  pd.DataFrame({
        "order_id": np.arange(1, n + 1),
        "order_date": np.random.choice(
            ["2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06"],
            size=n,
        ),
        "cust_id": customer_ids[customer_indices],
        "customer_name": customer_names[customer_indices],
        "city": customer_cities[customer_indices],
        "prod_id": product_ids[product_indices],
        "prod_name": catalog["prod_name"].to_numpy()[product_indices],
        "category": catalog["category"].to_numpy()[product_indices],
        "price": catalog["price"].to_numpy()[product_indices],
        "qty": np.where(np.random.rand(n) < 0.03, -1, np.random.randint(1, 6, size=n)),
        "status": np.random.choice(["Completed", "Cancelled", "returned"], size=n, p=[0.85, 0.10, 0.05]),
    })
    return columns.to_csv(filepath, index=False)

if __name__ == "__main__":
    generate_raw_orders("RealPulse_Lakehouse/data/raw_orders.csv",n=100000)





