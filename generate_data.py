import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)

def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

rows = []
customer_ids = [fake.uuid4()[:8] for _ in range(500)]

for _ in range(5000):
    rows.append({
        "customer_id": random.choice(customer_ids),
        "order_date": random_date(datetime(2023, 1, 1), datetime(2025, 1, 1)),
        "amount": round(random.uniform(10, 500), 2)
    })

df = pd.DataFrame(rows)
df.to_csv("orders.csv", index=False)
print(f"Generated {len(df)} orders for {df['customer_id'].nunique()} customers")