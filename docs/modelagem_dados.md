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

## Script de população para demonstração

O script `sql/populate_demo.py` lê `data/dados_sensores.csv` e gera `sql/inserts_demo.sql` com inserts Oracle prontos para execução.

Tabelas populadas pelo script:

- `cultura` — uma linha com a cultura Tomate e limites agronômicos de pH e umidade;
- `talhao` — um talhão de referência vinculado à cultura;
- `sensor` — quatro sensores virtuais (umidade, temperatura, pH, NPK);
- `leitura_sensor` — uma linha por leitura do CSV, com timestamps sequenciais reais;
- `irrigacao` — um registro por leitura, com o status ON/OFF vindo do CSV.

O banco está modelado em SQL compatível com Oracle. Os dados são provenientes de sensores simulados no ESP32/Wokwi. O script gera uma massa de demonstração que sustenta a apresentação do "Ir Além 1" e evidencia o fluxo completo: sensor → CSV → banco Oracle → pipeline de ML → dashboard Streamlit.

```bash
python sql/populate_demo.py
```

