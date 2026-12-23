---
title: "Odoo 17 ERP — End-to-End Data Flow & Data Dictionary"
subtitle: "Thai Accounting Localization (บัญชีไทย)"
version: "17.0.1.0.0"
status: "Technical Reference"
tags:
  - odoo17
  - erp
  - accounting
  - thai-localization
  - data-dictionary
  - dfd
---

# Odoo 17 ERP — End-to-End Data Flow & Data Dictionary

> [!abstract] Scope
> This manual documents the transactional data flow across **Sales/AR**, **Purchasing/AP**, **Inventory & Valuation**, **Fixed Assets**, **Thai Accounting Extensions** (WHT, Billing Note, Post-dated Cheque), and the **Finance Core** (GL → Journal Entries → Bank Reconciliation).
>
> Field names are taken from the **actual deployed source** in this repository, not from generic Odoo documentation:
> - `custom_addons/thai_accounting_extensions/` — WHT, Billing Note, Cheque
> - `oca_addons/account-financial-tools/account_asset_management/` — Assets
> - Odoo 17 Community core — `sale`, `purchase`, `stock`, `account`

**Deployment context**

| Item | Value |
|---|---|
| Odoo Version | `17.0` Community (Docker image `odoo:17.0`) |
| Database | PostgreSQL 16 |
| Addons Path | `/mnt/extra-addons`, `/mnt/oca-addons/*` |
| Custom Modules | `thai_accounting_core`, `thai_accounting_extensions`, `mrp_advanced_flow`, `odoo_core_custom` |
| OCA Repos | `account-financial-reporting`, `account-financial-tools`, `account-reconcile`, `l10n-th`, `reporting-engine`, `server-ux`, `server-tools` |
| Multi-Company | Enabled — target scale 54 companies |

---

## 1. Master Data Flow Diagram (Master DFD)

