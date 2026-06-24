
from sklearn.metrics import precision_score, recall_score, f1_score

def eval(y,yhat):
    return {
        "precision": precision_score(y,yhat),
        "recall": recall_score(y,yhat),
        "f1": f1_score(y,yhat)
    }
