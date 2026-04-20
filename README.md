# Template de Projeto de Engenharia de Dados

Este é um template profissional para projetos de Engenharia de Dados utilizando Python, seguindo as melhores práticas de desenvolvimento de software.

## 🚀 Tecnologias Utilizadas

- **Gerenciamento de Dependências**: [Poetry](https://python-poetry.org/)
- **Qualidade de Código**: [Ruff](https://astral.sh/ruff) (Lint & Format), [Mypy](https://mypy-lang.org/) (Type Checking)
- **Testes**: [Pytest](https://docs.pytest.org/)
- **Configuração**: [Pydantic Settings](https://docs.pydantic.dev/latest/usage/pydantic_settings/)
- **Logging**: [Loguru](https://github.com/Delgan/loguru)
- **Infra Local**: [Docker Compose](https://docs.docker.com/compose/)

## 📁 Estrutura do Projeto

```text
.
├── config/                 # Arquivos de configuração (YAML, JSON)
├── data/                   # Camadas de dados (ignoradas pelo git)
│   ├── raw/                # Dados brutos
│   ├── processed/          # Dados limpos/transformados
│   └── refined/            # Dados prontos para consumo (Analytics)
├── docker/                 # Dockerfiles e infra local
├── src/                    # Código fonte (Layout src/)
│   └── template_project/   # Pacote principal
│       ├── core/           # Configurações e classes base
│       ├── ingest/         # Lógica de ingestão (APIs, DBs, Files)
│       ├── transform/      # Lógica de negócio e transformações
│       ├── load/           # Escrita em destinos (Data Lake, DW)
│       └── utils/          # Helpers compartilhados
├── tests/                  # Suite de testes
└── Makefile                # Atalhos para comandos comuns
```

## 🛠️ Como Iniciar

1. **Instale o Poetry** (caso não tenha):
   ```bash
   pip install poetry
   ```

2. **Instale as dependências**:
   ```bash
   make install
   ```

3. **Configure as variáveis de ambiente**:
   ```bash
   cp .env.example .env
   ```

4. **Inicie a infraestrutura local (opcional)**:
   ```bash
   docker-compose up -d
   ```

## ⌨️ Comandos Úteis

| Comando | Descrição |
|---------|-----------|
| `make install` | Instala dependências e configura pre-commit |
| `make test` | Executa a suite de testes |
| `make lint` | Verifica a qualidade do código |
| `make format` | Formata o código automaticamente |
| `make clean` | Limpa arquivos temporários |

## 🛡️ Qualidade de Código

Este projeto utiliza **pre-commit hooks** para garantir que todo código commitado esteja formatado e sem erros básicos. Ao rodar `make install`, os hooks serão configurados automaticamente.

## 🔄 Executando o Pipeline

```bash
poetry run run-pipeline
```

## 🐳 Docker (Infraestrutura Local)

O `docker-compose.yml` inclui:
- **PostgreSQL 15**: Banco relacional para desenvolvimento
- **MinIO**: Armazenamento compatível com S3

```bash
docker-compose up -d     # Iniciar
docker-compose down       # Parar
```

## 🤝 Contribuindo

1. Crie uma branch a partir de `main`: `git checkout -b feature/minha-feature`
2. Faça suas alterações e rode `make lint` e `make test`
3. Abra um Pull Request

## 📄 Licença

Este projeto está licenciado sob a licença MIT — veja o arquivo [LICENSE](LICENSE) para detalhes.
