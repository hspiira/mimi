# Mimi architecture summary

One-page overview for contributors and technical review.

## Layers

The application uses a **layered architecture** with clear boundaries:

| Layer | Location | Responsibility |
|-------|----------|----------------|
| **Domain** | `app/domain/` | Entities, value objects, enums, domain exceptions. No infrastructure. |
| **Application** | `app/application/` | Use cases, DTOs, interfaces (Protocols). Orchestrates domain and ports. |
| **Infrastructure** | `app/infrastructure/` | Persistence (repos), storage, security. Implements application interfaces. |
| **Presentation** | `app/api/`, `app/schemas/` | HTTP routes, request/response schemas. Thin: delegates to use cases. |
| **Core** | `app/core/` | Config, lifespan, exception handlers. No business logic. |

- **Single composition root:** `app.api.v1.dependencies`. All FastAPI `Depends()` are defined there. Routes use only `Depends(get_*)`.
- **Dependency inversion:** Application depends on protocols; infrastructure implements them.

## Core lifecycle

Canonical pipeline (stable model):

```
Request → Quotation → Approval → LPO → Delivery → Invoice → Payment
```

LPO is the central financial commitment object. Budgets and Claims link to the flow but do not redefine it. See **[docs/PLANNING_SUMMARY.md](PLANNING_SUMMARY.md)** for domain invariants, state machines, and transaction rules.

## Request flow (example: issue LPO)

1. Client sends POST to `/api/v1/lpos` (or equivalent) with body and auth.
2. Route resolves use case / repos via `Depends(get_*)`.
3. **Application use case** validates state (e.g. purchase request approved, quotation selected), checks budget, generates LPO number, persists LPO + budget reservation in a **single transaction**.
4. Response returns the created LPO (id, LPO number, etc.).

All mutations are transactional. Money uses a value object (currency + minor units); no float arithmetic.

## Storage (documents)

- Delivery notes and invoices are stored via a **storage abstraction** (protocol in application; implementation in infrastructure).
- DB stores references and metadata only. Same pattern as new_timeline: local filesystem or S3-compatible backend, chosen by config.

## Deployment direction

Mimi uses **Option C: Monorepo, separate deploy** (see [PLANNING_SUMMARY.md](PLANNING_SUMMARY.md) §13):

- **Backend:** FastAPI app under `app/`, run via `uv run python main.py` (port 8000 in development). Deployed as an API service.
- **Frontend:** TanStack Start React app under `frontend/`, run via `pnpm dev` (port 3000 in development). Built with Vite and deployed as a static app.
- **Dev wiring:** `frontend/vite.config.ts` proxies `/api` to `http://localhost:8000`, so frontend code calls `/api/v1/...` without hard-coding host/port.
- **Production wiring:** Frontend uses a configurable API base URL (e.g. environment variable) to reach the deployed FastAPI API.

## Non-goals (Phase 1)

No workflow engine, event sourcing, CQRS, microservices, read replicas, or speculative abstraction. Reporting queries existing core entities; no duplicate reporting tables.
