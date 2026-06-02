# Roteiro de Video - FarmTech AI Fase 4

Este roteiro foi preparado para demonstrar a solucao da Fase 4 em video, comprovando o funcionamento do prototipo de Assistente Agricola Inteligente.

Tempo recomendado: ate 5 minutos para a apresentacao principal.

## 1. Abertura - 20 segundos

Fala sugerida:

> Ola, meu nome e [seu nome] e este e o projeto FarmTech AI da Fase 4. Nesta etapa, evoluimos o sistema FarmTech Solutions para um assistente agricola inteligente, integrando dados de sensores, banco de dados, modelos de Machine Learning com Scikit-Learn e um dashboard interativo em Streamlit.

Mostrar na tela:

- README do projeto no GitHub ou no editor.
- Nome do projeto e integrantes.

## 2. Contexto do problema - 30 segundos

Fala sugerida:

> O objetivo do projeto e transformar os dados coletados por sensores agricolas em previsoes e recomendacoes de manejo. A base utilizada vem da simulacao de sensores do ESP32/Wokwi, com informacoes como umidade do solo, temperatura, pH, nutrientes NPK e estado da irrigacao. Esses dados representam o comportamento do campo e servem como entrada para os modelos de inteligencia artificial.

Mostrar na tela:

- Arquivo `data/dados_sensores.csv`.
- Colunas principais: `humidity`, `temperature`, `ph`, `n`, `p`, `k`, `irrigation`.

## 3. Banco de dados e integracao IoT - 40 segundos

Fala sugerida:

> Para atender a parte de integracao IoT com banco de dados, o projeto contem uma modelagem SQL simples para armazenar leituras dos sensores, dados de talhao, cultura e recomendacoes. Essa estrutura permite registrar as leituras vindas do ESP32 ou dados simulados do Wokwi e usar essas informacoes posteriormente no pipeline de Machine Learning.

Mostrar na tela:

- Arquivo `sql/modelo_fisico_oracle.sql`.
- Documento `docs/modelagem_dados.md`.
- Mencionar que a Fase 3 ja validou a importacao das 119 leituras no Oracle.

## 3.1 Demonstração da ingestão SQL - 20 a 30 segundos

Fala sugerida:

> Para representar a integração IoT com banco de dados, o projeto possui uma modelagem Oracle e um script de população. O script lê as leituras simuladas dos sensores e gera inserts SQL para cultura, talhão, sensores, leituras e decisões de irrigação. Esse arquivo demonstra como os dados coletados seriam persistidos antes de alimentar os modelos de IA e o dashboard.

Mostrar na tela:

- Executar no terminal: `python sql/populate_demo.py`
- Abrir rapidamente: `sql/inserts_demo.sql`
- Mostrar lado a lado com: `sql/modelo_fisico_oracle.sql`

## 4. Pipeline de Machine Learning - 1 minuto

Fala sugerida:

> O pipeline de Machine Learning foi implementado em Python com Scikit-Learn. Primeiro, os dados sao carregados e tratados. Depois, sao criadas variaveis alvo para prever parametros agricolas importantes, como umidade futura, pH futuro, rendimento esperado, volume de irrigacao e necessidade de fertilizacao. Em seguida, os modelos de regressao sao treinados e avaliados com metricas como MAE, MSE, RMSE e R2.

Mostrar na tela:

- Arquivo `src/train_regression_models.py`.
- Arquivo `src/regression_utils.py`.
- Pasta `models/`.
- Arquivos de metricas em `docs/metricas_regressao.csv` ou `docs/regressao_metricas.json`.

Fala complementar:

> Alem da regressao, o projeto tambem mantem um modelo auxiliar de classificacao para indicar irrigacao ligada ou desligada, preservando a regra agronomica das fases anteriores.

Mostrar na tela:

- Arquivo `src/train_model.py`.
- Arquivo `models/irrigation_model.pkl`.

## 5. Demonstracao do dashboard Streamlit - 1 minuto e 40 segundos

Fala sugerida:

> Agora vou demonstrar o dashboard em funcionamento. A interface foi criada com Streamlit para que um gestor agricola consiga interpretar os dados sem precisar acessar diretamente o codigo. No dashboard, e possivel visualizar a base de sensores, graficos de correlacao, metricas dos modelos e uma area de simulacao para inserir novas leituras.

