# Modelagem de Dados

## Entidades

### CULTURA

Representa a cultura agricola monitorada.

- `id_cultura`
- `nome`
- `ph_min`
- `ph_max`
- `umidade_min`

### TALHAO

Representa a area produtiva.

- `id_talhao`
- `nome`
- `area_m2`
- `localizacao`
- `id_cultura`

### SENSOR

Representa sensores fisicos ou simulados.

- `id_sensor`
- `tipo_sensor`
- `descricao`
- `id_talhao`

### LEITURA_SENSOR

Armazena as leituras consolidadas do ESP32.

- `id_leitura`
- `id_talhao`
- `data_hora`
- `humidity`
- `temperature`
- `ph`
- `n`
- `p`
- `k`

### IRRIGACAO

Registra a decisao operacional de irrigacao.

- `id_irrigacao`
- `id_leitura`
- `status_irrigacao`
- `origem_decisao`

### MODELO_PREDICAO

Controla versoes do modelo de IA.

- `id_modelo`
- `nome_modelo`
- `versao`
- `data_treinamento`
- `metrica_f1`

### PREDICAO_IA

Registra cada previsao feita pelo modelo.

- `id_predicao`
- `id_modelo`
- `id_leitura`
- `probabilidade_on`
- `status_previsto`
- `explicacao`

## Relacionamentos

```mermaid
erDiagram
    CULTURA ||--o{ TALHAO : possui
    TALHAO ||--o{ SENSOR : instala
    TALHAO ||--o{ LEITURA_SENSOR : gera
    LEITURA_SENSOR ||--o| IRRIGACAO : orienta
    MODELO_PREDICAO ||--o{ PREDICAO_IA : gera
    LEITURA_SENSOR ||--o{ PREDICAO_IA : recebe
```

## Cardinalidade

- Uma cultura pode estar em varios talhoes.
- Um talhao pertence a uma cultura.
- Um talhao pode ter varios sensores.
- Uma leitura pertence a um talhao.
- Uma leitura pode gerar uma decisao de irrigacao.
- Um modelo pode gerar varias predicoes.
- Uma leitura pode receber varias predicoes em versoes diferentes do modelo.

## Justificativa

A modelagem separa dados operacionais, decisoes e predicoes. Isso melhora a rastreabilidade, permite auditoria das recomendacoes e evita misturar dado bruto com resultado de IA.

