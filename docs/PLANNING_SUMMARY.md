# Mimi — Planning Summary (For LLM Handoff)

This document summarizes architecture, principles, constraints, and behavioral rules to guide future implementation.

---

## 1. Architectural Model

Mimi is a **layered FastAPI backend** modeled after `new_timeline`.

### Layers

```
app/
 ├── domain/
 ├── application/
 ├── infrastructure/
 ├── api/
 ├── schemas/
 ├── core/
 └── shared/
```

### Domain

- Entities: PurchaseRequest, Quotation, LPO, DeliveryNote, Invoice, Payment, Supplier, Budget, Claim
- Value objects: LpoNumber, Money, Status enums
- Domain exceptions
- No infrastructure imports

### Application

- Use cases (business workflows)
- DTOs
- Interfaces (repositories, services, number generators, validators)
- Depends only on domain + protocols

### Infrastructure

- SQLAlchemy models + repositories
- Alembic migrations
- File storage abstraction (delivery notes, invoices)
- Auth implementation
- Implements application interfaces

### API / Presentation

- `/api/v1`
- Thin routes only
- All dependencies resolved via composition root (`dependencies.py`)

### Core

- Config (Settings)
- Lifespan
- Exception mapping
- No business logic

---

## 2. Core Lifecycle (Stable Model)

Canonical procurement pipeline:

```
Request → Quotation → Approval → LPO → Delivery → Invoice → Payment
```

Rules:

- LPO is the central financial commitment object.
- Budgets and Claims link to the flow but do not redefine it.
- Reporting must use these entities (no duplicate reporting models).

---

## 3. Domain Invariants (Must Never Be Violated)

### Purchase Request

- Cannot be approved without at least one quotation.
- Cannot be modified after LPO issuance (unless reopened explicitly).

### LPO

- Must reference exactly one approved quotation.
- LPO number generated once and immutable.
- Cannot exceed approved quotation value.
- Cannot be deleted after issuance.

### Delivery

- Delivered quantity cannot exceed LPO quantity.
- Partial deliveries allowed.

### Invoice

- Must reference LPO.
- Cannot exceed delivered value (unless explicitly flagged).
- Partial invoicing allowed.

### Payment

- Cannot exceed invoice amount.
- Partial payments allowed.
- Must be transactional.

All state-changing operations must be atomic (database transaction).

---

## 4. State Machines (Status-Driven Model)

Example:

### PurchaseRequest

```
DRAFT → SUBMITTED → QUOTATIONS_RECEIVED → APPROVED → LPO_ISSUED → CLOSED
```

Transitions must be validated.
No event sourcing.
No workflow engine in Phase 1.

---

## 5. ID and Numbering Strategy

- Internal IDs: UUID.
- LPO number: business identifier.
- Format defined in one place (domain or config).
- Sequence rules explicitly defined (global or per year/department).
- Single source of truth for generation.

---

## 6. Money Handling

- Use Money value object.
- Store currency + minor units.
- No float arithmetic in domain logic.
- Financial operations must be deterministic.

---

## 7. Transaction & Consistency Rules

- LPO issuance + budget reservation = single transaction.
- Invoice creation + validation = transactional.
- Payment recording = transactional.
- Budget validation occurs in application layer.

---

## 8. Authorization Model (Minimal Phase 1)

Roles:

- Requester
- Approver
- Finance
- Admin

Authorization enforced in application layer or dependencies, not in routes.

---

## 9. Audit Strategy

- Append-only audit log (optional Phase 1, recommended).
- Each state change records:
  - entity_type
  - entity_id
  - action
  - actor
  - timestamp

---

## 10. Principles (With Constraints)

### KISS

- No workflow engine.
- No event sourcing.
- No CQRS.
- No microservices.
- Introduce abstraction only when needed.

### DRY

- Single source of truth for:
  - Status enums
  - LPO numbering
  - Validation rules
  - Config

### SOLID

- SRP per module.
- Interfaces introduced only when:
  - Second implementation exists
  - Or testing requires it.

---

## 11. Explicit Non-Goals (Phase 1)

- No distributed architecture.
- No background job system unless justified.
- No advanced accounting engine.
- No read replicas.
- No speculative abstraction.
- No reporting data duplication.

---

## 12. Reporting Philosophy

Reports must:

- Query existing core entities.
- Use aggregation at query layer.
- Not introduce separate reporting tables.

---

## 13. Deployment Direction

Chosen option: **Option C — Monorepo, separate deploy**.

- This repository contains both:
  - The FastAPI backend under `app/` (served by `main.py` on port 8000 in development).
  - The TanStack Start React frontend under `frontend/` (Vite dev server on port 3000 in development).
- In development:
  - Backend: `uv run python main.py` → `http://localhost:8000`
  - Frontend: `cd frontend && pnpm dev` → `http://localhost:3000`
  - The frontend dev server proxies `/api` to `http://localhost:8000` (see `frontend/vite.config.ts`), so API calls use relative URLs like `/api/v1/...`.
- In production:
  - The backend and frontend are **built and deployed as separate artifacts**.
  - The frontend is deployed as a static app (e.g. to Netlify/Vercel/CloudFront) that calls the deployed FastAPI API via a configurable API base URL.

README and ARCHITECTURE document this choice and how to run both sides.

---

## 14. Implementation Guardrails for Agents

1. Routes must remain thin.
2. No manual repo instantiation in endpoints.
3. No infrastructure imports in domain/application.
4. All state transitions must be validated.
5. All mutations must be transactional.
6. Money logic must use Money value object.
7. Do not introduce new architectural patterns without justification.

---

## 15. Conceptual Accounting Distinction (Future-Ready)

- **Commitment** → LPO
- **Accrual** → Invoice
- **Settlement** → Payment

This supports future financial analytics without redesign.

---

## Final Summary

Mimi is:

- A layered FastAPI procurement system
- Status-driven lifecycle
- Transactionally consistent
- UUID-based internally
- Business-numbered LPOs
- Strict domain invariants
- Minimal abstraction until justified
- Designed for clarity, auditability, and financial integrity

The core must remain stable.
All enhancements must extend the pipeline, not redefine it.
