import matplotlib.pyplot as plt
import seaborn as sb
from pathlib import Path

def generate_reports(results,clean_df,reports_dir="RealPulse_Lakehouse/reports"):
    Path(reports_dir).mkdir(parents=True, exist_ok=True)
    fig,axes = plt.subplots(2,2,figsize=(14,10))
    sb.barplot(data=results["city_category_rev"],x="city",y="total_rev",hue="category",ax=axes[0,0])
    sb.lineplot(data=results["monthly_trend"],x="order_date",y="total_rev",marker="o",ax=axes[0,1])
    mon_trend = sb.barplot(data=results["category_health"],x="category",y="Completed",ax=axes[1,0])
    for c in mon_trend.containers:
        mon_trend.bar_label(c,fmt="%.0f")
    sb.barplot(data=results["top_customers"],x="customer_name",y="total_spent",hue="city",ax=axes[1,1])
    fig.suptitle("ORGANIZED REPORTS OF ORDERS")
    axes[0,0].set_title("REVENUE BY CITY")
    axes[0,1].set_title("REVENUE BY MONTH")
    axes[1,0].set_title("COMPLETED ORDERS BY CATEGORY")
    axes[1,1].set_title("REVENUE BY TOP CUSTOMERS")
    plt.savefig(f"{reports_dir}/executive_dashboard.png")
    plt.close()
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    sample = clean_df.sample(min(3000, len(clean_df)), random_state=42)
    sb.histplot(data=sample, x="revenue", kde=True, ax=axes[0])
    axes[0].set_title("Order Revenue Distribution")
    sb.boxplot(data=sample, x="category", y="revenue", ax=axes[1])
    axes[1].set_title("Revenue Outliers by Category")
    plt.tight_layout()
    plt.savefig(f"{reports_dir}/revenue_distribution.png", bbox_inches="tight")
    plt.close()












