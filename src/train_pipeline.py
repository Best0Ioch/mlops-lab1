import pandas as pd
import mlflow
import mlflow.sklearn
import pickle

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from pipeline import create_pipeline


def load_data():
    df = pd.read_csv("data/raw/bank.csv", sep=';')
    df['y'] = df['y'].map({'yes': 1, 'no': 0})
    df = pd.get_dummies(df)

    X = df.drop('y', axis=1)
    y = df['y']

    return train_test_split(X, y, test_size=0.2, random_state=42)


def train_pipeline():
    X_train, X_test, y_train, y_test = load_data()

    pipeline = create_pipeline()

    mlflow.set_experiment("pipeline")

    with mlflow.start_run():
        pipeline.fit(X_train, y_train)

        acc = accuracy_score(y_test, pipeline.predict(X_test))
        mlflow.log_metric("accuracy", acc)

        mlflow.sklearn.log_model(pipeline, "pipeline")

        with open("models/pipeline.pkl", "wb") as f:
            pickle.dump(pipeline, f)


if __name__ == "__main__":
    train_pipeline()