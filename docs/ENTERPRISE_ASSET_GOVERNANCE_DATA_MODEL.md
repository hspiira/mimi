# Enterprise IT Inventory & Asset Governance System — Data Model

**Version:** 1.0  
**Classification:** Design — Exhaustive, production-ready  
**Target:** PostgreSQL, enterprise scale, multi-branch, CMDB-aligned

---

# Part 0: Enumerations (Single Source of Truth)

## AssetStatus
| Value | Description |
|-------|-------------|
| DRAFT | Not yet commissioned |
| PENDING_RECEIPT | Ordered, not yet received |
| RECEIVED | Received, not yet tagged/commissioned |
| IN_STOCK | In warehouse, available |
| ALLOCATED | Assigned to cost center/location, not yet deployed |
| IN_USE | Deployed and in active use |
| IN_TRANSIT | Moving between locations |
| IN_REPAIR | At repair (internal or vendor) |
| UNDER_MAINTENANCE | Scheduled maintenance |
| RETIRED | Retired from use, pending disposal |
| DISPOSED | Disposed (see DisposalMethod) |
| LOST | Reported lost |
| STOLEN | Reported stolen |
| WRITTEN_OFF | Partial or total write-off |
| INSURANCE_TOTAL_LOSS | Declared total loss by insurer |
| CANNIBALIZED | Stripped for parts |

## AssetCondition
| Value | Description |
|-------|-------------|
| NEW | As-new |
| GOOD | Good working order |
| FAIR | Usable with minor defects |
| POOR | Significant wear, limited use |
| DAMAGED | Damaged, requires repair |
| UNREPAIRABLE | Beyond economic repair |
| UNKNOWN | Not assessed |

## RepairStatus
| Value | Description |
|-------|-------------|
| DRAFT | Fault logged, repair not yet initiated |
| REQUESTED | Repair request raised |
| APPROVED | Approved for repair |
| IN_PROGRESS | Work in progress |
| AWAITING_PARTS | Waiting for spare parts |
| AWAITING_VENDOR | With external vendor |
| COMPLETED | Repair completed |
| DEFERRED | Deferred/cancelled |
| FAILED | Repair attempted but failed |

## ClaimStatus (Insurance)
| Value | Description |
|-------|-------------|
| DRAFT | Claim not yet submitted |
| SUBMITTED | Submitted to insurer |
| UNDER_REVIEW | Insurer reviewing |
| APPROVED | Claim approved |
| PARTIALLY_PAID | Partial payout received |
| PAID | Full payout received |
| REJECTED | Claim rejected |
| WITHDRAWN | Withdrawn by claimant |
| CLOSED | Closed (any terminal state) |

## ProcurementStatus
| Value | Description |
|-------|-------------|
| DRAFT | Request/PO draft |
| PENDING_APPROVAL | Awaiting approval |
| APPROVED | Approved |
| REJECTED | Rejected |
| SENT_TO_VENDOR | PO sent |
| ACKNOWLEDGED | Vendor acknowledged |
| PARTIALLY_RECEIVED | Partial receipt |
| RECEIVED | Fully received |
| INVOICED | Invoiced |
| PARTIALLY_PAID | Partial payment |
| PAID | Fully paid |
| CLOSED | Closed |
| CANCELLED | Cancelled |

## ApprovalStatus
| Value | Description |
|-------|-------------|
| PENDING | Awaiting decision |
| APPROVED | Approved |
| REJECTED | Rejected |
| DELEGATED | Delegated to another approver |
| EXPIRED | Approval window expired |
| WITHDRAWN | Withdrawn by requester |

## WarrantyStatus
| Value | Description |
|-------|-------------|
| ACTIVE | Within warranty period |
| EXPIRED | Warranty period ended |
| VOIDED | Voided (e.g. misuse) |
| CLAIMED | Warranty claim in progress |
| NOT_APPLICABLE | No warranty |

## SLAStatus
| Value | Description |
|-------|-------------|
| PENDING | Not yet due |
| MET | Met within target |
| BREACHED | Breach occurred |
| WARNING | At risk (e.g. 80% of time used) |
| PAUSED | Paused (e.g. awaiting customer) |
| CANCELLED | SLA cancelled |

## DisposalMethod
| Value | Description |
|-------|-------------|
| SALE | Sold |
| DONATION | Donated |
| RECYCLING | Recycled |
| SCRAP | Scrapped |
| TRADE_IN | Trade-in |
| DESTRUCTION | Secure destruction (e.g. data-bearing) |
| LOST | Lost (after investigation) |
| STOLEN | Stolen (after police report) |
| WRITE_OFF | Written off (no physical disposal) |
| CANNIBALIZED | Used for parts |
| OTHER | Other (documented) |

## CustodyType
| Value | Description |
|-------|-------------|
| OWNERSHIP | Legal/financial owner |
| CUSTODY | Physical custody (e.g. branch) |
| ACCOUNTABILITY | Responsible person (e.g. assignee) |
| SUPERVISOR | Supervisory responsibility |

---

# Part 1: Reference & Configuration Module

## 1.1 Branch (Lookup)
- **Classification:** Lookup / Reference
- **Purpose:** Physical or logical branch/location for multi-branch operations.
- **Bounded Context:** Reference & Configuration

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| code | VARCHAR(32) | Yes | — | Unique | Branch code |
| name | VARCHAR(255) | Yes | — | | |
| short_name | VARCHAR(64) | No | — | | |
| address_line_1 | VARCHAR(255) | No | — | | |
| address_line_2 | VARCHAR(255) | No | — | | |
| city | VARCHAR(100) | No | — | | |
| state_region | VARCHAR(100) | No | — | | |
| postal_code | VARCHAR(20) | No | — | | |
| country_iso | CHAR(3) | No | — | | ISO 3166-1 alpha-3 |
| timezone | VARCHAR(64) | No | — | | IANA timezone |
| is_active | BOOLEAN | Yes | true | | |
| cost_center_code | VARCHAR(64) | No | — | | Link to Finance |
| gl_location_code | VARCHAR(64) | No | — | | General ledger |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** None (top-level reference).
- **Lifecycle:** N/A (reference).
- **Invariants:** code unique; is_active only toggled, no hard delete.
- **Reporting Use:** Allocation by branch, cost by location.
- **Financial Impact:** No (structural).

---

## 1.2 CostCenter (Lookup)
- **Classification:** Lookup / Reference
- **Purpose:** Cost center for budgeting and allocation.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| code | VARCHAR(32) | Yes | — | Unique | |
| name | VARCHAR(255) | Yes | — | | |
| description | TEXT | No | — | | |
| parent_id | UUID | No | — | FK → CostCenter | Hierarchy |
| branch_id | UUID | No | — | FK → Branch | |
| is_active | BOOLEAN | Yes | true | | |
| gl_code | VARCHAR(64) | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** parent_id → CostCenter (self); branch_id → Branch.
- **Financial Impact:** Yes (budget allocation).

