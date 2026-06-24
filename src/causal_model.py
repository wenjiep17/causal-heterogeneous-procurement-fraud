
import pandas as pd

def compute_uplift(df):
    treated = df[df["treatment"]==1]["amount"].mean()
    control = df[df["treatment"]==0]["amount"].mean()

    uplift = treated - control

    df = df.copy()
    df["causal_risk"] = df["amount"] * (1 + df["treatment"] * 0.3)
    return df
