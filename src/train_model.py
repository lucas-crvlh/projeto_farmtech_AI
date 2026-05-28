from __future__ import annotations

import json
import pickle
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from model_utils import FEATURES, load_sensor_data, project_root


def train_models() -> tuple[dict, pd.DataFrame]:
    df = load_sensor_data()
    X = df[FEATURES]
    y = df["irrigation_bin"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    candidates = {
        "Logistic Regression": Pipeline(
            [
                ("scaler", StandardScaler()),
                ("model", LogisticRegression(max_iter=1000, random_state=42)),
            ]
        ),
        "Decision Tree": DecisionTreeClassifier(max_depth=5, random_state=42),
        "Random Forest": RandomForestClassifier(
            n_estimators=200,
            max_depth=6,
            min_samples_leaf=1,
            random_state=42,
            class_weight="balanced",
        ),
    }

    results = []
    packages = {}

    for name, model in candidates.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        results.append(
            {
                "model": name,
                "accuracy": accuracy_score(y_test, y_pred),
                "f1_macro": f1_score(y_test, y_pred, average="macro"),
            }
        )
        packages[name] = {
            "name": name,
            "model": model,
            "features": FEATURES,
            "target": "irrigation_bin",
            "classification_report": classification_report(
                y_test,
                y_pred,
                target_names=["OFF", "ON"],
                output_dict=True,
                zero_division=0,
            ),
            "confusion_matrix": confusion_matrix(y_test, y_pred).tolist(),
        }

    ranking = pd.DataFrame(results).sort_values("f1_macro", ascending=False)
    best_name = ranking.iloc[0]["model"]
    best_package = packages[best_name]
    best_package["ranking"] = ranking.to_dict(orient="records")
    best_package["dataset_rows"] = len(df)
    best_package["target_distribution"] = df["irrigation"].value_counts().to_dict()
    return best_package, ranking


def main() -> None:
    root = project_root()
    models_dir = root / "models"
    docs_dir = root / "docs"
    models_dir.mkdir(exist_ok=True)
    docs_dir.mkdir(exist_ok=True)

    package, ranking = train_models()
    with open(models_dir / "irrigation_model.pkl", "wb") as f:
        pickle.dump(package, f)
    ranking.to_csv(docs_dir / "metricas_modelos.csv", index=False)

    with open(docs_dir / "modelo_metricas.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                "best_model": package["name"],
                "ranking": package["ranking"],
                "confusion_matrix": package["confusion_matrix"],
                "classification_report": package["classification_report"],
                "dataset_rows": package["dataset_rows"],
                "target_distribution": package["target_distribution"],
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    print("Treinamento concluido.")
    print(f"Melhor modelo: {package['name']}")
    print(ranking.to_string(index=False))


if __name__ == "__main__":
    main()