```mermaid
flowchart TD
    %% ═══════════════ MASTER DATA ═══════════════
    subgraph MD["🗄️ MASTER DATA — ข้อมูลหลัก"]
        direction LR
        PARTNER[("res.partner<br/>Customer / Vendor")]
        PRODUCT[("product.product<br/>product.template")]
        COA[("account.account<br/>Chart of Accounts — ผังบัญชี")]
        JOURNAL[("account.journal<br/>Sales / Purchase / Bank / Misc")]
        TAXES[("account.tax<br/>VAT 7% + WHT Rates")]
    end

    %% ═══════════════ SALES & AR ═══════════════
    subgraph SALES["💰 SALES &amp; ACCOUNTS RECEIVABLE — งานขาย"]
        direction TB
        SO["Sales Order<br/><b>sale.order</b>"]
        SOL["Order Lines<br/><b>sale.order.line</b>"]
        DO["Delivery Order<br/><b>stock.picking</b> — outgoing"]
        INV["Customer Invoice / Tax Invoice<br/><b>account.move</b> — out_invoice"]
        CN["Credit Note — ใบลดหนี้<br/><b>account.move</b> — out_refund"]
        BN["Billing Note — ใบวางบิล<br/><b>account.billing.note</b>"]
        RCPT["Customer Receipt — ใบรับชำระ<br/><b>account.payment</b> — inbound"]
    end

    %% ═══════════════ PURCHASE & AP ═══════════════
    subgraph PURCH["🛒 PURCHASING &amp; ACCOUNTS PAYABLE — งานซื้อ"]
        direction TB
        PO["Purchase Order<br/><b>purchase.order</b>"]
        POL["Order Lines<br/><b>purchase.order.line</b>"]
        RR["Goods Receipt<br/><b>stock.picking</b> — incoming"]
        BILL["Vendor Bill — ตั้งหนี้<br/><b>account.move</b> — in_invoice"]
        DN["Debit Note — ใบเพิ่มหนี้<br/><b>account.move</b> — in_refund"]
        PAY["Vendor Payment — ใบจ่ายชำระ<br/><b>account.payment</b> — outbound"]
    end

    %% ═══════════════ THAI ACCOUNTING ═══════════════
    subgraph THAI["🇹🇭 THAI ACCOUNTING EXTENSIONS — บัญชีไทย"]
        direction TB
        WHT["Withholding Tax — ภาษีหัก ณ ที่จ่าย<br/><b>account.payment</b> ext. fields"]
        CERT["WHT Certificate 50 ทวิ<br/>QWeb PDF Report"]
        PND["PND Filing — ภ.ง.ด. 1 / 3 / 53<br/>wht_pnd_type"]
        CHQ["Cheque Register — ทะเบียนเช็ค<br/><b>account.cheque</b>"]
        CHQST{"Cheque State<br/>draft → holding →<br/>cleared / bounced"}
    end

    %% ═══════════════ INVENTORY ═══════════════
    subgraph INVT["📦 INVENTORY &amp; VALUATION — สินค้าคงคลัง"]
        direction TB
        SM["Stock Move<br/><b>stock.move</b>"]
        SML["Move Lines / Lots<br/><b>stock.move.line</b>"]
        QUANT[("On-Hand Quantity<br/><b>stock.quant</b>")]
        SVL["Valuation Layer<br/><b>stock.valuation.layer</b>"]
    end

    %% ═══════════════ ASSETS ═══════════════
    subgraph ASSET["🏭 FIXED ASSETS — ทะเบียนสินทรัพย์"]
        direction TB
        APROF["Asset Profile<br/><b>account.asset.profile</b>"]
        AST["Asset Register<br/><b>account.asset</b>"]
        ALINE["Depreciation Table<br/><b>account.asset.line</b>"]
        ACRON{{"Scheduled Action<br/>Compute Depreciation"}}
    end

    %% ═══════════════ FINANCE CORE ═══════════════
    subgraph FIN["📒 FINANCE CORE — แกนบัญชีแยกประเภท"]
        direction TB
        MOVE["Journal Entry<br/><b>account.move</b>"]
        AML["Journal Items — Dr / Cr<br/><b>account.move.line</b>"]
        GL[("General Ledger<br/>Trial Balance / P&amp;L / BS")]
        BST["Bank Statement<br/><b>account.bank.statement</b>"]
        RECO{"Bank Reconciliation<br/>Widget"}
        LOCK{{"Period Lock Dates<br/>fiscalyear_lock_date"}}
    end

    %% ─────────── MASTER DATA WIRING ───────────
    PARTNER -->|"Sets partner_id + payment terms"| SO
    PARTNER -->|"Sets partner_id + payment terms"| PO
    PRODUCT -->|"Supplies price, UoM, taxes"| SOL
    PRODUCT -->|"Supplies cost, UoM, taxes"| POL
    TAXES -->|"Computes VAT 7%"| INV
    TAXES -->|"Computes VAT 7%"| BILL
    TAXES -->|"wht_tax_id — 1/2/3/5%"| WHT
    COA -->|"Defines account_id"| AML
    JOURNAL -->|"Defines journal_id + sequence"| MOVE

    %% ─────────── SALES FLOW ───────────
    SO --> SOL
    SO -->|"Confirms — creates procurement"| DO
    SOL -->|"Invoices via qty_to_invoice"| INV
    DO -->|"Validates — sets qty_delivered"| SM
    INV -->|"Grouped for collection"| BN
    BN -->|"Presented to customer"| RCPT
    INV -->|"Posts AR + Output VAT"| MOVE
    INV -->|"Reversed by"| CN
    CN -->|"Posts contra entry"| MOVE
    RCPT -->|"Reconciles amount_residual → 0"| INV
    RCPT -->|"Posts Dr Bank / Cr AR"| MOVE
    RCPT -.->|"Paid by cheque — inbound"| CHQ

    %% ─────────── PURCHASE FLOW ───────────
    PO --> POL
    PO -->|"Confirms — creates receipt"| RR
    POL -->|"Bills via qty_to_invoice"| BILL
    RR -->|"Validates — 3-way match"| SM
    BILL -->|"Posts AP + Input VAT"| MOVE
    BILL -->|"Adjusted by"| DN
    PAY -->|"Reconciles amount_residual → 0"| BILL
    PAY -->|"Posts Dr AP / Cr Bank"| MOVE
    PAY -->|"Deducts wht_amount from payable"| WHT
    PAY -.->|"Paid by cheque — outbound"| CHQ

    %% ─────────── THAI FLOW ───────────
    WHT -->|"Prints 50 ทวิ per payment"| CERT
    WHT -->|"Aggregates monthly by wht_income_type"| PND
    WHT -->|"Should post Cr WHT Payable"| MOVE
    CHQ --> CHQST
    CHQST -->|"action_clear — _create_clearing_entry"| MOVE
    CHQST -.->|"Bounced — manual reversal"| MOVE

    %% ─────────── INVENTORY FLOW ───────────
    SM --> SML
    SML -->|"Updates on-hand"| QUANT
    SM -->|"Generates on validation"| SVL
    SVL -->|"Posts Dr/Cr Stock Interim — AVCO/FIFO"| MOVE

    %% ─────────── ASSET FLOW ───────────
    BILL -.->|"Capitalises asset purchase"| AST
    APROF -->|"Supplies accounts, method, journal"| AST
    AST -->|"Generates schedule via compute_depreciation_board"| ALINE
    ACRON -->|"Monthly — create_move"| ALINE
    ALINE -->|"Posts Dr Depr. Expense / Cr Accum. Depr."| MOVE

    %% ─────────── FINANCE CORE FLOW ───────────
    MOVE --> AML
    AML -->|"Aggregates by account_id"| GL
    BST -->|"Imported / manual"| RECO
    RECO -->|"Matches to open AML"| AML
    RECO -->|"Creates counterpart entries"| MOVE
    LOCK -.->|"Blocks posting before date"| MOVE
    GL -->|"Feeds OCA financial reports"| RPT["📊 Reports<br/>Trial Balance · P&amp;L · Balance Sheet<br/>Aged AR/AP · General Ledger"]

    %% ─────────── STYLING ───────────
    classDef master fill:#E8EAF6,stroke:#3F51B5,stroke-width:2px,color:#1A1A1A
    classDef sales fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#1A1A1A
    classDef purch fill:#FFF3E0,stroke:#E65100,stroke-width:2px,color:#1A1A1A
    classDef thai fill:#FCE4EC,stroke:#AD1457,stroke-width:2px,color:#1A1A1A
    classDef inv fill:#E0F7FA,stroke:#00838F,stroke-width:2px,color:#1A1A1A
    classDef asset fill:#F3E5F5,stroke:#6A1B9A,stroke-width:2px,color:#1A1A1A
    classDef fin fill:#FFFDE7,stroke:#F9A825,stroke-width:3px,color:#1A1A1A

    class PARTNER,PRODUCT,COA,JOURNAL,TAXES master
    class SO,SOL,DO,INV,CN,BN,RCPT sales
    class PO,POL,RR,BILL,DN,PAY purch
    class WHT,CERT,PND,CHQ,CHQST thai
    class SM,SML,QUANT,SVL inv
    class APROF,AST,ALINE,ACRON asset
    class MOVE,AML,GL,BST,RECO,LOCK,RPT fin
```

> [!tip] Reading the diagram
> **Solid arrows** = automatic / system-generated data flow.
> **Dotted arrows** = optional or manually-triggered flow (cheque payment, asset capitalisation, bounce reversal).
> Every path eventually converges on `account.move` → `account.move.line`, which is the **single source of truth** for the General Ledger.

---

## 2. Domain Detail: Sales & Accounts Receivable

### 2.1 Flow Sequence

```mermaid
flowchart LR
    A["Quotation<br/>state=draft"] -->|"action_confirm"| B["Sales Order<br/>state=sale"]
    B -->|"_action_launch_stock_rule"| C["Delivery<br/>stock.picking"]
    C -->|"button_validate"| D["qty_delivered updated"]
    D -->|"_create_invoices"| E["Draft Invoice"]
    E -->|"action_post"| F["Posted Invoice<br/>payment_state=not_paid"]
    F -->|"account.billing.note"| G["Billing Note<br/>ใบวางบิล"]
    G -->|"account.payment.register"| H["Receipt<br/>payment_state=paid"]

    classDef s fill:#E8F5E9,stroke:#2E7D32,color:#1A1A1A
    class A,B,C,D,E,F,G,H s
```

### 2.2 Model & Field Mapping

#### `sale.order` — ใบสั่งขาย