---

## 1.3 AssetCategory (Lookup)
- **Classification:** Lookup / Reference
- **Purpose:** Category of asset (hardware, software, network, peripheral, etc.) for classification and reporting.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| code | VARCHAR(32) | Yes | — | Unique | |
| name | VARCHAR(255) | Yes | — | | |
| description | TEXT | No | — | | |
| parent_id | UUID | No | — | FK → AssetCategory | Hierarchy |
| asset_type | VARCHAR(32) | Yes | — | | HARDWARE, SOFTWARE, NETWORK, PERIPHERAL, LICENSE, OTHER |
| is_taggable | BOOLEAN | Yes | true | | Physical tag (barcode/RFID) |
| requires_serial | BOOLEAN | Yes | false | | |
| default_depreciation_method | VARCHAR(32) | No | — | | STRAIGHT_LINE, DECLINING_BALANCE |
| default_useful_life_years | DECIMAL(5,2) | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** parent_id → AssetCategory.
- **Financial Impact:** No (drives depreciation defaults).

---

## 1.4 Vendor (Lookup / Entity)
- **Classification:** Lookup / Entity (master data)
- **Purpose:** Supplier/vendor for procurement, repairs, and SLA.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| code | VARCHAR(32) | Yes | — | Unique | |
| legal_name | VARCHAR(255) | Yes | — | | |
| display_name | VARCHAR(255) | No | — | | |
| vendor_type | VARCHAR(32) | Yes | — | | SUPPLIER, REPAIR, MAINTENANCE, INSURER, OTHER |
| tax_id | VARCHAR(64) | No | — | | |
| registration_number | VARCHAR(64) | No | — | | |
| address_line_1 | VARCHAR(255) | No | — | | |
| address_line_2 | VARCHAR(255) | No | — | | |
| city | VARCHAR(100) | No | — | | |
| state_region | VARCHAR(100) | No | — | | |
| postal_code | VARCHAR(20) | No | — | | |
| country_iso | CHAR(3) | No | — | | |
| primary_contact_name | VARCHAR(255) | No | — | | |
| primary_contact_email | VARCHAR(255) | No | — | | |
| primary_contact_phone | VARCHAR(64) | No | — | | |
| payment_terms_days | INT | No | — | | |
| default_currency | CHAR(3) | No | — | | |
| bank_account_iban | VARCHAR(64) | No | — | | |
| bank_account_swift | VARCHAR(32) | No | — | | |
| is_active | BOOLEAN | Yes | true | | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** Referenced by PO, Repair, Contract, InsurancePolicy, etc.
- **Financial Impact:** Yes (procurement, payments).

---

## 1.5 Currency (Lookup)
- **Classification:** Lookup
- **Purpose:** Supported currencies for amounts.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| code | CHAR(3) | Yes | — | PK | ISO 4217 |
| name | VARCHAR(64) | Yes | — | | |
| symbol | VARCHAR(8) | No | — | | |
| decimal_places | SMALLINT | Yes | 2 | | |
| is_active | BOOLEAN | Yes | true | | |

- **Financial Impact:** Yes (all monetary amounts).

---

## 1.6 User / Identity (Lookup — align with AD)
- **Classification:** Lookup / Reference (often synced from IdP)
- **Purpose:** Person or system identity for ownership, approval, audit.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| external_id | VARCHAR(255) | No | — | Unique | AD object id / IdP sub |
| username | VARCHAR(128) | Yes | — | Unique | |
| email | VARCHAR(255) | No | — | | |
| display_name | VARCHAR(255) | No | — | | |
| employee_id | VARCHAR(64) | No | — | | |
| department_code | VARCHAR(64) | No | — | | |
| branch_id | UUID | No | — | FK → Branch | Default branch |
| is_active | BOOLEAN | Yes | true | | |
| last_sync_at | TIMESTAMPTZ | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** branch_id → Branch.
- **Financial Impact:** No.

---

## 1.7 TagScheme (Lookup)
- **Classification:** Lookup
- **Purpose:** Barcode/RFID tag encoding scheme (e.g. format, prefix rules).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| code | VARCHAR(32) | Yes | — | Unique | |
| name | VARCHAR(255) | Yes | — | | |
| format_pattern | VARCHAR(128) | No | — | | Regex or pattern |
| prefix | VARCHAR(16) | No | — | | |
| length_min | SMALLINT | No | — | | |
| length_max | SMALLINT | No | — | | |
| is_active | BOOLEAN | Yes | true | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Financial Impact:** No.

---

# Part 2: Core Asset Management Module

## 2.1 Asset (Aggregate Root)
- **Classification:** Aggregate Root
- **Purpose:** Core entity for an IT asset (hardware, software, etc.); lifecycle, tagging, allocation, valuation.
- **Bounded Context:** Core Asset Management

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| asset_number | VARCHAR(64) | Yes | — | Unique | Business key (tag/barcode) |
| secondary_tag | VARCHAR(64) | No | — | | RFID or alternate tag |
| serial_number | VARCHAR(128) | No | — | | Manufacturer serial |
| category_id | UUID | Yes | — | FK → AssetCategory | |
| name | VARCHAR(255) | Yes | — | | |
| description | TEXT | No | — | | |
| model | VARCHAR(255) | No | — | | |
| manufacturer | VARCHAR(255) | No | — | | |
| status | VARCHAR(32) | Yes | — | Index | AssetStatus enum |
| condition | VARCHAR(32) | No | — | Index | AssetCondition enum |
| tag_scheme_id | UUID | No | — | FK → TagScheme | |
| purchase_order_id | UUID | No | — | FK → PurchaseOrder | If procured |
| purchase_price_amount | DECIMAL(18,4) | No | — | | |
| purchase_price_currency | CHAR(3) | No | — | FK → Currency | |
| purchase_date | DATE | No | — | | |
| received_date | DATE | No | — | | |
| commissioned_at | TIMESTAMPTZ | No | — | | First placed in use |
| retired_at | TIMESTAMPTZ | No | — | | |
| disposed_at | TIMESTAMPTZ | No | — | | |
| disposal_method | VARCHAR(32) | No | — | | DisposalMethod enum |
| disposal_reference | VARCHAR(128) | No | — | | Doc/certificate |
| current_book_value_amount | DECIMAL(18,4) | No | — | | |
| current_book_value_currency | CHAR(3) | No | — | | |
| last_valuation_at | TIMESTAMPTZ | No | — | | |
| branch_id | UUID | No | — | FK → Branch | Current location |
| cost_center_id | UUID | No | — | FK → CostCenter | |
| custodian_user_id | UUID | No | — | FK → User | Custody |
| accountable_user_id | UUID | No | — | FK → User | Accountability |
| owning_branch_id | UUID | No | — | FK → Branch | Ownership (if different) |
| parent_asset_id | UUID | No | — | FK → Asset | Component of (e.g. disk in server) |
| is_component | BOOLEAN | Yes | false | | True if part of another asset |
| notes | TEXT | No | — | | |
| custom_attributes | JSONB | No | — | | Extensible key-value |
| soft_deleted_at | TIMESTAMPTZ | No | — | Index | Soft delete |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** category_id → AssetCategory; tag_scheme_id → TagScheme; purchase_order_id → PurchaseOrder; branch_id, owning_branch_id → Branch; cost_center_id → CostCenter; custodian_user_id, accountable_user_id → User; parent_asset_id → Asset.
- **Lifecycle:** See AssetStatus; transitions via AssetStatusHistory.
- **Invariants:** asset_number unique; status transitions validated; book value ≥ 0; disposed_at set only when status is DISPOSED/LOST/STOLEN/WRITTEN_OFF/INSURANCE_TOTAL_LOSS/CANNIBALIZED.
- **Reporting Use:** Inventory lists, allocation, valuation, compliance.
- **Financial Impact:** Yes (capitalization, depreciation, disposal).

