import pandas as pd

def clean_orders(raw_df):
    with open(raw_df) as f:
        df = pd.read_csv(f)
    clean_df = df.drop_duplicates()
    bad_mask = (df["price"] <= 0) | (df["qty"] <= 0) | (df["city"].isna())
    bad_df = df[bad_mask]
    clean_df = df[~bad_mask].copy()
    clean_df["city"]= clean_df["city"].str.strip().str.title()
    clean_df["status"]= clean_df["status"].str.strip().str.title()
    clean_df = clean_df.drop_duplicates(subset=["order_id"])
    clean_df["revenue"] = clean_df["qty"] * clean_df["price"]
    #IQR outline Flagging
    Q1 = clean_df["revenue"].quantile(0.25)
    Q3 = clean_df["revenue"].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    clean_df["is_outlier"] = clean_df["revenue"].apply(lambda x: True if x < lower or x > upper else False)
    bad_df.to_json("RealPulse_Lakehouse/data/quarantine_orders.json", orient="records", indent=2)
    return clean_df

if __name__ == '__main__':
    print(clean_orders("RealPulse_Lakehouse/data/raw_orders.csv"))


