| Field | Type | Purpose |
|---|---|---|
| `name` | Char | SO number, from `ir.sequence` (`sale.order`) |
| `partner_id` | Many2one `res.partner` | Customer — drives AR account & pricelist |
| `partner_invoice_id` | Many2one | Invoice address (may differ from delivery) |
| `date_order` | Datetime | Order date — basis for reporting periods |
| `state` | Selection | `draft` → `sent` → `sale` → `done` / `cancel` |
| `amount_untaxed` | Monetary | Net before VAT |
| `amount_tax` | Monetary | VAT 7% total |
| `amount_total` | Monetary | Gross payable |
| `invoice_status` | Selection | `no` / `to invoice` / `invoiced` / `upselling` |
| `picking_ids` | One2many `stock.picking` | Linked deliveries |
| `invoice_ids` | Many2many `account.move` | Generated invoices |
| `analytic_account_id` | Many2one | Cost centre — ศูนย์ต้นทุน |

#### `sale.order.line`

| Field | Type | Purpose |
|---|---|---|
| `product_id` | Many2one | Drives income account via product category |
| `product_uom_qty` | Float | Ordered quantity |
| `qty_delivered` | Float | Set by `stock.move` validation |
| `qty_invoiced` | Float | Set by invoice posting |
| `qty_to_invoice` | Float (computed) | `qty_delivered - qty_invoiced` |
| `price_unit` / `price_subtotal` | Float / Monetary | Pricing |
| `tax_id` | Many2many `account.tax` | VAT 7% Output |

#### `account.move` (`move_type = out_invoice`) — ใบกำกับภาษี / ใบแจ้งหนี้

| Field | Type | Purpose |
|---|---|---|
| `name` | Char | Invoice number, per-journal sequence |
| `move_type` | Selection | `out_invoice` / `out_refund` |
| `partner_id` | Many2one | Customer |
| `invoice_date` | Date | **Tax point** — determines VAT period |
| `invoice_date_due` | Date | Derived from `invoice_payment_term_id` |
| `state` | Selection | `draft` → `posted` → `cancel` |
| `payment_state` | Selection | `not_paid` / `in_payment` / `partial` / `paid` / `reversed` |
| `amount_total` | Monetary | Gross |
| `amount_residual` | Monetary | **Outstanding balance** — consumed by Billing Note |
| `line_ids` | One2many `account.move.line` | Dr/Cr postings |
| `invoice_origin` | Char | Source SO reference |

### 2.3 Accounting Impact — Invoicing

> Example: Sale of services THB 1,000 + VAT 7%

```text
POSTING: account.move (out_invoice) — action_post()

  Dr  1130-00  Trade Debtors (AR)                 1,070.00
        Cr  4110-00  Sales Revenue                            1,000.00
        Cr  2130-00  Output VAT 7% (ภาษีขาย)                     70.00
```

| Line | `account_id` source | `debit` | `credit` |
|---|---|---|---|
| Receivable | `partner_id.property_account_receivable_id` | 1,070.00 | — |
| Revenue | `product_id.property_account_income_id` | — | 1,000.00 |
| Output VAT | `account.tax.invoice_repartition_line_ids` | — | 70.00 |

> [!warning] Thai VAT Tax Point (จุดความรับผิดในการเสียภาษี)
> For **services**, Thai law sets the VAT tax point at **receipt of payment**, not at invoicing. Correct Thai practice therefore uses a **Deferred Output VAT** account (`ภาษีขายรอเรียกเก็บ`) at invoice time, reclassified to Output VAT on receipt.
> **This is not implemented** in `thai_accounting_extensions` — see §8 Gap Register.

### 2.4 Accounting Impact — Customer Receipt

```text
POSTING: account.payment (payment_type=inbound) — action_post()

  Dr  1010-00  Bank / Cash                        1,070.00
        Cr  1130-00  Trade Debtors (AR)                       1,070.00

  → Reconciliation sets invoice.amount_residual = 0
  → invoice.payment_state = 'paid'
```

### 2.5 Billing Note — ใบวางบิล (`account.billing.note`)

Custom model in `thai_accounting_extensions/models/account_billing_note.py`. This is a **collection document**, not an accounting document — it posts **no journal entry**.

| Field | Type | Notes |
|---|---|---|
| `name` | Char | Sequence `account.billing.note` → `BN/%(year)s/00001` (padding 5) |
| `partner_id` | Many2one `res.partner` | Domain `customer_rank > 0` |
| `date` | Date | Billing date — วันที่วางบิล |
| `expected_payment_date` | Date | Expected collection date |
| `invoice_ids` | Many2many `account.move` | Relation table `billing_note_invoice_rel` |
| `total_amount` | Monetary (computed, stored) | `sum(invoice_ids.amount_residual)` |
| `invoice_count` | Integer (computed, stored) | Number of grouped invoices |
| `state` | Selection | `draft` → `confirmed` → `done` / `cancelled` |
| `company_id` | Many2one `res.company` | Multi-company scoping |

**Invoice selection domain** (enforced both on the field and in `_onchange_partner_id`):

```python
[('partner_id', '=', self.partner_id.id),
 ('move_type', 'in', ['out_invoice', 'out_refund']),
 ('state', '=', 'posted'),
 ('payment_state', 'in', ['not_paid', 'partial'])]
```

**Business rules implemented**
- `action_confirm()` raises `UserError` if `invoice_ids` is empty.
- `_onchange_partner_id` clears `invoice_ids` via `[(5, 0, 0)]` when the customer changes — prevents cross-partner contamination.
- `total_amount` tracks `amount_residual`, so partial payments are reflected automatically.

> [!note] Design characteristic
> `total_amount` is **stored and recomputed** on `invoice_ids.amount_residual`. As invoices get paid, a confirmed Billing Note's total will decrease. The document does not freeze its value at confirmation time.

---

## 3. Domain Detail: Purchasing & Accounts Payable

### 3.1 Model & Field Mapping

#### `purchase.order` — ใบสั่งซื้อ

| Field | Type | Purpose |
|---|---|---|
| `name` | Char | PO number |
| `partner_id` | Many2one | Vendor |
| `date_order` / `date_planned` | Datetime | Order / expected receipt |
| `state` | Selection | `draft` → `sent` → `purchase` → `done` / `cancel` |
| `invoice_status` | Selection | `no` / `to invoice` / `invoiced` |
| `picking_ids` | One2many `stock.picking` | Goods receipts (RR) |
| `invoice_ids` | Many2many `account.move` | Vendor bills |
| `amount_total` | Monetary | Gross committed |

#### `purchase.order.line`

| Field | Type | Purpose |
|---|---|---|
| `product_qty` | Float | Ordered |
| `qty_received` | Float | Set by receipt validation |
| `qty_invoiced` | Float | Set by bill posting |
| `price_unit` | Float | Vendor price |
| `taxes_id` | Many2many `account.tax` | Input VAT 7% |
| `account_analytic_id` | Many2one | Cost centre |

