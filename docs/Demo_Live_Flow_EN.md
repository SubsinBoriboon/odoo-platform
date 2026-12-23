# Live Customer Demo: End-to-End Business Flow, from Products to Accounting

> System: Odoo 17 Community · http://localhost:8069 · database `odoo`
> Use together with the slide `erp-scope-slide.html`. Thai version: `Demo_Live_Flow_TH.md` (same step numbers)
> Format: every step is **Where you are → What to click → What you get**

### How to read the button labels

- Labels are written as **English label** (ไทย). Use the English one if the interface is in English, the Thai one if it is still in Thai.
- Some menus and buttons come from custom/Thai-localization modules and **stay in Thai even in the English interface**. They are written as **ไทย** *(meaning)* so you can find them on screen.
- Demo product names are stored in Thai only. They are written as **ขาโต๊ะ** *(Table Leg)*.

---

## The story we tell the customer

```text
[Part 1] Products (Master Data) ── standard product · kit · manufactured product (BOM)
        │
[Part 2] Buy raw materials ── PR → PO → partial receipt → bill → return → credit note → payment → bank reconciliation
        │
[Part 3] Buy with an installment plan ── one PO, several bills
        │
[Part 4] Manufacture ── assemble table legs + table tops into conference tables
        │
[Part 5] Sell ── Quotation → SO → delivery → tax invoice → customer return → credit note → receipt → reconciliation
        │
[Part 6] Sell with multiple down payments ── one SO, 2 deposits, deducted on the final invoice
        │
[Part 7] Accounting & reports ── everything above is already posted
```

> 🎤 Opening line: *"Today we'll play a company that sells conference tables and air-conditioner repair kits. We buy materials, assemble our own product, and sell to customers. Every step flows into the next automatically, all the way to the financial statements."*

### Demo data (already in the system)

| Role | Product | Type | Vendor / purchase price |
|---|---|---|---|
| Raw material | ขาโต๊ะ *(Table Leg)* | Storable Product | Ready Mat 20 THB |
| Raw material | ฝาโต๊ะ *(Table Top)* | Storable Product | Ready Mat 100 THB |
| Manufactured (BOM) | [FURN_7800] โต๊ะประชุม *(Conference Table)* | Storable Product | Made from 4 legs + 1 top · sales price 1,200 |
| Kit components | ฟิลเตอร์ / ผ้ากรอง / น้ำยาแอร์ *(Filter / Filter Cloth / Refrigerant)* | Storable Product | Doris Cole 10 / 5 / 120 THB |
| Kit | ชุดซ่อมเครื่องปรับอากาศ *(A/C Repair Kit)* | Consumable | 1 filter + 1 cloth + 1 refrigerant · sales price 799 |
| Customer | Deco Addict | | |

---

## Part 0 · Before the customer arrives (do not skip)

1. **Log in as `admin`.** Other users cannot see the **Journal Items** tab, which shows the debits and credits.
2. **Optional: switch the interface to English.**
   - Activate English: **Settings › Translations › Languages** → **English (US)** → **Activate**
   - Pick it for your user: click your avatar (top right) → **Preferences** → **Language** = English → Save → refresh
   - Custom Thai menus stay in Thai, as noted above.
3. **Keep these apps open in browser tabs:** **Inventory · Purchase · Manufacturing · Sales · Invoicing**.
4. **Put 1 PDF or image on the Desktop.** You attach it in Part 2.
5. **Rehearse the whole flow once** and note the document numbers you get (PR/PO/SO).

**Traps to know**
- **Purchase order lines:** always **enter the quantity first, then change the price.** Changing the quantity reloads the vendor price and overwrites a price you typed.
- **Partial receipts:** the system asks **Create Backorder** / **No Backorder**. On a Thai screen these read **สร้างคำสั่งล่วงหน้า** / **ไม่สร้างคำสั่งล่วงหน้า**. Choose **Create Backorder**.
- **Installment POs (Part 3):** **never click Create Bill at the top of the PO.** Bill only from the installment tab, or the bill amount is duplicated.

---

## Part 1 · Products (Master Data): 3 kinds

