from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier

def create_pipeline():
    return Pipeline([
        ('scaler', StandardScaler()),
        ('model', XGBClassifier(eval_metric='logloss'))
    ])