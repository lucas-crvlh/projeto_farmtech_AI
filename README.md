# FarmTech AI — Assistente Agrícola com Machine Learning e IoT

> Projeto acadêmico aplicado desenvolvido na FIAP. Sistema de regressão supervisionada para previsão de variáveis agrícolas, com dashboard Streamlit, integração IoT via ESP32 e banco Oracle. Aplicado ao cultivo de tomate.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)]()
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)]()
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)]()
[![Oracle](https://img.shields.io/badge/Oracle-Database-red)]()
[![Status](https://img.shields.io/badge/Status-Concluído-success)]()

---

## Índice

1. [Sobre o Projeto](#1-sobre-o-projeto)
2. [Problema de Negócio](#2-problema-de-negócio)
3. [Solução Implementada](#3-solução-implementada)
4. [Arquitetura](#4-arquitetura)
5. [Estrutura de Pastas](#5-estrutura-de-pastas)
6. [Stack](#6-stack)
7. [Modelos de Machine Learning](#7-modelos-de-machine-learning)
8. [Como Executar](#8-como-executar)
9. [Dashboard](#9-dashboard)
10. [Status Atual e Limitações](#10-status-atual-e-limitações)
11. [Próximos Passos](#11-próximos-passos)
12. [Equipe](#12-equipe)
13. [Contexto Acadêmico](#13-contexto-acadêmico)

---

## 1. Sobre o Projeto

O FarmTech AI é um protótipo de assistente agrícola inteligente para apoio à decisão de irrigação e manejo no cultivo de tomate. O sistema coleta dados de sensores IoT simulados (umidade do solo, temperatura, pH e nutrientes NPK), treina modelos de regressão supervisionada com Scikit-Learn e apresenta previsões e recomendações em um dashboard Streamlit interativo.

O projeto integra quatro camadas: hardware embarcado (ESP32/Wokwi), banco de dados relacional (Oracle), pipeline de Machine Learning (Python) e interface analítica (Streamlit).

---

## 2. Problema de Negócio

O uso ineficiente de água na irrigação agrícola é um dos principais desafios da produção de tomate. Irrigar em excesso desperdiça recursos e prejudica a cultura; irrigar de menos compromete a produtividade.

O problema central é a falta de previsibilidade: sem um modelo preditivo, o gestor agrícola toma decisões reativas, baseadas apenas na leitura atual dos sensores, sem antecipar o comportamento do campo nas próximas horas.

**Perguntas que o sistema responde:**

- Qual será a umidade do solo na próxima leitura?
- Qual o volume de irrigação recomendado para as próximas horas?
- Qual o rendimento esperado da cultura neste ciclo?
- É necessário fertilização adicional?

---

## 3. Solução Implementada

| Módulo | Descrição | Arquivo |
|--------|-----------|---------|
| Coleta de dados | Leituras simuladas de sensores IoT | `data/dados_sensores.csv` |
| Banco de dados | Modelagem relacional Oracle com ingestão de dados | `sql/modelo_fisico_oracle.sql` |
| Ingestão | Script de população do banco a partir do CSV | `sql/populate_demo.py` |
| Classificação | Modelo auxiliar de irrigação ON/OFF | `src/train_model.py` |
| Regressão | Modelos preditivos para 5 variáveis agrícolas | `src/train_regression_models.py` |
| Dashboard | Interface Streamlit com previsões e recomendações | `app.py` |
| IoT | Sketches ESP32 com lógica embarcada de irrigação | `esp32/` |

---

## 4. Arquitetura

```
ESP32 / Wokwi (sensores simulados)
        ↓
dados_sensores.csv
        ↓
populate_demo.py → Oracle (tabelas: cultura, talhao, sensor, leitura_sensor, irrigacao)
        ↓
Pipeline ML (Scikit-Learn)
  ├── Classificação: irrigação ON/OFF
  └── Regressão: 5 variáveis agrícolas
        ↓
models/irrigation_model.pkl
models/regression_models.pkl
        ↓
Dashboard Streamlit (app.py)
  ├── Visualização dos dados de sensores
  ├── Métricas dos modelos
  ├── Simulação de novas leituras
  └── Recomendações de irrigação e manejo
```

---

## 5. Estrutura de Pastas

```
projeto_farmtech_AI/
│
├── app.py                          # Dashboard principal Streamlit
├── requirements.txt
│
├── assets/
│   └── logo-fiap.png
│
├── data/
│   └── dados_sensores.csv          # 119 leituras simuladas de sensores
│
├── docs/
│   ├── relatorio_fase4.md          # Relatório técnico consolidado
│   ├── modelagem_dados.md          # Modelagem do banco Oracle
│   ├── modelo_metricas.json        # Métricas do modelo de classificação
│   ├── regressao_metricas.json     # Métricas dos modelos de regressão
│   ├── metricas_modelos.csv
│   ├── metricas_regressao.csv
│   ├── series_temporais.md
│   ├── seguranca_lgpd.md
│   ├── manual_etico_iag.md
│   └── checklist_entrega.md
│
├── esp32/
│   ├── sketch_fase4_base.ino       # Sketch base da lógica embarcada
│   └── sketch_fase4_recomendado.ino
│
├── models/
│   ├── irrigation_model.pkl        # Modelo de classificação serializado
│   └── regression_models.pkl      # Modelos de regressão serializados
│
├── sql/
│   ├── modelo_fisico_oracle.sql    # DDL do banco Oracle
│   ├── inserts_demo.sql            # Inserts gerados para demo
│   └── populate_demo.py            # Script de ingestão CSV → Oracle
│
└── src/
    ├── model_utils.py              # Funções auxiliares do modelo de classificação
    ├── regression_utils.py         # Funções auxiliares dos modelos de regressão
    ├── train_model.py              # Treino do modelo de irrigação ON/OFF
    └── train_regression_models.py  # Treino dos modelos de regressão
```

---

## 6. Stack

| Categoria | Tecnologia |
|-----------|-----------|
| Linguagem | Python 3.10+ |
| Machine Learning | Scikit-Learn |
| Dashboard | Streamlit |
| Visualização | Matplotlib, Altair |
| Dados | Pandas, NumPy |
| Banco de dados | Oracle (modelagem + DDL) |
| IoT | ESP32 + Wokwi (simulado) |
| Serialização | Pickle |

---

## 7. Modelos de Machine Learning

### Classificação — Irrigação ON/OFF

Modelo auxiliar para classificar se a irrigação deve ser ativada com base nas leituras atuais dos sensores.

| Modelo | Acurácia | F1-Macro |
|--------|---------|---------|
| Logistic Regression | 96,7% | 0.9666 |
| Decision Tree | 96,7% | 0.9666 |
| Random Forest | 96,7% | 0.9666 |

**Modelo selecionado:** Logistic Regression (melhor interpretabilidade com mesmo desempenho)

**Dataset:** 119 leituras — 56 ON / 63 OFF

### Regressão — Previsão de variáveis agrícolas

Modelos para prever 5 variáveis críticas do campo nas próximas leituras.

| Variável | MAE | RMSE | R² |
|---------|-----|------|-----|
| `humidity_next` | 4,58 | 5,88 | 0.731 |
| `ph_next` | 0,53 | 0,85 | 0.033 |
| `yield_expected_t_ha` | 1,07 | 1,62 | 0.870 |
| `irrigation_volume_l_ha` | 32,00 | 52,76 | 0.989 |
| `fertilizer_need_kg_ha` | 1,61 | 3,15 | 0.892 |

**Modelo selecionado:** Decision Tree Regressor (R² médio = 0.703)

**Observação técnica:** o R² de `ph_next` (0.033) indica que o modelo tem dificuldade em prever pH futuro a partir das variáveis disponíveis. Isso é esperado considerando que pH depende de fatores não capturados pelos sensores simulados (adubação, tipo de solo, interações químicas). As demais variáveis apresentam desempenho satisfatório para um protótipo com dados simulados.

---

## 8. Como Executar

### Pré-requisitos

- Python 3.10+
- Git

### Instalação

```bash
git clone https://github.com/lucas-crvlh/projeto_farmtech_AI.git
cd projeto_farmtech_AI
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
```

### Treinar os modelos (opcional — modelos já serializados em `models/`)

```bash
python src/train_regression_models.py
python src/train_model.py
```

### Executar o dashboard

```bash
streamlit run app.py
```

Acesse em: `http://localhost:8501`

### Demonstração de ingestão Oracle

```bash
python sql/populate_demo.py
```

O script lê `data/dados_sensores.csv` e gera `sql/inserts_demo.sql` com os inserts Oracle para as tabelas `cultura`, `talhao`, `sensor`, `leitura_sensor` e `irrigacao`.

---

## 9. Dashboard

O dashboard Streamlit permite ao gestor agrícola:

- visualizar a base de sensores utilizada (119 leituras)
- acompanhar métricas dos modelos de classificação e regressão
- simular novas leituras de campo com sliders interativos
- gerar previsões em tempo real para as 5 variáveis agrícolas
- receber recomendações automáticas de irrigação, fertilização e manejo
- interpretar tendências de produtividade por gráficos de correlação

---

## 10. Status Atual e Limitações

O FarmTech AI está em estágio de **protótipo funcional acadêmico**.

**Dados simulados:** os 119 registros foram gerados via simulação Wokwi/ESP32, não coletados em campo real. Os padrões aprendidos pelos modelos refletem a lógica embarcada de simulação, não comportamento real de solo agrícola.

**R² de pH baixo (0.033):** a variável `ph_next` apresenta desempenho preditivo muito limitado com as features disponíveis. pH é influenciado por fatores não capturados pelos sensores simulados. Esse resultado é honesto e esperado para um dataset de 119 registros simulados.

**Banco Oracle sem conexão ativa:** a integração Oracle é demonstrada via scripts SQL e CSV — não há conexão ativa ao banco no dashboard Streamlit. O fluxo de ingestão é ilustrativo.

**Escala do dataset:** 119 registros é suficiente para demonstração acadêmica, mas insuficiente para validar os modelos em cenários reais. Em produção, o dataset precisaria de pelo menos 1.000+ registros coletados em campo.

Os resultados devem ser interpretados como **prova de conceito** da arquitetura e do pipeline, não como sistema pronto para uso operacional.

---

## 11. Próximos Passos

- Coletar dados reais de sensores em campo ou parceria com produtor
- Melhorar previsão de pH com features adicionais (tipo de solo, histórico de adubação)
- Conectar dashboard ao banco Oracle em tempo real via SQLAlchemy
- Adicionar séries temporais para análise de tendências de longo prazo
- Implementar alertas automáticos quando variáveis saírem de faixas seguras
- Expandir para outras culturas além de tomate

---

## 12. Equipe

| Nome | RM | LinkedIn |
|------|----|---------|
| Lucas Carvalho Cordeiro | 570388 | [linkedin.com/in/lucas-crvlh00](https://www.linkedin.com/in/lucas-crvlh00/) |
| Abner Henrique Dias Rosa Sanches | 572253 | — |
| Breno Leardini | 572533 | — |
| Elton Dias | 572530 | — |
| Larissa da Silva Marcelino | 571790 | — |

---

## 13. Contexto Acadêmico

Projeto acadêmico aplicado desenvolvido em grupo na **FIAP** como parte da disciplina de Inteligência Artificial — Fase 4.

O objetivo da fase é construir um protótipo funcional integrando IoT, banco de dados relacional, Machine Learning supervisionado e interface analítica aplicada a um problema real do agronegócio.

**Tutora:** Nicolly Candida Rodrigues de Souza  
**Coordenador:** André Godoi
