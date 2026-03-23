# Cockpith Data Processor

Pipeline de padronização de arquivos Excel (`.xlsx`) para CSV, desenvolvido para processar dados cadastrais de múltiplos estados do Nordeste brasileiro.

---

## Problema resolvido

Arquivos Excel recebidos de diferentes fontes chegam com formatações inconsistentes: CNPJ/CPF com máscara, CEP com hífen, telefones com parênteses e espaços, valores numéricos com sufixo `.0` gerado pelo Excel. Este pipeline normaliza tudo para um CSV limpo e padronizado, pronto para ingestão em sistemas downstream.

---

## Tecnologias

| Tecnologia | Versão | Uso |
|---|---|---|
| Python | 3.11+ | Linguagem principal |
| pandas | 2.0+ | Leitura de Excel e manipulação de DataFrames |
| openpyxl | 3.1+ | Engine de leitura de arquivos `.xlsx` |
| pytest | 8.0+ | Suíte de testes unitários |
| python-dotenv | 1.0+ | Carregamento de variáveis de ambiente via `.env` |
| Docker | — | Containerização e portabilidade |

---

## Estrutura do projeto

```
padronizar_cockpith/
├── src/
│   ├── main.py          # Entrypoint — inicia o pipeline e propaga exit code
│   ├── config.py        # Configuração centralizada via variáveis de ambiente
│   ├── logger.py        # Logger estruturado (console + arquivo de auditoria)
│   ├── sanitizer.py     # Limpeza e normalização de valores individuais
│   ├── reader.py        # Leitura do Excel com validação de schema
│   ├── transformer.py   # Aplicação da sanitização e renomeação de colunas
│   ├── writer.py        # Persistência do CSV + checksum SHA-256
│   └── processor.py     # Orquestrador do pipeline completo
├── tests/
│   ├── test_sanitizer.py
│   ├── test_reader.py
│   └── test_transformer.py
├── .env.example         # Template de variáveis de ambiente
├── Dockerfile
├── Makefile
└── requirements.txt
```

---

## Como usar

### 1. Pré-requisitos

- Python 3.11+
- pip

### 2. Instalação

```bash
pip install -r requirements.txt
```

### 3. Configuração

Copie o arquivo de exemplo e ajuste os caminhos:

```bash
cp .env.example .env
```

Variáveis disponíveis:

```env
INPUT_DIR=./raw_data        # Diretório com os arquivos .xlsx de entrada
OUTPUT_DIR=./data_processed # Diretório onde os CSVs serão salvos
LOG_FILE=./auditoria.log    # Caminho do arquivo de log
LOG_LEVEL=INFO              # Nível de log: DEBUG, INFO, WARNING, ERROR
```

> Se as variáveis não forem definidas, o pipeline usa os caminhos relativos `raw_data/` e `data_processed/` como padrão.

### 4. Executar

```bash
py src/main.py
```

O processo retorna `exit code 0` em sucesso e `exit code 1` se qualquer arquivo falhar.

---

## Executar com Docker

```bash
# Build
docker build -t cockpith-processor .

# Run — monta os diretórios de dados como volumes
docker run --rm \
  -v "./raw_data:/app/raw_data" \
  -v "./data_processed:/app/data_processed" \
  cockpith-processor
```

---

## Testes

```bash
py -m pytest tests/ -v
```

Cobertura atual: **21 testes** distribuídos em 3 módulos.

| Módulo | Testes |
|---|---|
| `test_sanitizer.py` | Remoção de máscaras, sufixo `.0`, valores nulos |
| `test_reader.py` | Validação de schema, colunas ausentes, arquivo inexistente |
| `test_transformer.py` | Renomeação de colunas, sanitização integrada, nulos |

---

## Schema esperado

### Entrada (`.xlsx`)

| Coluna | Descrição |
|---|---|
| `DOCUMENTO` | CNPJ ou CPF (com ou sem máscara) |
| `CEP` | CEP (com ou sem hífen) |
| `NUMERO` | Número do endereço |
| `TELEFONE1` | Telefone (com ou sem formatação) |

### Saída (`.csv`)

| Coluna | Descrição |
|---|---|
| `DOCUMENTO` | Apenas dígitos |
| `CEP` | Apenas dígitos |
| `NUMERO` | Apenas dígitos |
| `TELEFONE` | Apenas dígitos |

---

## Segurança e conformidade LGPD

- Os diretórios `raw_data/` e `data_processed/` estão no `.gitignore` — dados reais nunca são versionados.
- Cada arquivo gerado tem seu **checksum SHA-256** registrado no log de auditoria, garantindo rastreabilidade de integridade.
- O arquivo `auditoria.log` registra timestamp, nível, arquivo processado e hash de cada operação.
- Nenhum segredo ou caminho absoluto está hardcoded no código-fonte.

---

## Makefile

```bash
make run          # Executa o pipeline localmente
make test         # Roda os testes
make docker-build # Build da imagem Docker
make docker-run   # Executa via Docker
make clean        # Remove __pycache__ e artefatos de build
```
