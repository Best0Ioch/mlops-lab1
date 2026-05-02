import pandas as pd
import mlflow
import mlflow.sklearn

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier


def load_data():
    df = pd.read_csv("data/raw/bank.csv", sep=';')

    df['y'] = df['y'].map({'yes': 1, 'no': 0})
    df = pd.get_dummies(df)

    X = df.drop('y', axis=1)
    y = df['y']

    return train_test_split(X, y, test_size=0.2, random_state=42)


def run_experiment(model, params, model_name):

    X_train, X_test, y_train, y_test = load_data()

    mlflow.set_experiment("bank-marketing")

    with mlflow.start_run():

        model.set_params(**params)
        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)

        mlflow.log_params(params)
        mlflow.log_metric("accuracy", acc)
        mlflow.set_tag("model", model_name)

        mlflow.sklearn.log_model(model, model_name)

        print(model_name, params, acc)


if __name__ == "__main__":

    #  XGBOOST (3 експерименти)
    run_experiment(XGBClassifier(eval_metric='logloss'),
                   {"n_estimators": 100, "max_depth": 5},
                   "xgboost")

    run_experiment(XGBClassifier(eval_metric='logloss'),
                   {"n_estimators": 200, "max_depth": 5},
                   "xgboost")

    run_experiment(XGBClassifier(eval_metric='logloss'),
                   {"n_estimators": 100, "max_depth": 10},
                   "xgboost")

    #  Logistic Regression (2)
    run_experiment(LogisticRegression(max_iter=1000),
                   {"C": 1.0},
                   "logreg")

    run_experiment(LogisticRegression(max_iter=1000),
                   {"C": 0.5},
                   "logreg")

    #  Random Forest (2)
    run_experiment(RandomForestClassifier(),
                   {"n_estimators": 100},
                   "rf")

    run_experiment(RandomForestClassifier(),
                   {"n_estimators": 200},
                   "rf")