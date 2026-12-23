# SETUP — คู่มือติดตั้ง (เขียนให้ทั้งคนและ AI อ่านทำตามได้)

โปรเจกต์: Odoo 17 Community + PostgreSQL 16 ผ่าน Docker Compose, custom addons + OCA addons

## 0. ข้อกำหนดเบื้องต้น
- Docker Desktop (มี `docker compose`), git
- พอร์ตว่าง: 8069 (web), 8072 (longpolling)

## 1. Clone
```bash
git clone https://github.com/SubsinBoriboon/odoo-platform.git odoo
cd odoo
```

## 2. Clone OCA addons (ไม่ได้เก็บใน repo, branch 17.0)
```bash
mkdir -p oca_addons && cd oca_addons
for r in account-financial-reporting account-financial-tools account-reconcile l10n-th mis-builder reporting-engine server-tools server-ux; do
  git clone --depth 1 -b 17.0 https://github.com/OCA/$r.git
done
cd ..
```
หมายเหตุ: โมดูล OCA บางตัวต้องใช้ Python lib เพิ่ม ดู `requirements.txt` ในแต่ละ repo

## 3. สร้างไฟล์ config (ไม่ได้ commit เพราะมีรหัสผ่าน)
```bash
cp .env.example .env
cp config/odoo.conf.example config/odoo.conf
```
แก้รหัสผ่านใน `.env` และ `config/odoo.conf` (`db_password` ต้องตรงกับ `POSTGRES_PASSWORD`, `admin_passwd` คือ master password)

## 4. รันระบบ
```bash
docker compose up -d
docker compose logs -f odoo
```
เปิด http://localhost:8069 → สร้างฐานข้อมูลใหม่ (ใช้ master password จาก odoo.conf) ไม่ต้องติ๊ก demo data

## 5. ติดตั้งโมดูล
Apps → Update Apps List → ติดตั้งตามลำดับ:
1. `odoo_core_custom`
2. `thai_accounting_core` (ดึง OCA account_financial_report, account_reconcile_oca, account_asset_management, l10n_th_amount_to_text)
3. `thai_accounting_extensions`
4. ที่เหลือตามต้องการ: `account_tax_report_th`, `account_wht_report_th`, `account_currency_revaluation`, `account_deferred_th`, `sale_installment_plan`, `purchase_installment_plan`, `purchase_requisition_vendor_price`, `outstanding_order_report`, `stock_kit_reservation_report`, `mrp_advanced_flow`

หรือผ่าน CLI:
```bash
docker compose exec odoo odoo -d <db_name> -i odoo_core_custom,thai_accounting_core,thai_accounting_extensions --stop-after-init
```
อัปเดตโมดูลหลังแก้โค้ด: `docker compose exec odoo odoo -d <db_name> -u <module> --stop-after-init` (compose เปิด `--dev=reload` อยู่แล้ว)

## 6. Backup / Restore
```bash
./scripts/backup_db.sh <db_name>          # ได้ backups/<db>_<timestamp>.sql.gz
gunzip -c backups/<file>.sql.gz | docker compose exec -T db psql -U odoo <db_name>
```

## 7. ปัญหาที่พบบ่อย
- Module not found → ตรวจว่า clone OCA ครบ และ `addons_path` ใน `config/odoo.conf` ครบทั้ง 8 repo
- DB connection error → `db_password` ใน odoo.conf ไม่ตรงกับ `.env`
- ห้าม commit `.env`, `config/odoo.conf`, ไฟล์ backup

## 8. หมายเหตุสำหรับ AI ที่มาอ่าน
- เริ่มอ่าน `README.md` (ฟีเจอร์) → `skill.md` (spec) → `docs/`
- โค้ดของเราอยู่ใน `custom_addons/` เท่านั้น; `oca_addons/` เป็นของภายนอก อย่าแก้
- ภาษา UI/เอกสารหลักเป็นไทย