#### `account.move` (`move_type = in_invoice`) — ตั้งหนี้

Same structural fields as the customer invoice, with:
- `partner_id.property_account_payable_id` driving the AP line
- `ref` holding the **vendor's own document number** (critical for Thai input-VAT reporting — รายงานภาษีซื้อ)

### 3.2 Accounting Impact — Vendor Bill

```text
POSTING: account.move (in_invoice) — action_post()

  Dr  5300-00  Expense / Inventory                1,000.00
  Dr  1150-00  Input VAT 7% (ภาษีซื้อ)               70.00
        Cr  2110-00  Trade Creditors (AP)                     1,070.00
```

### 3.3 Accounting Impact — Vendor Payment **with Withholding Tax**

This is the defining Thai transaction. Service payment of THB 1,000 + VAT 7%, WHT 3%:

```text
POSTING: account.payment (payment_type=outbound) + WHT

  Dr  2110-00  Trade Creditors (AP)               1,070.00
        Cr  1010-00  Bank                                     1,040.00
        Cr  2160-00  WHT Payable (ภาษีหัก ณ ที่จ่ายค้างจ่าย)      30.00
```

| Component | Calculation | Amount |
|---|---|---|
| `wht_base_amount` | Net excl. VAT | 1,000.00 |
| `wht_tax_id.amount` | Rate % | 3.0 |
| `wht_amount` | `abs(base × rate / 100)` | 30.00 |
| Cash actually paid | `amount_total − wht_amount` | 1,040.00 |

> [!danger] Implementation gap — WHT journal posting
> In `account_payment_wht.py` the WHT fields are **data-capture and reporting only**. The model extends `account.payment` with fields and a `_compute_wht_amount` method, but it does **not** override payment move-line generation (`_prepare_move_line_default_vals` or `_synchronize_to_moves`).
>
> **Consequence:** posting a payment credits the full `amount` to Bank. The `Cr WHT Payable 30.00` line above is **not** created automatically — it must be entered manually, or the module must be extended. See §8.

---

## 4. Domain Detail: Thai Accounting Extensions

### 4.1 Withholding Tax — ภาษีหัก ณ ที่จ่าย

**Model:** `account.payment` (inherited) — `custom_addons/thai_accounting_extensions/models/account_payment_wht.py`

| Field | Type | Definition |
|---|---|---|
| `wht_tax_id` | Many2one `account.tax` | WHT rate. Domain `type_tax_use = 'purchase'`. Typically 1% / 2% / 3% / 5% |
| `wht_base_amount` | Monetary | Base for calculation. Defaulted from `amount` via `_onchange_wht_tax_id` when blank |
| `wht_amount` | Monetary, computed + stored, `readonly=False` | `abs(wht_base_amount × wht_tax_id.amount / 100.0)` — user-overridable |
| `wht_reference` | Char, `copy=False` | Certificate number (หนังสือรับรอง 50 ทวิ) |
| `wht_date` | Date, `copy=False` | Certificate date, defaults to today |
| `wht_income_type` | Selection | Revenue Code Section 40 category |
| `wht_pnd_type` | Selection | `pnd1` / `pnd3` / `pnd53` filing form |

**`wht_income_type` — ประเภทเงินได้ ตามมาตรา 40**

| Code | Thai | English | Typical Rate |
|---|---|---|---|
| `1` | เงินเดือน ค่าจ้าง | Salary, wages — §40(1) | Progressive |
| `2` | ค่านายหน้า | Commission, brokerage — §40(2) | 3% |
| `3` | ค่าลิขสิทธิ์ | Royalties, goodwill — §40(3) | 3% |
| `4a` | ดอกเบี้ย | Interest — §40(4)(a) | 1% |
| `4b` | เงินปันผล | Dividends — §40(4)(b) | 10% |
| `5` | ค่าเช่าทรัพย์สิน | Rental of property — §40(5) | 5% |
| `6` | ค่าวิชาชีพอิสระ | Professional fees — §40(6) | 3% |
| `7` | ค่ารับเหมา | Construction / contracting — §40(7) | 3% |
| `8` | ค่าบริการ/อื่นๆ | Services, other — §40(8) | 3% |

**`wht_pnd_type` — แบบยื่นภาษี**

| Value | Form | Applies to | Filing deadline |
|---|---|---|---|
| `pnd1` | ภ.ง.ด. 1 | Employment income (§40(1)–(2)) | 7th of following month |
| `pnd3` | ภ.ง.ด. 3 | Payments to **individuals** (บุคคลธรรมดา) | 7th of following month |
| `pnd53` | ภ.ง.ด. 53 | Payments to **juristic persons** (นิติบุคคล) | 7th of following month |

**QWeb Report — 50 ทวิ Certificate**
`reports/wht_certificate_report.xml` renders from the payment record using:
`o.partner_id`, `o.company_id`, `o.date`, `o.currency_id`, `o.wht_reference`, `o.wht_date`, `o.wht_base_amount`, `o.wht_amount`, `o.wht_income_type`, `o.wht_pnd_type`.

### 4.2 Post-dated Cheque — เช็ครับ / เช็คจ่าย

**Model:** `account.cheque` — `custom_addons/thai_accounting_extensions/models/account_cheque.py`
`_order = 'date_due asc, id desc'` · inherits `mail.thread`, `mail.activity.mixin`

| Field | Type | Definition |
|---|---|---|
| `name` | Char, required, tracked | Cheque number — **manually entered** (no sequence) |
| `cheque_type` | Selection, required | `inbound` (เช็ครับ) / `outbound` (เช็คจ่าย) |
| `bank_id` | Many2one `res.bank`, required | Drawee bank |
| `bank_account_id` | Many2one `res.partner.bank` | Specific account |
| `amount` | Monetary, required, tracked | Face value. SQL constraint `CHECK(amount > 0)` |
| `date_issue` | Date, required | Issue date — defaults today |
| `date_due` | Date, required, tracked | **Post-dated maturity** — primary sort key |
| `partner_id` | Many2one `res.partner`, required | Drawer / payee |
| `state` | Selection, tracked | See state machine below |
| `journal_id` | Many2one `account.journal` | Domain `type in ('bank','cash')` — used for clearing |
| `move_id` | Many2one `account.move`, readonly | Generated clearing entry |
| `payment_id` | Many2one `account.payment`, readonly | Link back to originating payment |
| `company_id` | Many2one `res.company`, required | Multi-company scoping |

