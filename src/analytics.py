import duckdb as db
def run_analytics(warehouse_dir="RealPulse_Lakehouse/warehouse"):
    city_category_rev = db.sql("""
    SELECT c.city,p.category,SUM(f.revenue) AS total_rev
    FROM 'RealPulse_Lakehouse/warehouse/fact_orders.parquet' f 
    INNER JOIN 'RealPulse_Lakehouse/warehouse/dim_customers.parquet' c 
        ON f.cust_id = c.cust_id 
    INNER JOIN 'RealPulse_Lakehouse/warehouse/dim_products.parquet' p 
        ON f.prod_id = p.prod_id
    WHERE f.status = 'Completed'
    GROUP BY c.city,p.category """).df()

    monthly_trend = db.sql("""
    SELECT f.order_date,SUM(f.revenue) AS total_rev,LAG(SUM(f.revenue),1,0) OVER (ORDER BY f.order_date) AS prev_order
    FROM 'RealPulse_Lakehouse/warehouse/fact_orders.parquet' f
    WHERE f.status = 'Completed'
    GROUP BY f.order_date  """).df()

    top_customers = db.sql("""
        WITH total_spent AS (
        SELECT c.cust_id,c.customer_name,c.city,SUM(f.revenue) AS total_spent,RANK() OVER (ORDER BY (SUM(f.revenue)) DESC) AS ranks
        FROM 'RealPulse_Lakehouse/warehouse/dim_customers.parquet' c
        INNER JOIN 'RealPulse_Lakehouse/warehouse/fact_orders.parquet' f
            ON c.cust_id = f.cust_id
        WHERE f.status = 'Completed'
        GROUP BY c.cust_id,c.customer_name,c.city)
        SELECT cust_id,customer_name,city,total_spent,ranks
        FROM total_spent
        WHERE ranks <= 3
        ORDER BY ranks
        """).df()

    category_health = db.sql("""
    SELECT p.category,COUNT(DISTINCT f.order_id) AS Total_orders,SUM(CASE WHEN f.status = 'Completed' THEN 1 ELSE 0 END) AS Completed,SUM(CASE WHEN f.status IN ('Returned','Cancelled') THEN 1 ELSE 0 END) AS Not_completed
    FROM  'RealPulse_Lakehouse/warehouse/fact_orders.parquet' f
    INNER JOIN 'RealPulse_Lakehouse/warehouse/dim_products.parquet' p
        ON f.prod_id = p.prod_id
    GROUP BY p.category
    ORDER BY p.category """).df()
 
    return {"city_category_rev": city_category_rev, 
            "monthly_trend": monthly_trend, 
            "top_customers": top_customers,
            "category_health": category_health}
    
    

if __name__ =='__main__':
    for name, dataframe in run_analytics().items():
        print(f"\n{name}:")
        print(dataframe.to_string(index=False))
