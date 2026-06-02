from __future__ import annotations

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "dados_sensores.csv"
OUTPUT_PATH = ROOT / "sql" / "inserts_demo.sql"


def sql_str(value: str) -> str:
    return str(value).replace("'", "''")


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    start = pd.Timestamp("2026-05-01 06:00:00")

    lines = []
    lines.append("-- Inserts de demonstração gerados a partir de data/dados_sensores.csv")
    lines.append("-- Fluxo representado: sensores simulados/Wokwi -> banco Oracle -> ML -> dashboard Streamlit")
    lines.append("")

    lines.append(
        "INSERT INTO cultura (id_cultura, nome, ph_min, ph_max, umidade_min) "
        "VALUES (1, 'Tomate', 5.8, 7.2, 30.00);"
    )

    lines.append(
        "INSERT INTO talhao (id_talhao, nome, area_m2, localizacao, id_cultura) "
        "VALUES (1, 'Talhao A', 5000.00, 'Wokwi Simulado', 1);"
    )

    sensors = [
        (1, "umidade", "Sensor virtual de umidade do solo"),
        (2, "temperatura", "Sensor virtual de temperatura"),
        (3, "ph", "Sensor virtual de pH"),
        (4, "npk", "Indicadores virtuais de nutrientes NPK"),
    ]

    for id_sensor, tipo, descricao in sensors:
        lines.append(
            "INSERT INTO sensor (id_sensor, tipo_sensor, descricao, id_talhao) "
            f"VALUES ({id_sensor}, '{tipo}', '{descricao}', 1);"
        )

    lines.append("")

    for idx, row in df.iterrows():
        id_leitura = idx + 1
        ts = start + pd.Timedelta(hours=2 * idx)
        timestamp_literal = ts.strftime("%Y-%m-%d %H:%M:%S")

        lines.append(
            "INSERT INTO leitura_sensor "
            "(id_leitura, id_talhao, data_hora, humidity, temperature, ph, n, p, k) "
            f"VALUES ({id_leitura}, 1, TIMESTAMP '{timestamp_literal}', "
            f"{float(row['humidity']):.2f}, {float(row['temperature']):.2f}, {float(row['ph']):.2f}, "
            f"{int(row['n'])}, {int(row['p'])}, {int(row['k'])});"
        )

        status = sql_str(row["irrigation"])
        lines.append(
            "INSERT INTO irrigacao "
            "(id_irrigacao, id_leitura, status_irrigacao, origem_decisao) "
            f"VALUES ({id_leitura}, {id_leitura}, '{status}', 'ESP32_SIMULADO');"
        )

    lines.append("")
    lines.append("COMMIT;")
    lines.append("")

    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Gerado {OUTPUT_PATH} com {len(df)} leituras e {len(df)} registros de irrigação.")


if __name__ == "__main__":
    main()