#### State Machine

```mermaid
stateDiagram-v2
    [*] --> draft: create
    draft --> holding: action_receive()
    holding --> cleared: action_clear()<br/>→ _create_clearing_entry()
    holding --> bounced: action_bounce()
    draft --> cancelled: action_cancel()
    holding --> cancelled: action_cancel()
    cleared --> cancelled: action_cancel()<br/>→ _reverse_moves()
    bounced --> draft: action_reset_to_draft()
    cancelled --> draft: action_reset_to_draft()
    cleared --> [*]
```

**Transition guards implemented in code**

| Action | Precondition | Effect |
|---|---|---|
| `action_receive()` | `state == 'draft'` | → `holding` |
| `action_clear()` | `state == 'holding'` **and** `journal_id` set | Creates + posts `move_id`, → `cleared` |
| `action_bounce()` | `state == 'holding'` | → `bounced` (no reversal posted) |
| `action_cancel()` | Any state | If `move_id.state == 'posted'`, calls `_reverse_moves(cancel=True)`; → `cancelled` |
| `action_reset_to_draft()` | `state in ('cancelled','bounced')` | → `draft` |

Each guard raises `UserError` with a Thai-language message when violated.

#### Accounting Impact — Cheque Clearing

From `_create_clearing_entry()`:

**Inbound (เช็ครับ) — customer's cheque clears**
```text
  Dr  journal_id.default_account_id  (Bank)                   XXX
        Cr  partner_id.property_account_receivable_id  (AR)         XXX
```

**Outbound (เช็คจ่าย) — our cheque is presented**
```text
  Dr  partner_id.property_account_payable_id  (AP)            XXX
        Cr  journal_id.default_account_id  (Bank)                   XXX
```

Account resolution falls back to `company_id.account_journal_payment_debit_account_id` / `..._credit_account_id` (the outstanding receipts/payments accounts) when the partner property is unset. If neither resolves, a `UserError` is raised before any move is created.

> [!warning] Reconciliation behaviour
> `_create_clearing_entry()` builds the move directly from `line_ids` and calls `action_post()`. It **does not reconcile** the generated AR/AP line against the originating invoice or payment. The clearing entry therefore leaves an open item on the partner ledger that must be matched manually. `payment_id` is declared but never populated by the clearing logic.

> [!warning] No cheque sequence
> `data/sequence_data.xml` defines a sequence for `account.billing.note` only. `account.cheque.name` is a required free-text field — cheque numbers are transcribed from the physical cheque, which is correct for **inbound** cheques but means **outbound** cheque-book numbering is not system-controlled.

### 4.3 Security (`ir.model.access.csv`)

| Model | `account.group_account_user` | `account.group_account_manager` |
|---|---|---|
| `account.billing.note` | read / write / create | read / write / create / **unlink** |
| `account.cheque` | read / write / create | read / write / create / **unlink** |

Deletion is reserved to Accounting Managers on both models.

---

## 5. Domain Detail: Inventory & Valuation

### 5.1 Flow

```mermaid
flowchart LR
    A["stock.picking<br/>state=assigned"] -->|"button_validate"| B["stock.move<br/>state=done"]
    B --> C["stock.move.line<br/>lot_id / quantity"]
    C -->|"_update_available_quantity"| D[("stock.quant")]
    B -->|"_create_out_svl / _create_in_svl"| E["stock.valuation.layer"]
    E -->|"_account_entry_move"| F["account.move<br/>journal_id = stock journal"]

    classDef i fill:#E0F7FA,stroke:#00838F,color:#1A1A1A
    class A,B,C,D,E,F i
```

### 5.2 Model & Field Mapping

#### `stock.picking`

| Field | Type | Purpose |
|---|---|---|
| `name` | Char | Reference (WH/IN/00001, WH/OUT/00001) |
| `picking_type_id` | Many2one `stock.picking.type` | `code` = `incoming` / `outgoing` / `internal` |
| `partner_id` | Many2one | Vendor or customer |
| `scheduled_date` / `date_done` | Datetime | Planned vs. actual |
| `state` | Selection | `draft` → `waiting` → `confirmed` → `assigned` → `done` |
| `origin` | Char | Source SO / PO |

#### `stock.move` / `stock.move.line`

| Field | Model | Purpose |
|---|---|---|
| `product_id` | `stock.move` | Item moved |
| `product_uom_qty` | `stock.move` | Demand |
| `quantity` | `stock.move` | Done quantity (Odoo 17 field name) |
| `location_id` / `location_dest_id` | `stock.move` | Source / destination — determines valuation impact |
| `lot_id` | `stock.move.line` | Lot / serial traceability |
| `state` | `stock.move` | `done` triggers valuation |

#### `stock.valuation.layer`

| Field | Type | Purpose |
|---|---|---|
| `stock_move_id` | Many2one | Originating move |
| `quantity` | Float | Signed quantity delta |
| `unit_cost` | Float | Cost applied (AVCO / FIFO / Standard) |
| `value` | Monetary | Signed valuation delta |
| `remaining_qty` / `remaining_value` | Float / Monetary | FIFO layer consumption tracking |
| `account_move_id` | Many2one `account.move` | GL entry, when perpetual valuation is on |

### 5.3 Accounting Impact — Perpetual (Automated) Valuation

> Requires `product.category.property_valuation = 'real_time'`

**Goods Receipt (รับสินค้า)**
```text
  Dr  1310-00  Inventory / Stock Valuation                    XXX
        Cr  2140-00  Stock Interim — Received (GR/IR)              XXX
```
On vendor bill posting, the interim account is cleared:
```text
  Dr  2140-00  Stock Interim — Received                       XXX
  Dr  1150-00  Input VAT 7%                                    XX
        Cr  2110-00  Trade Creditors (AP)                          XXX
```

**Delivery (จ่ายสินค้าออก) — COGS recognition**
```text
  Dr  5110-00  Cost of Goods Sold                             XXX
        Cr  1310-00  Inventory / Stock Valuation                   XXX
```

| Account role | Source field on `product.category` |
|---|---|
| Stock Valuation | `property_stock_valuation_account_id` |
| Stock Input (GR/IR) | `property_stock_account_input_categ_id` |
| Stock Output | `property_stock_account_output_categ_id` |
| COGS | `property_account_expense_categ_id` |
| Stock Journal | `property_stock_journal` |

