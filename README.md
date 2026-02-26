# Mimi

An internal enterprise procurement and LPO lifecycle management system that digitizes quotation handling, approval workflows, LPO issuance, delivery tracking, invoice reconciliation, and payment tracking with full auditability and budget control.

## Documentation

- **[Planning summary (LLM handoff)](docs/PLANNING_SUMMARY.md)** — Architecture, domain invariants, state machines, principles, guardrails, and deployment options.
- **[Concept & workflow](docs/concept.txt)** — Problem context, target workflow, core entities, and features.
- **[Architecture](docs/ARCHITECTURE.md)** — Layers, core lifecycle, request flow, deployment direction.
- **[Agent guidelines](docs/AGENT_GUIDELINES.md)** — How to work on the codebase (principles, layers, DI, style).
- **[Docstring standard](docs/DOCSTRING_STANDARD.md)** — Google-style docstrings.

## Deployment

Deployment strategy is **TBD**. Options: (A) backend-only / frontend separate repo, (B) monolith (API + SPA in same repo), (C) monorepo with separate deploy. See [docs/PLANNING_SUMMARY.md](docs/PLANNING_SUMMARY.md) §13.

## Run (development)

```bash
uv sync
uv run python main.py
```

API: http://localhost:8000  
Docs: http://localhost:8000/api/v1/docs

## Project layout

```
app/
 ├── domain/       # Entities, value objects, exceptions
 ├── application/  # Use cases, DTOs, interfaces
 ├── infrastructure/
 ├── api/          # Routes, v1/endpoints, v1/dependencies
 ├── schemas/
 ├── core/         # Config, lifespan, exception handlers
 └── shared/
```
