# Manual Etico de IA - FarmTech AI

## Proposito

O FarmTech AI usa inteligencia artificial para apoiar decisoes de irrigacao. O sistema nao substitui o agricultor, o agronomo ou o responsavel tecnico pela operacao.

## Principios

### Transparencia

Toda recomendacao deve informar quais dados foram usados:

- umidade;
- temperatura;
- pH;
- nitrogenio;
- fosforo;
- potassio.

### Explicabilidade

O dashboard apresenta uma explicacao simples da recomendacao, comparando a previsao do modelo com a regra original do ESP32.

### Supervisao humana

O usuario final deve poder revisar a recomendacao antes de ligar ou desligar qualquer sistema real de irrigacao.

### Limites do modelo

O dataset possui 119 leituras simuladas. Portanto, o modelo e adequado para prototipo academico, mas nao deve ser usado em producao sem:

- coleta de dados reais em campo;
- validacao com agronomo;
- testes em diferentes solos;
- monitoramento continuo;
- calibracao por cultura e talhao.

### Uso responsavel de IA generativa

Ferramentas de IA generativa podem apoiar documentacao, revisao e organizacao de ideias, mas o grupo deve compreender, revisar e validar tecnicamente todo o conteudo entregue.

## Riscos Eticos

| Risco | Mitigacao |
|---|---|
| Recomendacao incorreta de irrigacao | Manter regra de negocio explicavel e supervisao humana |
| Confianca excessiva no modelo | Exibir limitacoes e probabilidade da previsao |
| Dados enviesados ou pouco representativos | Ampliar coleta em campo e comparar diferentes cenarios |
| Falta de rastreabilidade | Versionar modelo, dataset e metricas |

## Conclusao

O sistema deve ser tratado como uma ferramenta de apoio a decisao. A responsabilidade final pela operacao agricola permanece humana.

