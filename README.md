# FIAP - Faculdade de Informática e Administração Paulista

<p align="center">
  <a href="https://www.fiap.com.br/">
    <img src="assets/logo-fiap.png" alt="FIAP - Faculdade de Informática e Administração Paulista" border="0" width="40%" height="40%">
  </a>
</p>

<br>

# FarmTech AI - Fase 4

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Scikit--Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Oracle](https://img.shields.io/badge/Oracle-Database-red)
![Status](https://img.shields.io/badge/Status-Concluído-success)

## Grupo 8 - FarmTech Solutions

## 👨‍🎓 Integrantes

- <a href="https://www.linkedin.com/">Abner Henrique Dias Rosa Sanches</a> — RM 572253
- <a href="https://www.linkedin.com/">Brenoezo Leardini</a> — RM 572533
- <a href="https://www.linkedin.com/">Elton Dias</a> — RM 572530
- <a href="https://www.linkedin.com/">Larissa da Silva Marcelino</a> — RM 571790
- <a href="https://www.linkedin.com/">Lucas Carvalho Cordeiro</a> — RM 570388

## 👩‍🏫 Professores

### Tutora

- Nicolly Candida Rodrigues de Souza

### Coordenador

- André Godoi

## 📜 Descrição

O projeto FarmTech AI - Fase 4 consolida a evolução da solução FarmTech Solutions para um protótipo de Assistente Agrícola Inteligente. A proposta integra dados agrícolas coletados por sensores IoT reais ou simulados no Wokwi, persistência em banco de dados, modelos de aprendizado de máquina supervisionado e uma interface analítica em Streamlit para apoiar gestores agrícolas na tomada de decisão.

Nesta fase, os dados de sensores como umidade do solo, temperatura, pH e indicadores de nutrientes NPK são transformados em conhecimento por meio de modelos de regressão implementados com Scikit-Learn. O sistema prevê variáveis críticas do campo, como umidade futura, pH futuro, volume estimado de irrigação, necessidade de fertilização e rendimento esperado da cultura. Com base nessas previsões, o dashboard apresenta recomendações de manejo agrícola, permitindo avaliar ações futuras de irrigação e fertilização de forma objetiva.

A aplicação também mantém uma classificação auxiliar para indicação de irrigação `ON/OFF`, baseada na regra agronômica trabalhada nas fases anteriores. Assim, o projeto conecta a lógica embarcada do ESP32, a modelagem relacional em SQL e o pipeline de ciência de dados em Python, formando uma base inicial para a chamada Agricultura Cognitiva, em que sensores e algoritmos trabalham juntos para tornar a produção mais eficiente, sustentável e produtiva.

## 🎯 Objetivo

Construir um protótipo funcional que:

- modele um banco de dados simples para armazenar leituras agrícolas de sensores;
- treine modelos de regressão supervisionada para prever parâmetros do campo;
- avalie os modelos com MAE, MSE, RMSE e R²;
- sugira ações futuras de irrigação e manejo agrícola;
- apresente previsões, métricas e gráficos em um dashboard Streamlit;
- documente a solução considerando IA, dados, segurança, LGPD e uso responsável.

## 📁 Estrutura de pastas

Dentre os arquivos e pastas presentes na raiz do projeto, definem-se:

- <b>assets</b>: imagens e elementos visuais utilizados na documentação do repositório.

- <b>data</b>: base de dados utilizada no projeto, incluindo leituras simuladas de sensores agrícolas.

- <b>docs</b>: documentos de apoio da Fase 4, como relatório consolidado, modelagem de dados, segurança, ética, séries temporais e checklist de entrega.

- <b>esp32</b>: sketches de referência para a lógica embarcada e representação do conhecimento no ESP32/Wokwi.

- <b>models</b>: modelos treinados e serializados, incluindo o modelo auxiliar de irrigação e os modelos de regressão.

- <b>sql</b>: scripts SQL com a modelagem física do banco de dados.

- <b>src</b>: código-fonte do pipeline de machine learning, treinamento, avaliação e funções auxiliares.

- <b>app.py</b>: aplicação principal do dashboard em Streamlit.

- <b>requirements.txt</b>: dependências necessárias para executar o projeto.

- <b>README.md</b>: guia geral do projeto.

## 🧠 Pipeline de Machine Learning

O pipeline de IA foi implementado em Python com Scikit-Learn e contempla:

- carregamento e tratamento dos dados agrícolas;
- engenharia de atributos com sensores e indicadores de manejo;
- treino de modelos de regressão para múltiplas variáveis alvo;
- avaliação com MAE, MSE, RMSE e R²;
- seleção do melhor modelo;
- geração de previsões para uso no dashboard;
- recomendação de ações agrícolas com base nos resultados previstos.

Variáveis previstas:

| Variável | Descrição |
| --- | --- |
| `humidity_next` | Umidade futura estimada do solo |
| `ph_next` | pH futuro estimado |
| `yield_expected_t_ha` | Rendimento esperado em toneladas por hectare |
| `irrigation_volume_l_ha` | Volume estimado de irrigação em litros por hectare |
| `fertilizer_need_kg_ha` | Necessidade estimada de fertilização em kg por hectare |

## 📊 Dashboard

O dashboard Streamlit permite que o gestor agrícola:

- visualize a base de sensores utilizada;
- acompanhe gráficos de correlação;
- consulte métricas dos modelos;
- simule novas leituras de campo;
- gere previsões em tempo real;
- receba recomendações de irrigação, fertilização e manejo;
- interprete tendências de produtividade.

## ✅ Entregáveis da Fase 4

| Item solicitado | Implementação no projeto |
| --- | --- |
| Integração de ML com Scikit-Learn e Streamlit | `src/train_regression_models.py`, `src/regression_utils.py`, `app.py` |
| Modelos de regressão para previsão agrícola | `models/regression_models.pkl` |
| Métricas MAE, MSE, RMSE e R² | `docs/regressao_metricas.json`, `docs/metricas_regressao.csv` |
| Sugestões de irrigação e manejo | `app.py`, `src/regression_utils.py` |
| Dashboard analítico interativo | `app.py` |
| Banco de dados SQL para sensores IoT | `sql/modelo_fisico_oracle.sql`, `docs/modelagem_dados.md` |
| Ingestão/população de dados IoT | `docs/modelagem_dados.md`, `data/dados_sensores.csv` |
| Representação ESP32/Wokwi | `esp32/sketch_fase4_base.ino`, `esp32/sketch_fase4_recomendado.ino` |
| Relatório consolidado | `docs/relatorio_fase4.md` |
| Ética, IA generativa e LGPD | `docs/manual_etico_iag.md`, `docs/seguranca_lgpd.md` |

## 🔧 Como executar o código

### Pré-requisitos

- Python 3.10 ou superior
- Git
- Bibliotecas listadas em `requirements.txt`
- Navegador web para acessar o Streamlit

### Instalação

Clone o repositório:

```bash
git clone https://github.com/IA-Grupo-8A-FIAP/farmtech-ai-fase4.git
cd farmtech-ai-fase4
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Treine novamente os modelos, se desejar:

```bash
python src/train_regression_models.py
python src/train_model.py
```

Execute o dashboard:

```bash
streamlit run app.py
```

Depois, acesse o endereço local exibido pelo Streamlit, normalmente:

```text
http://localhost:8501
```

### Demonstração de ingestão de dados no Oracle

Para demonstrar o fluxo de integração entre dados simulados de sensores e banco de dados SQL, o projeto inclui o script `sql/populate_demo.py`.

O script lê `data/dados_sensores.csv` e gera o arquivo `sql/inserts_demo.sql`, contendo inserts Oracle para as tabelas `cultura`, `talhao`, `sensor`, `leitura_sensor` e `irrigacao`.

```bash
python sql/populate_demo.py
```

Esse fluxo representa a etapa de ingestão/população dos dados IoT simulados antes do uso dos dados no pipeline de Machine Learning e no dashboard Streamlit.


## 🗃 Histórico de lançamentos

* 0.4.0 - 24/05/2026
    * README reestruturado no modelo FIAP.
    * Inclusão do logo FIAP e organização da documentação principal.
* 0.3.0 - 21/05/2026
    * Inclusão do pipeline de regressão supervisionada.
    * Integração das previsões com o dashboard Streamlit.
* 0.2.0 - 21/05/2026
    * Inclusão da modelagem SQL, documentação de dados, ética, LGPD e séries temporais.
* 0.1.0 - 21/05/2026
    * Estrutura inicial do projeto FarmTech AI - Fase 4.

## 📋 Licença

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1">

<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/">
  <a property="dct:title" rel="cc:attributionURL" href="https://github.com/IA-Grupo-8A-FIAP/farmtech-ai-fase4">FarmTech AI - Fase 4</a> por Grupo 8A - FarmTech Solutions está licenciado sobre
  <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.
</p>