---

## 2.2 AssetStatusHistory (Entity / Log)
- **Classification:** Log / History
- **Purpose:** Full status history for audit and reporting.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | BIGSERIAL | Yes | — | PK | |
| asset_id | UUID | Yes | — | FK → Asset, Index | |
| from_status | VARCHAR(32) | No | — | | Null = initial |
| to_status | VARCHAR(32) | Yes | — | Index | |
| effective_at | TIMESTAMPTZ | Yes | now() | Index | |
| reason_code | VARCHAR(32) | No | — | | |
| reason_notes | TEXT | No | — | | |
| changed_by | VARCHAR(255) | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** asset_id → Asset.
- **Partitioning:** By effective_at (e.g. monthly) for scale.
- **Financial Impact:** No.

---

## 2.3 AssetAssignmentHistory (Entity / Log)
- **Classification:** Log / History
- **Purpose:** Who had custody/accountability when (allocation/reallocation tracking).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | BIGSERIAL | Yes | — | PK | |
| asset_id | UUID | Yes | — | FK → Asset, Index | |
| assignment_type | VARCHAR(32) | Yes | — | | CustodyType: CUSTODY, ACCOUNTABILITY |
| user_id | UUID | No | — | FK → User | |
| branch_id | UUID | No | — | FK → Branch | |
| cost_center_id | UUID | No | — | FK → CostCenter | |
| assigned_at | TIMESTAMPTZ | Yes | now() | Index | |
| unassigned_at | TIMESTAMPTZ | No | — | Index | Null = current |
| assigned_by | VARCHAR(255) | No | — | | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** asset_id → Asset; user_id → User; branch_id → Branch; cost_center_id → CostCenter.
- **Invariants:** For each (asset_id, assignment_type) at most one row with unassigned_at IS NULL.
- **Reporting Use:** Custody trail, reallocation reports.
- **Financial Impact:** No (operational).

---

## 2.4 AssetDepreciationSchedule (Entity)
- **Classification:** Entity (financial)
- **Purpose:** Per-asset depreciation schedule (period, opening/closing book value, depreciation amount).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| asset_id | UUID | Yes | — | FK → Asset, Index | |
| period_start | DATE | Yes | — | Index | |
| period_end | DATE | Yes | — | Index | |
| opening_book_value | DECIMAL(18,4) | Yes | — | | |
| depreciation_amount | DECIMAL(18,4) | Yes | — | | |
| closing_book_value | DECIMAL(18,4) | Yes | — | | |
| currency | CHAR(3) | Yes | — | | |
| method | VARCHAR(32) | Yes | — | | STRAIGHT_LINE, etc. |
| useful_life_years | DECIMAL(5,2) | No | — | | |
| posted_to_gl | BOOLEAN | Yes | false | | |
| gl_journal_ref | VARCHAR(128) | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |

- **Relationships:** asset_id → Asset.
- **Invariants:** closing_book_value = opening_book_value - depreciation_amount; no overlapping periods per asset.
- **Financial Impact:** Yes (depreciation expense).

---

## 2.5 AssetValuationHistory (Entity / Log)
- **Classification:** Log
- **Purpose:** Historical book/valuation snapshots (e.g. for revaluation, write-down).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| asset_id | UUID | Yes | — | FK → Asset, Index | |
| as_at_date | DATE | Yes | — | Index | |
| book_value_amount | DECIMAL(18,4) | Yes | — | | |
| currency | CHAR(3) | Yes | — | | |
| valuation_type | VARCHAR(32) | Yes | — | | BOOK, FAIR_VALUE, IMPAIRMENT |
| reason | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |

- **Relationships:** asset_id → Asset.
- **Financial Impact:** Yes.

---

# Part 3: Repairs & Maintenance Module

## 3.1 FaultReport (Aggregate Root)
- **Classification:** Aggregate Root
- **Purpose:** Fault/incident reported against an asset; drives repair workflow.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| fault_number | VARCHAR(64) | Yes | — | Unique | Business key |
| asset_id | UUID | Yes | — | FK → Asset, Index | |
| reported_at | TIMESTAMPTZ | Yes | now() | Index | |
| reported_by_user_id | UUID | No | — | FK → User | |
| reported_by_contact | VARCHAR(255) | No | — | | If not user |
| branch_id | UUID | No | — | FK → Branch | Where fault observed |
| title | VARCHAR(255) | Yes | — | | |
| description | TEXT | No | — | | |
| fault_type | VARCHAR(32) | No | — | | HARDWARE, SOFTWARE, USER_ERROR, ENVIRONMENT, OTHER |
| severity | VARCHAR(32) | No | — | | LOW, MEDIUM, HIGH, CRITICAL |
| status | VARCHAR(32) | Yes | — | Index | DRAFT, LOGGED, IN_REPAIR, RESOLVED, CLOSED, CANCELLED |
| resolved_at | TIMESTAMPTZ | No | — | | |
| closed_at | TIMESTAMPTZ | No | — | | |
| resolution_notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** asset_id → Asset; reported_by_user_id → User; branch_id → Branch.
- **Lifecycle:** DRAFT → LOGGED → IN_REPAIR → RESOLVED → CLOSED (or CANCELLED).
- **Financial Impact:** No (operational); links to RepairOrder (cost).