> [!note] Manual (Periodic) valuation
> If `property_valuation = 'manual_periodic'`, `stock.valuation.layer` records are still created for reporting, but **no `account.move` is generated**. COGS must be posted by period-end journal entry. Confirm which mode each of the 54 companies uses before relying on the postings above.

---

## 6. Domain Detail: Fixed Assets & Depreciation

**Module:** `oca_addons/account-financial-tools/account_asset_management`

### 6.1 Flow

```mermaid
flowchart TD
    A["account.asset.profile<br/>Template: accounts + method + journal"] -->|"profile_id"| B["account.asset<br/>state=draft"]
    B -->|"compute_depreciation_board()"| C["account.asset.line<br/>type=depreciate"]
    B -->|"validate()"| D["state=open"]
    E{{"Scheduled Action<br/>ir.cron — monthly"}} -->|"create_move()"| C
    C -->|"posts"| F["account.move<br/>Dr Expense / Cr Accum. Depr."]
    F -->|"move_check=True"| C
    D -->|"fully depreciated"| G["state=close"]
    D -->|"disposal / date_remove"| H["state=removed"]

    classDef a fill:#F3E5F5,stroke:#6A1B9A,color:#1A1A1A
    class A,B,C,D,E,F,G,H a
```

### 6.2 `account.asset.profile` — Asset Category Template

| Field | Type | Purpose |
|---|---|---|
| `name` | Char, required | Profile name (e.g. "Office Equipment — 5 yrs") |
| `account_asset_id` | Many2one `account.account` | **Asset (cost) account** — Dr on acquisition |
| `account_depreciation_id` | Many2one | **Accumulated Depreciation** — Cr each period |
| `account_expense_depreciation_id` | Many2one | **Depreciation Expense** — Dr each period |
| `account_plus_value_id` | Many2one | Gain on disposal |
| `account_min_value_id` | Many2one | Loss on disposal |
| `account_residual_value_id` | Many2one | Residual value on removal |
| `journal_id` | Many2one `account.journal` | Journal for depreciation entries |
| `method` | Selection | `linear` / `degressive` / `degr-linear` / `degr-limit` |
| `method_number` | Integer | Number of depreciation periods |
| `method_period` | Selection | `month` / `quarter` / `year` |
| `method_time` | Selection | `year` / `number` / `end` |
| `method_progress_factor` | Float | Degressive factor (default 0.3) |
| `prorata` | Boolean | Prorate first period from `date_start` |
| `days_calc` | Boolean | Calculate on exact day count |
| `use_leap_years` | Boolean | Leap-year adjustment |
| `salvage_value` / `salvage_type` | Float / Selection | Residual handling |
| `open_asset` | Boolean | Auto-confirm asset on creation |
| `allow_reversal` | Boolean | Permit reversal of posted depreciation |
| `company_id` | Many2one | Multi-company scoping |

### 6.3 `account.asset` — ทะเบียนสินทรัพย์

| Field | Type | Purpose |
|---|---|---|
| `name` | Char, required | Asset description |
| `code` | Char | Asset tag / inventory number |
| `profile_id` | Many2one `account.asset.profile`, required | Inherits accounts + method |
| `purchase_value` | Monetary, required | **Acquisition cost** |
| `salvage_value` | Monetary | Residual value not depreciated |
| `depreciation_base` | Monetary, computed | `purchase_value − salvage_value` |
| `value_depreciated` | Monetary, computed | Accumulated to date |
| `value_residual` | Monetary, computed | **Net Book Value (NBV)** |
| `date_start` | Date, required | Depreciation start — in-service date |
| `date_remove` | Date, readonly | Disposal date |
| `method` | Selection | Overrides profile if needed |
| `method_number` | Integer | Periods |
| `method_period` | Selection | `month` / `quarter` / `year` |
| `method_end` | Date | Alternative to `method_number` |
| `method_progress_factor` | Float | Degressive factor |
| `prorata` | Boolean | First-period proration |
| `carry_forward_missed_depreciations` | Boolean | Roll unposted periods forward |
| `state` | Selection | `draft` → `open` → `close` / `removed` |
| `partner_id` | Many2one | Supplier of the asset |
| `depreciation_line_ids` | One2many `account.asset.line` | Depreciation schedule |
| `account_move_line_ids` | One2many `account.move.line` | All GL lines linked to the asset |
| `group_ids` | Many2many `account.asset.group` | Reporting hierarchy |
| `company_id` / `currency_id` | Many2one | Scoping |

### 6.4 `account.asset.line` — Depreciation Schedule Row

| Field | Type | Purpose |
|---|---|---|
| `asset_id` | Many2one `account.asset` | Parent |
| `previous_id` | Many2one (self) | Prior line — chains the schedule |
| `line_date` | Date, required | **Depreciation date** — posting date of the entry |
| `line_days` | Integer, readonly | Day count used when `days_calc = True` |
| `amount` | Monetary, required | Depreciation charge for the period |
| `depreciation_base` | Monetary | Base at line creation |
| `depreciated_value` | Monetary | Cumulative depreciation up to this line |
| `remaining_value` | Monetary | NBV after this line |
| `type` | Selection | `create` / `depreciate` / `remove` |
| `move_id` | Many2one `account.move`, readonly | Posted entry |
| `move_check` | Boolean | True once posted — blocks recomputation |
| `init_entry` | Boolean | Opening balance line (migrated data, not posted) |
| `parent_state` | Selection (related) | Asset state |

### 6.5 Accounting Impact — Asset Lifecycle

**1. Acquisition** (from vendor bill, capitalised)
```text
  Dr  1610-00  Fixed Asset — Cost  [profile.account_asset_id]      100,000.00
  Dr  1150-00  Input VAT 7%                                          7,000.00
        Cr  2110-00  Trade Creditors (AP)                                 107,000.00
```

**2. Monthly Depreciation** — generated by `account.asset.line.create_move()`
> Straight-line, 5 years, no salvage → 100,000 / 60 = 1,666.67 per month

```text
  Dr  5610-00  Depreciation Expense  [account_expense_depreciation_id]  1,666.67
        Cr  1690-00  Accumulated Depreciation  [account_depreciation_id]     1,666.67
```

The debit/credit direction is resolved in `account_asset_line.py` by the sign of the computed amount, so **negative adjustment lines automatically reverse** the entry direction.

