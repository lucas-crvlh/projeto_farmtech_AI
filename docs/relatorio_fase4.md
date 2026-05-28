# Relatorio da Fase 4 - FarmTech AI

## 1. Contexto

A FarmTech Solutions evoluiu, nas fases anteriores, de um sistema de irrigacao simulado no ESP32 para uma base de dados importada no Oracle. A Fase 4 adiciona uma camada de inteligencia preditiva e uma interface de visualizacao para apoiar decisoes de irrigacao.

O problema central continua sendo o uso eficiente de agua no cultivo de tomate. A irrigacao deve ocorrer apenas quando o solo esta seco, o pH esta na faixa adequada e os nutrientes N, P e K estao em condicoes favoraveis.

## 2. Objetivo

Construir um prototipo funcional que use dados de sensores para prever o status de irrigacao e apresentar a recomendacao ao usuario de forma clara, explicavel e segura.

## 3. Dados

Foi utilizada a base `dados_sensores.csv`, com 119 leituras da Fase 3.

Resumo:

- 119 leituras totais;
- 56 leituras com irrigacao `ON`;
- 63 leituras com irrigacao `OFF`;
- umidade media aproximada de 41,75%;
- temperatura media aproximada de 24,28 C;
- pH medio aproximado de 6,55.

A base representa leituras geradas pela simulacao Wokwi/ESP32 e preserva a regra original do sistema embarcado.

## 4. Modelos de Machine Learning

### 4.1 Regressao supervisionada

O foco principal da Fase 4 e a regressao supervisionada. Foram treinados modelos para prever:

- umidade futura do solo (`humidity_next`);
- pH futuro (`ph_next`);
- rendimento esperado (`yield_expected_t_ha`);
- volume recomendado de irrigacao (`irrigation_volume_l_ha`);
- necessidade estimada de fertilizacao (`fertilizer_need_kg_ha`).

As variaveis de entrada foram:

- `humidity`;
- `temperature`;
- `ph`;
- `n`;
- `p`;
- `k`.

Foram comparados tres modelos:

- Linear Regression;
- Decision Tree Regressor;
- Random Forest Regressor.

Resultado geral:

| Modelo | R2 medio | RMSE medio |
|---|---:|---:|
| Decision Tree Regressor | 0,7030 | 12,8528 |
| Random Forest Regressor | 0,7002 | 9,9335 |
| Linear Regression | 0,4869 | 72,8333 |

Metricas do melhor modelo:

| Target | MAE | MSE | RMSE | R2 |
|---|---:|---:|---:|---:|
| humidity_next | 4,5810 | 34,5811 | 5,8806 | 0,7312 |
| ph_next | 0,5337 | 0,7175 | 0,8470 | 0,0327 |
| yield_expected_t_ha | 1,0726 | 2,6378 | 1,6241 | 0,8700 |
| irrigation_volume_l_ha | 32,0000 | 2784,0000 | 52,7636 | 0,9894 |
| fertilizer_need_kg_ha | 1,6109 | 9,9150 | 3,1488 | 0,8918 |

O pH futuro apresentou R2 baixo, indicando que a variacao de pH na base simulada nao possui um padrao temporal forte suficiente para previsao robusta. Isso foi documentado como limitacao do prototipo.

### 4.2 Classificacao auxiliar

Tambem foi mantido um modelo auxiliar para prever `irrigation` como `ON` ou `OFF`, aproveitando a regra historica do ESP32.

Foram comparados:

- Logistic Regression;
- Decision Tree;
- Random Forest.

O script `src/train_model.py` separa treino e teste com amostragem estratificada, treina os modelos, compara metricas e salva o melhor modelo em `models/irrigation_model.pkl`.

Metricas da classificacao auxiliar:

- acuracia;
- F1-macro;
- matriz de confusao;
- classification report.

Resultado obtido apos treinamento:

| Modelo | Acuracia | F1-macro |
|---|---:|---:|
| Logistic Regression | 0,9667 | 0,9666 |
| Decision Tree | 0,9667 | 0,9666 |
| Random Forest | 0,9667 | 0,9666 |

O melhor modelo salvo foi `Logistic Regression`, com matriz de confusao:

|  | Predito OFF | Predito ON |
|---|---:|---:|
| Real OFF | 15 | 1 |
| Real ON | 0 | 14 |

O resultado indica alta aderencia ao comportamento original do ESP32, com apenas um falso positivo no conjunto de teste.

## 5. Dashboard Streamlit

O arquivo `app.py` implementa uma interface interativa com quatro abas:

- Painel: indicadores gerais, serie temporal simulada e graficos;
- Regressao: ranking de modelos, MAE, MSE, RMSE, R2, correlacoes e tendencia de rendimento;
- Classificacao: ranking de modelos e matriz de confusao auxiliar;
- Simulador: entrada manual de uma nova leitura, previsoes de regressao e recomendacoes de manejo;
- Dados: tabela completa com as leituras.

## 6. Series Temporais

Como a base original nao possui timestamp real, foi criada uma coluna temporal simulada com intervalo de 2 horas entre leituras. Isso permite demonstrar a evolucao de umidade, temperatura e pH ao longo do tempo.

A analise temporal ajuda a identificar ciclos de solo seco, eventos de acionamento de irrigacao e estabilidade do pH.

## 7. Modelagem de Dados

Foi proposta uma modelagem com as entidades:

- Cultura;
- Talhao;
- Sensor;
- Leitura Sensor;
- Irrigacao;
- Modelo Predicao;
- Predicao IA.

Essa estrutura cria rastreabilidade entre sensor, leitura, decisao de irrigacao e previsao do modelo.

## 8. Etica e IA

O sistema e definido como apoio a decisao, nao como substituto do produtor ou agronomo. A recomendacao deve ser explicavel, auditavel e documentada.

Principios adotados:

- transparencia;
- rastreabilidade;
- explicabilidade;
- supervisao humana;
- documentacao das limitacoes.

## 9. Seguranca

O projeto documenta cuidados com:

- protecao de dados de talhoes e sensores;
- ausencia de chaves hardcoded;
- validacao de entradas;
- logs e auditoria;
- separacao entre ambiente academico e producao.

## 10. Conclusao

A Fase 4 transforma o projeto FarmTech em uma solucao mais completa de Agricultura 4.0. A entrega integra sensores, dados, banco, machine learning, dashboard, modelagem, etica e seguranca.

O prototipo demonstra que os dados historicos da irrigacao podem ser usados para apoiar novas decisoes, com previsoes explicaveis e uma interface acessivel ao usuario final.
