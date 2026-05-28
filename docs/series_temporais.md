# Series Temporais

## Objetivo

Demonstrar como as leituras de sensores podem ser analisadas ao longo do tempo para apoiar decisoes de irrigacao.

## Limitacao da Base

O arquivo original da Fase 3 nao possui coluna de data/hora. Para fins academicos, o projeto cria uma coluna `timestamp` simulada, iniciando em `2026-05-01 06:00:00`, com intervalo de 2 horas entre leituras.

## Variaveis Observadas

- `humidity`: identifica queda ou recuperacao da umidade do solo.
- `temperature`: ajuda a contextualizar evaporacao e estresse termico.
- `ph`: indica estabilidade quimica do solo.
- `irrigation`: mostra quando o sistema recomenda irrigar.

## Analises Possiveis

1. Evolucao da umidade ao longo do tempo.
2. Frequencia de acionamento da irrigacao.
3. Comparacao entre pH e status da bomba.
4. Identificacao de periodos com solo seco.
5. Relacao entre temperatura e reducao de umidade.

## Proxima Evolucao

Em uma versao real, o ESP32 deve enviar um timestamp junto com cada leitura:

```text
CSV,timestamp,humidity,temperature,ph,n,p,k,irrigation
```

Isso permitiria criar modelos de previsao futura, por exemplo:

- prever a umidade nas proximas horas;
- estimar quando a irrigacao sera necessaria;
- comparar periodos secos e chuvosos;
- integrar previsao climatica.

