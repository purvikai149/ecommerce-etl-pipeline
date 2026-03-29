import pandas as pd
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from extract.extract import run_extract

def run_transform():
    print("=== TRANSFORM PHASE ===")

    data        = run_extract()
    orders      = data["orders"]
    order_items = data["order_items"]
    customers   = data["customers"]
    payments    = data["payments"]

    # --- Parse dates ---
    date_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
    for col in date_cols:
        orders[col] = pd.to_datetime(orders[col], errors='coerce')

    # --- Filter only delivered orders ---
    orders = orders[orders["order_status"] == "delivered"].copy()
    print(f"Delivered orders: {len(orders):,}")

    # --- Derived columns ---
    orders["delivery_days"] = (
        orders["order_delivered_customer_date"] - orders["order_purchase_timestamp"]
    ).dt.days

    orders["is_late"] = (
        orders["order_delivered_customer_date"] > orders["order_estimated_delivery_date"]
    )

    orders["order_month"] = orders["order_purchase_timestamp"].dt.to_period("M").astype(str)
    orders["order_year"]  = orders["order_purchase_timestamp"].dt.year

    # --- Aggregate payments per order ---
    payment_agg = payments.groupby("order_id").agg(
        total_payment=("payment_value", "sum"),
        payment_installments=("payment_installments", "max"),
        payment_type=("payment_type", "first")
    ).reset_index()

    # --- Order items: count + freight per order ---
    items_agg = order_items.groupby("order_id").agg(
        item_count=("order_item_id", "count"),
        freight_value=("freight_value", "sum")
    ).reset_index()

    # --- Merge everything ---
    df = orders.merge(customers, on="customer_id", how="left")
    df = df.merge(payment_agg, on="order_id", how="left")
    df = df.merge(items_agg, on="order_id", how="left")

    # --- Drop rows missing critical fields ---
    df = df.dropna(subset=["delivery_days", "total_payment"])

    print(f"Final merged table: {len(df):,} rows, {len(df.columns)} columns")
    print(f"Late deliveries:    {df['is_late'].sum():,} ({df['is_late'].mean()*100:.1f}%)")

    return df

if __name__ == "__main__":
    df = run_transform()
    print("\nSample output:")
    print(df[["order_id", "order_month", "delivery_days", "is_late", "total_payment"]].head())