---

## 3.2 RepairOrder (Aggregate Root)
- **Classification:** Aggregate Root
- **Purpose:** Repair workflow (internal or vendor); cost and parts tracking.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| repair_number | VARCHAR(64) | Yes | — | Unique | |
| asset_id | UUID | Yes | — | FK → Asset, Index | |
| fault_report_id | UUID | No | — | FK → FaultReport | |
| repair_type | VARCHAR(32) | Yes | — | | INTERNAL, VENDOR, WARRANTY |
| status | VARCHAR(32) | Yes | — | Index | RepairStatus enum |
| vendor_id | UUID | No | — | FK → Vendor | If repair_type = VENDOR |
| vendor_reference | VARCHAR(128) | No | — | | Vendor's reference |
| requested_at | TIMESTAMPTZ | Yes | now() | Index | |
| approved_at | TIMESTAMPTZ | No | — | | |
| started_at | TIMESTAMPTZ | No | — | | |
| completed_at | TIMESTAMPTZ | No | — | | |
| estimated_cost_amount | DECIMAL(18,4) | No | — | | |
| estimated_cost_currency | CHAR(3) | No | — | | |
| actual_cost_amount | DECIMAL(18,4) | No | — | | |
| actual_cost_currency | CHAR(3) | No | — | | |
| branch_id | UUID | No | — | FK → Branch | Where repair done |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** asset_id → Asset; fault_report_id → FaultReport; vendor_id → Vendor; branch_id → Branch.
- **Lifecycle:** RepairStatus.
- **Invariants:** completed_at set when status = COMPLETED; actual cost optional until closed.
- **Financial Impact:** Yes (repair cost; may capitalize or expense).

---

## 3.3 RepairOrderStatusHistory (Log)
- **Classification:** Log
- **Purpose:** Status history for repair orders.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | BIGSERIAL | Yes | — | PK | |
| repair_order_id | UUID | Yes | — | FK → RepairOrder, Index | |
| from_status | VARCHAR(32) | No | — | | |
| to_status | VARCHAR(32) | Yes | — | | |
| effective_at | TIMESTAMPTZ | Yes | now() | Index | |
| changed_by | VARCHAR(255) | No | — | | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** repair_order_id → RepairOrder.
- **Financial Impact:** No.

---

## 3.4 RepairSparePartUsage (Entity)
- **Classification:** Entity
- **Purpose:** Spare parts consumed in a repair.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| repair_order_id | UUID | Yes | — | FK → RepairOrder, Index | |
| spare_part_id | UUID | Yes | — | FK → SparePart | |
| quantity | DECIMAL(12,4) | Yes | — | | |
| unit_cost_amount | DECIMAL(18,4) | No | — | | |
| unit_cost_currency | CHAR(3) | No | — | | |
| total_cost_amount | DECIMAL(18,4) | No | — | | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** repair_order_id → RepairOrder; spare_part_id → SparePart.
- **Financial Impact:** Yes (parts cost).

---

## 3.5 SparePart (Entity / Lookup)
- **Classification:** Entity (inventory)
- **Purpose:** Spare parts stock for repairs.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| code | VARCHAR(64) | Yes | — | Unique | |
| name | VARCHAR(255) | Yes | — | | |
| description | TEXT | No | — | | |
| part_number | VARCHAR(128) | No | — | | Manufacturer part # |
| category_id | UUID | No | — | FK → AssetCategory | |
| unit_of_measure | VARCHAR(32) | Yes | — | | EA, BOX, etc. |
| reorder_level | DECIMAL(12,4) | No | — | | |
| quantity_on_hand | DECIMAL(12,4) | Yes | 0 | | |
| branch_id | UUID | No | — | FK → Branch | Location |
| standard_cost_amount | DECIMAL(18,4) | No | — | | |
| standard_cost_currency | CHAR(3) | No | — | | |
| is_active | BOOLEAN | Yes | true | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** category_id → AssetCategory; branch_id → Branch.
- **Financial Impact:** Yes (inventory value).

---

## 3.6 SparePartMovement (Transaction)
- **Classification:** Transaction / Log
- **Purpose:** Movement of spare parts (in, out, transfer, adjustment).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| spare_part_id | UUID | Yes | — | FK → SparePart, Index | |
| movement_type | VARCHAR(32) | Yes | — | | IN, OUT, TRANSFER, ADJUSTMENT |
| quantity | DECIMAL(12,4) | Yes | — | | + or - |
| from_branch_id | UUID | No | — | FK → Branch | |
| to_branch_id | UUID | No | — | FK → Branch | |
| repair_order_id | UUID | No | — | FK → RepairOrder | If OUT for repair |
| reference_doc | VARCHAR(128) | No | — | | |
| movement_at | TIMESTAMPTZ | Yes | now() | Index | |
| created_by | VARCHAR(255) | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** spare_part_id → SparePart; from_branch_id, to_branch_id → Branch; repair_order_id → RepairOrder.
- **Financial Impact:** Yes (inventory valuation).

---

## 3.7 Warranty (Entity)
- **Classification:** Entity
- **Purpose:** Warranty period and terms per asset (or batch).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| asset_id | UUID | Yes | — | FK → Asset, Index | |
| vendor_id | UUID | No | — | FK → Vendor | Warranty provider |
| warranty_type | VARCHAR(32) | No | — | | STANDARD, EXTENDED, ON_SITE |
| start_date | DATE | Yes | — | Index | |
| end_date | DATE | Yes | — | Index | |
| status | VARCHAR(32) | Yes | — | | WarrantyStatus enum |
| reference_number | VARCHAR(128) | No | — | | |
| terms | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** asset_id → Asset; vendor_id → Vendor.
- **Invariants:** end_date >= start_date.
- **Financial Impact:** No (operational; affects repair cost allocation).

---

# Part 4: Procurement Module

## 4.1 PurchaseRequest (Aggregate Root)
- **Classification:** Aggregate Root
- **Purpose:** Request for procurement (request → approval → PO).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| request_number | VARCHAR(64) | Yes | — | Unique | |
| title | VARCHAR(255) | Yes | — | | |
| description | TEXT | No | — | | |
| requester_user_id | UUID | Yes | — | FK → User, Index | |
| cost_center_id | UUID | No | — | FK → CostCenter | |
| branch_id | UUID | No | — | FK → Branch | Delivery to |
| requested_delivery_date | DATE | No | — | | |
| priority | VARCHAR(32) | No | — | | LOW, MEDIUM, HIGH, URGENT |
| status | VARCHAR(32) | Yes | — | Index | ProcurementStatus (DRAFT..CLOSED) |
| total_estimated_amount | DECIMAL(18,4) | No | — | | |
| total_estimated_currency | CHAR(3) | No | — | | |
| approved_at | TIMESTAMPTZ | No | — | | |
| approved_by | VARCHAR(255) | No | — | | |
| rejection_reason | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** requester_user_id → User; cost_center_id → CostCenter; branch_id → Branch.
- **Lifecycle:** ProcurementStatus.
- **Financial Impact:** Yes (commitment).

