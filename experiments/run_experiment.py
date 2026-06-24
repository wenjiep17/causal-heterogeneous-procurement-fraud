
from src.data_generator import generate_data
from src.baseline import rule_score, iso_score
from src.model import train
from src.causal_model import compute_uplift
from src.evaluation import eval

df = generate_data()

y = df["label"]

r1 = rule_score(df)
r2 = iso_score(df)
r3 = train(df)

df2 = compute_uplift(df)
r4 = (df2["causal_risk"] > df2["causal_risk"].mean()).astype(int)

print("Rule:", eval(y,r1))
print("Isolation:", eval(y,r2))
print("ML:", eval(y,r3))
print("Causal:", eval(y,r4))