Mostrar na tela:

- App aberto em `http://localhost:8501`.
- Area de dados e graficos.
- Metricas dos modelos.

Passo a passo da demonstracao:

1. Abrir o dashboard com `streamlit run app.py`.
2. Mostrar a tabela de dados.
3. Mostrar graficos de correlacao e tendencias.
4. Ir para a area de previsao/simulacao.
5. Alterar valores de umidade, temperatura, pH e nutrientes.
6. Exibir as previsoes geradas.
7. Ler a recomendacao de manejo apresentada pela aplicacao.

Fala sugerida durante a simulacao:

> Ao alterar os valores de entrada, o modelo gera previsoes em tempo real. Aqui conseguimos ver a umidade futura estimada, o pH futuro, o rendimento esperado, o volume recomendado de irrigacao e a necessidade de fertilizacao. Com esses resultados, o sistema sugere uma acao de manejo para apoiar a tomada de decisao.

## 6. Interpretacao das metricas - 40 segundos

Fala sugerida:

> As metricas sao usadas para avaliar a qualidade das previsoes. O MAE e o RMSE indicam o tamanho medio dos erros do modelo, enquanto o R2 mostra o quanto o modelo consegue explicar a variacao dos dados. Esses indicadores aparecem no dashboard para que o gestor entenda a confiabilidade das previsoes antes de tomar uma decisao.

Mostrar na tela:

- Secao de metricas do dashboard.
- Arquivo `docs/metricas_regressao.csv`, se quiser reforcar.

## 7. Entregaveis e fechamento - 50 segundos

Fala sugerida:

> Com isso, o projeto atende aos principais requisitos da Fase 4: possui modelagem de banco de dados, usa dados de sensores IoT reais ou simulados, treina modelos de regressao com Scikit-Learn, avalia os resultados com metricas, sugere acoes futuras de irrigacao e manejo e apresenta tudo em um dashboard interativo online com Streamlit.

> A solucao representa uma evolucao da FarmTech Solutions para um ecossistema agricola inteligente, em que dados do campo sao usados para gerar previsoes, apoiar decisoes e contribuir para uma producao mais eficiente e sustentavel.

Mostrar na tela:

- README.
- Tabela de entregaveis.
- Dashboard funcionando.

## Roteiro curto para video de ate 3 minutos - Ir Alem 1

Fala sugerida:

> Nesta demonstracao complementar, apresento a integracao dos dados IoT com o banco de dados. O projeto utiliza dados gerados por sensores simulados no ESP32/Wokwi, contendo umidade, temperatura, pH, NPK e estado da irrigacao. Esses dados sao organizados em CSV e podem ser importados para uma tabela SQL. A modelagem fisica esta documentada no arquivo `modelo_fisico_oracle.sql`, permitindo armazenar leituras, cultura, talhao e recomendacoes. Assim, os dados coletados no campo passam a alimentar o pipeline de analise e os modelos de inteligencia artificial.

Mostrar na tela:

- `data/dados_sensores.csv`
- `sql/modelo_fisico_oracle.sql`
- `docs/modelagem_dados.md`

## Roteiro curto para video de ate 5 minutos - Ir Alem 2

Fala sugerida:

> Nesta demonstracao, apresento o dashboard analitico da FarmTech AI. A interface mostra os dados dos sensores, graficos de correlacao, tendencias de produtividade e resultados de previsao. O usuario pode simular novas condicoes de campo e receber recomendacoes de irrigacao, fertilizacao e manejo. Isso facilita a interpretacao dos resultados por gestores agricolas e transforma os dados coletados em apoio pratico para a tomada de decisao.

Mostrar na tela:

- Dashboard Streamlit.
- Graficos de correlacao.
- Metricas dos modelos.
- Simulador de previsoes.
- Recomendacao final.

## Checklist antes de gravar

- Confirmar que o Streamlit esta abrindo em `http://localhost:8501`.
- Conferir se o README esta atualizado no GitHub.
- Deixar abertas as abas principais: GitHub, VS Code/editor e dashboard.
- Treinar a fala uma vez antes de gravar.
- Manter o video principal com no maximo 5 minutos.
- Falar devagar e mostrar apenas as telas essenciais.

