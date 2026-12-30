# MediFlow AI

A learning-focused healthcare backend exploring secure APIs, database-driven authorization and role-aware AI agents using FastAPI and FastMCP.

> **Status:** Early development. Database foundation and RBAC seeding are complete; authentication and clinical features are not yet implemented or verified. Use synthetic data only. Not intended for clinical or production use.

## Objectives

- Build a modular, layered Python backend with shared business logic for REST and MCP.
- Implement authentication using Argon2id password hashing and JWT access tokens (RS256).
- Enforce database-driven role-based access control (RBAC) and resource-level authorization.
- Build doctor, patient and admin agents with permission-filtered tool discovery and execution checks.
- Explore OAuth 2.0, OpenID Connect and alternative token formats such as PASETO later.

## Technology stack

| Component | Technology |
| --- | --- |
| REST API | FastAPI, Uvicorn |
| MCP | FastMCP (planned integration) |
| Database | PostgreSQL |
| ORM / driver | SQLAlchemy 2, Psycopg 3 |
| Migrations | Alembic |
| Configuration | Pydantic Settings |
| Authentication (planned) | PyJWT (RS256), pwdlib (Argon2id) |
| Session management (planned) | Opaque refresh tokens, rotation and revocation |
| Environment | Python 3.12, uv, requirements.txt |

## Architecture

```mermaid
flowchart TD
    Client --> API[FastAPI REST]
    Agents[Role-aware AI agents] --> MCP[FastMCP]
    API --> Auth[Authentication and authorization]
    MCP --> Auth
    Auth --> Services[Shared services]
    Services --> Repos[Repositories]
    Repos --> DB[(PostgreSQL)]
```

This diagram represents the target architecture, not the currently implemented system. Both API and MCP entry points must enforce authorization independently of agent behavior.

## Project structure

```text
mediflow-ai/
└── backend/
    ├── app/
    │   ├── main.py
    │   ├── api/v1/          # REST endpoints and routing
    │   ├── core/            # Configuration, security, dependencies, RBAC
    │   ├── db/              # Declarative base and database sessions
    │   ├── models/          # SQLAlchemy models and audit mixin
    │   ├── schemas/         # Request and response schemas
    │   ├── repositories/    # Data access
    │   ├── services/        # Shared business logic
    │   ├── seeders/         # RBAC baseline data and seed functions
    │   ├── mcp/             # MCP server, registry, authorization and tools
    │   ├── agents/          # Doctor, patient and admin agents
    │   └── llm/             # LLM provider abstractions
    ├── alembic/             # Database migrations
    ├── tests/               # Unit and integration tests
    ├── alembic.ini
    ├── requirements.txt
    ├── .env.example
    └── .gitignore
```

Some modules are scaffolding for future phases.

## Local setup (Windows / Git Bash)

Prerequisites: Python 3.12, uv, PostgreSQL and optionally pgAdmin. Docker is not required.

From the project root:

```bash
cd backend
uv venv --python 3.12
source .venv/Scripts/activate
uv pip install -r requirements.txt --link-mode=copy
```

Create a local PostgreSQL database named `mediflow_db`. Copy the environment template:

```bash
cp .env.example .env
```

Configure `.env` using your own local credentials:

```dotenv
APP_NAME="MediFlow AI"
APP_ENV=development
DEBUG=true
DATABASE_URL=postgresql+psycopg://YOUR_USER:YOUR_PASSWORD@localhost:5432/mediflow_db
```

URL-encode special characters in database credentials. Never commit `.env`, real credentials or private signing keys. Use a dedicated least-privilege database account outside local learning environments.

### Apply migrations and seed RBAC

```bash
uv run --no-sync alembic upgrade head
uv run --no-sync python -m app.seeders.main
```

Expected baseline counts:

```sql
SELECT
    (SELECT COUNT(*) FROM roles) AS total_roles,
    (SELECT COUNT(*) FROM permissions) AS total_permissions,
    (SELECT COUNT(*) FROM role_permissions) AS total_mappings;
```

Expected result: `3 | 17 | 17`.

The development seeder adds missing baseline records. Re-running it can restore deliberately removed permission mappings; it is not a production permission synchronization mechanism.

### Run the API

```bash
uv run --no-sync uvicorn app.main:app --reload
```

- Swagger UI: http://127.0.0.1:8000/docs
- Health endpoint: http://127.0.0.1:8000/api/v1/health

## Database and RBAC

Implemented tables: `users`, `roles`, `permissions`, `user_roles`, `role_permissions` (plus Alembic's version table). The mapping tables use composite primary keys. The reusable audit mixin provides `created_at`, `created_by`, `updated_at` and `updated_by` fields.

| Role | Baseline permissions | Intended access boundary |
| --- | ---: | --- |
| Doctor | 7 | Assigned patients and related clinical resources |
| Patient | 4 | Own records, prescriptions and appointments |
| Admin | 6 | User and role administration; no default clinical access |

<details>
<summary>Baseline permission matrix</summary>

| Permission | Doctor | Patient | Admin |
| --- | :---: | :---: | :---: |
| patient.read_assigned | Yes | — | — |
| medical_record.read_assigned | Yes | — | — |
| medical_record.read_own | — | Yes | — |
| medical_record.create | Yes | — | — |
| prescription.create | Yes | — | — |
| prescription.read_assigned | Yes | — | — |
| prescription.read_own | — | Yes | — |
| appointment.create | — | Yes | — |
| appointment.read_own | — | Yes | — |
| appointment.read_assigned | Yes | — | — |
| appointment.update_assigned | Yes | — | — |
| user.create | — | — | Yes |
| user.read | — | — | Yes |
| user.update | — | — | Yes |
| role.read | — | — | Yes |
| role.assign | — | — | Yes |
| permission.read | — | — | Yes |

</details>

These are seeded policy definitions, not proof of runtime enforcement. Role assignment must also prevent unauthorized privilege escalation.

## Security design (planned)

- Argon2id password hashing; never store plaintext passwords.
- Short-lived RS256 JWT access tokens (initial target: 15 minutes), with fixed algorithm and issuer, audience, expiry and subject validation.
- Keep private signing keys secret; distribute verification keys through a planned JWKS mechanism.
- Store only hashes of opaque refresh tokens; implement rotation, revocation and replay handling.
- Load active users and effective permissions from the database rather than trusting stale token roles.
- Check permissions at tool discovery and again at execution; enforce patient ownership and doctor assignment in shared services.
- Avoid medical data in tokens and logs; implement audit logging, HTTPS and security tests before any real deployment.
- Add OAuth 2.0 / OIDC using appropriate standards and identity providers; JWT alone does not implement OAuth.

## Development roadmap

- [x] Modular project scaffolding
- [x] Environment configuration and PostgreSQL connection
- [x] SQLAlchemy base and session management
- [x] Alembic migrations and audit mixin
- [x] RBAC models and ORM relationships
- [x] Seed 3 roles, 17 permissions and 17 mappings
- [ ] Verify seeder idempotency and full permission matrix
- [ ] Phase 8.1: Argon2id password hashing and verification
- [ ] RSA key generation and JWT configuration
- [ ] JWT creation and validation
- [ ] Refresh token model, rotation and revocation
- [ ] User repository, authentication service and login APIs
- [ ] Current-user dependency and runtime RBAC enforcement
- [ ] Clinical models, services and resource-level authorization
- [ ] FastMCP authentication and permission-filtered tools
- [ ] Doctor, patient and admin agents and LLM providers
- [ ] OAuth 2.0 / OIDC integration and JWKS
- [ ] Audit logging, automated tests and deployment hardening
- [ ] Optional PASETO exploration