**3. Disposal** (NBV 40,000, sold for 45,000)
```text
  Dr  1690-00  Accumulated Depreciation                          60,000.00
  Dr  1010-00  Bank — proceeds                                   45,000.00
        Cr  1610-00  Fixed Asset — Cost                                  100,000.00
        Cr  4910-00  Gain on Disposal  [account_plus_value_id]             5,000.00
```
A loss instead posts to `account_min_value_id`.

> [!tip] Thai tax alignment
> Thai Revenue Code prescribes maximum depreciation rates (commonly 20% p.a. for equipment/vehicles, 5% for buildings, 20%–33.3% for computers). Where book depreciation differs from tax depreciation, maintain the difference as a **book–tax reconciliation** outside Odoo, or run a second asset profile for tax purposes.

---

## 7. Domain Detail: Finance Core

### 7.1 The Convergence Point

Every domain in §2–§6 terminates in the same two tables. This is the architectural invariant of the system:

```mermaid
flowchart TD
    SRC1["Customer Invoice"] --> M["<b>account.move</b><br/>Journal Entry Header"]
    SRC2["Vendor Bill"] --> M
    SRC3["Payment / Receipt"] --> M
    SRC4["Cheque Clearing"] --> M
    SRC5["Stock Valuation"] --> M
    SRC6["Asset Depreciation"] --> M
    SRC7["Manual Entry"] --> M
    M --> L["<b>account.move.line</b><br/>debit / credit / account_id"]
    L --> GL[("General Ledger")]
    GL --> R1["Trial Balance"]
    GL --> R2["Profit &amp; Loss"]
    GL --> R3["Balance Sheet"]
    GL --> R4["Aged AR / AP"]
    GL --> R5["VAT Reports — ภาษีซื้อ / ภาษีขาย"]

    classDef f fill:#FFFDE7,stroke:#F9A825,stroke-width:2px,color:#1A1A1A
    class M,L,GL,R1,R2,R3,R4,R5 f
```

### 7.2 `account.account` — Chart of Accounts (ผังบัญชี)

| Field | Type | Purpose |
|---|---|---|
| `code` | Char | Account code — sorting and reporting key |
| `name` | Char | Account name |
| `account_type` | Selection | `asset_receivable`, `liability_payable`, `income`, `expense`, `asset_fixed`, `liability_current`, … |
| `reconcile` | Boolean | **Must be True** for AR/AP/Outstanding accounts |
| `currency_id` | Many2one | Forces a foreign currency |
| `tax_ids` | Many2many `account.tax` | Default taxes |
| `company_id` | Many2one | Per-company CoA (54 companies) |
| `deprecated` | Boolean | Blocks new postings without deleting history |

### 7.3 `account.move` / `account.move.line`

#### `account.move`

| Field | Type | Purpose |
|---|---|---|
| `name` | Char | Entry number from journal sequence |
| `journal_id` | Many2one `account.journal`, required | Determines sequence and default accounts |
| `date` | Date, required | **GL posting date** — drives the fiscal period |
| `ref` | Char | External reference (vendor doc no., cheque no.) |
| `state` | Selection | `draft` → `posted` → `cancel` |
| `move_type` | Selection | `entry`, `out_invoice`, `in_invoice`, `out_refund`, `in_refund`, … |
| `line_ids` | One2many `account.move.line` | Must balance: Σ debit = Σ credit |
| `company_id` | Many2one | Scoping |

#### `account.move.line`

| Field | Type | Purpose |
|---|---|---|
| `account_id` | Many2one `account.account`, required | GL account hit |
| `partner_id` | Many2one | Subledger key for Aged AR/AP |
| `name` | Char | Line label |
| `debit` / `credit` | Monetary | **Never both non-zero on one line** |
| `balance` | Monetary | `debit − credit` |
| `amount_currency` | Monetary | Foreign-currency amount |
| `date_maturity` | Date | Due date — drives ageing buckets |
| `reconciled` | Boolean | Fully matched |
| `full_reconcile_id` | Many2one `account.full.reconcile` | Reconciliation group |
| `matching_number` | Char | Human-readable match ref |
| `analytic_distribution` | JSON | Cost-centre allocation (Odoo 17 replaces `analytic_account_id`) |
| `tax_ids` / `tax_line_id` | Many2many / Many2one | Tax base vs. tax line — drives VAT reports |

> [!important] The balancing invariant
> `account.move` cannot be posted unless `sum(line_ids.debit) == sum(line_ids.credit)`. Every Dr/Cr block in this document represents exactly one `account.move` with two or more `account.move.line` records.

### 7.4 Bank Reconciliation

**Modules:** Odoo core `account` + OCA `account-reconcile` (`account_reconciliation_widget`)

```mermaid
flowchart LR
    A["Bank Statement Import<br/><b>account.bank.statement</b>"] --> B["Statement Lines<br/><b>account.bank.statement.line</b>"]
    B --> C{"Reconciliation<br/>Widget"}
    C -->|"Match existing"| D["Open account.move.line<br/>Outstanding Receipts/Payments"]
    C -->|"Create counterpart"| E["New account.move"]
    C -->|"Reconciliation Model"| F["Auto-match rules<br/>bank fees, rounding"]
    D --> G["full_reconcile_id set<br/>reconciled = True"]
    E --> G

    classDef f fill:#FFFDE7,stroke:#F9A825,color:#1A1A1A
    class A,B,C,D,E,F,G f
```

| Model | Key Fields |
|---|---|
| `account.bank.statement` | `name`, `date`, `journal_id`, `balance_start`, `balance_end_real`, `line_ids` |
| `account.bank.statement.line` | `date`, `payment_ref`, `partner_id`, `amount`, `is_reconciled`, `move_id` |
| `account.reconcile.model` | `name`, `rule_type`, `match_*` criteria, auto-generated line templates |

**Reconciliation posting pattern**

```text
Customer payment lands in bank:

  Statement line  +1,070.00 matched against:
      account.move.line  [Outstanding Receipts]  Dr 1,070.00

  Resulting entry:
    Dr  1010-00  Bank                             1,070.00
          Cr  1015-00  Outstanding Receipts                 1,070.00
```

### 7.5 Period Control — การปิดงวดบัญชี

| Field on `res.company` | Effect |
|---|---|
| `fiscalyear_lock_date` | Blocks **all** posting on/before the date |
| `tax_lock_date` | Blocks entries affecting tax reports |
| `period_lock_date` | Blocks non-advisers from posting |

