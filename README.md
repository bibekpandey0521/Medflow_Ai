# MediFlow AI

MediFlow AI is a healthcare workflow API built with FastAPI. The backend is organized around API routes, application services, repositories, and SQLAlchemy models, with role-based access control (RBAC) and foundations for AI agents and Model Context Protocol (MCP) tools.

> **Project status:** The API currently exposes a health endpoint at `/api/v1/health`. Authentication, patient, doctor, appointment, administration, agent, and MCP modules are present in the codebase, but their routes are not yet mounted in the API router.

## Architecture

```mermaid
flowchart TB
    Client[API client]
    API[FastAPI application]
    Router[Versioned API router]
    Health[Health endpoint]
    Domain[Planned domain endpoints<br/>auth · patients · doctors · appointments · admin]
    Services[Application services]
    Repos[Repositories]
    DB[(PostgreSQL<br/>SQLAlchemy + Alembic)]
    Agents[Agent layer<br/>patient · doctor · admin]
    LLM[LLM providers<br/>OpenAI · Ollama]
    MCP[MCP server and tools]
    RBAC[Authentication and RBAC]

    Client --> API --> Router
    Router --> Health
    Router -. planned wiring .-> Domain
    Domain --> Services --> Repos --> DB
    Services --> RBAC
    Agents --> Services
    Agents --> LLM
    MCP --> Agents
    MCP --> RBAC
```

## Technology

- Python 3.12+
- FastAPI and Uvicorn
- SQLAlchemy, PostgreSQL, and Alembic
- JWT authentication and Argon2 password hashing dependencies
- Agent and MCP modules, with OpenAI and Ollama provider modules
- `uv` for dependency management (lockfile included)

## Getting started

From the `backend/` directory:

1. Install Python 3.12 and [uv](https://docs.astral.sh/uv/).
2. Create a local environment file:

   ```powershell
   Copy-Item .env.example .env
   ```

3. Edit `.env` and set `DATABASE_URL` to your PostgreSQL connection string before using database-backed modules.
4. Install dependencies and start the API:

   ```powershell
   uv sync
   uv run uvicorn app.main:app --reload
   ```

5. Check the running service at `http://127.0.0.1:8000/api/v1/health`. Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

The health endpoint responds with:

```json
{"status": "ok"}
```

## Database migrations

After setting `DATABASE_URL` in `.env`, apply the Alembic migrations from `backend/`:

```powershell
uv run alembic upgrade head
```

## Repository layout

```text
app/
  agents/       Agent implementations and factory
  api/v1/       Versioned HTTP API routes
  core/         Configuration, security, RBAC, and shared dependencies
  db/           Database session and model metadata
  llm/          LLM provider interfaces and implementations
  mcp/          MCP server, authorization, registry, and tools
  models/       SQLAlchemy data models
  repositories/ Data access layer
  schemas/      Request and response schemas
  seeders/      Initial RBAC data setup
  services/     Application and domain logic
alembic/        Database migrations
tests/          Unit and integration test locations
```

## Development

Run the test suite with:

```powershell
uv run pytest
```

Run Ruff checks with:

```powershell
uv run ruff check .
```

## Configuration

Settings are loaded from environment variables or a local `.env` file. The included `.env.example` lists the current configuration keys. Keep credentials and local environment files out of version control.
