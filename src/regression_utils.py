from __future__ import annotations

from pathlib import Path
import pickle
from typing import Dict

import pandas as pd

try:
    from .model_utils import FEATURES, classify_rule, load_sensor_data, project_root
except ImportError:
    from model_utils import FEATURES, classify_rule, load_sensor_data, project_root


REGRESSION_TARGETS = [
    "humidity_next",
    "ph_next",
    "yield_expected_t_ha",
    "irrigation_volume_l_ha",
    "fertilizer_need_kg_ha",
]


def build_regression_dataset() -> pd.DataFrame:
    df = load_sensor_data().copy()

    ph_balance = (1 - (df["ph"] - 6.5).abs() / 6.5).clip(lower=0)
    humidity_balance = (1 - (df["humidity"] - 45).abs() / 45).clip(lower=0)
    npk_score = (df["n"] + df["p"] + df["k"]) / 3
    irrigation_bonus = (df["irrigation"] == "ON").astype(int) * 4

    # Targets simulados para regressao academica. Em campo, estes valores
    # viriam de sensores historicos, produtividade real e manejo agronomico.
    df["humidity_next"] = df["humidity"].shift(-1)
    df["ph_next"] = df["ph"].shift(-1)
    df["yield_expected_t_ha"] = (
        42
        + 22 * humidity_balance
        + 18 * ph_balance
        + 14 * npk_score
        + irrigation_bonus
        - 0.35 * (df["temperature"] - 24).abs()
    ).round(2)
    df["irrigation_volume_l_ha"] = (
        (40 - df["humidity"]).clip(lower=0) * 120
    ).round(2)
    df["fertilizer_need_kg_ha"] = (
        (3 - (df["n"] + df["p"] + df["k"])) * 35
        + (df["ph"] - 6.5).abs() * 8
    ).round(2)

    return df.dropna(subset=["humidity_next", "ph_next"]).reset_index(drop=True)


def load_regression_model(path: str | Path | None = None) -> dict:
    model_path = Path(path) if path else project_root() / "models" / "regression_models.pkl"
    if not model_path.exists():
        raise FileNotFoundError(
            "Modelos de regressao nao encontrados. Execute: python src/train_regression_models.py"
        )
    with open(model_path, "rb") as f:
        return pickle.load(f)


def recommend_actions(predictions: Dict[str, float], current_values: Dict[str, float]) -> list[str]:
    actions = []
    rule_status, reasons = classify_rule(current_values)

    if predictions["humidity_next"] < 40 or predictions["irrigation_volume_l_ha"] > 0:
        actions.append(
            f"Irrigar aproximadamente {predictions['irrigation_volume_l_ha']:.0f} L/ha para recuperar a umidade do solo."
        )
    else:
        actions.append("Manter irrigacao desligada e continuar monitorando a umidade.")

    if predictions["ph_next"] < 5.8:
        actions.append("Avaliar correcao de acidez do solo, pois o pH previsto esta abaixo da faixa ideal.")
    elif predictions["ph_next"] > 7.2:
        actions.append("Avaliar manejo para reduzir alcalinidade, pois o pH previsto esta acima da faixa ideal.")
    else:
        actions.append("pH previsto dentro da faixa adequada para tomate.")

    if predictions["fertilizer_need_kg_ha"] > 20:
        actions.append(
            f"Planejar fertilizacao complementar estimada em {predictions['fertilizer_need_kg_ha']:.0f} kg/ha."
        )
    else:
        actions.append("Nutrientes em condicao adequada; fertilizacao emergencial nao indicada.")

    actions.append(f"Regra original ESP32 para a leitura atual: {rule_status} ({', '.join(reasons)}).")
    return actions