---

## 4.2 PurchaseRequestLine (Entity)
- **Classification:** Entity (child of PurchaseRequest)
- **Purpose:** Line item on a purchase request.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| purchase_request_id | UUID | Yes | — | FK → PurchaseRequest, Index | |
| line_number | SMALLINT | Yes | — | | |
| description | VARCHAR(500) | Yes | — | | |
| quantity | DECIMAL(12,4) | Yes | — | | |
| unit_of_measure | VARCHAR(32) | No | — | | |
| estimated_unit_price | DECIMAL(18,4) | No | — | | |
| estimated_total_amount | DECIMAL(18,4) | No | — | | |
| currency | CHAR(3) | No | — | | |
| asset_category_id | UUID | No | — | FK → AssetCategory | For capitalization |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** purchase_request_id → PurchaseRequest; asset_category_id → AssetCategory.
- **Financial Impact:** Yes.

---

## 4.3 Approval (Entity)
- **Classification:** Entity
- **Purpose:** Single approval step (multi-level approval chain).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| approvable_type | VARCHAR(64) | Yes | — | | Polymorphic: PurchaseRequest, PurchaseOrder, etc. |
| approvable_id | UUID | Yes | — | Index | |
| approval_level | SMALLINT | Yes | — | | 1, 2, 3... |
| status | VARCHAR(32) | Yes | — | Index | ApprovalStatus enum |
| approver_user_id | UUID | No | — | FK → User | |
| due_at | TIMESTAMPTZ | No | — | | |
| decided_at | TIMESTAMPTZ | No | — | | |
| decision_notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** approver_user_id → User.
- **Invariants:** decided_at set when status in (APPROVED, REJECTED, DELEGATED, EXPIRED, WITHDRAWN).
- **Financial Impact:** No (governance).

---

## 4.4 PurchaseOrder (Aggregate Root)
- **Classification:** Aggregate Root
- **Purpose:** Purchase order (after approval); links to vendor, receipt, invoice.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| po_number | VARCHAR(64) | Yes | — | Unique | |
| purchase_request_id | UUID | No | — | FK → PurchaseRequest | |
| vendor_id | UUID | Yes | — | FK → Vendor, Index | |
| status | VARCHAR(32) | Yes | — | Index | ProcurementStatus enum |
| order_date | DATE | Yes | — | Index | |
| requested_delivery_date | DATE | No | — | | |
| branch_id | UUID | No | — | FK → Branch | Delivery to |
| cost_center_id | UUID | No | — | FK → CostCenter | |
| total_amount | DECIMAL(18,4) | No | — | | |
| currency | CHAR(3) | Yes | — | | |
| sent_to_vendor_at | TIMESTAMPTZ | No | — | | |
| acknowledged_at | TIMESTAMPTZ | No | — | | |
| closed_at | TIMESTAMPTZ | No | — | | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** purchase_request_id → PurchaseRequest; vendor_id → Vendor; branch_id → Branch; cost_center_id → CostCenter.
- **Lifecycle:** ProcurementStatus.
- **Financial Impact:** Yes.

---

## 4.5 PurchaseOrderLine (Entity)
- **Classification:** Entity
- **Purpose:** Line item on PO; links to request line, receipt, asset (if capitalized).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| purchase_order_id | UUID | Yes | — | FK → PurchaseOrder, Index | |
| line_number | SMALLINT | Yes | — | | |
| purchase_request_line_id | UUID | No | — | FK → PurchaseRequestLine | |
| description | VARCHAR(500) | Yes | — | | |
| quantity_ordered | DECIMAL(12,4) | Yes | — | | |
| quantity_received | DECIMAL(12,4) | Yes | 0 | | |
| quantity_invoiced | DECIMAL(12,4) | Yes | 0 | | |
| unit_price | DECIMAL(18,4) | No | — | | |
| total_amount | DECIMAL(18,4) | No | — | | |
| currency | CHAR(3) | No | — | | |
| asset_category_id | UUID | No | — | FK → AssetCategory | |
| asset_id | UUID | No | — | FK → Asset | If capitalized |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** purchase_order_id → PurchaseOrder; purchase_request_line_id → PurchaseRequestLine; asset_category_id → AssetCategory; asset_id → Asset.
- **Invariants:** quantity_received ≤ quantity_ordered; quantity_invoiced ≤ quantity_received (or per policy).
- **Financial Impact:** Yes.

---

## 4.6 GoodsReceipt (Transaction)
- **Classification:** Transaction
- **Purpose:** Receipt of goods against PO (partial/full).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| receipt_number | VARCHAR(64) | Yes | — | Unique | |
| purchase_order_id | UUID | Yes | — | FK → PurchaseOrder, Index | |
| received_at | TIMESTAMPTZ | Yes | now() | Index | |
| received_by_user_id | UUID | No | — | FK → User | |
| branch_id | UUID | No | — | FK → Branch | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |

- **Relationships:** purchase_order_id → PurchaseOrder; received_by_user_id → User; branch_id → Branch.
- **Financial Impact:** No (operational); drives PO line quantity_received.

---

## 4.7 GoodsReceiptLine (Entity)
- **Classification:** Entity
- **Purpose:** Per-line receipt quantity.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| goods_receipt_id | UUID | Yes | — | FK → GoodsReceipt, Index | |
| purchase_order_line_id | UUID | Yes | — | FK → PurchaseOrderLine, Index | |
| quantity_received | DECIMAL(12,4) | Yes | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** goods_receipt_id → GoodsReceipt; purchase_order_line_id → PurchaseOrderLine.
- **Invariants:** Sum of quantity_received per PO line ≤ quantity_ordered.
- **Financial Impact:** No.

---

