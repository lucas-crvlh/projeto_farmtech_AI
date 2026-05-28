# ESP32 e Representacao do Conhecimento

## Estado Atual

O projeto original usa ESP32 no Wokwi para ler:

- umidade;
- temperatura;
- pH simulado por LDR;
- NPK simulado por botoes;
- status da irrigacao.

Na Fase 3, o sketch foi adaptado para exportar linhas CSV pelo Serial Monitor.

## Evolucao Proposta para a Fase 4

Para melhorar a representacao do conhecimento no ESP32, recomenda-se:

1. Exibir leituras de forma tabular no Serial Monitor.
2. Incluir timestamp quando houver RTC, NTP ou envio pelo sistema receptor.
3. Separar mensagem humana e mensagem CSV.
4. Usar status padronizado `ON` e `OFF`.
5. Enviar tambem uma explicacao curta da decisao.

## Formato de Saida Recomendado

```text
CSV,timestamp,humidity,temperature,ph,n,p,k,irrigation,reason
CSV,2026-05-01T06:00:00,35.20,24.50,6.80,1,1,1,ON,DRY_SOIL_PH_OK_NPK_OK
```

## Beneficio

Esse formato melhora:

- importacao em banco de dados;
- analise temporal;
- rastreabilidade;
- treinamento de modelos;
- auditoria da decisao.

