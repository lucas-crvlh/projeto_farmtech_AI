from __future__ import annotations

from pathlib import Path
import pickle
from typing import Dict, Tuple

import pandas as pd


FEATURES = ["humidity", "temperature", "ph", "n", "p", "k"]
TARGET = "irrigation"


def project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_sensor_data(path: str | Path | None = None) -> pd.DataFrame:
    csv_path = Path(path) if path else project_root() / "data" / "dados_sensores.csv"
    df = pd.read_csv(csv_path)
    df.columns = [col.strip().lower() for col in df.columns]

    required = set(FEATURES + [TARGET])
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Colunas ausentes no dataset: {sorted(missing)}")

    df[TARGET] = df[TARGET].str.upper().str.strip()
    df["irrigation_bin"] = (df[TARGET] == "ON").astype(int)
    df["timestamp"] = pd.date_range("2026-05-01 06:00:00", periods=len(df), freq="2h")
    return df


def classify_rule(row: Dict[str, float]) -> Tuple[str, list[str]]:
    reasons = []
    dry_soil = row["humidity"] < 40
    ph_ok = 5.8 <= row["ph"] <= 7.2
    npk_ok = int(row["n"]) == 1 and int(row["p"]) == 1 and int(row["k"]) == 1

    if dry_soil:
        reasons.append("solo seco")
    else:
        reasons.append("umidade suficiente")

    if ph_ok:
        reasons.append("pH adequado")
    else:
        reasons.append("pH fora da faixa ideal")

    if npk_ok:
        reasons.append("NPK adequado")
    else:
        reasons.append("algum nutriente NPK inadequado")

    return ("ON" if dry_soil and ph_ok and npk_ok else "OFF"), reasons


def load_model(path: str | Path | None = None) -> dict:
    model_path = Path(path) if path else project_root() / "models" / "irrigation_model.pkl"
    if not model_path.exists():
        raise FileNotFoundError(
            "Modelo nao encontrado. Execute primeiro: python src/train_model.py"
        )
    with open(model_path, "rb") as f:
        return pickle.load(f)


def predict_irrigation(model_package: dict, values: Dict[str, float]) -> dict:
    model = model_package["model"]
    X = pd.DataFrame([{feature: values[feature] for feature in FEATURES}])
    probability_on = float(model.predict_proba(X)[0][1])
    prediction = "ON" if probability_on >= 0.5 else "OFF"
    rule_prediction, reasons = classify_rule(values)

    return {
        "prediction": prediction,
        "probability_on": probability_on,
        "rule_prediction": rule_prediction,
        "reasons": reasons,
    }