> 🎤 *"Before buying or selling we need product master data. The system supports three kinds: standard products, kits, and products we manufacture ourselves."*

### 1A · Standard product (create one live)

| # | Where | Click | Result |
|---|---|---|---|
| 1 | **Inventory** app | **Products › Products** → **New** (ใหม่) | Empty product form |
| 2 | Tab **General Information** (ข้อมูลทั่วไป) | Name "Meeting Chair" · **Product Type** = **Storable Product** (สินค้าที่จัดเก็บได้) · **Internal Reference** = CHAIR-01 · **Sales Price** 900 · **Cost** 500 · tick **Can be Sold** and **Can be Purchased** | 👉 Point out the 3 product types: Storable (stock tracked) / Consumable / Service |
| 3 | Tab **Purchase** (สั่งซื้อ) | **Add a line** → vendor Ready Mat, price 450 | Vendor pricelist, used to auto-fill PO prices |
| 4 | Tab **Inventory** (คลังสินค้า) | **Routes** (เส้นทาง): tick **Buy** (ซื้อ) | The system knows this product is purchased |
| 5 | Form header | Save (cloud icon) | Product ready · smart buttons show **On Hand** and **Forecasted** |

### 1B · Kit: one product code made of several codes

| # | Where | Click | Result |
|---|---|---|---|
| 6 | **Inventory › Products › Products** | Search "ชุดซ่อมเครื่องปรับอากาศ" *(A/C Repair Kit)* → open | Kit product form |
| 7 | Product form | Smart button **Bill of Materials** (บิลวัสดุ) → open the BoM | 👉 **BoM Type** = **Kit** (ชุดอุปกรณ์) · **Components**: filter 1 · cloth 1 · refrigerant 1 |

> 🎤 *"We sell it as one kit code, but stock is deducted from each component. There's no need to stock the kit itself."* (Matches the "Product Bundling (BOM)" box on the slide.)

### 1C · Manufactured product (production BOM)

| # | Where | Click | Result |
|---|---|---|---|
| 8 | **Inventory › Products › Products** | Open "[FURN_7800] โต๊ะประชุม" → tab **Inventory** | 👉 **Routes**: **Manufacture** (การผลิต) ticked |
| 9 | Product form | Smart button **Bill of Materials** → open | **BoM Type** = **Manufacture this product** (ผลิตสินค้ารายการนี้) · components: 4 legs + 1 top |
| 10 | BoM form | **BoM Overview** (ภาพรวมของ BoM), if shown | Structure and unit cost from component prices |

> 💡 If asked how to create a new BoM: **Manufacturing › Products › Bills of Materials › New** → choose product → choose BoM type → add component lines → save.

---

## Part 2 · Buying raw materials, end to end

> 🎤 *"Production requests materials, purchasing picks a vendor, we receive goods, record the payable, return a damaged item, get a credit note, and pay. Every document is linked."*

### 2.1 PR · Purchase Requisition (no vendor needed)

| # | Where | Click | Result |
|---|---|---|---|
| 11 | **Purchase** app | **Orders › ใบขอซื้อ (PR)** *(Purchase Requisition)* → **New** | PR form |
| 12 | PR form | Type = **ใบขอซื้อ (PR - ไม่ต้องมีผู้ขาย)** *(PR – no vendor required)* · add **ขาโต๊ะ 40** and **ฝาโต๊ะ 10** · **leave Vendor empty** | 👉 *"The requester doesn't need to know who we'll buy from."* |
| 13 | PR form | **Confirm** (ยืนยัน) | PR gets a document number |

### 2.2 PO · Purchase Order

| # | Where | Click | Result |
|---|---|---|---|
| 14 | PR form | **New Quotation** (ใบเสนอราคาใหม่) | Request for Quotation with products and quantities copied from the PR |
| 15 | RFQ form | **Vendor** = **Ready Mat** | 👉 Prices fill in automatically: leg 20 · top 100 (custom feature) |
| 16 | RFQ form | **Confirm Order** (ยืนยันการสั่งซื้อ) | Status **Purchase Order** · smart button **Receipt** (ใบเสร็จ) = goods to receive |
| 17 | PO form | Right panel (chatter) → **paperclip** icon → choose the vendor's quotation file | 👉 Document permanently attached to the PO (Attachments box on the slide) |

