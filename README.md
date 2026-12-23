# Odoo 17 Community — Thai ERP Platform

ระบบ ERP บน Odoo 17 Community (Docker) พร้อมโมดูลบัญชีไทยและ flow ซื้อ/ขาย/คลัง/ผลิต
เริ่มติดตั้งดู [setup.md](setup.md)

## Stack
- Odoo 17.0 + PostgreSQL 16 (Docker Compose)
- OCA addons (branch 17.0) + custom addons ใน `custom_addons/`

## ฟีเจอร์ปัจจุบัน (Custom Addons)

| โมดูล | ฟีเจอร์ |
|---|---|
| `odoo_core_custom` | โมดูลฐาน รวม purchase, sale, stock, account, mrp |
| `thai_accounting_core` | ระบบบัญชีไทยเต็มรูปแบบ (งบการเงิน, reconcile, สินทรัพย์ถาวร, จำนวนเงินเป็นตัวอักษร) บน OCA |
| `thai_accounting_extensions` | หัก ณ ที่จ่าย (WHT), ใบวางบิล (Billing Note), เช็คล่วงหน้า (Post-dated Cheque), ภาษี |
| `account_tax_report_th` | รายงานภาษีซื้อ-ภาษีขาย สำหรับ ภ.พ.30 |
| `account_wht_report_th` | สรุปภาษีหัก ณ ที่จ่าย ภ.ง.ด.1 / 3 / 53 |
| `account_currency_revaluation` | ปรับมูลค่าเงินตราต่างประเทศ ณ สิ้นงวด (Unrealized Gain/Loss) |
| `account_deferred_th` | รายได้รอตัดบัญชี / ค่าใช้จ่ายจ่ายล่วงหน้า ทยอยรับรู้รายเดือนอัตโนมัติ |
| `sale_installment_plan` | แบ่งงวดชำระใน SO แล้วออกใบแจ้งหนี้ทีละงวด |
| `purchase_installment_plan` | แบ่งงวดจ่ายใน PO แล้วออกบิลทีละงวด |
| `purchase_requisition_vendor_price` | ดึงราคาผู้จำหน่ายอัตโนมัติเมื่อสร้าง RFQ จาก PR / Blanket Order |
| `outstanding_order_report` | รายงาน PO ค้างรับ / SO ค้างส่ง |
| `stock_kit_reservation_report` | รายงานสินค้าชุด (Kit) ที่ค้างจองเพราะชิ้นส่วนขาด |
| `mrp_advanced_flow` | สเปคสินค้าขั้นสูง, legacy migration ID, API hooks สำหรับ React Flow |

## OCA addons ที่ใช้
account-financial-reporting, account-financial-tools, account-reconcile, l10n-th, mis-builder, reporting-engine, server-tools, server-ux (ไม่เก็บใน repo — clone ตาม setup.md)

## เอกสารเพิ่มเติม
- [skill.md](skill.md) — แผนงานและ spec บัญชีไทย
- [docs/](docs/) — Flow map, data dictionary, สคริปต์ demo (TH/EN)
- `scripts/backup_db.sh` — backup ฐานข้อมูล
