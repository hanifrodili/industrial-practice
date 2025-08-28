import time
import random #generates random numbers and picks items (to simulate real factory randomness).
import pandas as pd #handles data in tables (rows/columns like Excel).
from sqlalchemy import create_engine #connects Python to databases (here: SQLite file).
from datetime import datetime

engine = create_engine(
    "sqlite:///production.db",
    connect_args={"check_same_thread": False}
)

def safe_insert(df, retries=5):
    for i in range(retries):
        try:
            df.to_sql("production_log", engine, if_exists="append", index=False)
            return
        except Exception as e:
            print(f"DB locked, retrying... ({i+1}/{retries})")
            time.sleep(1)

def log_production_data():
    while True:
        lot_id = f"LOT-{random.randint(1000, 9999)}"
        products = ["ChipA", "ChipB", "ChipC"]
        operators = ["Alice", "Bob", "Charlie", "Siti"]
        operator = random.choice(operators)
        product = random.choice(products)
        yield_rate = round(random.uniform(85, 99), 2)  # in %
        quantity = random.randint(200, 500)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        df = pd.DataFrame([{
            "lot_id": lot_id,
            "operator": operator,
            "product": product,
            "quantity": quantity,
            "yield_rate": yield_rate,
            "timestamp": timestamp
        }])

        # df.to_sql("production_log", engine, if_exists="append", index=False)
        safe_insert(df)
        print(f"[{timestamp}] Logged: {lot_id}, {product}, qty={quantity}, op={operator}, yield={yield_rate}%")

        time.sleep(5)  # wait for 5 seconds before logging next entry

if __name__ == "__main__":
    print("Starting continuous production logger... Press CTRL+C to stop.")
    try:
        log_production_data()
    except KeyboardInterrupt:
        print("\nProduction logger stopped manually.")