Requires the `account.group_account_user` group with *Show Full Accounting Features* enabled. OCA `account_lock_date_update` and `account_journal_lock_date` extend this to per-journal granularity.

---

## 8. Gap Register — Known Implementation Deltas

> [!danger] Read before relying on the accounting impacts in §3.3 and §4.2
> These are discrepancies between the **documented intent** (`skill.md`) and the **current source code**. Each requires development work before the flows above post correctly end-to-end.

| # | Area | Documented Intent | Current Code State | Impact |
|---|---|---|---|---|
| 1 | **WHT posting** | Deduct WHT from payment and post `Cr WHT Payable` | `account_payment_wht.py` adds fields + `_compute_wht_amount` only. No override of payment move-line generation | Bank is credited the **full** amount. WHT liability is not recognised in the GL. Manual JE required for every WHT payment |
| 2 | **WHT ↔ Bill link** | WHT tied to the underlying bill lines | `wht_base_amount` defaults from `payment.amount` (gross, incl. VAT) via `_onchange_wht_tax_id` | WHT base defaults to the VAT-inclusive figure. Thai WHT is computed on the **net** amount — user must correct it manually every time |
| 3 | **Cheque reconciliation** | Cheque clearing settles the invoice | `_create_clearing_entry()` posts to AR/AP but never calls `reconcile()` | Clearing entry sits as an open item alongside the original invoice — partner ledger double-counts until manually matched |
| 4 | **Cheque ↔ Payment link** | `payment_id` links cheque to its payment | Field declared, never written by any method | No traceability from payment to cheque register |
| 5 | **Cheque bounce** | Bounce reverses the accounting | `action_bounce()` only sets `state = 'bounced'` | Bounced cheque leaves the cleared entry posted. Reversal is manual |
| 6 | **Outbound cheque numbering** | Cheque register | Sequence exists for Billing Note only; `account.cheque.name` is free text | Cheque-book control is not system-enforced |
| 7 | **Billing Note back-link** | See the BN from an invoice | M2M is defined on `account.billing.note` only; no inverse field on `account.move` | Cannot tell from an invoice which Billing Note it sits on without a reverse search |
| 8 | **Deferred Output VAT** | Thai service VAT tax point = receipt | Not implemented | VAT is recognised at invoice date rather than payment date for services — a filing exposure |
| 9 | **PND report** | ภ.ง.ด. 3 / 53 filing files | `wht_pnd_type` field exists; no aggregation report or RD text-file export | Monthly filing must be assembled outside Odoo |

**Recommended remediation order:** #1 → #2 (WHT correctness, highest audit exposure) → #3 → #5 (cheque ledger integrity) → #9 (filing automation) → remainder.

---

## 9. Consolidated Journal Entry Reference

Quick-reference card for the full transaction set.

| # | Event | Model | Debit | Credit |
|---|---|---|---|---|
| 1 | Customer Invoice | `account.move` `out_invoice` | AR, (COGS) | Revenue, Output VAT, (Inventory) |
| 2 | Customer Receipt | `account.payment` inbound | Bank / Outstanding Receipts | AR |
| 3 | Credit Note | `account.move` `out_refund` | Revenue, Output VAT | AR |
| 4 | Inbound cheque cleared | `account.cheque` | Bank | AR |
| 5 | Vendor Bill | `account.move` `in_invoice` | Expense/Inventory, Input VAT | AP |
| 6 | Vendor Payment | `account.payment` outbound | AP | Bank, **WHT Payable** |
| 7 | Debit Note | `account.move` `in_refund` | AP | Expense, Input VAT |
| 8 | Outbound cheque cleared | `account.cheque` | AP | Bank |
| 9 | Goods Receipt | `stock.valuation.layer` | Inventory | Stock Interim (GR/IR) |
| 10 | Delivery | `stock.valuation.layer` | COGS | Inventory |
| 11 | Asset Acquisition | `account.move` | Fixed Asset, Input VAT | AP |
| 12 | Monthly Depreciation | `account.asset.line` | Depreciation Expense | Accumulated Depreciation |
| 13 | Asset Disposal (gain) | `account.move` | Accum. Depr., Bank | Fixed Asset, Gain on Disposal |
| 14 | VAT Settlement | `account.move` | Output VAT | Input VAT, VAT Payable |
| 15 | WHT Remittance (ภ.ง.ด.) | `account.move` | WHT Payable | Bank |
| 16 | Bank Reconciliation | `account.bank.statement.line` | Bank | Outstanding Receipts |

*Rows 6 and 15 depend on Gap #1 being closed.*

---

## 10. Model Index

| Model | Module | Role |
|---|---|---|
| `res.partner` | `base` | Customer / vendor master |
| `product.template` / `product.product` | `product` | Item master |
| `sale.order` / `sale.order.line` | `sale_management` | Sales orders |
| `purchase.order` / `purchase.order.line` | `purchase` | Purchase orders |
| `stock.picking` / `stock.move` / `stock.move.line` | `stock` | Logistics |
| `stock.quant` | `stock` | On-hand quantities |
| `stock.valuation.layer` | `stock_account` | Inventory valuation |
| `account.account` | `account` | Chart of accounts |
| `account.journal` | `account` | Journals & sequences |
| `account.move` / `account.move.line` | `account` | **Journal entries — GL core** |
| `account.payment` | `account` | Payments & receipts (+ WHT fields) |
| `account.tax` | `account` | VAT & WHT rates |
| `account.bank.statement(.line)` | `account` | Bank statements |
| `account.reconcile.model` | `account` | Auto-match rules |
| **`account.billing.note`** | `thai_accounting_extensions` | ใบวางบิล |
| **`account.cheque`** | `thai_accounting_extensions` | ทะเบียนเช็ค |
| `account.asset.profile` | `account_asset_management` (OCA) | Asset templates |
| `account.asset` | `account_asset_management` (OCA) | Asset register |
| `account.asset.line` | `account_asset_management` (OCA) | Depreciation schedule |
| `account.asset.group` | `account_asset_management` (OCA) | Asset grouping |

---

> [!info] Document provenance
> Field names, domains, state machines, and guard conditions in §2.5, §4.1, §4.2, §4.3, and §6 were read directly from the source files in this repository. Core Odoo 17 field names (§2.2, §3.1, §5.2, §7.2–§7.5) follow standard Odoo 17 Community definitions. Account codes in the Dr/Cr examples are illustrative placeholders — substitute the actual codes from each company's `account.account` records.
