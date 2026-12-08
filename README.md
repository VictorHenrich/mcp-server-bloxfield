# Roblox FPS MCP Server

Servidor MCP em Python para disponibilizar rules, skills, agents e especificacoes em Markdown de projetos Roblox.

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

Os caminhos dos catalogos de rules, skills e agents sao relativos ao diretorio do arquivo `server.yml`. Os documentos ficam sob o diretorio `knowledge.base_directory`. O caminho de cada categoria e seu estado habilitado sao configurados em `server.yml`; os metadados de rules, skills e agents ficam em `config/rules.yml`, `config/skills.yml` e `config/agents.yml`.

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
| `create_project_specification` | Cria uma especificacao Markdown com metadados |
| `read_project_specification` | Le uma especificacao por projeto, categoria e ID |
| `search_project_specifications` | Pesquisa especificacoes por conteudo e metadados |

Com a configuracao padrao, conecte o cliente MCP ao servidor HTTP em `http://127.0.0.1:8000/mcp`.

## Especificacoes de projeto

As especificacoes sao criadas sob `<knowledge.base_directory>/<knowledge.project_specifications.path>/<project_id>/<category>/<specification_id>.md`. O servidor cria as pastas quando necessario. Configure o caminho e habilite ou desabilite esse recurso em `knowledge.project_specifications` no `server.yml`. IDs de projeto e documento aceitam letras minusculas, numeros e hifens. As categorias aceitas sao `overview`, `specifications`, `systems`, `architecture`, `decisions` e `tasks`; os status aceitos sao `draft`, `active`, `planned`, `accepted` e `deprecated`.

Use `create_project_specification` para fornecer o ID do projeto, categoria, ID e nome do documento, conteudo Markdown e metadados opcionais (`version`, `status`, `tags`, `dependencies`). A criacao nao sobrescreve arquivos: IDs devem ser unicos dentro do projeto e categoria. Use `search_project_specifications` para localizar documentos e `read_project_specification` para ler o documento e seus metadados.

O documento tambem fica disponivel como resource MCP em `project-spec://{project_id}/{category}/{specification_id}`. As especificacoes sao carregadas sob demanda, nao durante a inicializacao do servidor.

Para executar os testes da camada de especificacoes:

```sh
python -m unittest discover -s src
```

## Estrutura

```text
config/       Configuracao do servidor e catalogos YAML
knowledge/    Markdown compartilhado e especificacoes criadas por projeto
src/          Servidor MCP, controllers, schemas e services
run.bat       Inicializacao automatizada para Windows
run.sh        Inicializacao automatizada para Linux/macOS
```
