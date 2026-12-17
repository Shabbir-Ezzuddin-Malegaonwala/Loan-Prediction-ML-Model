"""Trains the model and saves it to model.joblib. Run: python train.py"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier, VotingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from fields import CHOICES, COLUMNS, NUMBERS

HERE = Path(__file__).parent
METRICS = {"accuracy": "accuracy", "balanced accuracy": "balanced_accuracy"}


def load_data():
    data = pd.read_csv(HERE / "data" / "loans.csv", encoding="utf-8-sig")
    data["Credit_History"] = data["Credit_History"].map({1.0: "1", 0.0: "0"})
    return data[COLUMNS], (data["Loan_Status"] == "Y").astype(int)


def build_model():
    prepare = ColumnTransformer([
        ("numbers", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMBERS),
        ("choices", make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")), CHOICES),
    ])
    estimator = VotingClassifier(
        [
            ("logistic", LogisticRegression(max_iter=1000)),
            ("forest", RandomForestClassifier(n_estimators=200, min_samples_leaf=5, random_state=42)),
            ("boosting", GradientBoostingClassifier(n_estimators=60, max_depth=2, random_state=42)),
        ],
        voting="soft",
    )
    return Pipeline([("prepare", prepare), ("model", estimator)])


def main():
    x, y = load_data()
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_validate(build_model(), x, y, cv=folds, scoring=METRICS)
    for name in METRICS:
        print(f"{name}: {abs(scores[f'test_{name}'].mean()):.3f}")
    joblib.dump(build_model().fit(x, y), HERE / "model.joblib", compress=3)


if __name__ == "__main__":
    main()
