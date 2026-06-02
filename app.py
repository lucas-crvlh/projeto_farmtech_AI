from __future__ import annotations

import altair as alt
import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split

from src.model_utils import FEATURES, load_model, load_sensor_data, predict_irrigation
from src.regression_utils import (
    REGRESSION_TARGETS,
    build_regression_dataset,
    load_regression_model,
    recommend_actions,
)


st.set_page_config(
    page_title="FarmTech AI - Fase 4",
    page_icon="🌱",
    layout="wide",
)


@st.cache_data
def get_data() -> pd.DataFrame:
    return load_sensor_data()


@st.cache_resource
def get_model() -> dict:
    return load_model()


@st.cache_resource
def get_regression_model() -> dict:
    return load_regression_model()


@st.cache_data
def get_regression_data() -> pd.DataFrame:
    return build_regression_dataset()


df = get_data()
model_package = get_model()
regression_package = get_regression_model()
regression_df = get_regression_data()

st.title("FarmTech AI")
st.caption("Sistema inteligente de apoio à irrigação para cultivo de tomate")

total_readings = len(df)
on_count = int((df["irrigation"] == "ON").sum())
off_count = total_readings - on_count
avg_humidity = df["humidity"].mean()
avg_ph = df["ph"].mean()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Leituras", f"{total_readings}")
col2.metric("Irrigação ON", f"{on_count}")
col3.metric("Irrigação OFF", f"{off_count}")
col4.metric("Umidade média", f"{avg_humidity:.2f}%")

tab_overview, tab_regression, tab_model, tab_simulator, tab_data = st.tabs(
    ["Painel", "Regressão", "Classificação", "Simulador", "Dados"]
)

with tab_overview:
    left, right = st.columns((1.2, 1))

    with left:
        st.subheader("Série temporal simulada")
        metric = st.selectbox(
            "Variável",
            ["humidity", "temperature", "ph"],
            index=0,
        )
        line_chart = (
            alt.Chart(df)
            .mark_line(point=True)
            .encode(
                x=alt.X("timestamp:T", title="Data/hora simulada"),
                y=alt.Y(f"{metric}:Q", title=metric),
                color=alt.Color("irrigation:N", title="Irrigação"),
                tooltip=["timestamp:T", metric, "irrigation"],
            )
            .properties(height=360)
        )
        st.altair_chart(line_chart, use_container_width=True)

    with right:
        st.subheader("Distribuição da irrigação")
        pie_source = df["irrigation"].value_counts().reset_index()
        pie_source.columns = ["irrigation", "count"]
        bar_chart = (
            alt.Chart(pie_source)
            .mark_bar()
            .encode(
                x=alt.X("irrigation:N", title="Status"),
                y=alt.Y("count:Q", title="Leituras"),
                color=alt.Color("irrigation:N", legend=None),
                tooltip=["irrigation", "count"],
            )
            .properties(height=360)
        )
        st.altair_chart(bar_chart, use_container_width=True)

    st.subheader("Relação entre umidade e pH")
    scatter = (
        alt.Chart(df)
        .mark_circle(size=90, opacity=0.75)
        .encode(
            x=alt.X("humidity:Q", title="Umidade (%)"),
            y=alt.Y("ph:Q", title="pH"),
            color=alt.Color("irrigation:N", title="Irrigação"),
            tooltip=["humidity", "temperature", "ph", "n", "p", "k", "irrigation"],
        )
        .properties(height=360)
    )
    st.altair_chart(scatter, use_container_width=True)

with tab_model:
    st.subheader("Modelo de classificação auxiliar")
    st.write(
        "Este modelo auxiliar aprende a regra ON/OFF da irrigação das fases anteriores. "
        "A atividade da Fase 4, porém, é atendida principalmente pela aba Regressão."
    )

    ranking = pd.DataFrame(model_package["ranking"])
    st.dataframe(ranking, use_container_width=True, hide_index=True)

    cm = pd.DataFrame(
        model_package["confusion_matrix"],
        index=["Real OFF", "Real ON"],
        columns=["Predito OFF", "Predito ON"],
    )
    st.write("Matriz de confusão do melhor modelo:")
    st.dataframe(cm, use_container_width=True)