## 4.8 Invoice (Aggregate Root — Procurement)
- **Classification:** Aggregate Root
- **Purpose:** Vendor invoice against PO; payment tracking.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| invoice_number | VARCHAR(64) | Yes | — | Unique | Our reference |
| vendor_invoice_number | VARCHAR(128) | No | — | | Vendor's number |
| purchase_order_id | UUID | Yes | — | FK → PurchaseOrder, Index | |
| vendor_id | UUID | Yes | — | FK → Vendor, Index | |
| invoice_date | DATE | Yes | — | Index | |
| due_date | DATE | No | — | | |
| total_amount | DECIMAL(18,4) | Yes | — | | |
| tax_amount | DECIMAL(18,4) | No | — | | |
| currency | CHAR(3) | Yes | — | | |
| status | VARCHAR(32) | Yes | — | Index | DRAFT, SUBMITTED, APPROVED, PARTIALLY_PAID, PAID, CANCELLED |
| paid_amount | DECIMAL(18,4) | Yes | 0 | | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** purchase_order_id → PurchaseOrder; vendor_id → Vendor.
- **Invariants:** paid_amount ≤ total_amount; status PAID when paid_amount = total_amount.
- **Financial Impact:** Yes.

---

## 4.9 InvoiceLine (Entity)
- **Classification:** Entity
- **Purpose:** Invoice line linked to PO line.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| invoice_id | UUID | Yes | — | FK → Invoice, Index | |
| purchase_order_line_id | UUID | Yes | — | FK → PurchaseOrderLine, Index | |
| line_number | SMALLINT | Yes | — | | |
| quantity | DECIMAL(12,4) | Yes | — | | |
| unit_price | DECIMAL(18,4) | No | — | | |
| total_amount | DECIMAL(18,4) | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** invoice_id → Invoice; purchase_order_line_id → PurchaseOrderLine.
- **Financial Impact:** Yes.

---

## 4.10 Payment (Transaction)
- **Classification:** Transaction
- **Purpose:** Payment against invoice (partial/full).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| payment_reference | VARCHAR(128) | Yes | — | Unique | Our reference |
| invoice_id | UUID | Yes | — | FK → Invoice, Index | |
| amount | DECIMAL(18,4) | Yes | — | | |
| currency | CHAR(3) | Yes | — | | |
| payment_date | DATE | Yes | — | Index | |
| payment_method | VARCHAR(32) | No | — | | BANK_TRANSFER, CARD, CHEQUE, OTHER |
| bank_reference | VARCHAR(128) | No | — | | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |

- **Relationships:** invoice_id → Invoice.
- **Invariants:** Sum of Payment.amount per invoice ≤ Invoice.total_amount.
- **Financial Impact:** Yes.

---

# Part 5: Insurance & Claims Module

## 5.1 InsurancePolicy (Aggregate Root)
- **Classification:** Aggregate Root
- **Purpose:** Insurance policy covering assets (portfolio or scheduled).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| policy_number | VARCHAR(64) | Yes | — | Unique | |
| insurer_vendor_id | UUID | Yes | — | FK → Vendor, Index | |
| policy_type | VARCHAR(32) | Yes | — | | ALL_RISK, FIRE, THEFT, etc. |
| start_date | DATE | Yes | — | Index | |
| end_date | DATE | Yes | — | Index | |
| total_sum_insured_amount | DECIMAL(18,4) | No | — | | |
| total_sum_insured_currency | CHAR(3) | No | — | | |
| premium_amount | DECIMAL(18,4) | No | — | | |
| premium_currency | CHAR(3) | No | — | | |
| deductible_amount | DECIMAL(18,4) | No | — | | |
| status | VARCHAR(32) | Yes | — | | ACTIVE, EXPIRED, CANCELLED |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** insurer_vendor_id → Vendor.
- **Financial Impact:** Yes (premium, claims).

---

## 5.2 InsurancePolicyAsset (Bridge Table)
- **Classification:** Bridge Table
- **Purpose:** Schedule of assets (or categories) covered under a policy; sum insured per item.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| insurance_policy_id | UUID | Yes | — | FK → InsurancePolicy, Index | |
| asset_id | UUID | No | — | FK → Asset | Specific asset |
| asset_category_id | UUID | No | — | FK → AssetCategory | Or category blanket |
| sum_insured_amount | DECIMAL(18,4) | No | — | | |
| sum_insured_currency | CHAR(3) | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** insurance_policy_id → InsurancePolicy; asset_id → Asset; asset_category_id → AssetCategory.
- **Invariants:** Either asset_id or asset_category_id (or both for different rows).
- **Financial Impact:** Yes.

---

## 5.3 InsuranceEndorsement (Entity)
- **Classification:** Entity
- **Purpose:** Endorsement/amendment to policy (change in sum insured, coverage, etc.).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| insurance_policy_id | UUID | Yes | — | FK → InsurancePolicy, Index | |
| endorsement_number | VARCHAR(64) | Yes | — | | |
| effective_date | DATE | Yes | — | Index | |
| description | TEXT | No | — | | |
| change_type | VARCHAR(32) | No | — | | ADD_COVERAGE, REDUCE, INCREASE, etc. |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |

- **Relationships:** insurance_policy_id → InsurancePolicy.
- **Financial Impact:** Yes (coverage change).

---

## 5.4 InsuranceClaim (Aggregate Root)
- **Classification:** Aggregate Root
- **Purpose:** Claim against insurer (e.g. loss, damage, theft).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| claim_number | VARCHAR(64) | Yes | — | Unique | |
| insurance_policy_id | UUID | Yes | — | FK → InsurancePolicy, Index | |
| asset_id | UUID | No | — | FK → Asset | Claimed asset |
| claim_type | VARCHAR(32) | Yes | — | | THEFT, DAMAGE, TOTAL_LOSS, etc. |
| incident_date | DATE | No | — | Index | |
| incident_description | TEXT | No | — | | |
| reported_to_insurer_at | TIMESTAMPTZ | No | — | | |
| status | VARCHAR(32) | Yes | — | Index | ClaimStatus enum |
| claimed_amount | DECIMAL(18,4) | No | — | | |
| claimed_currency | CHAR(3) | No | — | | |
| approved_amount | DECIMAL(18,4) | No | — | | |
| paid_amount | DECIMAL(18,4) | No | — | | |
| rejection_reason | TEXT | No | — | | |
| closed_at | TIMESTAMPTZ | No | — | | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** insurance_policy_id → InsurancePolicy; asset_id → Asset.
- **Lifecycle:** ClaimStatus.
- **Invariants:** paid_amount ≤ approved_amount ≤ claimed_amount (typically).
- **Financial Impact:** Yes.

---

## 5.5 InsuranceClaimPayout (Entity)
- **Classification:** Entity
- **Purpose:** Payout(s) against a claim (partial/full); reconciliation.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| insurance_claim_id | UUID | Yes | — | FK → InsuranceClaim, Index | |
| payout_date | DATE | Yes | — | Index | |
| amount | DECIMAL(18,4) | Yes | — | | |
| currency | CHAR(3) | Yes | — | | |
| reference | VARCHAR(128) | No | — | | Bank/insurer ref |
| payment_method | VARCHAR(32) | No | — | | |
| reconciled_at | TIMESTAMPTZ | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |

- **Relationships:** insurance_claim_id → InsuranceClaim.
- **Invariants:** Sum of Payout.amount ≤ Claim.approved_amount.
- **Financial Impact:** Yes.

---

# Part 6: Budget & Finance Module

## 6.1 Budget (Aggregate Root)
- **Classification:** Aggregate Root
- **Purpose:** Budget pool (e.g. annual IT budget by cost center).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| code | VARCHAR(64) | Yes | — | Unique | |
| name | VARCHAR(255) | Yes | — | | |
| cost_center_id | UUID | No | — | FK → CostCenter, Index | |
| branch_id | UUID | No | — | FK → Branch | |
| fiscal_year | SMALLINT | Yes | — | Index | e.g. 2026 |
| period_start | DATE | Yes | — | | |
| period_end | DATE | Yes | — | | |
| total_amount | DECIMAL(18,4) | Yes | — | | |
| currency | CHAR(3) | Yes | — | | |
| status | VARCHAR(32) | Yes | — | Index | DRAFT, ACTIVE, CLOSED |
| owner_user_id | UUID | No | — | FK → User | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |
| updated_by | VARCHAR(255) | No | — | | |

- **Relationships:** cost_center_id → CostCenter; branch_id → Branch; owner_user_id → User.
- **Invariants:** Consumed + reserved ≤ total_amount (enforced in application or constraint).
- **Financial Impact:** Yes.

---

## 6.2 BudgetConsumption (Transaction)
- **Classification:** Transaction
- **Purpose:** Consumption of budget (PO, invoice, repair, etc.).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| budget_id | UUID | Yes | — | FK → Budget, Index | |
| consumable_type | VARCHAR(64) | Yes | — | | Polymorphic: PurchaseOrder, Invoice, RepairOrder |
| consumable_id | UUID | Yes | — | Index | |
| amount | DECIMAL(18,4) | Yes | — | | |
| currency | CHAR(3) | Yes | — | | |
| consumed_at | TIMESTAMPTZ | Yes | now() | Index | |
| description | VARCHAR(255) | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |

- **Relationships:** budget_id → Budget.
- **Financial Impact:** Yes.

---

## 6.3 BudgetReservation (Entity)
- **Classification:** Entity
- **Purpose:** Reserved amount (e.g. for PO) against budget until committed.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| budget_id | UUID | Yes | — | FK → Budget, Index | |
| reservable_type | VARCHAR(64) | Yes | — | | PurchaseRequest, PurchaseOrder |
| reservable_id | UUID | Yes | — | Index | |
| amount | DECIMAL(18,4) | Yes | — | | |
| currency | CHAR(3) | Yes | — | | |
| reserved_at | TIMESTAMPTZ | Yes | now() | Index | |
| released_at | TIMESTAMPTZ | No | — | | Null = active |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |

- **Relationships:** budget_id → Budget.
- **Invariants:** Sum of active reservations + sum of consumption ≤ budget.total_amount.
- **Financial Impact:** Yes.

---

## 6.4 CostTrackingBreakdown (Entity)
- **Classification:** Entity
- **Purpose:** Cost breakdown (e.g. asset cost: purchase + freight + installation).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| asset_id | UUID | No | — | FK → Asset | Or link to PO line |
| purchase_order_line_id | UUID | No | — | FK → PurchaseOrderLine | |
| cost_type | VARCHAR(32) | Yes | — | Index | PURCHASE, FREIGHT, TAX, INSTALLATION, etc. |
| amount | DECIMAL(18,4) | Yes | — | | |
| currency | CHAR(3) | Yes | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| created_by | VARCHAR(255) | No | — | | |

- **Relationships:** asset_id → Asset; purchase_order_line_id → PurchaseOrderLine.
- **Financial Impact:** Yes (capitalization basis).

---

# Part 7: Governance & Compliance Module

## 7.1 AuditLog (Log)
- **Classification:** Log
- **Purpose:** Append-only audit trail (who did what, when).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | BIGSERIAL | Yes | — | PK | |
| entity_type | VARCHAR(64) | Yes | — | Index | |
| entity_id | UUID | Yes | — | Index | |
| action | VARCHAR(32) | Yes | — | Index | CREATE, UPDATE, DELETE, STATUS_CHANGE |
| actor | VARCHAR(255) | No | — | Index | |
| actor_user_id | UUID | No | — | FK → User | |
| occurred_at | TIMESTAMPTZ | Yes | now() | Index | |
| old_values | JSONB | No | — | | Snapshot before (optional) |
| new_values | JSONB | No | — | | Snapshot after (optional) |
| ip_address | VARCHAR(45) | No | — | | |
| user_agent | TEXT | No | — | | |
| request_id | VARCHAR(64) | No | — | Index | Correlation |

- **Relationships:** actor_user_id → User.
- **Partitioning:** By occurred_at (e.g. monthly); consider archiving after N years.
- **Financial Impact:** No (compliance).

---

## 7.2 ComplianceCheck (Entity)
- **Classification:** Entity
- **Purpose:** Compliance check (e.g. policy, regulatory) with result.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| check_type | VARCHAR(64) | Yes | — | Index | |
| check_name | VARCHAR(255) | Yes | — | | |
| entity_type | VARCHAR(64) | No | — | | Asset, Policy, etc. |
| entity_id | UUID | No | — | Index | |
| performed_at | TIMESTAMPTZ | Yes | now() | Index | |
| result | VARCHAR(32) | Yes | — | | PASS, FAIL, WARNING, N/A |
| details | JSONB | No | — | | |
| created_by | VARCHAR(255) | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Financial Impact:** No (governance).

---

## 7.3 VendorContract (Entity)
- **Classification:** Entity
- **Purpose:** Contract with vendor (support, SLA, procurement framework).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| contract_number | VARCHAR(64) | Yes | — | Unique | |
| vendor_id | UUID | Yes | — | FK → Vendor, Index | |
| contract_type | VARCHAR(32) | Yes | — | | SUPPORT, SLA, FRAMEWORK, etc. |
| start_date | DATE | Yes | — | Index | |
| end_date | DATE | Yes | — | Index | |
| status | VARCHAR(32) | Yes | — | | ACTIVE, EXPIRED, TERMINATED |
| document_ref | VARCHAR(255) | No | — | | |
| notes | TEXT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** vendor_id → Vendor.
- **Financial Impact:** Yes (contract value).

