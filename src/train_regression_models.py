from __future__ import annotations

import json
import pickle

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.multioutput import MultiOutputRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

from model_utils import FEATURES, project_root
from regression_utils import REGRESSION_TARGETS, build_regression_dataset


def evaluate_regression(y_true, y_pred) -> dict:
    metrics = {}
    for idx, target in enumerate(REGRESSION_TARGETS):
        mae = mean_absolute_error(y_true.iloc[:, idx], y_pred[:, idx])
        mse = mean_squared_error(y_true.iloc[:, idx], y_pred[:, idx])
        rmse = mse ** 0.5
        r2 = r2_score(y_true.iloc[:, idx], y_pred[:, idx])
        metrics[target] = {
            "MAE": mae,
            "MSE": mse,
            "RMSE": rmse,
            "R2": r2,
        }
    metrics["media_R2"] = sum(m["R2"] for m in metrics.values()) / len(REGRESSION_TARGETS)
    return metrics


def train() -> tuple[dict, pd.DataFrame]:
    df = build_regression_dataset()
    X = df[FEATURES]
    y = df[REGRESSION_TARGETS]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
    )

    candidates = {
        "Linear Regression": Pipeline(
            [
                ("scaler", StandardScaler()),
                ("model", LinearRegression()),
            ]
        ),
        "Decision Tree Regressor": DecisionTreeRegressor(max_depth=6, random_state=42),
        "Random Forest Regressor": RandomForestRegressor(
            n_estimators=250,
            max_depth=8,
            min_samples_leaf=2,
            random_state=42,
        ),
    }

    rows = []
    packages = {}

    for name, estimator in candidates.items():
        model = MultiOutputRegressor(estimator)
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        metrics = evaluate_regression(y_test, pred)
        rows.append(
            {
                "model": name,
                "mean_R2": metrics["media_R2"],
                "mean_RMSE": sum(m["RMSE"] for k, m in metrics.items() if k != "media_R2")
                / len(REGRESSION_TARGETS),
            }
        )
        packages[name] = {
            "name": name,
            "model": model,
            "features": FEATURES,
            "targets": REGRESSION_TARGETS,
            "metrics": metrics,
            "dataset_rows": len(df),
        }

    ranking = pd.DataFrame(rows).sort_values("mean_R2", ascending=False).reset_index(drop=True)
    best_name = ranking.iloc[0]["model"]
    package = packages[best_name]
    package["ranking"] = ranking.to_dict(orient="records")
    return package, ranking


def main() -> None:
    root = project_root()
    models_dir = root / "models"
    docs_dir = root / "docs"
    models_dir.mkdir(exist_ok=True)
    docs_dir.mkdir(exist_ok=True)

    package, ranking = train()

    with open(models_dir / "regression_models.pkl", "wb") as f:
        pickle.dump(package, f)

    ranking.to_csv(docs_dir / "metricas_regressao.csv", index=False)
    with open(docs_dir / "regressao_metricas.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                "best_model": package["name"],
                "ranking": package["ranking"],
                "metrics": package["metrics"],
                "dataset_rows": package["dataset_rows"],
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    print("Treinamento de regressao concluido.")
    print(f"Melhor modelo: {package['name']}")
    print(ranking.to_string(index=False))


if __name__ == "__main__":
    main()