### 2.3 Partial receipt (backorder)

| # | Where | Click | Result |
|---|---|---|---|
| 18 | PO form | Smart button **Receipt** | Receipt document (WH/IN/…) |
| 19 | Receipt | **Quantity**: leg **40** · change top to **6** → **Validate** (ตรวจสอบ) | Dialog asks about the missing goods |
| 20 | Dialog | **Create Backorder** (สร้างคำสั่งล่วงหน้า) | 👉 Receipt done + a new receipt "top × 4" waiting · PO shows **Receipt 2** · **Received**: leg 40 / top 6 |

> ⚠️ The quantity on the new backorder receipt (4) is pre-filled. **Do not click Validate** until the goods actually arrive.

### 2.4 Vendor bill (accounts payable)

| # | Where | Click | Result |
|---|---|---|---|
| 21 | PO form | **Create Bill** (สร้างบิล) | Draft bill with **only what was received**: leg 40 · top 6 |
| 22 | Bill | Set **Bill Date** → **Confirm** (ยืนยัน) | Status **Posted** · (40×20 + 6×100) = 1,400 + VAT 98 = **1,498** |
| 23 | Bill | Tab **Journal Items** (รายการบันทึก) | 👉 Dr cost/inventory 1,400 + input VAT 98 / Cr accounts payable 1,498 |

> 🎤 *"No typing the bill. One click, and it only bills what we actually received. You can't overbill."*

### 2.5 Return one damaged item

| # | Where | Click | Result |
|---|---|---|---|
| 24 | PO → **Receipt** → open the **Done** receipt | **Return** (ส่งคืน) | Return dialog |
| 25 | Return dialog | Remove the leg line (or set 0) · top = **1** → **Return** | Return to vendor document |
| 26 | Return document | **Validate** | Table-top stock −1 · PO **Received** top = 5 |

### 2.6 Credit note

| # | Where | Click | Result |
|---|---|---|---|
| 27 | Bill from step 22 | **Credit Note** (ใบลดหนี้) → Reason "Returned 1 damaged table top" → **Reverse** (ย้อนหลัง) | Draft credit note with all lines at full quantity |
| 28 | Draft credit note | Delete the leg line · set top **Quantity** = **1** → **Confirm** | Credit note (number starts with R): 100 + VAT 7 = **107** |
| 29 | Credit note | Look at the status | 👉 **Paid** (ชำระแล้ว), because it was automatically offset against the unpaid bill. No money moved. |
| 30 | Back to the bill | Look at the bottom | Bill status **Partial** (บางส่วน) · amount due 1,498 − 107 = **1,391** |

> 🎤 *"The credit note is offset against the bill automatically. We only pay the difference."*
> 💡 If the bill was already paid, the credit note stays **Not Paid** (ยังไม่ได้จ่าย). Then either the vendor refunds you (**Register Payment** on the credit note) or you keep it as a credit for the next bill.

### 2.7 Pay the vendor

| # | Where | Click | Result |
|---|---|---|---|
| 31 | Bill | **Register Payment** (ลงทะเบียนการชำระเงิน) | Payment dialog with 1,391 pre-filled |
| 32 | Payment dialog | **Journal** = **Bank** (ธนาคาร) or **Cash** (เงินสด) → **Create Payment** (สร้างการชำระเงิน) | Bill is **Paid**, or **In Payment** (= waiting for bank reconciliation) |

> 💡 Paying by cheque: **Invoicing › ทะเบียนเช็ค (Cheques) › เช็คจ่าย (Outbound)** *(Outgoing cheques)*. Withholding tax: section **ภาษีหัก ณ ที่จ่าย** *(Withholding Tax)* on the payment form.

### 2.8 Bank reconciliation

| # | Where | Click | Result |
|---|---|---|---|
| 33 | **Invoicing** › **Dashboard** | **Bank** card → open its statement lines (Bank reconcile) | OCA reconciliation screen (English labels) |
| 34 | Reconciliation screen | Add a statement line of **−1,391** (money out per bank statement) | Line waiting to be reconciled |
| 35 | That line | Select the suggested payment from step 32 → **Validate** | 👉 Bank line matched to the payment · bill fully **Paid** |

