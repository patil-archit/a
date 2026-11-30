from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pandas as pd

TITANIC_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
FEATURE_COLUMNS = ["pclass", "sex", "age", "sibsp", "parch", "fare", "embarked"]
NUMERIC_FEATURES = ["pclass", "age", "sibsp", "parch", "fare"]
CATEGORICAL_FEATURES = ["sex", "embarked"]


def load_titanic_data() -> tuple[pd.DataFrame, pd.Series]:
    """Load titanic.csv beside this file, or download the public dataset."""
    csv_path = Path(__file__).with_name("titanic.csv")
    if csv_path.is_file():
        data = pd.read_csv(csv_path)
    else:
        with urlopen(TITANIC_URL, timeout=30) as response:
            data = pd.read_csv(response)
    data.columns = data.columns.str.strip().str.lower()

    required_columns = set(FEATURE_COLUMNS + ["survived"])
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        raise ValueError(
            "Titanic data is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )

    data = data.dropna(subset=["survived"])
    features = data[FEATURE_COLUMNS].copy()
    target = data["survived"].astype(int)
    return features, target


def prepare_features(
    X_train: pd.DataFrame, X_test: pd.DataFrame
) -> tuple[np.ndarray, np.ndarray]:
    train = X_train.reset_index(drop=True).copy()
    test = X_test.reset_index(drop=True).copy()

    for column in NUMERIC_FEATURES:
        median = train[column].median()
        train[column] = train[column].fillna(median)
        test[column] = test[column].fillna(median)

    for column in CATEGORICAL_FEATURES:
        modes = train[column].mode(dropna=True)
        fill_value = modes.iloc[0] if not modes.empty else "Unknown"
        train[column] = train[column].fillna(fill_value)
        test[column] = test[column].fillna(fill_value)

    combined = pd.concat([train, test], ignore_index=True)
    encoded = pd.get_dummies(
        combined, columns=CATEGORICAL_FEATURES, dtype=float
    ).to_numpy(dtype=float)
    train_values = encoded[: len(train)]
    test_values = encoded[len(train) :]

    means = train_values.mean(axis=0)
    scales = train_values.std(axis=0)
    scales[scales == 0] = 1
    return (train_values - means) / scales, (test_values - means) / scales
