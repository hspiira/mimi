# Aggregates and Domain Events

This document describes aggregate roots, consistency boundaries, and how domain events are persisted and used.

---

## 1. Aggregate roots

An **aggregate** is a cluster of entities and value objects with a single **aggregate root**. All changes to the aggregate go through the root; invariants are enforced there.


| Aggregate root      | Consistency boundary                                                                            | Children / related                                                                   |
| ------------------- | ----------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| **PurchaseRequest** | Request lifecycle (DRAFT → … → CLOSED). Cannot approve without at least one accepted quotation. | Quotations reference it; one request can have many quotations.                       |
| **Quotation**       | Single quotation lifecycle (PENDING → ACCEPTED or REJECTED).                                    | —                                                                                    |
| **Lpo**             | LPO lifecycle and “delivered ≤ LPO amount”, “invoiced ≤ delivered”, “paid ≤ invoiced”.          | DeliveryNote, Invoice, Payment reference LPO/Invoice; Lpo validates delivery totals. |
| **Budget**          | “Total reservations ≤ budget amount”.                                                           | BudgetReservation; Budget validates reservation totals.                              |
| **Claim**           | Claim lifecycle (OPEN → CLOSED).                                                                | —                                                                                    |


**Invariants enforced on the root**

- **PurchaseRequest**: Transition rules (see `app/domain/enums.py`); approval requires ≥1 accepted quotation (enforced in use case).
- **Lpo**: `validate_delivery_total(current_delivered, additional)` — raises if total would exceed LPO amount.
- **Invoice**: `validate_payment_total(current_paid, additional)` — raises if total would exceed invoice amount.
- **Budget**: `validate_reservation(current_reserved, additional)` — raises if total would exceed budget amount.

---

## 2. Domain events

When a meaningful state change happens (e.g. request submitted, quotation accepted, LPO issued), the entity method returns a **domain event** in addition to the new entity instance.

**Event shape** (`app/domain/events.py`)

- `entity_type`, `entity_id`, `occurred_at`, `payload` (e.g. `{"action": "submitted"}`).
- Factory functions: `purchase_request_submitted`, `quotation_accepted`, `lpo_issued`, etc.

**Persistence**

- Events are stored in the `**domain_events`** table (append-only) in the **same transaction** as the aggregate update.
- Repository: `DomainEventRepository.add(event)`.
- Use cases that perform transitions call the entity method, persist the new state via `update_from_entity`, then `event_repo.add(event)` when an event is returned.

**Usage**

- **Audit / history**: Query `domain_events` by `entity_type`, `entity_id`, or `occurred_at`.
- **Integration**: In the future, events can be published to a bus or outbox after the transaction commits.
- **No side effects in domain**: Domain only returns events; application layer decides persistence and publishing.

---

## 3. ORM ↔ domain mapping

- **Mappers** live in `app/infrastructure/persistence/mappers/`: one module per aggregate/entity (e.g. `purchase_request_mapper`, `lpo_mapper`).
- **To domain**: `*_to_entity(orm_model)` → domain entity (with Money, LpoNumber, enums).
- **From domain**: `update_*_orm_from_entity(orm_model, entity)` updates the ORM row in place after a transition.
- Repositories expose `get_entity_by_id` and `update_from_entity` so use cases can load → call entity method → persist.

---

## 4. Use cases and entities


| Use case                       | Entity usage                                                                                                                                                                                  | Events                          |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Update purchase request status | Load `PurchaseRequest` entity; `submit(occurred_at)` / `approve(occurred_at)` / `mark_lpo_issued(occurred_at)` or `transition_to(status)`; `update_from_entity`; persist event when returned. | submitted, approved, lpo_issued |
| Update quotation status        | Load `Quotation` entity; `accept(occurred_at)` or `reject()`; `update_from_entity`; persist event on accept.                                                                                  | accepted                        |
| Create delivery note           | Load `Lpo` entity; `validate_delivery_total(current_delivered, additional)`; create delivery note.                                                                                            | —                               |
| Create payment                 | Load `Invoice` entity; `validate_payment_total(current_paid, additional)`; create payment.                                                                                                    | —                               |
| Create budget reservation      | Load `Budget` entity; `validate_reservation(current_reserved, additional)`; create reservation.                                                                                               | —                               |


---

## 5. References

- Domain enums and transition rules: `app/domain/enums.py`
- Domain events: `app/domain/events.py`
- Entity behaviour: `app/domain/entities/`
- Planning and invariants: [PLANNING_SUMMARY.md](PLANNING_SUMMARY.md)