> ⚠️ This screen comes from an OCA module. **Rehearse it first.** If unsure, stop at step 32 and only show the menu **Invoicing › Accounting › Actions › Reconcile**.

### 2.9 Close the purchase: receive the backorder

| # | Where | Click | Result |
|---|---|---|---|
| 36 | PO → **Receipt** → open the waiting one (top × 4) | **Validate** | All tops received · **Received** = 9 (10 − 1 returned) |
| 37 | PO form | **Create Bill** → **Confirm** | Second bill, for the 4 tops only |

> 🎤 Wrap-up: *"Ordered 10, received 10, returned 1, billed net 9. Stock, payables, and the PO all agree."*

---

## Part 3 · Purchase with an installment plan (multiple payments on one PO)

> 🎤 *"For a big job the vendor bills 40% now and 60% later. The system issues each bill from the plan."*

| # | Where | Click | Result |
|---|---|---|---|
| 38 | **Purchase › Orders › Purchase Orders** → **New** | Vendor **Doris Cole** · filter 20 · cloth 20 · refrigerant 20 → **Confirm Order** | PO total (200 + 100 + 2,400) = 2,700 + VAT |
| 39 | PO form | Tab **แผนแบ่งงวดการจ่ายเงิน** *(Payment Installment Plan)* → **สร้างแผนงวดอัตโนมัติ** *(Generate installments)* → 2 installments (40% / 60%) | Installment table with % and due dates |
| 40 | Installment table | Installment 1 → **ออกบิลงวดนี้** *(Bill this installment)* | Draft bill for 40% of every line · installment status = billed |
| 41 | Installment table | **ดูบิล** *(View bill)* → **Confirm** → **Register Payment** | First 40% paid |
| 42 | Installment table | Installment 2 → **ออกบิลงวดนี้** → Confirm | Second bill (60%) |
| 43 | PO form | **Receipt** → **Validate** | Goods received as usual |

> ⚠️ Once a PO uses an installment plan, **do not click Create Bill at the top of the PO.** It would bill the full amount again.
> ⚠️ On the purchase side this splits billing by installment. There is no "deduct deposits on the final bill" step like the sales side (Part 6).

---

## Part 4 · Simple manufacturing (using the BOM)

> 🎤 *"We take the materials we bought and assemble conference tables. The system consumes the materials and adds the finished goods automatically."*

| # | Where | Click | Result |
|---|---|---|---|
| 44 | **Manufacturing** app | **Operations › Manufacturing Orders** → **New** | Manufacturing Order (MO) form |
| 45 | MO form | Product **[FURN_7800] โต๊ะประชุม** · **Quantity To Produce** 2 | 👉 Tab **Components** filled from the BOM: legs 8 · tops 2 |
| 46 | MO form | **Confirm** → **Check availability** (if shown) | Materials reserved |
| 47 | MO form | **Produce All** (ผลิตทั้งหมด) or **Mark as Done** (ทำเครื่องหมายว่าสำเร็จ) | Status Done |
| 48 | **Inventory › Reporting › Moves History** | Search the MO number | 👉 legs −8 · tops −2 · conference tables +2 |

---

## Part 5 · Sales, end to end (mirror of purchasing)

> 🎤 *"The customer asks for a quote, confirms it as a sales order, we deliver, issue the tax invoice, accept a return, issue a credit note, and collect the money."*

### 5.1 Quotation → Sales Order

| # | Where | Click | Result |
|---|---|---|---|
| 49 | **Sales** app | **Orders › Quotations** → **New** | Quotation form |
| 50 | Quotation | Customer **Deco Addict** · **โต๊ะประชุม × 2** (1,200) and **ชุดซ่อมเครื่องปรับอากาศ × 3** (799) | Prices + 7% output VAT calculated |
| 51 | Quotation | **Print** or **Send by Email** | Quotation PDF |
| 52 | Quotation | **Confirm** | 👉 Becomes a **Sales Order** with the same number · smart button **Delivery** (การจัดส่ง) |

### 5.2 Delivery (delivery slip / picking)

