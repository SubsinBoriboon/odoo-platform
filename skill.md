# SKILL.md: Odoo Community ERP Implementation Plan & Thai Full Accounting Specification

## 1. การตั้งค่าระบบพื้นฐาน (Base System & Apps)
- [ ] **ติดตั้งแอปพลิเคชันหลัก:** `purchase`, `sale_management`, `stock`, `account`, `mrp`
- [ ] **เตรียมและดึง OCA Modules (สำหรับ Odoo 17 Community):**
  - `account_financial_report` (จาก `OCA/account-financial-reporting`): งบดุล, งบกำไรขาดทุน, งบทดลอง, สมุดรายวันทั่วไป
  - `account_reconciliation_widget` (จาก `OCA/account-reconciliation`): หน้าจอสำหรับ Reconcile สเตทเมนต์ธนาคาร
  - `account_asset_management` (จาก `OCA/account-financial-tools`): ทะเบียนสินทรัพย์ และคำนวณตัดค่าเสื่อมราคาอัตโนมัติ
  - `account_budget` (จาก `OCA/account-budgeting`): ระบบวางแผนงบประมาณรายศูนย์งาน (Analytic Account)
- [ ] **ตั้งค่า Multi-Company:** เปิดใช้งานระบบหลายบริษัท เตรียม Environment รองรับฐานข้อมูล 54 บริษัท

---

## 2. งานซื้อ (Purchasing Flow)
- [ ] **ใบสั่งซื้อ (PO):** ใช้ Workflow ปกติของโมดูล Purchase
- [ ] **รับสินค้า (RR):** รับสินค้าเข้าคลัง (Receipts) อ้างอิงจาก PO
- [ ] **ตั้งหนี้ (Vendor Bill):** สร้างบิลจาก RR หรือ PO -> Map เข้า AP
- [ ] **ใบลดหนี้/ส่งคืนสินค้า (Debit Note / Return):** รองรับการทำ Return Delivery
- [ ] **ใบจ่ายชำระ (Payment):**
  - กระบวนการชำระเงินรองรับการ หัก ณ ที่จ่าย (WHT) ผ่าน Custom Module
  - รองรับการจ่ายด้วย เช็คจ่าย (Post-dated Cheque) ผ่าน Custom Module

---

## 3. งานขาย (Sales Flow)
- [ ] **ใบสั่งขาย (SO):** ใช้เป็นจุดเริ่มต้น
- [ ] **ใบวางบิล (Billing Note):** ดึงรายการ Invoice ที่ยังไม่ชำระมาจัดกลุ่มเพื่อออกเอกสารใบวางบิล (ผ่าน Custom Module)
- [ ] **ใบกำกับภาษี/ใบแจ้งหนี้ (Customer Invoice/Billing):** สร้างเอกสารตั้งหนี้ลูกค้า -> Map เข้า AR
- [ ] **ใบลดหนี้/รับคืนสินค้า (Credit Note / Return):** รองรับการรับของคืน
- [ ] **ใบรับชำระ (Receipt):**
  - รองรับการรับเช็คล่วงหน้า (Post-dated Cheque)

---

## 4. สินค้าคงคลัง (Inventory Management)
- [ ] **รับสินค้าเข้า (Inbound) / จ่ายสินค้าออก (Outbound) / โอนย้าย (Internal Transfer)**
- [ ] **สินค้าชุด (Kitting):** ใช้งานแอป `mrp` เลือก BoM ประเภท **"Kit"**

---

## 5. งานผลิตและสูตรการผลิต (Manufacturing & Advanced BOM)
- [ ] **การตั้งค่า BOM:** รองรับ Multi-level BOM 
- [ ] **สเปกสินค้าขั้นสูง (Custom Product Specs):**
  - จัดเก็บข้อมูลส่วนประกอบวัสดุ (Material Components) และน้ำหนักเป็นกรัม (Exact Weight) สำหรับแบรนด์ Graspifier, Groundsplay, และ Scramkey
