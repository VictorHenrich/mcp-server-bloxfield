# Roblox FPS MCP Server

Servidor MCP em Python para disponibilizar rules, skills e agents de um projeto Roblox. O conteudo descreve praticas para um FPS multiplayer original, com combate em equipe, classes e objetivos.

## Requisitos

- Python 3.10 ou superior
- `pip`
- Windows: Python Launcher (`py`) ou Python no `PATH`

As dependencias Python estao em [`src/requirements.txt`](src/requirements.txt).

## Rodar

### Windows

Execute na raiz do repositorio:

```bat
run.bat
```

### Linux ou macOS

```sh
bash run.sh
```

O script cria `.venv` na primeira execucao, instala as dependencias e inicia `src/main.py`. Ele reutiliza o ambiente virtual nas execucoes seguintes.

## Instalacao e inicializacao manual

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r src\requirements.txt
.\.venv\Scripts\python.exe src\main.py
```

### Linux ou macOS

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r src/requirements.txt
.venv/bin/python src/main.py
```

## Configuracao

O servidor carrega [`config/server.yml`](config/server.yml), que define nome, transporte, host, porta e quais categorias ficam habilitadas. Por padrao, usa o transporte `streamable-http` em `127.0.0.1:8000`.

Para usar outro arquivo de configuracao:

- PowerShell: `$env:SERVER_CONFIG_PATH = "C:\caminho\server.yml"`
- Linux/macOS: `export SERVER_CONFIG_PATH="/caminho/server.yml"`

Os caminhos de rules, skills e agents sao relativos ao diretorio do arquivo `server.yml`. Os arquivos de conhecimento ficam sob `knowledge/`; os metadados e seus caminhos sao definidos em `config/rules.yml`, `config/skills.yml` e `config/agents.yml`.

## Tools MCP

As categorias habilitadas em `server.yml` registram estes tools:

| Tool | Funcao |
| --- | --- |
| `search_rules` | Busca rules por texto e estado habilitado |
| `load_rule` | Carrega o Markdown de uma rule pelo ID |
| `search_skills` | Busca skills por texto e estado habilitado |
| `load_skill` | Carrega o Markdown de uma skill pelo ID |
| `search_agents` | Busca agents por texto e estado habilitado |
| `load_agent` | Carrega o Markdown de um agent pelo ID |

Com a configuracao padrao, conecte o cliente MCP ao servidor HTTP em `http://127.0.0.1:8000/mcp`.

## Estrutura

```text
config/       Configuracao do servidor e catalogos YAML
knowledge/    Markdown de rules, skills e agents
src/          Servidor MCP, controllers, schemas e services
run.bat       Inicializacao automatizada para Windows
run.sh        Inicializacao automatizada para Linux/macOS
```
