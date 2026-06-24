
from sklearn.ensemble import RandomForestClassifier

def train(df):
    X = df[["amount","treatment"]]
    y = df["label"]

    model = RandomForestClassifier(n_estimators=80, random_state=42)
    model.fit(X,y)

    return model.predict(X)
