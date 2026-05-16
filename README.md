# Med Control

![CI](https://github.com/PhhS2/controle-de-medicamentos/actions/workflows/ci.yml/badge.svg)
![Versão](https://img.shields.io/badge/versão-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11+-green)
![Licença](https://img.shields.io/badge/licença-MIT-lightgrey)
![Testes](https://img.shields.io/badge/testes-33%20casos-brightgreen)
[![Docker Hub](https://img.shields.io/badge/Docker%20Hub-phhs2%2Fcontrole--de--medicamentos-blue?logo=docker)](https://hub.docker.com/r/phhs2/controle-de-medicamentos)

## 🐳 Deploy — Executar via Docker

Qualquer pessoa pode rodar a aplicação sem instalar Python:

```bash
docker pull phhs2/controle-de-medicamentos:1.0.0
docker run -it phhs2/controle-de-medicamentos:1.0.0
```

> Link público: https://hub.docker.com/r/phhs2/controle-de-medicamentos

---

## 📋 Índice

- [Descrição do Problema](#-descrição-do-problema)
- [Proposta de Solução](#-proposta-de-solução)
- [Público-alvo](#-público-alvo)
- [Funcionalidades](#-funcionalidades)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Instalação](#-instalação)
- [Execução](#-execução)
- [Exemplo de Uso](#-exemplo-de-uso)
- [Testes Automatizados](#-testes-automatizados)
- [Lint e Análise Estática](#-lint-e-análise-estática)
- [Integração Contínua](#-integração-contínua)
- [Integração com API OpenFDA](#-integração-com-api-openfda)
- [Versionamento](#-versionamento)
- [Autor](#-autor)
- [Licença](#-licença)

---

## Descrição do Problema

O Brasil possui mais de 32 milhões de idosos, e grande parte desse grupo faz uso contínuo de múltiplos medicamentos para controle de doenças crônicas como hipertensão, diabetes e doenças cardiovasculares. O gerenciamento diário desses remédios é um desafio real e frequente.

Problemas comuns enfrentados por idosos e seus cuidadores:

- **Esquecimento de doses:** o idoso não lembra se já tomou o remédio ou não
- **Dupla medicação:** ao esquecer que já tomou, toma o remédio novamente, o que pode ser perigoso
- **Dificuldade de organização:** quando há muitos medicamentos em horários diferentes, fica difícil acompanhar sem uma ferramenta de apoio
- **Falta de registro:** sem histórico, o cuidador ou familiar não consegue verificar se o remédio foi administrado

Esse cenário pode resultar em complicações de saúde sérias, internações desnecessárias e piora da qualidade de vida do idoso.

---

## Proposta de Solução

O **Med Control** é uma aplicação de linha de comando (CLI) desenvolvida em Python que resolve diretamente esse problema. Com ela, é possível:

- Cadastrar todos os medicamentos que o idoso usa, com nome, dose e horário
- Visualizar de forma clara quais remédios estão pendentes e quais já foram tomados no dia
- Marcar cada medicamento como tomado conforme o horário chega
- Remover medicamentos que não são mais utilizados
- Resetar o controle diário para começar um novo dia
- Consultar informações reais sobre medicamentos via API OpenFDA

Os dados são armazenados localmente em um banco de dados **SQLite**, garantindo persistência das informações sem necessidade de internet, servidores externos ou cadastros em plataformas. A aplicação funciona completamente offline.

---

##  Público-alvo

- Idosos que fazem uso contínuo de medicamentos
- Cuidadores profissionais ou voluntários de idosos
- Familiares responsáveis pelo acompanhamento da medicação de um parente

---

## Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| Cadastrar medicamento | Registra nome, dose e horário de um medicamento no banco de dados |
| Listar medicamentos do dia | Exibe todos os medicamentos cadastrados, ordenados por horário, com status de tomado ou pendente |
| Marcar como tomado | Atualiza o status de um medicamento para "tomado" pelo seu ID |
| Remover medicamento | Exclui permanentemente um medicamento do banco de dados |
| Resetar o dia | Desmarca todos os medicamentos para iniciar o controle de um novo dia |
| Consultar OpenFDA | Busca informações reais sobre o medicamento (nome genérico, fabricante, advertências) |

---

## Tecnologias Utilizadas

| Tecnologia | Versão | Finalidade |
|---|---|---|
| Python | 3.11+ | Linguagem principal da aplicação |
| SQLite | nativo | Banco de dados local via módulo `sqlite3` |
| OpenFDA API | — | Consulta de informações reais sobre medicamentos |
| pytest | 8.3.5 | Framework de testes automatizados |
| ruff | 0.9.10 | Lint e análise estática do código |
| GitHub Actions | — | Pipeline de integração contínua (CI) |
| Docker | — | Containerização e deploy |

---

## Estrutura do Projeto

```
controle-de-medicamentos/
├── src/
│   ├── __init__.py
│   ├── cli.py                      # Interface de linha de comando
│   ├── database.py                 # Conexão e inicialização do SQLite
│   ├── medicamentos.py             # Regras de negócio: CRUD e validações
│   └── api_medicamentos.py         # Integração com a API OpenFDA
├── tests/
│   ├── __init__.py
│   ├── test_medicamentos.py        # 22 testes unitários
│   └── test_integracao_api.py      # 11 testes de integração com mock
├── .github/
│   └── workflows/
│       └── ci.yml                  # Pipeline de CI com GitHub Actions
├── dados/                          # Criado automaticamente (ignorado pelo git)
├── .gitignore
├── CHANGELOG.md
├── Dockerfile
├── LICENSE
├── pyproject.toml
├── requirements.txt
└── README.md
```

**`src/database.py`** — gerencia a conexão com o banco SQLite. Configura `PRAGMA WAL` e `PRAGMA foreign_keys` e inicializa a tabela na primeira execução.

**`src/medicamentos.py`** — toda a lógica de negócio. Validações de entrada, formato de horário via regex e proteção contra SQL injection via parâmetros posicionais.

**`src/cli.py`** — interface de linha de comando com menu interativo.

**`src/api_medicamentos.py`** — integração com a API OpenFDA. Trata erros de rede, timeout e respostas inválidas.

---

## Instalação

### Pré-requisitos

- Python 3.11 ou superior
- Git

```bash
python3 --version
```

### Passo a passo

**1. Clone o repositório:**

```bash
git clone https://github.com/PhhS2/controle-de-medicamentos.git
cd controle-de-medicamentos
```

**2. Crie e ative um ambiente virtual:**

```bash
python3 -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows
```

**3. Instale as dependências:**

```bash
pip install -r requirements.txt
```

---

##  Execução

```bash
python -m src.cli
```

Na primeira execução, o banco de dados será criado automaticamente em `dados/medicamentos.db`.

---

## Exemplo de Uso

### Menu principal

```
==================================================
     CONTROLADOR DE MEDICAMENTOS PARA IDOSOS
==================================================
  1. Cadastrar medicamento
  2. Listar medicamentos do dia
  3. Marcar medicamento como tomado
  4. Remover medicamento
  5. Resetar dia (desmarcar todos)
  6. Consultar informações de um medicamento 
  0. Sair
--------------------------------------------------
```

### Cadastrando um medicamento

```
Nome do medicamento: Losartana
Dose (ex: 1 comprimido, 5ml): 50mg
Horário (ex: 08:00): 08:00

Medicamento 'Losartana' cadastrado com sucesso! (ID: 1)
```

### Listando os medicamentos do dia

```
  [1] Losartana    | 50mg   | 08:00 |  Tomado
  [2] Metformina   | 500mg  | 12:00 |  Pendente
  [3] Atenolol     | 25mg   | 20:00 |  Pendente
```

### Consultando informações na OpenFDA

```
🔍 Consultando OpenFDA...

  📋 INFORMAÇÕES: LOSARTAN
  Nome genérico  : LOSARTAN POTASSIUM
  Nome comercial : COZAAR
  Fabricante     : Merck Sharp & Dohme LLC
  Via            : ORAL
    Advertências: Fetal toxicity: When pregnancy is detected...
```

### Validação de entrada incorreta

```
Horário (ex: 08:00): 25:99
 Erro: O horário deve estar no formato HH:MM (ex: 08:00, 22:30).
```

---

## Testes Automatizados

O projeto possui **33 casos de teste**:

```bash
pytest --tb=short -v
```

### Testes unitários (22) — `test_medicamentos.py`

- Caminho feliz: cadastro, listagem, marcação, remoção, reset
- Entradas inválidas: nome/dose/horário vazios, formato inválido, tamanho máximo
- Casos limite: IDs inexistentes, banco vazio, espaços extras, SQL injection

### Testes de integração (11) — `test_integracao_api.py`

Validam a comunicação com a OpenFDA usando **mock** (sem internet):

- Medicamento encontrado retorna dados corretos
- Medicamento não encontrado retorna `encontrado: False`
- HTTP 404 tratado como sem resultado
- Erros de conexão e HTTP 500 levantam `ErroAPI`
- JSON inválido levanta `ErroAPI`
- Nome vazio levanta `ValueError`
- Advertências truncadas em 300 caracteres

---

## 🔍 Lint e Análise Estática

```bash
ruff check src/ tests/
```

Regras configuradas no `pyproject.toml`: `E`, `F`, `W`, `I`.

---

## ⚙️ Integração Contínua

O projeto usa **GitHub Actions** rodando automaticamente em `push` e `pull_request` nas branches `main` e `entrega-intermediaria`.

**Passos da pipeline:**
1. Checkout do repositório
2. Setup Python 3.11
3. `pip install -r requirements.txt`
4. `ruff check src/ tests/`
5. `pytest --tb=short -v`

---

##  Integração com API OpenFDA

Na etapa intermediária foi integrada a API pública **OpenFDA** (U.S. Food and Drug Administration).

- **Endpoint:** `https://api.fda.gov/drug/label.json`
- **Gratuita:** sem necessidade de chave de API
- **Dados retornados:** nome genérico, nome comercial, fabricante, via de administração e advertências
- **Branch:** `entrega-intermediaria` — [Issue #2](https://github.com/PhhS2/controle-de-medicamentos/issues/2)

---

## Versionamento

Este projeto segue o padrão **MAJOR.MINOR.PATCH**:

- `MAJOR` — mudanças incompatíveis
- `MINOR` — novas funcionalidades compatíveis
- `PATCH` — correções de bugs

**Versão atual: `1.0.0`**

Histórico completo: [CHANGELOG.md](CHANGELOG.md)

---

##  Autor

**Paulo Henrique** — [github.com/PhhS2](https://github.com/PhhS2)

---
