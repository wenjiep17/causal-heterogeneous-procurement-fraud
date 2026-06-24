
from sklearn.ensemble import IsolationForest

def rule_score(df):
    return (df["amount"] > df["amount"].mean()*1.8).astype(int)

def iso_score(df):
    model = IsolationForest(contamination=0.1, random_state=42)
    return (model.fit_predict(df[["amount"]]) == -1).astype(int)
