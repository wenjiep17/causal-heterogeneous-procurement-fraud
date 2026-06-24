
import numpy as np
import pandas as pd

def generate_data(n=1200):
    np.random.seed(42)

    vendors = [f"V{i}" for i in range(25)]
    agencies = [f"A{i}" for i in range(5)]
    contracts = [f"C{i}" for i in range(40)]

    rows = []

    fraud_vendors = set(np.random.choice(vendors, 5, replace=False))

    for i in range(n):
        v = np.random.choice(vendors)
        a = np.random.choice(agencies)
        c = np.random.choice(contracts)

        base = np.random.gamma(2, 120)

        treatment = 1 if (a in ["A1","A2"] and c in ["C1","C2","C3"]) else 0

        if v in fraud_vendors:
            amount = base * np.random.uniform(2.5, 4.5)
            label = 1
        else:
            amount = base
            label = 0

        rows.append([v,a,c,amount,treatment,label])

    return pd.DataFrame(rows, columns=["vendor","agency","contract","amount","treatment","label"])
