# Med Control
 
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
- [Versionamento](#-versionamento)
 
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
 
Os dados são armazenados localmente em um banco de dados **SQLite**, garantindo persistência das informações sem necessidade de internet, servidores externos ou cadastros em plataformas. A aplicação funciona completamente offline.
 
A solução é simples, objetiva e pode ser operada por cuidadores, familiares ou pelo próprio idoso com um mínimo de familiaridade com o terminal.
 
---
 
## Público-alvo
 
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
 
---
 
## Tecnologias Utilizadas
 
| Tecnologia | Versão | Finalidade |
|---|---|---|
| Python | 3.11+ | Linguagem principal da aplicação |
| SQLite | nativo | Banco de dados local via módulo `sqlite3` |
| pytest | 8.3.5 | Framework de testes automatizados |
| ruff | 0.9.10 | Lint e análise estática do código |
| GitHub Actions | — | Pipeline de integração contínua (CI) |
 
> O SQLite é um banco de dados embutido no Python — não é necessário instalar nenhum servidor ou serviço externo.
 
---
 
## Estrutura do Projeto
 
```
med-control/
├── src/                          # Código-fonte principal
│   ├── __init__.py               # Torna src/ um pacote Python
│   ├── cli.py                    # Interface de linha de comando (menus e interação)
│   ├── database.py               # Conexão, configuração e inicialização do SQLite
│   └── medicamentos.py           # Regras de negócio: CRUD e validações
├── tests/                        # Testes automatizados
│   ├── __init__.py               # Torna tests/ um pacote Python
│   └── test_medicamentos.py      # 22 casos de teste com pytest
├── .github/
│   └── workflows/
│       └── ci.yml                # Pipeline de CI com GitHub Actions
├── dados/                        # Criado automaticamente em execução (ignorado pelo git)
│   └── medicamentos.db           # Banco de dados SQLite (gerado na primeira execução)
├── .gitignore                    # Arquivos ignorados pelo git
├── CHANGELOG.md                  # Histórico de versões e mudanças
├── LICENSE                       # Licença MIT
├── pyproject.toml                # Manifesto do projeto, versão e configurações
├── requirements.txt              # Dependências de desenvolvimento
└── README.md                     # Este arquivo
```
 
### Responsabilidade de cada arquivo de código
 
**`src/database.py`** — gerencia a conexão com o banco SQLite. Cria a pasta `dados/` automaticamente se não existir, configura o banco com `PRAGMA WAL` (proteção contra corrupção) e `PRAGMA foreign_keys`, e contém a função que inicializa a tabela `medicamentos` na primeira execução.
 
**`src/medicamentos.py`** — contém toda a lógica de negócio da aplicação. Implementa as operações de cadastrar, listar, marcar como tomado, remover e resetar. Inclui validações de entrada (campos obrigatórios, formato de horário HH:MM via regex, tamanho máximo de campos) e proteção contra SQL injection via parâmetros posicionais.
 
**`src/cli.py`** — implementa a interface de linha de comando. Exibe o menu, lê a entrada do usuário, chama as funções de `medicamentos.py` e exibe as respostas formatadas no terminal.
 
---
 
## Instalação
 
### Pré-requisitos
 
- Python 3.11 ou superior
- Git
 
Para verificar sua versão do Python:
 
```bash
python3 --version
```
 
### Passo a passo
 
**1. Clone o repositório:**
 
```bash
git clone https://github.com/PhhS2/med-control.git
cd med-control
```
 
**2. Crie e ative um ambiente virtual** (recomendado para não afetar o Python do sistema):
 
```bash
# Criar o ambiente virtual
python3 -m venv venv
 
# Ativar no Linux/macOS
source venv/bin/activate
 
# Ativar no Windows
venv\Scripts\activate
```
 
Você saberá que está ativo quando o terminal exibir `(venv)` no início da linha.
 
**3. Instale as dependências:**
 
```bash
pip install -r requirements.txt
```
 
> Para sair do ambiente virtual depois: `deactivate`
 
---
 
## Execução
 
Com o ambiente virtual ativo, dentro da pasta do projeto:
 
```bash
python -m src.cli
```
 
Na primeira execução, o banco de dados será criado automaticamente em `dados/medicamentos.db`. Nenhuma configuração adicional é necessária.
 
---
 
## 🖥 Exemplo de Uso
 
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
  0. Sair
--------------------------------------------------
Escolha uma opção:
```
 
### Cadastrando um medicamento
 
```
--------------------------------------------------
  CADASTRAR MEDICAMENTO
--------------------------------------------------
Nome do medicamento: Losartana
Dose (ex: 1 comprimido, 5ml): 50mg
Horário (ex: 08:00): 08:00
 
 Medicamento 'Losartana' cadastrado com sucesso! (ID: 1)
```
 
### Listando os medicamentos do dia
 
```
--------------------------------------------------
  MEDICAMENTOS DO DIA
--------------------------------------------------
  [1] Losartana    | 50mg   | 08:00 | Tomado
  [2] Metformina   | 500mg  | 12:00 | Pendente
  [3] Atenolol     | 25mg   | 20:00 | Pendente
```
 
### Validação de entrada incorreta
 
```
Nome do medicamento: Losartana
Dose (ex: 1 comprimido, 5ml): 50mg
Horário (ex: 08:00): 25:99
 
Erro: O horário deve estar no formato HH:MM (ex: 08:00, 22:30).
```
 
---
 
## Testes Automatizados
 
O projeto possui **22 casos de teste** organizados em três categorias:
 
### Executar os testes
 
```bash
pytest --tb=short -v
```
 
### Categorias de teste
 
**Caminho feliz** — verifica que as operações funcionam corretamente com dados válidos:
- Cadastro completo de medicamento
- Listagem ordenada por horário
- Marcação como tomado
- Remoção de medicamento existente
- Reset do dia
 
**Entradas inválidas** — garante que a aplicação rejeita dados incorretos:
- Nome, dose ou horário vazios
- Horário em formato inválido (`8h`, `25:00`, `08:99`)
- Nome ou dose com tamanho acima do limite permitido
 
**Casos limite** — testa comportamentos em situações extremas:
- Operações com IDs inexistentes (retornam `False` sem lançar erro)
- Banco de dados vazio
- Entradas com espaços extras (são normalizadas automaticamente)
- IDs zero ou negativos (rejeitados com `ValueError`)
- SQL injection (tratado como texto comum, banco permanece intacto)
 
### Saída esperada dos testes
 
```
tests/test_medicamentos.py::test_cadastrar_medicamento_com_sucesso PASSED
tests/test_medicamentos.py::test_listar_retorna_medicamentos_cadastrados PASSED
tests/test_medicamentos.py::test_marcar_como_tomado PASSED
tests/test_medicamentos.py::test_remover_medicamento_existente PASSED
tests/test_medicamentos.py::test_resetar_dia_desmarca_todos PASSED
tests/test_medicamentos.py::test_listar_ordenado_por_horario PASSED
tests/test_medicamentos.py::test_cadastrar_nome_vazio_levanta_erro PASSED
...
22 passed in 0.45s
```
 
---
 
## Lint e Análise Estática
 
O projeto usa o **ruff** para verificação estática do código. O ruff analisa problemas de estilo, imports não utilizados, variáveis indefinidas e inconsistências de formatação.
 
### Executar o lint
 
```bash
ruff check src/ tests/
```
 
### Configuração
 
As regras estão definidas no `pyproject.toml`:
 
```toml
[tool.ruff.lint]
select = ["E", "F", "W", "I"]
```
 
- `E` — erros de estilo (PEP 8)
- `F` — erros lógicos (variáveis não usadas, imports faltando)
- `W` — avisos gerais
- `I` — ordenação de imports
 
---
 
## Integração Contínua
 
O projeto usa **GitHub Actions** para rodar automaticamente lint e testes a cada `push` ou `pull request` na branch `main`.
 
### O que a pipeline faz
 
1. Faz o checkout do repositório
2. Configura o Python 3.11
3. Instala as dependências (`pip install -r requirements.txt`)
4. Executa o lint com ruff (`ruff check src/ tests/`)
5. Executa os testes com pytest (`pytest --tb=short -v`)
 
Se qualquer etapa falhar, o build é marcado como ❌ e o merge é bloqueado. Se tudo passar, o build fica ✅ e o badge no topo deste README é atualizado automaticamente.
 
O arquivo de configuração está em `.github/workflows/ci.yml`.
 
---
 
## Versionamento
 
Este projeto segue o padrão de **versionamento semântico** (`MAJOR.MINOR.PATCH`):
 
- `MAJOR` — mudanças incompatíveis com versões anteriores
- `MINOR` — novas funcionalidades compatíveis
- `PATCH` — correções de bugs
 
**Versão atual: `1.0.0`**

## 🐳 Deploy — Executar via Docker

[![Docker Hub](https://img.shields.io/badge/Docker%20Hub-phhs2%2Fcontrole--de--medicamentos-blue?logo=docker)](https://hub.docker.com/r/phhs2/controle-de-medicamentos)

Qualquer pessoa pode rodar a aplicação sem instalar Python:

```bash
docker pull phhs2/controle-de-medicamentos:1.0.0
docker run -it phhs2/controle-de-medicamentos:1.0.0
```

**2. Faz commit e push na main:**

```bash
git checkout main
git add README.md
git commit -m "docs: adiciona link do deploy no Docker Hub"
git push origin main
```

**3. Confere ele** — abre no navegador:
https://hub.docker.com/r/phhs2/controle-de-medicamentos
 
---
 