| # | Where | Click | Result |
|---|---|---|---|
| 53 | SO form | Smart button **Delivery** | Delivery order (WH/OUT/…) referencing the SO |
| 54 | Delivery | 👉 Point out: 3 A/C kits are exploded into filter 3 · cloth 3 · refrigerant 3 | *"Sold as a kit, stock deducted per component."* |
| 55 | Delivery | **Print › Delivery Slip** (ใบส่งของ) | Delivery slip PDF |
| 56 | Delivery | **Validate** | Stock reduced · SO shows fully delivered |

> 💡 Partial delivery works too: lower the quantity → **Validate** → **Create Backorder** (same as steps 19–20).

### 5.3 Tax invoice

| # | Where | Click | Result |
|---|---|---|---|
| 57 | SO form | **Create Invoice** (สร้างใบแจ้งหนี้) → **Regular invoice** (ใบแจ้งหนี้ปกติ) → **Create Draft Invoice** | Draft invoice for the delivered quantities |
| 58 | Invoice | **Confirm** | (2×1,200 + 3×799) = 4,797 + VAT 335.79 = **5,132.79** |
| 59 | Invoice | Tab **Journal Items** · **Print** | 👉 Dr accounts receivable / Cr revenue + output VAT · tax invoice PDF |

### 5.4 Customer returns 1 kit

| # | Where | Click | Result |
|---|---|---|---|
| 60 | SO → **Delivery** → the Done delivery | **Return** | Return dialog (shows components) |
| 61 | Return dialog | filter 1 · cloth 1 · refrigerant 1 (= 1 kit) · remove the table line → **Return** → **Validate** | Goods back in stock |

### 5.5 Customer credit note

| # | Where | Click | Result |
|---|---|---|---|
| 62 | Invoice from step 58 | **Credit Note** → Reason "Customer returned 1 A/C kit" → **Reverse** | Draft credit note |
| 63 | Draft credit note | Delete the table line · kit **Quantity** = **1** → **Confirm** | Credit note 799 + VAT 55.93 = **854.93** · offset against the invoice automatically |
| 64 | Back to the invoice | Look at the amount due | Status **Partial** · due 5,132.79 − 854.93 = **4,277.86** |

### 5.6 Collect payment + reconcile

| # | Where | Click | Result |
|---|---|---|---|
| 65 | Invoice | **Register Payment** → **Bank** → **Create Payment** | Invoice **Paid**, or **In Payment** (= waiting for reconciliation) |
| 66 | Bank reconciliation | Same as steps 33–35, amount **+4,277.86** | Fully settled |

> 💡 Payment by cheque: **ทะเบียนเช็ค (Cheques) › เช็ครับ (Inbound)** *(Incoming cheques)* → **รับเช็ค / ออกเช็ค (Receive/Issue)** → on the clearing date **เคลียร์ (Clear)**.

---

## Part 6 · Sales with multiple down payments

> 🎤 *"A project customer pays two deposits. The system deducts all deposits from the final invoice automatically."*

| # | Where | Click | Result |
|---|---|---|---|
| 67 | **Sales › Orders › Quotations** → **New** | Customer Deco Addict · โต๊ะประชุม × 10 → **Confirm** | SO total 12,000 + VAT |
| 68 | SO form | **Create Invoice** → **Down payment (percentage)** 20 → **Create Draft Invoice** → **Confirm** | Deposit invoice #1 (20%) |
| 69 | SO form | Again: **Down payment (fixed amount)** 3,000 → **Confirm** | Deposit invoice #2 👉 **more than one deposit on a single sale** |
| 70 | Each deposit invoice | **Register Payment** | Both deposits collected |
| 71 | SO form | Deliver (**Delivery** → **Validate**) | |
| 72 | SO form | **Create Invoice** → **Regular invoice** → tick **Deduct down payments** (หักเงินดาวน์) → **Create Draft Invoice** | 👉 Final invoice contains lines deducting both deposits. Only the remainder is charged. |

---

## Part 7 · Accounting & reports (everything above is already posted)

> 🎤 *"Everything we just did, accounting didn't have to key in anything. Let's look at the results."*
> All menus below are in the **Invoicing** app.