---

## 7.4 VendorSLA (Entity)
- **Classification:** Entity
- **Purpose:** SLA definition (e.g. response time, resolution time).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| vendor_contract_id | UUID | Yes | — | FK → VendorContract, Index | |
| sla_type | VARCHAR(32) | Yes | — | | RESPONSE, RESOLUTION, UPTIME |
| target_minutes | INT | No | — | | Or target % for uptime |
| severity_level | VARCHAR(32) | No | — | | P1, P2, P3 |
| created_at | TIMESTAMPTZ | Yes | now() | | |
| updated_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** vendor_contract_id → VendorContract.
- **Financial Impact:** No (governance; may link to penalties).

---

## 7.5 VendorSLAInstance (Entity)
- **Classification:** Entity
- **Purpose:** One SLA instance (e.g. per fault/repair); status and breach.

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| vendor_sla_id | UUID | Yes | — | FK → VendorSLA, Index | |
| repair_order_id | UUID | No | — | FK → RepairOrder | Or fault_report_id |
| started_at | TIMESTAMPTZ | Yes | now() | Index | |
| due_at | TIMESTAMPTZ | No | — | Index | |
| completed_at | TIMESTAMPTZ | No | — | | |
| status | VARCHAR(32) | Yes | — | Index | SLAStatus enum |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** vendor_sla_id → VendorSLA; repair_order_id → RepairOrder.
- **Financial Impact:** No (vendor performance metrics).

---

## 7.6 VendorPerformanceMetric (Entity / Log)
- **Classification:** Log / Aggregate
- **Purpose:** Vendor performance (on-time delivery, SLA met, quality).

| Field | Type | Required | Default | Index | Notes |
|-------|------|----------|---------|-------|-------|
| id | UUID | Yes | gen_random_uuid() | PK | |
| vendor_id | UUID | Yes | — | FK → Vendor, Index | |
| metric_type | VARCHAR(32) | Yes | — | Index | DELIVERY_ON_TIME, SLA_MET, etc. |
| period_start | DATE | Yes | — | Index | |
| period_end | DATE | Yes | — | Index | |
| value | DECIMAL(12,4) | No | — | | e.g. percentage |
| count_met | INT | No | — | | |
| count_total | INT | No | — | | |
| created_at | TIMESTAMPTZ | Yes | now() | | |

- **Relationships:** vendor_id → Vendor.
- **Financial Impact:** No (governance).

---

# Part 8: Bounded Contexts & Aggregate Summary

## Bounded Contexts
1. **Reference & Configuration** — Branch, CostCenter, AssetCategory, Vendor, Currency, User, TagScheme.
2. **Core Asset Management** — Asset (AR), AssetStatusHistory, AssetAssignmentHistory, AssetDepreciationSchedule, AssetValuationHistory.
3. **Repairs & Maintenance** — FaultReport (AR), RepairOrder (AR), RepairOrderStatusHistory, RepairSparePartUsage, SparePart, SparePartMovement, Warranty.
4. **Procurement** — PurchaseRequest (AR), PurchaseRequestLine, Approval, PurchaseOrder (AR), PurchaseOrderLine, GoodsReceipt, GoodsReceiptLine, Invoice (AR), InvoiceLine, Payment.
5. **Insurance & Claims** — InsurancePolicy (AR), InsurancePolicyAsset, InsuranceEndorsement, InsuranceClaim (AR), InsuranceClaimPayout.
6. **Budget & Finance** — Budget (AR), BudgetConsumption, BudgetReservation, CostTrackingBreakdown; AssetDepreciationSchedule, AssetValuationHistory.
7. **Governance & Compliance** — AuditLog, ComplianceCheck, VendorContract, VendorSLA, VendorSLAInstance, VendorPerformanceMetric.

## Aggregate Roots
- **Asset** — Consistency: status, assignment, valuation, depreciation; children: status history, assignment history, depreciation schedule, valuation history.
- **FaultReport** — Consistency: fault lifecycle; can spawn RepairOrder.
- **RepairOrder** — Consistency: repair lifecycle, spare part usage; cost.
- **PurchaseRequest** — Consistency: lines, approval; spawns PO.
- **PurchaseOrder** — Consistency: lines, receipt, invoice linkage; financial commitment.
- **Invoice** — Consistency: lines, payments; paid_amount vs total_amount.
- **InsurancePolicy** — Consistency: schedule, endorsements, claims.
- **InsuranceClaim** — Consistency: payouts; claimed vs approved vs paid.
- **Budget** — Consistency: reservations + consumption ≤ total.

## Critical Invariants
- Asset: status transitions valid; book value ≥ 0; disposal method when disposed.
- PO: sum of line totals = total; quantity_received ≤ quantity_ordered per line.
- Invoice: sum of payments ≤ total_amount; paid_amount = sum(Payment.amount).
- Budget: sum(active BudgetReservation) + sum(BudgetConsumption) ≤ Budget.total_amount.
- RepairOrder: actual cost optional until COMPLETED; spare part usage deducts stock.

## High-Risk Consistency Areas
- **Budget reservation vs consumption:** Reserve on PR/PO, release or convert to consumption on receipt/invoice; use transactional boundaries.
- **Asset status vs assignment:** Status IN_USE should have at least one current assignment (custody or accountability); consider eventual consistency or saga.
- **Invoice vs PO line quantity_invoiced:** Sum of invoice line quantities per PO line ≤ quantity_received; enforce in application and/or trigger.

## Tables Likely > 1M Rows
- **AuditLog** — Partition by occurred_at; archive after 2–5 years.
- **AssetStatusHistory** — Partition by effective_at or asset_id range.
- **AssetAssignmentHistory** — Same as above.
- **ComplianceCheck** — If run frequently; partition by performed_at.
- **GoodsReceiptLine / InvoiceLine / Payment** — High volume in large orgs; index (entity_id, created_at).

## Archiving Strategy
- **AuditLog:** Archive to cold storage by occurred_at (e.g. > 2 years).
- **AssetStatusHistory / AssetAssignmentHistory:** Archive by effective_at for assets already DISPOSED/RETIRED.
- **Old fiscal Budget/BudgetConsumption:** Archive after year-end close and external audit.

## Event Sourcing Consideration
- **Asset:** Status and assignment changes are good candidates for event log (AssetStatusHistory is already a form of log); full event sourcing would store every change as event and derive current state.
- **Approval:** Approval chain could be event-sourced (each decision as event).
- **Budget:** Reservation and consumption could be event-sourced for full traceability.

---

*End of data model document. Implement in phases; ensure FK constraints, indexes, and application-layer invariants align with this design.*