with tab_regression:
    st.subheader("Modelos de regressão supervisionada")
    st.write(
        "Os modelos de regressão estimam variáveis críticas do campo: umidade futura, "
        "pH futuro, rendimento esperado, volume de irrigação e necessidade de fertilização."
    )

    ranking_reg = pd.DataFrame(regression_package["ranking"])
    st.write("Comparação dos modelos:")
    st.dataframe(ranking_reg, use_container_width=True, hide_index=True)

    metric_rows = []
    for target, metrics in regression_package["metrics"].items():
        if target == "media_R2":
            continue
        metric_rows.append(
            {
                "target": target,
                "MAE": metrics["MAE"],
                "MSE": metrics["MSE"],
                "RMSE": metrics["RMSE"],
                "R2": metrics["R2"],
            }
        )
    st.write(f"Melhor modelo: {regression_package['name']}")
    st.dataframe(pd.DataFrame(metric_rows), use_container_width=True, hide_index=True)

    st.info(
        "Nota técnica: o target `ph_next` apresenta R² baixo porque, nos dados simulados, "
        "a variação do pH não possui padrão temporal forte o suficiente para uma previsão robusta. "
        "Isso não indica erro de implementação do pipeline; indica uma limitação da base simulada "
        "e foi mantido de forma transparente no protótipo acadêmico."
    )

    st.subheader("Correlação entre variáveis")
    corr_cols = FEATURES + REGRESSION_TARGETS
    corr = regression_df[corr_cols].corr().reset_index().melt("index")
    corr.columns = ["variavel_x", "variavel_y", "correlacao"]
    heatmap = (
        alt.Chart(corr)
        .mark_rect()
        .encode(
            x=alt.X("variavel_x:N", title=""),
            y=alt.Y("variavel_y:N", title=""),
            color=alt.Color("correlacao:Q", scale=alt.Scale(scheme="redblue", domain=[-1, 1])),
            tooltip=["variavel_x", "variavel_y", alt.Tooltip("correlacao:Q", format=".2f")],
        )
        .properties(height=430)
    )
    st.altair_chart(heatmap, use_container_width=True)

    st.subheader("Tendência de rendimento esperado")
    yield_line = (
        alt.Chart(regression_df)
        .mark_line(point=True)
        .encode(
            x=alt.X("timestamp:T", title="Data/hora simulada"),
            y=alt.Y("yield_expected_t_ha:Q", title="Rendimento esperado (t/ha)"),
            color=alt.Color("irrigation:N", title="Irrigação"),
            tooltip=["timestamp:T", "yield_expected_t_ha", "humidity", "ph", "irrigation"],
        )
        .properties(height=360)
    )
    st.altair_chart(yield_line, use_container_width=True)

    st.subheader("Predito vs Real — Umidade futura")
    _X = regression_df[regression_package["features"]]
    _y = regression_df[regression_package["targets"]]
    _X_train, _X_test, _y_train, _y_test = train_test_split(
        _X, _y, test_size=0.25, random_state=42
    )
    _y_pred = regression_package["model"].predict(_X_test)
    _target_idx = list(regression_package["targets"]).index("humidity_next")
    _scatter_df = pd.DataFrame(
        {
            "real": _y_test.iloc[:, _target_idx].values,
            "predito": _y_pred[:, _target_idx],
        }
    )
    _pts = (
        alt.Chart(_scatter_df)
        .mark_circle(size=80, opacity=0.7)
        .encode(
            x=alt.X("real:Q", title="Valor real (%)"),
            y=alt.Y("predito:Q", title="Valor predito (%)"),
            tooltip=[alt.Tooltip("real:Q", format=".1f"), alt.Tooltip("predito:Q", format=".1f")],
        )
    )
    _min_val = float(_scatter_df[["real", "predito"]].min().min())
    _max_val = float(_scatter_df[["real", "predito"]].max().max())
    _diag_df = pd.DataFrame({"x": [_min_val, _max_val], "y": [_min_val, _max_val]})
    _diag = (
        alt.Chart(_diag_df)
        .mark_line(color="red", strokeDash=[4, 4])
        .encode(x="x:Q", y="y:Q")
    )
    st.altair_chart((_pts + _diag).properties(height=360), use_container_width=True)

with tab_simulator:
    st.subheader("Simular nova leitura e prever manejo")
    c1, c2, c3 = st.columns(3)
    humidity = c1.slider("Umidade do solo (%)", 0.0, 100.0, 35.0, 0.1)
    temperature = c2.slider("Temperatura (C)", 0.0, 50.0, 24.0, 0.1)
    ph = c3.slider("pH do solo", 0.0, 14.0, 6.5, 0.1)

    c4, c5, c6 = st.columns(3)
    n = c4.toggle("Nitrogênio adequado", value=True)
    p = c5.toggle("Fósforo adequado", value=True)
    k = c6.toggle("Potássio adequado", value=True)

    values = {
        "humidity": humidity,
        "temperature": temperature,
        "ph": ph,
        "n": int(n),
        "p": int(p),
        "k": int(k),
    }

    result = predict_irrigation(model_package, values)
    reg_model = regression_package["model"]
    reg_predictions_raw = reg_model.predict(pd.DataFrame([values])[FEATURES])[0]
    reg_predictions = {
        target: float(reg_predictions_raw[idx])
        for idx, target in enumerate(regression_package["targets"])
    }
    probability = result["probability_on"]
    status = result["prediction"]

    st.write("Previsões de regressão:")
    pr1, pr2, pr3, pr4, pr5 = st.columns(5)
    pr1.metric("Umidade futura", f"{reg_predictions['humidity_next']:.1f}%")
    pr2.metric("pH futuro", f"{reg_predictions['ph_next']:.2f}")
    pr3.metric("Rendimento", f"{reg_predictions['yield_expected_t_ha']:.1f} t/ha")
    pr4.metric("Irrigação", f"{reg_predictions['irrigation_volume_l_ha']:.0f} L/ha")
    pr5.metric("Fertilização", f"{reg_predictions['fertilizer_need_kg_ha']:.0f} kg/ha")

    st.caption(
        "Rendimento esperado, volume de irrigação e necessidade de fertilização são estimativas "
        "baseadas em fórmulas agronômicas simplificadas para fins acadêmicos. Em uma aplicação real, "
        "esses targets seriam calibrados com histórico de produtividade, manejo e medições de campo."
    )

    st.write("Ações recomendadas:")
    for action in recommend_actions(reg_predictions, values):
        st.write(f"- {action}")

    st.divider()
    st.write("Classificação auxiliar ON/OFF:")
    if status == "ON":
        st.success(f"Recomendação: ligar irrigação ({probability:.1%} de chance de ON)")
    else:
        st.info(f"Recomendação: manter irrigação desligada ({probability:.1%} de chance de ON)")

    st.write("Explicação:")
    st.write(", ".join(result["reasons"]).capitalize() + ".")
    st.caption(f"Validação pela regra original do ESP32: {result['rule_prediction']}")

with tab_data:
    st.subheader("Base de leituras")
    st.dataframe(df[["timestamp"] + FEATURES + ["irrigation"]], use_container_width=True)
