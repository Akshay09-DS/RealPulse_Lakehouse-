from pathlib import Path

def build_star_schema(clean_df,warehouse_dir="RealPulse_Lakehouse/warehouse"):
    
    dim_customers = clean_df[["cust_id","customer_name","city"]].drop_duplicates(subset=["cust_id"])
    dim_customers.to_parquet("RealPulse_Lakehouse/warehouse/dim_customers.parquet",index=False)
    dim_products = clean_df[["prod_id","prod_name","category","price"]].drop_duplicates(subset=["prod_id"])
    dim_products.to_parquet("RealPulse_Lakehouse/warehouse/dim_products.parquet",index=False)
    fact_orders = clean_df[["order_id","order_date","cust_id","prod_id","qty","revenue","status","is_outlier"]]
    fact_orders.to_parquet("RealPulse_Lakehouse/warehouse/fact_orders.parquet",index=False)


from .cleaner import clean_orders
if __name__ =='__main__':
    build_star_schema(clean_orders("RealPulse_Lakehouse/data/raw_orders.csv"))

















