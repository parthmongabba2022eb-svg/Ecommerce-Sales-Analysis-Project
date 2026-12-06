from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(ROOT / "ecommerce_orders.csv", parse_dates=["order_date"])

# Basic data quality checks
print("Rows:", len(df))
print("Duplicate order IDs:", df["order_id"].duplicated().sum())
print("Missing values:\n", df.isna().sum())
df = df.drop_duplicates(subset="order_id").copy()
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# Core KPIs
total_sales = df["net_sales"].sum()
orders = df["order_id"].nunique()
kpis = pd.DataFrame({
    "metric": ["Net sales", "Orders", "Average order value", "Units sold",
               "Return rate", "Cancellation rate"],
    "value": [total_sales, orders, total_sales / orders, df["quantity"].sum(),
              (df["order_status"] == "Returned").mean(),
              (df["order_status"] == "Cancelled").mean()]
})
kpis.to_csv(OUT / "kpi_summary.csv", index=False)

# Business summaries
category = df.groupby("category", as_index=False)["net_sales"].sum().sort_values("net_sales", ascending=False)
city = df.groupby("city", as_index=False)["net_sales"].sum().sort_values("net_sales", ascending=False)
channel = df.groupby("sales_channel", as_index=False)["net_sales"].sum().sort_values("net_sales", ascending=False)
monthly = df.groupby("month", as_index=False)["net_sales"].sum().sort_values("month")
for name, table in [("sales_by_category", category), ("sales_by_city", city),
                    ("sales_by_channel", channel), ("monthly_sales", monthly)]:
    table.to_csv(OUT / f"{name}.csv", index=False)

# Charts
for table, x, y, filename, title in [
    (category, "category", "net_sales", "sales_by_category.png", "Net Sales by Category"),
    (city, "city", "net_sales", "sales_by_city.png", "Net Sales by City"),
    (monthly, "month", "net_sales", "monthly_sales.png", "Monthly Net Sales")
]:
    plt.figure(figsize=(10, 5))
    plt.bar(table[x], table[y])
    plt.title(title)
    plt.ylabel("Net sales")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=150)
    plt.close()

print("\nKPI SUMMARY")
print(kpis.to_string(index=False))
print("\nTop category:", category.iloc[0]["category"])
print("Top city:", city.iloc[0]["city"])
print("Top channel:", channel.iloc[0]["sales_channel"])
print(f"\nFiles saved to: {OUT}")
