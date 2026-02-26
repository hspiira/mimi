# Agent Guidelines for Mimi

This document defines how all agents (AI or human) should work on this codebase. Follow it when adding features, fixing bugs, refactoring, or reviewing code.

**Architecture, domain invariants, state machines, and implementation guardrails:** See **[docs/PLANNING_SUMMARY.md](PLANNING_SUMMARY.md)**. That document is the single source of truth for the stable lifecycle, invariants, and non-goals.

---

## 1. Design Principles (KISS, DRY, SOLID)

### KISS (Keep It Simple)

- No workflow engine, event sourcing, CQRS, or microservices in Phase 1.
- Introduce abstraction only when a second implementation exists or is planned (e.g. storage: local vs S3), or when testing requires a double.
- Prefer concrete implementations until abstraction is justified.

### DRY (Don't Repeat Yourself)

- Single source of truth for config (`Settings`), status enums, LPO numbering format, validation rules, and exception→HTTP mapping.
- Reuse use cases and repositories; do not duplicate logic in routes or across layers.
- Avoid duplication: validation rules live in domain or Pydantic schemas, not repeated in routes and infra.

### SOLID

- **S – Single Responsibility:** Each module/class has one reason to change. Use cases do one workflow; repositories do persistence only.
- **O – Open/Closed:** Extend via new implementations and configuration; use protocols so new behaviour can be added without changing callers.
- **L – Liskov Substitution:** Implementations of an interface must be substitutable.
- **I – Interface Segregation:** Small, focused interfaces (e.g. `ISupplierRepository`, `ILpoNumberGenerator`). Introduce protocols when a second implementation exists or testing requires it.
- **D – Dependency Inversion:** Depend on abstractions (protocols in `app.application.interfaces`). Wiring happens in the composition root (`app.api.v1.dependencies`).

### OOP

- Composition over inheritance; prefer injecting dependencies over deep inheritance.
- Tell, don't ask: call methods that encapsulate behaviour (e.g. `lpo_service.issue_lpo(...)`).
- Domain entities and value objects can carry behaviour where it clarifies the domain.

---

## 2. Architecture and Layers

The project uses a **layered architecture**. Respect boundaries and dependencies.

| Layer | Location | Responsibility | May depend on |
|-------|----------|-----------------|---------------|
| **Domain** | `app/domain/` | Entities, value objects, enums, domain exceptions. No infrastructure. | Nothing |
| **Application** | `app/application/` | Use cases, DTOs, interfaces (protocols). Orchestrates domain and ports. | Domain only; protocols only (no concrete infra) |
| **Infrastructure** | `app/infrastructure/` | Persistence (DB, migrations, repos), storage, security. Implements application interfaces. | Application interfaces + domain |
| **Presentation** | `app/api/`, `app/schemas/` | HTTP routes, request/response schemas. Thin: delegate to application use cases. | Application; infra only via DI |
| **Core** | `app/core/` | Config, lifespan, exception handlers. No business logic. | Config from env |

**Rules:**

- Domain must not import from application, infrastructure, or presentation.
- Application must not import concrete infrastructure. Use `TYPE_CHECKING` and protocols for type hints that reference infra types.
- Presentation (API routes) must not construct repositories or services manually. Use `app.api.v1.dependencies` and `Depends(...)` only.
- Infrastructure implements interfaces defined in `app.application.interfaces` and uses domain entities/exceptions.

---

## 3. Dependency Injection and Composition Root

- **Single composition root:** `app.api.v1.dependencies`. All FastAPI `Depends()` for DB sessions, repositories, and application services are defined there.
- **Routes** receive use cases or repos only via `Depends(get_*)`. Do not instantiate repositories or services inside endpoint modules.
- **New use case or repo:** Add a `get_*` function in `dependencies.py` and use it in the route with `Depends(get_*)`.
- **Database sessions:** When persistence is added, use transactional sessions for writes (POST, PUT, PATCH, DELETE) and read-only sessions for reads. Do not commit manually in routes.

---

## 4. Configuration and Environment

