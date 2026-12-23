# DocOps AI Agent

Pipeline de perguntas e respostas sobre documentos em Python, focado em saídas estruturadas, busca híbrida e evals automatizados.
Projeto solo em desenvolvimento inicial: hoje a base da API está pronta e testada; ingestão de PDFs, busca e extração ainda estão no roadmap.

## Funcionalidades

O que já roda hoje:

- Aplicação FastAPI criada por Application Factory (`create_app()` em `src/docops/main.py`)
- Endpoint `GET /health` com contrato de saída validado por Pydantic (`response_model`)
- Configuração tipada com Pydantic Settings, injetada nas rotas via `Depends`
- Teste automatizado do health check com Pytest e TestClient
- Lint com Ruff e CI no GitHub Actions

## Stack

**Python • FastAPI • Pydantic v2 • Uvicorn • Pytest • Ruff**

Dependências já declaradas no `pyproject.toml` para as próximas etapas, ainda sem uso no código: SQLAlchemy, Alembic, psycopg, pgvector e Redis.

## Fluxo da aplicação

Fluxo atual, do que já existe:

```text
GET /health
    ↓
APIRouter (api/health.py)
    ↓
Depends(get_settings) → Settings (Pydantic Settings, cache com lru_cache)
    ↓
HealthResponse validado (status, app_name, environment)
```

Fluxo alvo do pipeline completo (planejado): ingestão e chunking de PDFs → PostgreSQL com pgvector → busca híbrida (vetorial + full-text) → extração com LLM e saída estruturada → validação Pydantic e recusa segura quando não há evidência no documento.

## Contrato da API

`GET /health` — retorna `200` com o corpo validado pelo modelo `HealthResponse`:

```json
{
  "status": "ok",
  "app_name": "DocOps AI Agent",
  "environment": "local"
}
```

## Estrutura

```text
docops-ai-agent/
├── .github/
│   └── workflows/
├── src/
│   └── docops/
│       ├── agents/      (reservado, ainda vazio)
│       ├── api/
│       │   └── health.py
│       ├── core/
│       │   └── config.py
│       ├── db/          (reservado, ainda vazio)
│       ├── rag/         (reservado, ainda vazio)
│       ├── tools/       (reservado, ainda vazio)
│       └── main.py
├── tests/
│   └── test_health.py
├── .env.example         (arquivo vazio por enquanto)
├── .gitignore
├── Dockerfile           (arquivo vazio por enquanto)
├── docker-compose.yml   (arquivo vazio por enquanto)
├── pyproject.toml
└── README.md
```

## Executando localmente

Requer Python 3.12 ou superior.

```bash
git clone https://github.com/murilloalvz/docops-ai-agent.git
cd docops-ai-agent
python -m venv venv
```

Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

Instale o projeto com as dependências de desenvolvimento e suba a API:

```bash
pip install -e ".[dev]"
uvicorn docops.main:app --reload
```

A API fica em `http://127.0.0.1:8000`, com o health check em `/health` e a documentação interativa em `/docs`. Para rodar os testes e o lint:

```bash
pytest
ruff check .
```

`Dockerfile`, `docker-compose.yml` e `.env.example` ainda são arquivos vazios, então `docker compose up` não funciona hoje.

## Status e roadmap

**Já funciona**

- Base da API: Application Factory, APIRouter, injeção de dependência e contrato de saída
- Configuração tipada e validada na subida (fail-fast)
- Teste do health check, Ruff e CI

**Planejado, ainda não implementado**

1. Ingestão e chunking de PDFs
2. PostgreSQL + pgvector e busca híbrida (vetorial + full-text) — um banco só para documentos, metadados e vetores, em vez de um banco vetorial dedicado
3. Extração com LLM, saída estruturada validada por Pydantic e recusa segura quando falta evidência
4. Suíte de evals em Pytest e `docker compose up` funcionando a partir de um clone limpo

## Possíveis evoluções

Metas da suíte de evals quando ela existir — são alvos, não resultados medidos:

| Métrica | O que verifica | Meta | Atual |
| --- | --- | --- | --- |
| Acurácia de extração | Campos iguais ao esperado | >= 90% | - |
| Taxa de recusa segura | Perguntas sem evidência recusadas | >= 95% | - |
| Taxa de alucinação | Afirmações sem suporte no documento | <= 2% | - |
| Latência (p95) | Tempo total da consulta | <= 3 s | - |
| Custo por consulta | Gasto com LLM por requisição | só reportar | - |

## Autor

**Murillo Lourenço**
ADS — FATEC Sorocaba
