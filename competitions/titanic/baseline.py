"""Evaluate a Titanic baseline and generate a Kaggle submission."""

from argparse import ArgumentParser
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

PROJECT_ROOT = Path(__file__).resolve().parents[2]
NUMERIC_FEATURES = ["Age", "SibSp", "Parch", "Fare"]
CATEGORICAL_FEATURES = ["Pclass", "Sex", "Embarked"]


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=PROJECT_ROOT / "data/titanic")
    parser.add_argument(
        "--output", type=Path, default=PROJECT_ROOT / "submissions/titanic/baseline.csv"
    )
    args = parser.parse_args()

    try:
        train = pd.read_csv(args.data_dir / "train.csv")
        test = pd.read_csv(args.data_dir / "test.csv")
    except FileNotFoundError as error:
        parser.error(f"Missing {error.filename}. Download the Titanic data as shown in README.md.")

    # Apply the same preprocessing to validation and test rows using training data only.
    preprocessing = ColumnTransformer(
        [
            (
                "numeric",
                make_pipeline(SimpleImputer(strategy="median"), StandardScaler()),
                NUMERIC_FEATURES,
            ),
            (
                "categorical",
                make_pipeline(
                    SimpleImputer(strategy="most_frequent"),
                    OneHotEncoder(handle_unknown="ignore"),
                ),
                CATEGORICAL_FEATURES,
            ),
        ]
    )
    model = make_pipeline(preprocessing, LogisticRegression(max_iter=1000))

    features = train[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    target = train["Survived"]
    train_features, valid_features, train_target, valid_target = train_test_split(
        features, target, test_size=0.2, random_state=42, stratify=target
    )
    model.fit(train_features, train_target)
    print(f"Validation accuracy: {model.score(valid_features, valid_target):.3f}")

    model.fit(features, target)
    submission = pd.DataFrame(
        {"PassengerId": test["PassengerId"], "Survived": model.predict(test)}
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    submission.to_csv(args.output, index=False)
    print(f"Wrote {len(submission)} predictions to {args.output}")


if __name__ == "__main__":
    main()