- **Single source of truth:** `app.core.config.Settings` (pydantic-settings). All env vars and validation live there.
- **Access:** Use `get_settings()` or the cached `settings`. Do not read `os.environ` directly in application or infrastructure code (except inside `Settings` or scripts).
- **New setting:** Add the field to `Settings`; document in `.env.example` and README if user-facing.

---

## 5. Database (PostgreSQL)

- **PostgreSQL:** SQLAlchemy async engine, Alembic migrations, repositories in `app.infrastructure.persistence.repositories`. All API routes use dependencies for DB sessions; `DATABASE_URL` is required when persistence is enabled.
- **Migrations:** Alembic is a main dependency. Migrations run in CI/CD or at deploy time.
- **Transactions:** All state-changing operations must be atomic. LPO issuance + budget reservation, invoice creation, payment recording — each in a single transaction.

---

## 6. Exceptions and HTTP Responses

- **Domain errors:** Raise a base domain exception (e.g. `MimiException`) with an `error_code`. Exception handlers map these to HTTP status codes in `app.core.exception_handlers`.
- **Validation:** Use Pydantic and FastAPI for request validation. For domain validation, raise domain exceptions so handlers return consistent JSON.
- **New error code:** Add mapping in exception_handlers if it should map to a specific HTTP status.

---

## 7. Domain Invariants and Money

- **Invariants:** Enforce the rules in [PLANNING_SUMMARY.md](PLANNING_SUMMARY.md) §3 (Purchase Request, LPO, Delivery, Invoice, Payment). Validation occurs in application layer (use cases) or domain where appropriate.
- **Money:** Use a Money value object. Store currency + minor units (integer). No float arithmetic in domain logic. Financial operations must be deterministic.
- **State transitions:** All status changes must be validated against the state machines defined in PLANNING_SUMMARY §4.

---

## 8. Code Style and Quality

- **Docstrings:** Google-style. See [docs/DOCSTRING_STANDARD.md](DOCSTRING_STANDARD.md). All public modules, classes, and functions have a docstring.
- **Type hints:** Use on all public function and method signatures. Prefer `str | None`, `list[...]`, etc.
- **Imports:** Use the `app` package. Order: standard library, third-party, `app.*`. Use `isort` and `black` when configured.

---

## 9. Testing

- **Location:** `tests/`. Use `tests/conftest.py` for fixtures (e.g. async client against `app.main:app`).
- **Style:** Pytest; async tests with `pytest.mark.asyncio`. Use `httpx.AsyncClient` with `ASGITransport(app=app)` for API tests.
- **Coverage:** Prefer meaningful tests. Smoke tests (health) plus tests per new or changed endpoint when feasible.

---

## 10. Scripts

- **Location:** `scripts/`. Entry point: `uv run python -m scripts.<script_name>`.
- **Imports:** Use `app.*`. Scripts assume Postgres when they touch the DB; document in script docstring and README.

---

## 11. Documentation and README

- **README.md:** Project overview, how to run, required env, project layout, development (run, test, lint). Deployment direction (TBD until Option A/B/C is chosen) — see [PLANNING_SUMMARY.md](PLANNING_SUMMARY.md) §13.
- **Internal docs:** Use `docs/`. [PLANNING_SUMMARY.md](PLANNING_SUMMARY.md) is the canonical reference for architecture, invariants, and guardrails. [ARCHITECTURE.md](ARCHITECTURE.md) gives a one-page technical overview.

---

## 12. Checklist for New or Changed Code

- [ ] Design principles: KISS (no speculative abstraction), DRY, SOLID (SRP, depend on interfaces when justified).
- [ ] Correct layer: no domain → infra or application → concrete infra imports.
- [ ] DI: new use cases/repos wired in `dependencies.py`; routes use `Depends(get_*)` only.
- [ ] Config: new env in `Settings`; `.env.example` and README updated if user-facing.
- [ ] Domain invariants and transactions: state changes atomic; Money used for financial logic; transitions validated.
- [ ] Docstrings: Google-style; public API documented.
- [ ] Tests: smoke or endpoint tests updated/added as appropriate.
