import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')

def run_extract():
    print("=== EXTRACT PHASE ===")

    orders      = pd.read_csv(f"{DATA_DIR}/olist_orders_dataset.csv")
    order_items = pd.read_csv(f"{DATA_DIR}/olist_order_items_dataset.csv")
    customers   = pd.read_csv(f"{DATA_DIR}/olist_customers_dataset.csv")
    payments    = pd.read_csv(f"{DATA_DIR}/olist_order_payments_dataset.csv")
    products    = pd.read_csv(f"{DATA_DIR}/olist_products_dataset.csv")

    print(f"Orders loaded:      {len(orders):,} rows")
    print(f"Order items loaded: {len(order_items):,} rows")
    print(f"Customers loaded:   {len(customers):,} rows")
    print(f"Payments loaded:    {len(payments):,} rows")
    print(f"Products loaded:    {len(products):,} rows")

    return {
        "orders": orders,
        "order_items": order_items,
        "customers": customers,
        "payments": payments,
        "products": products
    }

if __name__ == "__main__":
    data = run_extract()
    print("\nExtract complete!")
