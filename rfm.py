import pandas as pd
from datetime import datetime

def compute_rfm(path):
    df = pd.read_csv(path, parse_dates=["order_date"])
    snapshot_date = df["order_date"].max() + pd.Timedelta(days=1)

    rfm = df.groupby("customer_id").agg(
        recency=("order_date", lambda x: (snapshot_date - x.max()).days),
        frequency=("order_date", "count"),
        monetary=("amount", "sum")
    ).reset_index()

    rfm["r_score"] = pd.qcut(rfm["recency"], 5, labels=[5, 4, 3, 2, 1])
    rfm["f_score"] = pd.qcut(rfm["frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
    rfm["m_score"] = pd.qcut(rfm["monetary"], 5, labels=[1, 2, 3, 4, 5])

    rfm["rfm_score"] = (
        rfm["r_score"].astype(int) +
        rfm["f_score"].astype(int) +
        rfm["m_score"].astype(int)
    )

    def segment(row):
        r = row["r_score"]
        f = row["f_score"]
        m = row["m_score"]
        score = row["rfm_score"]

        if r >= 4 and f >= 4 and m >= 4:
            return "Champions"
        elif r >= 3 and f >= 3:
            return "Loyal Customers"
        elif r >= 4 and f <= 2:
            return "New Customers"
        elif r >= 3 and f <= 2 and m <= 2:
            return "Potential Loyalists"
        elif r <= 2 and f >= 3:
            return "At Risk"
        elif r <= 2 and f <= 2 and m >= 3:
            return "Can't Lose Them"
        elif r == 1 and f == 1:
            return "Lost"
        else:
            return "Needs Attention"

    rfm["segment"] = rfm.apply(segment, axis=1)
    return rfm

if __name__ == "__main__":
    rfm = compute_rfm("orders.csv")
    print(rfm["segment"].value_counts())
    rfm.to_csv("rfm.csv", index=False)
    print("Saved: rfm.csv")