- [ ] **กระบวนการผลิต (Routing & Flow Control):**
  - เตรียมโครงสร้าง Timecycle และ Flow Control Hooks ฝั่ง Odoo เพื่อรอรับ API จากระบบ Frontend (Next.js / React Flow)
- [ ] **Data Migration Script:** 
  - สร้าง Field `legacy_migration_id` รองรับการ Import ข้อมูล BOM ของทั้ง 54 บริษัทจาก MS Access และ MySQL

---

## 6. งานบัญชีไทยเต็มรูปแบบ & ปรับโครงสร้างเมนู (Thai Full Accounting)
- [ ] **โครงสร้างเมนู "บัญชี" (`thai_accounting_core`):** 
  - เปลี่ยนชื่อเมนู Invoicing เป็น "บัญชี" รวบรวมเมนูย่อยทั้งหมดไว้ที่เดียว
- [ ] **การปิดงวดบัญชี (Lock Dates):** เปิดใช้งานผ่านสิทธิ์ `Show Full Accounting Features`
- [ ] **ศูนย์ต้นทุน (Analytic Accounting):** เปิดใช้งานจาก Settings เพื่อผูกรายได้/ค่าใช้จ่ายตามโปรเจกต์
- [ ] **การกระทบยอดธนาคาร & สินทรัพย์:** พึ่งพาโมดูลจาก OCA

---

## 7. ส่วนต่อขยายบัญชีไทย (Thai Accounting Extensions - Custom Build)
เนื่องจาก OCA สำหรับ Odoo 17 ยังขาดฟีเจอร์เหล่านี้ จึงต้องสร้าง Custom Module `thai_accounting_extensions`:
- [ ] **ภาษีหัก ณ ที่จ่าย (Withholding Tax):** 
  - เพิ่มฟิลด์ WHT ในหน้า Payment
  - สร้าง QWeb Report พิมพ์หนังสือรับรองการหัก ณ ที่จ่าย (50 ทวิ)
- [ ] **ใบวางบิล (Billing Note):**
  - สร้าง Model ใหม่เพื่อ Group ใบแจ้งหนี้ที่ค้างชำระ
  - สร้าง QWeb Report พิมพ์ใบวางบิล
- [ ] **ระบบเช็ครับ-เช็คจ่าย (Post-dated Cheques):**
  - สร้าง Model เก็บทะเบียนเช็ค (Draft, Holding, Cleared, Bounced)
  - Auto-generate Journal Entries เมื่อสถานะเช็คเปลี่ยนเป็น Cleared

---

## 8. Technical Specification: Custom Modules Architecture

AI Agent จะต้องทำการสร้างและดูแล Custom Modules ในโฟลเดอร์ `custom_addons/` ดังนี้:

### 8.1 Module: `thai_accounting_core` (UI & Menu Bridge)
*ทำหน้าที่จัดระเบียบเมนูและผูก OCA เข้าด้วยกัน*

### 8.2 Module: `thai_accounting_extensions` (Thai Business Logic)
*ทำหน้าที่เสริมฟีเจอร์ WHT, Billing Note, และ Cheque*

### 8.3 Module: `mrp_advanced_flow` (Advanced Manufacturing Logic)
*ทำหน้าที่เสริมสเปกวัสดุ, Timecycle, และเปิด API รองรับ React Flow Frontend*

## 9. Agent Automated Execution Workflow

1. **Verify Environment:** ตรวจสอบ Odoo 17 Version ว่า `custom_addons` อยู่ใน `addons_path`
2. **Fetch OCA:** ยืนยันการมีอยู่ของ OCA Modules (Financial Report, Asset, Reconciliation)
3. **Generate Custom Modules:** สร้างโครงสร้าง `thai_accounting_core`, `thai_accounting_extensions`, และ `mrp_advanced_flow` ตามข้อ 8
4. **Install & Upgrade:** รันคำสั่ง Odoo CLI:
   ```bash
   odoo -c /path/to/odoo.conf -d <database_name> -i mrp,thai_accounting_core,thai_accounting_extensions,mrp_advanced_flow --stop-after-init