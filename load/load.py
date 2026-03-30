import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from transform.transform import run_transform

load_dotenv()

def get_engine():
    host     = os.getenv("DB_HOST", "localhost")
    port     = os.getenv("DB_PORT", "5432")
    db       = os.getenv("DB_NAME", "ecommerce_db")
    user     = os.getenv("DB_USER", "postgres")
    password = os.getenv("DB_PASSWORD", "admin123")
    return create_engine(
        f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}",
        isolation_level="AUTOCOMMIT"
    )

def run_load():
    print("=== LOAD PHASE ===")

    df     = run_transform()
    engine = get_engine()

    with engine.connect() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS ecommerce"))
        conn.execute(text("DROP TABLE IF EXISTS ecommerce.orders_fact CASCADE"))

    df.to_sql(
        name="orders_fact",
        schema="ecommerce",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=1000
    )

    print(f"Loaded {len(df):,} rows into ecommerce.orders_fact")

    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM ecommerce.orders_fact"))
        count  = result.scalar()
        print(f"Verified row count in DB: {count:,}")

if __name__ == "__main__":
    run_load()
    print("\nLoad complete!")