| Box on the slide | Menu | Then | Result |
|---|---|---|---|
| ⚡ Automatic posting | **Accounting › Journals › Journal Items** | Search the PO/SO numbers from the demo | 👉 Every entry comes from a source document |
| Chart of Accounts | **Configuration › Accounting › Chart of Accounts** | Scroll | Thai standard chart of accounts |
| Journals | **Configuration › Accounting › Journals** | Scroll | Purchase / Sales / Cash / Bank journals |
| Bank Reconciliation | (shown in steps 33–35) · **Accounting › Actions › Reconcile** | | Bank balance matches the statement |
| Multi-Currency (trade) | Create a PO/SO and change **Currency** to **USD** | Run the normal flow until payment | Converted to THB + realized FX gain/loss posted at payment |
| Multi-Currency (period-end revaluation) | **Accounting › Generate Entries › การแปลงค่าเงินต่างประเทศ** *(Currency Revaluation)* | Enter date → **คำนวณรายการ** *(Compute)* → review the table → **บันทึกบัญชี** *(Post)* | Revaluation entry + automatic reversal the next day |
| Trial Balance | **Reporting › รายงานบัญชี (OCA)** *(Accounting Reports)* **› งบทดลอง (Trial Balance)** | Pick a date range | Trial balance (screen / PDF / Excel) |
| Profit & Loss | **Reporting › MIS Reporting › MIS Reports** → **Profit & Loss** | Preview | P&L statement |
| Balance Sheet | **Reporting › MIS Reporting › MIS Reports** → **Balance Sheet** | Preview | Balance sheet |
| Tax reports | **Reporting › รายงานภาษีซื้อ** *(Input VAT Report)* / **รายงานภาษีขาย** *(Output VAT Report)* / **สรุปภาษีหัก ณ ที่จ่าย** *(WHT Summary)* | Pick a month | For Thai filings P.P.30 and P.N.D.1/3/53 |
| General Ledger | **Reporting › รายงานบัญชี (OCA) › บัญชีแยกประเภททั่วไป (General Ledger)** | Pick a date range / accounts | General ledger |

### Operational reports (closing)

| Report | Menu | Answers |
|---|---|---|
| Outstanding PO (to receive) | **Purchase › Reporting › รายงานค้างรับ (PO)** | *"How much from Part 2 is still to be received?"* |
| Outstanding SO (to deliver) | **Sales › Reporting › รายงานค้างส่ง (SO)** | *"Has the customer received everything?"* |
| Purchase / Sales analysis | **Purchase › Reporting › Purchase** · **Sales › Reporting › Sales** | Switch to **Pivot / Graph**, group by month |
| Stock movement | **Inventory › Reporting › Moves History** | Every receipt, delivery, production, and return |
| Kit reservation backlog | **Inventory › Reporting › ค้างจองสินค้าชุด** *(Kit Reservation Report)* | *"Which kits can't ship, and which component is missing?"* |

---

## Closing summary (Key Differentiators bar on the slide)

1. **PR without a vendor** → step 12
2. **More than one deposit** → purchase steps 39–42 · sales steps 68–72
3. **Kit BOM + drill-down** → steps 7, 54 and the Kit Reservation Report
4. **Multi-Currency + FX gain/loss** → Part 7

---

## ⚠️ What to say so you don't over-promise

- **"Automatic billing"** means one click on **Create Bill**. The system pulls the received quantities. The bill is not created by itself when goods arrive.
- **Purchase deposits** split the billing by installment. There is no deposit deduction on the final bill as on the sales side.
- **Temporary delivery note**: uses the standard **Delivery Slip** form referencing the SO number.
- **Stock valuation is not posted at receipt/delivery right now.** Product categories use periodic valuation, so journal entries appear when bills and invoices are confirmed. Real-time (perpetual) stock accounting needs extra configuration.
- **Currencies**: only THB and USD are active.
- **Bank reconciliation screen**: English only (OCA module).
- **Custom menus and buttons** (PR, installment plan, cheques, Thai tax reports, kit reservation) stay in Thai in the English interface.
- Amounts in this guide come from the vendor and sales prices currently configured. They change if prices are edited.
