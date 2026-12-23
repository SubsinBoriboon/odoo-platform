# Live System Demonstration: End-to-End Business Flow
<sub>การสาธิตระบบจริง: กระบวนการธุรกิจตั้งแต่ต้นจนจบ</sub>

> System: Odoo 17 Community · http://localhost:8069 · database `odoo`
> <sub>ระบบ Odoo 17 Community · ฐานข้อมูล `odoo`</sub>
>
> Use after `Slide_Overview_Script_EN_TH.md` · step numbers match `Demo_Live_Flow_EN.md` and `Demo_Live_Flow_TH.md`
> <sub>ใช้ต่อจากสคริปต์ภาพรวมสไลด์ · เลขขั้นตรงกับไฟล์ภาษาอังกฤษและภาษาไทย</sub>

### How to use this script
<sub>วิธีใช้สคริปต์นี้</sub>

Each section follows the same rhythm:
<sub>ทุกหัวข้อใช้จังหวะเดียวกัน:</sub>

1. 🎤 **Before clicking** — explain to the customer what this step means in their business.
   <sub>ก่อนกด — อธิบายให้ลูกค้าเข้าใจว่าขั้นนี้คืออะไรในธุรกิจของเขา</sub>
2. 📋 **Table** — perform the clicks (for you; no need to read aloud).
   <sub>ตาราง — สำหรับคุณกดตาม ไม่ต้องอ่านออกเสียง</sub>
3. 💬 **What just happened** — summarise the result for the customer.
   <sub>สิ่งที่เพิ่งเกิดขึ้น — สรุปผลให้ลูกค้าฟัง</sub>

Button labels are written as **English label** (ไทย). Custom menus that remain in Thai are written as **ไทย** *(meaning)*. Demo product names are in Thai only, written as **ขาโต๊ะ** *(Table Leg)*.
<sub>ชื่อปุ่มเขียนเป็น อังกฤษ (ไทย) · เมนูที่พัฒนาเพิ่มเป็นภาษาไทยเสมอ · ชื่อสินค้าตัวอย่างมีแต่ภาษาไทย</sub>

### Key terms (in case the customer asks)
<sub>คำศัพท์สำคัญ (เผื่อลูกค้าถาม)</sub>

| Term<br><sub>คำศัพท์</sub> | Plain explanation<br><sub>คำอธิบาย</sub> |
|---|---|
| Purchase Requisition (PR)<br><sub>ใบขอซื้อ</sub> | An internal request to purchase, raised by the department that needs the goods.<br><sub>คำขอซื้อภายใน จากหน่วยงานที่ต้องการสินค้า</sub> |
| Request for Quotation (RFQ)<br><sub>ใบขอใบเสนอราคา</sub> | A draft purchase order sent to a supplier before it is confirmed.<br><sub>ใบสั่งซื้อฉบับร่างที่ส่งถึงผู้ขายก่อนยืนยัน</sub> |
| Purchase Order (PO)<br><sub>ใบสั่งซื้อ</sub> | The confirmed order to the supplier.<br><sub>คำสั่งซื้อที่ยืนยันกับผู้ขายแล้ว</sub> |
| Backorder<br><sub>รายการค้างรับ / ค้างส่ง</sub> | The remaining quantity that has not yet been received or delivered.<br><sub>จำนวนที่ยังไม่ได้รับหรือยังไม่ได้ส่ง</sub> |
| Credit note<br><sub>ใบลดหนี้</sub> | A document that reduces an amount owed, usually after a return.<br><sub>เอกสารลดยอดหนี้ มักเกิดหลังการคืนสินค้า</sub> |
| Bill of Materials (BOM)<br><sub>สูตรการผลิต / บิลวัสดุ</sub> | The list of components needed to make or form one product.<br><sub>รายการชิ้นส่วนที่ใช้ประกอบเป็นสินค้า 1 หน่วย</sub> |
| Kit<br><sub>สินค้าชุด</sub> | A product sold under one code but made up of several stocked components.<br><sub>สินค้าที่ขายภายใต้รหัสเดียว แต่ประกอบด้วยหลายชิ้นส่วนที่มีสต็อก</sub> |
| Manufacturing Order (MO)<br><sub>ใบสั่งผลิต</sub> | An instruction to produce a quantity of a product from its components.<br><sub>คำสั่งให้ผลิตสินค้าตามจำนวนจากชิ้นส่วน</sub> |
| Down payment<br><sub>เงินมัดจำ</sub> | A partial payment received before the final invoice.<br><sub>เงินที่รับล่วงหน้าบางส่วนก่อนใบแจ้งหนี้สุดท้าย</sub> |
| Bank reconciliation<br><sub>กระทบยอดธนาคาร</sub> | Matching the bank statement with the payments recorded in the system.<br><sub>การจับคู่รายการเดินบัญชีธนาคารกับการรับจ่ายที่บันทึกในระบบ</sub> |

---

## The business scenario
<sub>สถานการณ์ทางธุรกิจที่ใช้สาธิต</sub>

```text
[Part 1] Products ── standard · kit · manufactured (BOM)
         สินค้า ── ธรรมดา · ชุด · ผลิต
        │
[Part 2] Procurement ── PR → PO → partial receipt → bill → return → credit note → payment → reconciliation
         จัดซื้อ ── ขอซื้อ → สั่งซื้อ → รับไม่ครบ → บิล → คืนของ → ใบลดหนี้ → จ่าย → กระทบยอด
        │
[Part 3] Procurement by instalments ── one PO, several bills
         จัดซื้อแบบแบ่งงวด ── PO เดียว หลายบิล
        │
[Part 4] Manufacturing ── legs + tops → conference tables
         การผลิต ── ขาโต๊ะ + ฝาโต๊ะ → โต๊ะประชุม
        │
[Part 5] Sales ── quotation → order → delivery → invoice → return → credit note → receipt → reconciliation
         การขาย ── ใบเสนอราคา → ใบสั่งขาย → ส่งของ → ใบกำกับภาษี → รับคืน → ใบลดหนี้ → รับเงิน → กระทบยอด
        │
[Part 6] Sales with multiple deposits ── 2 deposits, deducted on the final invoice
         ขายแบบรับมัดจำหลายครั้ง ── มัดจำ 2 ครั้ง หักในใบสุดท้าย
        │
[Part 7] Accounting and reports ── all of the above is already recorded
         บัญชีและรายงาน ── ทุกรายการข้างต้นบันทึกบัญชีแล้ว
```

> ℹ️ *Already said in the transition at the end of `Slide_Overview_Script_EN_TH.md`. Use only if you start the demo without the slide.*
> <sub>พูดไปแล้วในช่วงส่งต่อท้ายสคริปต์ภาพรวม ใช้เฉพาะกรณีเริ่มเดโมโดยไม่ผ่านสไลด์</sub>
>
> 🎤 *"For this demonstration, we will take the role of a company that sells conference tables and air-conditioner repair kits. We purchase materials, assemble our own product, and sell to customers. I will show how each step passes its information to the next, all the way to the financial statements."*
> <sub>🇹🇭 ในการสาธิตนี้ เราจะสมมติเป็นบริษัทที่จำหน่ายโต๊ะประชุมและชุดซ่อมเครื่องปรับอากาศ จัดซื้อวัตถุดิบ ประกอบสินค้าเอง และขายให้ลูกค้า ผมจะแสดงให้เห็นว่าแต่ละขั้นตอนส่งต่อข้อมูลไปยังขั้นถัดไปอย่างไร จนถึงงบการเงินครับ</sub>

### Demo data (already in the system)
<sub>ข้อมูลตัวอย่าง (มีอยู่ในระบบแล้ว)</sub>

| Role<br><sub>บทบาท</sub> | Product<br><sub>สินค้า</sub> | Type<br><sub>ประเภท</sub> | Supplier / price<br><sub>ผู้ขาย / ราคา</sub> |
|---|---|---|---|
| Raw material<br><sub>วัตถุดิบ</sub> | ขาโต๊ะ *(Table Leg)* | Storable Product<br><sub>สินค้าที่จัดเก็บได้</sub> | Ready Mat 20 THB |
| Raw material<br><sub>วัตถุดิบ</sub> | ฝาโต๊ะ *(Table Top)* | Storable Product<br><sub>สินค้าที่จัดเก็บได้</sub> | Ready Mat 100 THB |
| Manufactured (BOM)<br><sub>สินค้าผลิต</sub> | [FURN_7800] โต๊ะประชุม *(Conference Table)* | Storable Product<br><sub>สินค้าที่จัดเก็บได้</sub> | 4 legs + 1 top · sells at 1,200<br><sub>ขา 4 + ฝา 1 · ราคาขาย 1,200</sub> |
| Kit components<br><sub>ชิ้นส่วนสินค้าชุด</sub> | ฟิลเตอร์ / ผ้ากรอง / น้ำยาแอร์ *(Filter / Cloth / Refrigerant)* | Storable Product<br><sub>สินค้าที่จัดเก็บได้</sub> | Doris Cole 10 / 5 / 120 THB |
| Kit<br><sub>สินค้าชุด</sub> | ชุดซ่อมเครื่องปรับอากาศ *(A/C Repair Kit)* | Consumable<br><sub>บริโภคภัณฑ์</sub> | 1 of each component · sells at 799<br><sub>อย่างละ 1 · ราคาขาย 799</sub> |
| Customer<br><sub>ลูกค้า</sub> | Deco Addict | | |

---

## Part 0 · Preparation (before the customer arrives)
<sub>ภาค 0 · การเตรียมตัว (ก่อนลูกค้าเข้าห้อง)</sub>

1. **Sign in as `admin`.** Other users cannot see the **Journal Items** tab, which shows the debits and credits.
   <sub>ล็อกอินด้วย admin ผู้ใช้อื่นจะไม่เห็นแท็บ "รายการบันทึก" (Dr/Cr)</sub>
2. **Optional: switch the interface to English.** **Settings › Translations › Languages** → **English (US)** → **Activate**, then avatar → **Preferences** → **Language** = English → Save → refresh.
   <sub>หากต้องการหน้าจอภาษาอังกฤษ: เปิดใช้ที่ การตั้งค่า › การแปล › ภาษา แล้วเลือกที่ รูปโปรไฟล์ › การตั้งค่าส่วนตัว</sub>
3. **Keep these apps open in browser tabs:** Inventory · Purchase · Manufacturing · Sales · Invoicing.
   <sub>เปิดแท็บค้างไว้: คลังสินค้า · สั่งซื้อ · การผลิต · การขาย · ออกใบแจ้งหนี้</sub>
4. **Place one PDF or image on the Desktop** for attaching in Part 2.
   <sub>เตรียมไฟล์ PDF หรือรูป 1 ไฟล์ไว้ที่ Desktop สำหรับแนบในภาค 2</sub>
5. **Rehearse once** and note the document numbers (PR, PO, SO).
   <sub>ซ้อม 1 รอบ และจดเลขที่เอกสารไว้</sub>

**Points to watch**
<sub>ข้อควรระวัง</sub>

- **On purchase order lines, enter the quantity first and the price second.** Changing the quantity reloads the supplier price.
  <sub>ในใบสั่งซื้อ ใส่จำนวนก่อนแล้วค่อยแก้ราคา เพราะเปลี่ยนจำนวนแล้วระบบจะดึงราคาผู้ขายมาทับ</sub>
- **Partial receipt dialog:** **Create Backorder** / **No Backorder** (Thai screen: **สร้างคำสั่งล่วงหน้า** / **ไม่สร้างคำสั่งล่วงหน้า**). Choose **Create Backorder**.
  <sub>เมื่อรับไม่ครบ ให้กด "สร้างคำสั่งล่วงหน้า"</sub>
- **Instalment purchase orders (Part 3): never click Create Bill at the top of the PO.**
  <sub>ใบสั่งซื้อแบบแบ่งงวด ห้ามกด "สร้างบิล" ที่หัว PO มิฉะนั้นจะได้บิลซ้ำ</sub>

---

## Part 1 · Products (master data)
<sub>ภาค 1 · ข้อมูลหลักสินค้า</sub>

> 🎤 *"Every transaction in the system refers to a product, so product information is the foundation. The system supports three kinds of product: standard products that we buy and sell, kits sold as a set, and products that we manufacture ourselves. Allow me to show each of them."*
> <sub>🇹🇭 ทุกรายการในระบบอ้างอิงถึงสินค้า ข้อมูลสินค้าจึงเป็นรากฐานครับ ระบบรองรับสินค้า 3 แบบ ได้แก่ สินค้าทั่วไปที่ซื้อมาขายไป สินค้าชุดที่ขายเป็นเซ็ต และสินค้าที่ผลิตเอง ขออนุญาตแสดงทีละแบบครับ</sub>

### 1A · Standard product (created live)
<sub>สินค้าทั่วไป (สร้างให้ชมสดๆ)</sub>

> 🎤 **Before clicking:** *"I will create a new product from the beginning so that you can see what information is recorded. The most important setting is the product type, which tells the system whether stock should be tracked."*
> <sub>🇹🇭 ผมจะสร้างสินค้าใหม่ตั้งแต่ต้น ให้ท่านเห็นว่าบันทึกข้อมูลอะไรบ้าง สิ่งที่สำคัญที่สุดคือประเภทสินค้า ซึ่งบอกระบบว่าต้องติดตามสต็อกหรือไม่ครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 1 | **Inventory** app<br><sub>แอปคลังสินค้า</sub> | **Products › Products** → **New** (ใหม่)<br><sub>สินค้า › สินค้า › ใหม่</sub> | Empty product form<br><sub>ฟอร์มสินค้าว่าง</sub> |
| 2 | Tab **General Information** (ข้อมูลทั่วไป) | Name "Meeting Chair" · **Product Type** = **Storable Product** · **Internal Reference** CHAIR-01 · **Sales Price** 900 · **Cost** 500 · tick **Can be Sold** + **Can be Purchased**<br><sub>ชื่อ "เก้าอี้ประชุม" · ประเภท = สินค้าที่จัดเก็บได้ · อ้างอิงภายใน · ราคาขาย · ต้นทุน · ติ๊ก สามารถขายได้ + สามารถซื้อ</sub> | 👉 Point out the three types: Storable / Consumable / Service<br><sub>ชี้ว่ามี 3 ประเภท: จัดเก็บได้ / บริโภคภัณฑ์ / บริการ</sub> |
| 3 | Tab **Purchase** (สั่งซื้อ) | **Add a line** → Ready Mat, price 450<br><sub>เพิ่มบรรทัด → ผู้ขาย Ready Mat ราคา 450</sub> | Supplier price list<br><sub>รายการราคาผู้ขาย</sub> |
| 4 | Tab **Inventory** (คลังสินค้า) | **Routes**: tick **Buy** (ซื้อ)<br><sub>เส้นทาง: ติ๊ก ซื้อ</sub> | Product is obtained by purchasing<br><sub>สินค้าได้มาโดยการซื้อ</sub> |
| 5 | Form header<br><sub>หัวฟอร์ม</sub> | Save (cloud icon)<br><sub>บันทึก (ไอคอนเมฆ)</sub> | Smart buttons **On Hand** / **Forecasted**<br><sub>ปุ่ม ที่มีอยู่ / คาดการณ์</sub> |

> 💬 **What just happened:** *"The product is now ready to be purchased and sold. Because we recorded the supplier's price, it will be applied automatically whenever we order this product from that supplier."*
> <sub>🇹🇭 สินค้าพร้อมสำหรับการซื้อและการขายแล้วครับ เนื่องจากเราบันทึกราคาผู้ขายไว้ ระบบจะใช้ราคานี้โดยอัตโนมัติทุกครั้งที่สั่งซื้อจากผู้ขายรายนี้</sub>

### 1B · Kit (one code, several components)
<sub>สินค้าชุด (1 รหัส หลายชิ้นส่วน)</sub>

> 🎤 **Before clicking:** *"Some products are sold as a set. Here, an air-conditioner repair kit contains a filter, a filter cloth, and refrigerant. The customer orders one kit, but our warehouse holds the three parts separately."*
> <sub>🇹🇭 สินค้าบางรายการขายเป็นชุด ตัวอย่างนี้คือชุดซ่อมเครื่องปรับอากาศ ประกอบด้วยฟิลเตอร์ ผ้ากรอง และน้ำยาแอร์ ลูกค้าสั่ง 1 ชุด แต่ในคลังเราเก็บ 3 ชิ้นแยกกันครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 6 | **Inventory › Products › Products** | Search "ชุดซ่อมเครื่องปรับอากาศ" *(A/C Repair Kit)* → open<br><sub>ค้นหาแล้วเปิด</sub> | Kit product form<br><sub>ฟอร์มสินค้าชุด</sub> |
| 7 | Product form<br><sub>ฟอร์มสินค้า</sub> | Smart button **Bill of Materials** (บิลวัสดุ) → open<br><sub>กดปุ่มบิลวัสดุ → เปิด</sub> | 👉 **BoM Type** = **Kit** (ชุดอุปกรณ์) · filter 1 · cloth 1 · refrigerant 1<br><sub>ประเภท BoM = ชุดอุปกรณ์ · ส่วนประกอบอย่างละ 1</sub> |

> 💬 **What just happened:** *"This screen is the recipe for the kit. Nothing has moved in stock yet. When a kit is sold, the system will use this recipe to deduct each of the three parts automatically. There is no need to hold stock of the kit itself."*
> <sub>🇹🇭 หน้านี้คือสูตรของสินค้าชุดครับ ยังไม่มีการเคลื่อนไหวสต็อก เมื่อขายสินค้าชุด ระบบจะใช้สูตรนี้ตัดสต็อกทั้ง 3 ชิ้นให้อัตโนมัติ ไม่จำเป็นต้องเก็บสต็อกตัวชุดเอง</sub>

### 1C · Manufactured product (production BOM)
<sub>สินค้าที่ผลิตเอง (สูตรการผลิต)</sub>

> 🎤 **Before clicking:** *"The conference table is produced in-house. Its recipe states that one table requires four legs and one table top. Later in the demonstration, we will build tables from this recipe."*
> <sub>🇹🇭 โต๊ะประชุมเป็นสินค้าที่ผลิตเอง สูตรระบุว่าโต๊ะ 1 ตัวใช้ขาโต๊ะ 4 ขาและฝาโต๊ะ 1 แผ่น ในช่วงหลังของการสาธิต เราจะผลิตโต๊ะจากสูตรนี้ครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 8 | **Inventory › Products › Products** | Open "[FURN_7800] โต๊ะประชุม" → tab **Inventory**<br><sub>เปิดโต๊ะประชุม → แท็บคลังสินค้า</sub> | 👉 **Routes**: **Manufacture** (การผลิต) ticked<br><sub>เส้นทาง: ติ๊ก การผลิต</sub> |
| 9 | Product form<br><sub>ฟอร์มสินค้า</sub> | **Bill of Materials** → open<br><sub>กดบิลวัสดุ → เปิด</sub> | **BoM Type** = **Manufacture this product** · 4 legs + 1 top<br><sub>ประเภท = ผลิตสินค้ารายการนี้ · ขา 4 + ฝา 1</sub> |
| 10 | BoM form<br><sub>ฟอร์ม BoM</sub> | **BoM Overview** (ภาพรวมของ BoM), if shown<br><sub>ถ้ามีปุ่ม</sub> | Structure and unit cost<br><sub>โครงสร้างและต้นทุนต่อหน่วย</sub> |

> 💬 **What just happened:** *"The difference from the kit is that here the product is physically assembled first and then held in stock as a finished table. The overview also shows the cost of one table, calculated from the cost of its components."*
> <sub>🇹🇭 ความต่างจากสินค้าชุดคือ สินค้านี้ต้องประกอบก่อน แล้วจึงเก็บในสต็อกเป็นโต๊ะสำเร็จรูป หน้าภาพรวมยังแสดงต้นทุนต่อโต๊ะ 1 ตัว ซึ่งคำนวณจากต้นทุนชิ้นส่วนครับ</sub>

> 💡 Creating a new BOM: **Manufacturing › Products › Bills of Materials › New** → product → BoM type → add components → save.
> <sub>สร้าง BoM ใหม่: การผลิต › สินค้า › บิลวัสดุ › ใหม่ → เลือกสินค้า → ประเภท → เพิ่มส่วนประกอบ → บันทึก</sub>

---

## Part 2 · Procurement, end to end
<sub>ภาค 2 · งานจัดซื้อ ครบวงจร</sub>

> 🎤 *"We will now follow one purchase from the initial request to the final payment. I will also include two situations that occur in practice: a partial delivery and a damaged item that must be returned."*
> <sub>🇹🇭 ต่อไปเราจะติดตามการจัดซื้อ 1 รายการ ตั้งแต่คำขอจนถึงการชำระเงิน และจะแสดง 2 สถานการณ์ที่เกิดขึ้นจริง คือ ผู้ขายส่งของไม่ครบ และสินค้าชำรุดที่ต้องส่งคืนครับ</sub>

### 2.1 Purchase requisition (no supplier required)
<sub>ใบขอซื้อ (ไม่ต้องระบุผู้ขาย)</sub>

> 🎤 **Before clicking:** *"Our production team needs 40 table legs and 10 table tops. They raise a purchase requisition stating only what they need and how many. They are not required to know the supplier."*
> <sub>🇹🇭 ฝ่ายผลิตต้องการขาโต๊ะ 40 ขาและฝาโต๊ะ 10 แผ่น จึงออกใบขอซื้อระบุเพียงสินค้าและจำนวน โดยไม่จำเป็นต้องทราบผู้ขายครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 11 | **Purchase** app<br><sub>แอปสั่งซื้อ</sub> | **Orders › ใบขอซื้อ (PR)** → **New**<br><sub>คำสั่ง › ใบขอซื้อ (PR) › ใหม่</sub> | PR form<br><sub>ฟอร์ม PR</sub> |
| 12 | PR form | Type = **ใบขอซื้อ (PR - ไม่ต้องมีผู้ขาย)** *(no supplier required)* · ขาโต๊ะ **40** · ฝาโต๊ะ **10** · **leave Vendor empty**<br><sub>ไม่ต้องใส่ผู้ขาย</sub> | 👉 Point out that the supplier field is empty<br><sub>ชี้ว่าช่องผู้ขายว่างอยู่</sub> |
| 13 | PR form | **Confirm** (ยืนยัน) | PR receives a document number<br><sub>PR ได้เลขที่เอกสาร</sub> |

> 💬 **What just happened:** *"The requisition has been recorded with a document number, but no purchase has been made yet. It is simply a formal request. Choosing the supplier remains the responsibility of the purchasing team."*
> <sub>🇹🇭 ใบขอซื้อถูกบันทึกพร้อมเลขที่เอกสารแล้ว แต่ยังไม่ใช่การสั่งซื้อ เป็นเพียงคำขออย่างเป็นทางการ การเลือกผู้ขายยังเป็นหน้าที่ของฝ่ายจัดซื้อครับ</sub>

### 2.2 Purchase order
<sub>ใบสั่งซื้อ</sub>

> 🎤 **Before clicking:** *"The purchasing team now converts the requisition into an order. They do not retype the items; the products and quantities are copied from the requisition. They only need to choose the supplier."*
> <sub>🇹🇭 ฝ่ายจัดซื้อแปลงใบขอซื้อเป็นใบสั่งซื้อ โดยไม่ต้องพิมพ์รายการใหม่ สินค้าและจำนวนคัดลอกมาจากใบขอซื้อ เพียงเลือกผู้ขายเท่านั้นครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 14 | PR form | **New Quotation** (ใบเสนอราคาใหม่) | RFQ with products and quantities copied<br><sub>ใบขอใบเสนอราคา ดึงสินค้าและจำนวนมาให้</sub> |
| 15 | RFQ form | **Vendor** = **Ready Mat**<br><sub>ผู้ขาย = Ready Mat</sub> | 👉 Prices fill in: leg 20 · top 100<br><sub>ราคาเติมให้เอง</sub> |
| 16 | RFQ form | **Confirm Order** (ยืนยันการสั่งซื้อ) | Status **Purchase Order** · smart button **Receipt** (ใบเสร็จ)<br><sub>เป็นใบสั่งซื้อ · มีปุ่มของรอรับ</sub> |
| 17 | PO form | Chatter → **paperclip** → choose the supplier's quotation file<br><sub>แผงขวา → คลิปหนีบกระดาษ → เลือกไฟล์</sub> | 👉 File attached to the PO<br><sub>แนบเอกสารไว้กับ PO</sub> |

> 💬 **What just happened:**
> - *"When we selected the supplier, the system applied the prices previously agreed with that supplier. Nobody needed to look them up."*
>   <sub>🇹🇭 เมื่อเลือกผู้ขาย ระบบนำราคาที่ตกลงไว้กับผู้ขายรายนั้นมาใส่ให้ ไม่ต้องเปิดค้นหาครับ</sub>
> - *"On confirmation, the order became official and remains linked to the original requisition. The warehouse can already see the goods it should expect."*
>   <sub>🇹🇭 เมื่อยืนยัน ใบสั่งซื้อมีผลอย่างเป็นทางการ และยังเชื่อมโยงกับใบขอซื้อต้นทาง คลังสินค้าเห็นได้ทันทีว่ากำลังจะมีของเข้าอะไรบ้างครับ</sub>
> - *"The supplier's quotation is attached to the order, so the supporting document is always available to anyone who opens it."*
>   <sub>🇹🇭 ใบเสนอราคาของผู้ขายแนบอยู่กับใบสั่งซื้อ ใครเปิดดูก็เห็นเอกสารประกอบได้ทันทีครับ</sub>

### 2.3 Partial receipt
<sub>รับสินค้าไม่ครบ</sub>

> 🎤 **Before clicking:** *"The supplier delivers today, but only 6 of the 10 table tops are available. Let us see how the warehouse records this situation."*
> <sub>🇹🇭 ผู้ขายส่งของวันนี้ แต่ฝาโต๊ะมีมาเพียง 6 จาก 10 แผ่น มาดูกันว่าคลังสินค้าบันทึกกรณีนี้อย่างไรครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 18 | PO form | Smart button **Receipt**<br><sub>ปุ่มใบเสร็จ</sub> | Receipt WH/IN/…<br><sub>ใบรับสินค้า</sub> |
| 19 | Receipt<br><sub>ใบรับสินค้า</sub> | **Quantity**: leg **40** · top **6** → **Validate** (ตรวจสอบ)<br><sub>ปริมาณ: ขา 40 · ฝา 6 → ตรวจสอบ</sub> | Dialog about the missing goods<br><sub>หน้าต่างถามเรื่องของที่ยังไม่มา</sub> |
| 20 | Dialog<br><sub>หน้าต่าง</sub> | **Create Backorder** (สร้างคำสั่งล่วงหน้า) | 👉 Receipt done + new receipt for 4 tops · **Received**: leg 40 / top 6<br><sub>เสร็จสิ้น + ใบค้างรับฝาโต๊ะ 4 · ได้รับ ขา 40 / ฝา 6</sub> |

> 💬 **What just happened:** *"The 40 legs and 6 tops are now in stock. The system has automatically opened a separate receipt for the 4 tops still outstanding, so the remaining quantity will not be overlooked. The purchase order also shows exactly how much has been received."*
> <sub>🇹🇭 ขาโต๊ะ 40 ขาและฝาโต๊ะ 6 แผ่นเข้าสต็อกแล้วครับ ระบบเปิดใบรับแยกสำหรับฝาโต๊ะ 4 แผ่นที่ยังค้างให้อัตโนมัติ ยอดคงค้างจึงไม่ถูกมองข้าม และใบสั่งซื้อแสดงจำนวนที่รับแล้วอย่างชัดเจน</sub>

> ⚠️ The backorder quantity (4) is pre-filled. **Do not Validate** it until the goods arrive.
> <sub>ใบค้างรับใส่จำนวนไว้แล้ว อย่ากดตรวจสอบจนกว่าของจะมาจริง</sub>

### 2.4 Supplier invoice (accounts payable)
<sub>ใบแจ้งหนี้ผู้ขาย (ตั้งหนี้)</sub>

> 🎤 **Before clicking:** *"The supplier now sends its invoice. Instead of typing it in, the accounting team creates it directly from the purchase order. Please note which quantities the system uses."*
> <sub>🇹🇭 ผู้ขายส่งใบแจ้งหนี้มา แทนที่จะพิมพ์บันทึกเอง ฝ่ายบัญชีสร้างจากใบสั่งซื้อได้โดยตรง ขอให้ท่านสังเกตว่าระบบใช้จำนวนใดครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 21 | PO form | **Create Bill** (สร้างบิล) | Draft bill for **received quantities only**: leg 40 · top 6<br><sub>บิลร่าง เฉพาะที่รับแล้ว</sub> |
| 22 | Bill<br><sub>บิล</sub> | **Bill Date** → **Confirm** (ยืนยัน)<br><sub>ใส่วันที่บิล → ยืนยัน</sub> | **Posted** · 1,400 + VAT 98 = **1,498**<br><sub>ลงรายการ · ยอด 1,498</sub> |
| 23 | Bill | Tab **Journal Items** (รายการบันทึก) | 👉 Dr cost 1,400 + input VAT 98 / Cr payable 1,498<br><sub>Dr ต้นทุน + ภาษีซื้อ / Cr เจ้าหนี้</sub> |

> 💬 **What just happened:**
> - *"The invoice includes only the 6 table tops that were actually received, not the 10 that were ordered. This prevents the company from paying for goods it has not received."*
>   <sub>🇹🇭 ใบแจ้งหนี้รวมเฉพาะฝาโต๊ะ 6 แผ่นที่รับจริง ไม่ใช่ 10 แผ่นตามที่สั่ง ป้องกันไม่ให้บริษัทจ่ายเงินค่าสินค้าที่ยังไม่ได้รับครับ</sub>
> - *"Once confirmed, the accounting entry was recorded automatically: the cost of the goods, the input VAT, and the amount owed to the supplier. The accountant does not need to record it separately."*
>   <sub>🇹🇭 เมื่อยืนยัน ระบบบันทึกบัญชีให้อัตโนมัติ ทั้งต้นทุนสินค้า ภาษีซื้อ และยอดค้างจ่ายผู้ขาย นักบัญชีไม่ต้องบันทึกแยกครับ</sub>

### 2.5 Returning a damaged item
<sub>การส่งคืนสินค้าชำรุด</sub>

> 🎤 **Before clicking:** *"During inspection we find that one table top is damaged. We return it to the supplier. The return is recorded against the original receipt, so the history remains complete."*
> <sub>🇹🇭 ระหว่างตรวจสอบพบว่าฝาโต๊ะ 1 แผ่นชำรุด เราจึงส่งคืนผู้ขาย การคืนบันทึกอ้างอิงใบรับเดิม ประวัติจึงครบถ้วนครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 24 | PO → **Receipt** → the **Done** receipt<br><sub>เปิดใบรับที่เสร็จสิ้น</sub> | **Return** (ส่งคืน) | Return dialog<br><sub>หน้าต่างส่งคืน</sub> |
| 25 | Return dialog | Remove the leg line · top = **1** → **Return**<br><sub>ลบบรรทัดขา · ฝา = 1 → ส่งคืน</sub> | Return document<br><sub>ใบส่งคืนผู้ขาย</sub> |
| 26 | Return document | **Validate** (ตรวจสอบ) | Stock −1 · **Received** top = 5<br><sub>สต็อกลด 1 · ได้รับฝา = 5</sub> |

> 💬 **What just happened:** *"Stock has been reduced by one table top, and the purchase order now shows 5 tops received in net terms. The system therefore knows the supplier may charge us for only 5."*
> <sub>🇹🇭 สต็อกลดลง 1 แผ่น และใบสั่งซื้อแสดงยอดรับสุทธิ 5 แผ่น ระบบจึงทราบว่าผู้ขายเรียกเก็บเงินได้เพียง 5 แผ่นครับ</sub>

### 2.6 Credit note
<sub>ใบลดหนี้</sub>

> 🎤 **Before clicking:** *"Because we returned one item, the supplier issues a credit note to reduce what we owe. We create it from the original invoice so that the two documents remain linked."*
> <sub>🇹🇭 เมื่อคืนสินค้า 1 รายการ ผู้ขายออกใบลดหนี้เพื่อลดยอดที่เราค้างจ่าย เราสร้างจากใบแจ้งหนี้เดิม เพื่อให้เอกสารทั้งสองเชื่อมโยงกันครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 27 | Bill (step 22)<br><sub>บิลจากข้อ 22</sub> | **Credit Note** (ใบลดหนี้) → Reason "Returned 1 damaged table top" → **Reverse** (ย้อนหลัง)<br><sub>ใส่เหตุผล → ย้อนหลัง</sub> | Draft credit note with full quantities<br><sub>ใบลดหนี้ร่าง ดึงมาเต็มจำนวน</sub> |
| 28 | Draft credit note | Delete the leg line · top **Quantity** = **1** → **Confirm**<br><sub>ลบบรรทัดขา · ฝา ปริมาณ = 1 → ยืนยัน</sub> | Credit note 100 + VAT 7 = **107**<br><sub>ใบลดหนี้ 107</sub> |
| 29 | Credit note | Look at the status<br><sub>ดูสถานะ</sub> | 👉 **Paid** — offset against the unpaid bill<br><sub>ชำระแล้ว เพราะหักกับบิลที่ยังไม่จ่าย</sub> |
| 30 | Back to the bill<br><sub>กลับไปที่บิล</sub> | Look at the bottom<br><sub>ดูด้านล่าง</sub> | **Partial** · due 1,498 − 107 = **1,391**<br><sub>บางส่วน · ค้างชำระ 1,391</sub> |

> 💬 **What just happened:** *"The credit note reversed the cost and VAT for one table top. As the original invoice was still unpaid, the system offset the two automatically. The credit note shows 'Paid' because it has been fully used, and no money has changed hands. We now owe the supplier 1,391 baht."*
> <sub>🇹🇭 ใบลดหนี้กลับรายการต้นทุนและภาษีของฝาโต๊ะ 1 แผ่น เนื่องจากใบแจ้งหนี้เดิมยังไม่ได้ชำระ ระบบจึงหักกลบกันให้อัตโนมัติ ใบลดหนี้แสดงว่า "ชำระแล้ว" เพราะถูกใช้หักครบแล้ว โดยไม่มีการรับจ่ายเงินจริง ขณะนี้เราค้างจ่ายผู้ขาย 1,391 บาทครับ</sub>

> 💡 If the invoice had already been paid, the credit note would remain **Not Paid**. The supplier would then either refund us (**Register Payment** on the credit note) or deduct it from the next invoice.
> <sub>หากใบแจ้งหนี้จ่ายไปแล้ว ใบลดหนี้จะเป็น "ยังไม่ได้จ่าย" ผู้ขายจะคืนเงิน หรือนำไปหักกับบิลถัดไป</sub>

### 2.7 Payment to the supplier
<sub>การชำระเงินผู้ขาย</sub>

> 🎤 **Before clicking:** *"We now pay the remaining balance. The amount is already calculated for us, taking the credit note into account."*
> <sub>🇹🇭 ต่อไปชำระยอดคงเหลือ ระบบคำนวณยอดไว้ให้แล้ว โดยหักใบลดหนี้เรียบร้อยครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 31 | Bill | **Register Payment** (ลงทะเบียนการชำระเงิน) | Dialog with 1,391 pre-filled<br><sub>หน้าต่างจ่ายเงิน ยอด 1,391</sub> |
| 32 | Payment dialog | **Journal** = **Bank** (ธนาคาร) / **Cash** (เงินสด) → **Create Payment** (สร้างการชำระเงิน) | **Paid**, or **In Payment** (awaiting bank reconciliation)<br><sub>ชำระแล้ว หรือ ชำระเงิน (รอกระทบยอด)</sub> |

> 💬 **What just happened:** *"The payment has been recorded from the bank account and linked to the invoice. The amount owed to this supplier for this order is now settled."*
> <sub>🇹🇭 บันทึกการจ่ายเงินจากบัญชีธนาคาร และเชื่อมโยงกับใบแจ้งหนี้แล้ว ยอดค้างจ่ายผู้ขายสำหรับคำสั่งซื้อนี้ปิดเรียบร้อยครับ</sub>

> 💡 Cheque payments: **Invoicing › ทะเบียนเช็ค (Cheques) › เช็คจ่าย (Outbound)**. Withholding tax: section **ภาษีหัก ณ ที่จ่าย** on the payment form.
> <sub>จ่ายด้วยเช็ค: ทะเบียนเช็ค › เช็คจ่าย · หัก ณ ที่จ่าย: ใส่ในใบชำระเงิน</sub>

### 2.8 Bank reconciliation
<sub>การกระทบยอดธนาคาร</sub>

> 🎤 **Before clicking:** *"At the end of the period, the accountant confirms that every payment in the system actually appears on the bank statement. This is bank reconciliation."*
> <sub>🇹🇭 เมื่อสิ้นงวด นักบัญชีต้องยืนยันว่าการจ่ายเงินทุกรายการในระบบปรากฏในรายการเดินบัญชีธนาคารจริง ขั้นตอนนี้เรียกว่าการกระทบยอดธนาคารครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 33 | **Invoicing › Dashboard**<br><sub>ออกใบแจ้งหนี้ › แดชบอร์ด</sub> | **Bank** card → statement lines (Bank reconcile)<br><sub>การ์ดธนาคาร → รายการเดินบัญชี</sub> | Reconciliation screen (English)<br><sub>หน้ากระทบยอด (ภาษาอังกฤษ)</sub> |
| 34 | Reconciliation screen | Add a statement line of **−1,391**<br><sub>เพิ่มรายการเดินบัญชี −1,391</sub> | Line awaiting reconciliation<br><sub>บรรทัดรอกระทบ</sub> |
| 35 | That line | Select the suggested payment → **Validate**<br><sub>เลือกรายการจ่ายที่ระบบแนะนำ → Validate</sub> | 👉 Matched · bill fully **Paid**<br><sub>จับคู่แล้ว · ชำระแล้วสมบูรณ์</sub> |

> 💬 **What just happened:** *"The line from the bank statement has been matched to our recorded payment. This confirms that the money has actually left the bank, and the records are now complete."*
> <sub>🇹🇭 รายการจากสเตทเมนต์ธนาคารจับคู่กับการจ่ายที่เราบันทึกไว้แล้ว ยืนยันว่าเงินออกจากธนาคารจริง และการบันทึกครบถ้วนครับ</sub>

> ⚠️ This screen comes from an OCA module — **rehearse first**. If uncertain, stop at step 32 and only show **Invoicing › Accounting › Actions › Reconcile**.
> <sub>ต้องซ้อมก่อน ถ้าไม่มั่นใจให้หยุดที่ข้อ 32 แล้วเปิดเมนู Reconcile ให้ดูแทน</sub>

### 2.9 Receiving the outstanding quantity
<sub>รับสินค้าที่ค้างอยู่</sub>

> 🎤 **Before clicking:** *"A few days later, the supplier delivers the remaining four table tops. The warehouse simply opens the outstanding receipt that the system kept for us."*
> <sub>🇹🇭 ไม่กี่วันต่อมา ผู้ขายส่งฝาโต๊ะที่เหลือ 4 แผ่น คลังสินค้าเพียงเปิดใบค้างรับที่ระบบเก็บไว้ให้ครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 36 | PO → **Receipt** → the waiting receipt (top × 4)<br><sub>เปิดใบค้างรับฝาโต๊ะ 4</sub> | **Validate** | **Received** = 9 (10 − 1 returned)<br><sub>ได้รับ = 9</sub> |
| 37 | PO form | **Create Bill** → **Confirm** | Second bill for 4 tops<br><sub>บิลใบที่ 2 ฝาโต๊ะ 4 แผ่น</sub> |

> 💬 **What just happened:** *"The remaining four tops are now in stock and have been invoiced separately. In summary, we ordered 10, received 10, returned 1, and were invoiced for 9. Stock, the amount owed, and the purchase order all agree."*
> <sub>🇹🇭 ฝาโต๊ะ 4 แผ่นที่เหลือเข้าสต็อกและออกใบแจ้งหนี้แยกแล้วครับ สรุปคือ สั่ง 10 รับ 10 คืน 1 และถูกเรียกเก็บ 9 สต็อก ยอดค้างจ่าย และใบสั่งซื้อตรงกันทั้งหมด</sub>

---

## Part 3 · Procurement by instalments
<sub>ภาค 3 · การจัดซื้อแบบแบ่งชำระเป็นงวด</sub>

> 🎤 *"For larger orders, a supplier may request payment in stages, for example 40 percent on order and 60 percent later. The system allows you to plan those instalments on the purchase order and issue each invoice when it falls due."*
> <sub>🇹🇭 สำหรับคำสั่งซื้อขนาดใหญ่ ผู้ขายอาจขอรับเงินเป็นงวด เช่น 40% เมื่อสั่ง และ 60% ภายหลัง ระบบให้ท่านวางแผนงวดไว้ในใบสั่งซื้อ และออกใบแจ้งหนี้แต่ละงวดเมื่อถึงกำหนดครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 38 | **Purchase › Orders › Purchase Orders** → **New** | Vendor **Doris Cole** · filter 20 · cloth 20 · refrigerant 20 → **Confirm Order**<br><sub>ผู้ขาย Doris Cole · อย่างละ 20 → ยืนยันการสั่งซื้อ</sub> | PO 2,700 + VAT |
| 39 | PO form | Tab **แผนแบ่งงวดการจ่ายเงิน** *(Instalment Plan)* → **สร้างแผนงวดอัตโนมัติ** *(Generate)* → 2 instalments (40% / 60%) | Instalment table<br><sub>ตารางงวดพร้อม % และวันครบกำหนด</sub> |
| 40 | Instalment table<br><sub>ตารางงวด</sub> | Instalment 1 → **ออกบิลงวดนี้** *(Bill this instalment)* | Draft bill for 40% · status billed<br><sub>บิลร่าง 40% · สถานะออกบิลแล้ว</sub> |
| 41 | Instalment table | **ดูบิล** *(View bill)* → **Confirm** → **Register Payment** | First 40% paid<br><sub>จ่ายงวดแรก</sub> |
| 42 | Instalment table | Instalment 2 → **ออกบิลงวดนี้** → Confirm | Second bill (60%)<br><sub>บิลงวดที่ 2</sub> |
| 43 | PO form | **Receipt** → **Validate** | Goods received<br><sub>รับของเข้าคลัง</sub> |

> 💬 **What just happened:** *"Each instalment produced its own supplier invoice for the agreed percentage. The plan shows at a glance which instalments have been invoiced and which are still to come, so payments to the supplier can be scheduled with confidence."*
> <sub>🇹🇭 แต่ละงวดสร้างใบแจ้งหนี้ผู้ขายตามสัดส่วนที่ตกลงไว้ ตารางแผนแสดงได้ทันทีว่างวดใดออกใบแจ้งหนี้แล้ว และงวดใดยังไม่ถึง จึงวางแผนการจ่ายเงินผู้ขายได้อย่างมั่นใจครับ</sub>

> ⚠️ With an instalment plan, **never click Create Bill at the top of the PO**; it would invoice the full amount again.
> <sub>PO แบบแบ่งงวด ห้ามกดสร้างบิลที่หัว PO จะได้บิลเต็มจำนวนซ้ำ</sub>
>
> ⚠️ On the purchase side, the invoice is divided by instalment. There is no "deduct deposits on the final invoice" step as on the sales side (Part 6).
> <sub>ฝั่งซื้อเป็นการแบ่งบิลตามงวด ไม่มีขั้นหักมัดจำในบิลสุดท้ายแบบฝั่งขาย</sub>

---

## Part 4 · Manufacturing
<sub>ภาค 4 · การผลิต</sub>

> 🎤 *"With the materials in stock, we can now produce conference tables. The production team issues a manufacturing order, and the system uses the recipe we saw earlier to determine the materials required."*
> <sub>🇹🇭 เมื่อมีวัตถุดิบในสต็อกแล้ว เราสามารถผลิตโต๊ะประชุมได้ ฝ่ายผลิตออกใบสั่งผลิต และระบบใช้สูตรที่เราดูไปก่อนหน้า เพื่อกำหนดวัตถุดิบที่ต้องใช้ครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 44 | **Manufacturing** app<br><sub>แอปการผลิต</sub> | **Operations › Manufacturing Orders** → **New**<br><sub>การปฏิบัติการ › ใบสั่งผลิต › ใหม่</sub> | MO form<br><sub>ฟอร์มใบสั่งผลิต</sub> |
| 45 | MO form | Product **[FURN_7800] โต๊ะประชุม** · **Quantity To Produce** 2<br><sub>จำนวนที่จะผลิต 2</sub> | 👉 **Components** from the BOM: legs 8 · tops 2<br><sub>ส่วนประกอบดึงจาก BOM: ขา 8 · ฝา 2</sub> |
| 46 | MO form | **Confirm** → **Check availability** (if shown)<br><sub>ยืนยัน → ตรวจสอบความพร้อม</sub> | Materials reserved<br><sub>วัตถุดิบถูกจอง</sub> |
| 47 | MO form | **Produce All** (ผลิตทั้งหมด) or **Mark as Done** (ทำเครื่องหมายว่าสำเร็จ) | Done<br><sub>เสร็จสิ้น</sub> |
| 48 | **Inventory › Reporting › Moves History**<br><sub>คลังสินค้า › การรายงาน › ประวัติการย้าย</sub> | Search the MO number<br><sub>ค้นหาเลข MO</sub> | 👉 legs −8 · tops −2 · tables +2<br><sub>ขา −8 · ฝา −2 · โต๊ะ +2</sub> |

> 💬 **What just happened:** *"For two tables, the system calculated that 8 legs and 2 tops were required, without any manual calculation. When production was completed, those materials were deducted from stock and two finished tables were added. The movement history records every step for later review."*
> <sub>🇹🇭 สำหรับโต๊ะ 2 ตัว ระบบคำนวณว่าต้องใช้ขาโต๊ะ 8 ขาและฝาโต๊ะ 2 แผ่นโดยไม่ต้องคำนวณเอง เมื่อผลิตเสร็จ ระบบตัดวัตถุดิบออกจากสต็อกและเพิ่มโต๊ะสำเร็จรูป 2 ตัว ประวัติการเคลื่อนไหวบันทึกทุกขั้นตอนไว้ตรวจสอบภายหลังครับ</sub>

---

## Part 5 · Sales, end to end
<sub>ภาค 5 · งานขาย ครบวงจร</sub>

> 🎤 *"We now turn to the sales side, which mirrors procurement. A customer requests a quotation, confirms the order, receives the goods, and pays. I will again include a return, so that you can see how exceptions are handled."*
> <sub>🇹🇭 ต่อไปเป็นงานขาย ซึ่งมีลักษณะเดียวกับงานจัดซื้อ ลูกค้าขอใบเสนอราคา ยืนยันคำสั่ง รับสินค้า และชำระเงิน ผมจะแสดงกรณีรับคืนสินค้าด้วย เพื่อให้ท่านเห็นการจัดการกรณีพิเศษครับ</sub>

### 5.1 Quotation and sales order
<sub>ใบเสนอราคาและใบสั่งขาย</sub>

> 🎤 **Before clicking:** *"Our customer, Deco Addict, asks for a price for two conference tables and three repair kits. We prepare a quotation."*
> <sub>🇹🇭 ลูกค้าของเรา Deco Addict ขอราคาโต๊ะประชุม 2 ตัวและชุดซ่อม 3 ชุด เราจึงจัดทำใบเสนอราคาครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 49 | **Sales** app<br><sub>แอปการขาย</sub> | **Orders › Quotations** → **New**<br><sub>คำสั่ง › ใบเสนอราคา › ใหม่</sub> | Quotation form<br><sub>ฟอร์มใบเสนอราคา</sub> |
| 50 | Quotation | **Deco Addict** · โต๊ะประชุม × 2 (1,200) · ชุดซ่อมเครื่องปรับอากาศ × 3 (799) | Prices + 7% VAT<br><sub>ราคา + ภาษีขาย 7%</sub> |
| 51 | Quotation | **Print** or **Send by Email**<br><sub>พิมพ์ หรือ ส่งโดยอีเมล</sub> | Quotation PDF |
| 52 | Quotation | **Confirm** (ยืนยัน) | 👉 **Sales Order**, same number · smart button **Delivery** (การจัดส่ง)<br><sub>เป็นใบสั่งขาย เลขเดิม · มีปุ่มการจัดส่ง</sub> |

> 💬 **What just happened:** *"When the customer accepted, the quotation became a confirmed sales order with the same number. At the same moment, the warehouse received an instruction to deliver the goods, without any additional paperwork."*
> <sub>🇹🇭 เมื่อลูกค้าตอบรับ ใบเสนอราคากลายเป็นใบสั่งขายที่ยืนยันแล้ว โดยใช้เลขเดิม ในขณะเดียวกัน คลังสินค้าได้รับคำสั่งให้จัดส่งทันที โดยไม่ต้องทำเอกสารเพิ่มครับ</sub>

### 5.2 Delivery
<sub>การส่งสินค้า</sub>

> 🎤 **Before clicking:** *"The warehouse now prepares the delivery. Please note how the repair kits appear on the delivery document."*
> <sub>🇹🇭 คลังสินค้าจัดเตรียมการส่ง ขอให้ท่านสังเกตว่าชุดซ่อมปรากฏในใบส่งของอย่างไรครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 53 | SO form | **Delivery** | Delivery order WH/OUT/… referencing the SO<br><sub>ใบส่งของอ้างอิงเลข SO</sub> |
| 54 | Delivery | 👉 Point out: 3 kits shown as filter 3 · cloth 3 · refrigerant 3<br><sub>ชี้ให้ดู: ชุด 3 ชุด แสดงเป็นชิ้นส่วนอย่างละ 3</sub> | Kits listed by component<br><sub>แสดงเป็นรายชิ้นส่วน</sub> |
| 55 | Delivery | **Print › Delivery Slip** (ใบส่งของ) | Delivery slip PDF<br><sub>PDF ใบส่งของ/ใบเบิก</sub> |
| 56 | Delivery | **Validate** | Stock reduced · SO fully delivered<br><sub>สต็อกลด · ส่งครบ</sub> |

> 💬 **What just happened:** *"The three kits were listed as their individual parts, which is exactly what the warehouse staff need to pick from the shelves. On validation, each part was deducted from stock, and the delivery slip was printed with a reference to the sales order."*
> <sub>🇹🇭 ชุดซ่อม 3 ชุดแสดงเป็นชิ้นส่วนแต่ละรายการ ซึ่งตรงกับที่พนักงานคลังต้องหยิบจากชั้นวาง เมื่อกดตรวจสอบ ระบบตัดสต็อกแต่ละชิ้น และพิมพ์ใบส่งของที่อ้างอิงเลขใบสั่งขายครับ</sub>

> 💡 Partial delivery is also possible: reduce the quantity → **Validate** → **Create Backorder** (as in steps 19–20).
> <sub>ส่งไม่ครบก็ได้ แก้ปริมาณ → ตรวจสอบ → สร้างคำสั่งล่วงหน้า</sub>

### 5.3 Tax invoice
<sub>ใบกำกับภาษี</sub>

> 🎤 **Before clicking:** *"With the goods delivered, we issue the tax invoice. As on the purchasing side, it is created from the order and based on the quantity delivered."*
> <sub>🇹🇭 เมื่อส่งสินค้าแล้ว เราออกใบกำกับภาษี เช่นเดียวกับฝั่งจัดซื้อ ใบนี้สร้างจากใบสั่งขาย โดยอ้างอิงจำนวนที่ส่งจริงครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 57 | SO form | **Create Invoice** → **Regular invoice** → **Create Draft Invoice**<br><sub>สร้างใบแจ้งหนี้ → ใบแจ้งหนี้ปกติ → สร้าง</sub> | Draft invoice for the delivered quantities<br><sub>ใบแจ้งหนี้ร่างตามจำนวนที่ส่ง</sub> |
| 58 | Invoice | **Confirm** | 4,797 + VAT 335.79 = **5,132.79** |
| 59 | Invoice | Tab **Journal Items** · **Print**<br><sub>แท็บรายการบันทึก · พิมพ์</sub> | 👉 Dr receivable / Cr revenue + output VAT · tax invoice PDF<br><sub>Dr ลูกหนี้ / Cr รายได้ + ภาษีขาย · PDF ใบกำกับภาษี</sub> |

> 💬 **What just happened:** *"The tax invoice was prepared from the quantities delivered, with output VAT calculated automatically. On confirmation, the system recorded the amount receivable from the customer, the sales revenue, and the VAT payable, with no manual accounting entry."*
> <sub>🇹🇭 ใบกำกับภาษีจัดทำจากจำนวนที่ส่งจริง พร้อมคำนวณภาษีขายให้อัตโนมัติ เมื่อยืนยัน ระบบบันทึกยอดลูกหนี้ รายได้จากการขาย และภาษีขาย โดยไม่ต้องบันทึกบัญชีด้วยมือครับ</sub>

### 5.4 Customer return
<sub>การรับคืนสินค้าจากลูกค้า</sub>

> 🎤 **Before clicking:** *"The customer later returns one repair kit. The warehouse records the return against the original delivery."*
> <sub>🇹🇭 ต่อมาลูกค้าคืนชุดซ่อม 1 ชุด คลังสินค้าบันทึกการรับคืนโดยอ้างอิงใบส่งของเดิมครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 60 | SO → **Delivery** → the Done delivery<br><sub>เปิดใบส่งของที่เสร็จสิ้น</sub> | **Return** (ส่งคืน) | Return dialog (by component)<br><sub>หน้าต่างส่งคืน (แสดงเป็นชิ้นส่วน)</sub> |
| 61 | Return dialog | filter 1 · cloth 1 · refrigerant 1 · remove the table line → **Return** → **Validate**<br><sub>ชิ้นส่วนอย่างละ 1 (= 1 ชุด) · ลบบรรทัดโต๊ะ</sub> | Goods back in stock<br><sub>ของกลับเข้าคลัง</sub> |

> 💬 **What just happened:** *"The three parts of one kit have returned to stock, and the return remains linked to the original delivery for audit purposes."*
> <sub>🇹🇭 ชิ้นส่วนทั้ง 3 ของชุดซ่อม 1 ชุดกลับเข้าสต็อกแล้ว และการรับคืนเชื่อมโยงกับใบส่งของเดิม เพื่อการตรวจสอบครับ</sub>

### 5.5 Customer credit note
<sub>ใบลดหนี้ให้ลูกค้า</sub>

> 🎤 **Before clicking:** *"We now issue a credit note to the customer for the returned kit, created from the original tax invoice."*
> <sub>🇹🇭 ต่อไปออกใบลดหนี้ให้ลูกค้าสำหรับชุดที่คืน โดยสร้างจากใบกำกับภาษีเดิมครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 62 | Invoice (step 58) | **Credit Note** → Reason "Customer returned 1 A/C kit" → **Reverse**<br><sub>ใบลดหนี้ → ใส่เหตุผล → ย้อนหลัง</sub> | Draft credit note<br><sub>ใบลดหนี้ร่าง</sub> |
| 63 | Draft credit note | Delete the table line · kit **Quantity** = **1** → **Confirm**<br><sub>ลบบรรทัดโต๊ะ · ชุดซ่อมแอร์ = 1 → ยืนยัน</sub> | 799 + VAT 55.93 = **854.93** · offset automatically<br><sub>หักกับใบแจ้งหนี้ให้เอง</sub> |
| 64 | Back to the invoice | Amount due<br><sub>ดูยอดค้าง</sub> | **Partial** · due **4,277.86**<br><sub>บางส่วน · ค้างรับ 4,277.86</sub> |

> 💬 **What just happened:** *"The credit note reversed the revenue and VAT for one kit and was offset against the customer's unpaid invoice. The customer now owes 4,277.86 baht, and both documents remain linked."*
> <sub>🇹🇭 ใบลดหนี้กลับรายการรายได้และภาษีของชุดซ่อม 1 ชุด และหักกับใบแจ้งหนี้ที่ลูกค้ายังไม่ชำระ ขณะนี้ลูกค้าค้างชำระ 4,277.86 บาท และเอกสารทั้งสองเชื่อมโยงกันครับ</sub>

### 5.6 Customer payment and reconciliation
<sub>การรับชำระเงินและกระทบยอด</sub>

> 🎤 **Before clicking:** *"Finally, the customer transfers the balance, and we record the receipt."*
> <sub>🇹🇭 สุดท้าย ลูกค้าโอนเงินยอดคงเหลือ และเราบันทึกการรับชำระครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 65 | Invoice | **Register Payment** → **Bank** → **Create Payment** | **Paid** / **In Payment**<br><sub>ชำระแล้ว / ชำระเงิน (รอกระทบยอด)</sub> |
| 66 | Bank reconciliation | As in steps 33–35, amount **+4,277.86**<br><sub>ทำแบบข้อ 33–35</sub> | Fully settled<br><sub>ปิดหนี้สมบูรณ์</sub> |

> 💬 **What just happened:** *"The customer's payment has been recorded and matched to the invoice, so the amount receivable is now closed. The sales cycle is complete."*
> <sub>🇹🇭 บันทึกการรับชำระของลูกค้าและจับคู่กับใบแจ้งหนี้แล้ว ยอดลูกหนี้จึงปิด วงจรการขายเสร็จสมบูรณ์ครับ</sub>

> 💡 Cheque receipts: **ทะเบียนเช็ค (Cheques) › เช็ครับ (Inbound)** → **รับเช็ค / ออกเช็ค (Receive/Issue)** → on the clearing date **เคลียร์ (Clear)**.
> <sub>รับเป็นเช็ค: เช็ครับ → รับเช็ค → ถึงวันกดเคลียร์</sub>

---

## Part 6 · Sales with multiple deposits
<sub>ภาค 6 · การขายแบบรับเงินมัดจำหลายครั้ง</sub>

> 🎤 *"For project sales, a customer may pay several deposits before delivery. A common concern is the risk of charging the customer twice. Allow me to show how the system prevents this."*
> <sub>🇹🇭 สำหรับงานขายแบบโครงการ ลูกค้าอาจจ่ายเงินมัดจำหลายครั้งก่อนส่งมอบ ข้อกังวลที่พบบ่อยคือความเสี่ยงที่จะเรียกเก็บเงินซ้ำ ขออนุญาตแสดงให้เห็นว่าระบบป้องกันเรื่องนี้อย่างไรครับ</sub>

| # | Where<br><sub>อยู่หน้าไหน</sub> | Click<br><sub>กดอะไร</sub> | Result<br><sub>ได้อะไร</sub> |
|---|---|---|---|
| 67 | **Sales › Orders › Quotations** → **New** | Deco Addict · โต๊ะประชุม × 10 → **Confirm** | SO 12,000 + VAT |
| 68 | SO form | **Create Invoice** → **Down payment (percentage)** 20 → **Create Draft Invoice** → **Confirm**<br><sub>เงินดาวน์ (เปอร์เซ็นต์) 20</sub> | Deposit invoice no. 1 (20%)<br><sub>ใบมัดจำใบที่ 1</sub> |
| 69 | SO form | Again: **Down payment (fixed amount)** 3,000 → **Confirm**<br><sub>ทำซ้ำ: จำนวนเงินดาวน์ (จำนวนคงที่) 3,000</sub> | Deposit invoice no. 2 👉 **more than one deposit per sale**<br><sub>ใบมัดจำใบที่ 2 มากกว่า 1 ใบในการขายเดียว</sub> |
| 70 | Each deposit invoice<br><sub>ใบมัดจำแต่ละใบ</sub> | **Register Payment** | Both deposits received<br><sub>รับเงินมัดจำครบ</sub> |
| 71 | SO form | **Delivery** → **Validate** | Delivered<br><sub>ส่งของแล้ว</sub> |
| 72 | SO form | **Create Invoice** → **Regular invoice** → tick **Deduct down payments** (หักเงินดาวน์) → **Create Draft Invoice** | 👉 Final invoice deducts both deposits<br><sub>ใบสุดท้ายหักมัดจำทั้ง 2 ใบ</sub> |

> 💬 **What just happened:** *"Each deposit was issued as its own invoice and paid separately. On the final invoice, the system listed both deposits as deductions, so the customer is charged only the remaining balance. The total collected equals the order value exactly."*
> <sub>🇹🇭 เงินมัดจำแต่ละครั้งออกเป็นใบแจ้งหนี้แยกและชำระแยกกัน ในใบแจ้งหนี้สุดท้าย ระบบแสดงรายการหักมัดจำทั้งสองครั้ง ลูกค้าจึงชำระเฉพาะยอดคงเหลือ และยอดที่เรียกเก็บรวมเท่ากับมูลค่าคำสั่งซื้อพอดีครับ</sub>

---

## Part 7 · Accounting and reports
<sub>ภาค 7 · บัญชีและรายงาน</sub>

> 🎤 *"Throughout this demonstration, nobody in accounting has entered a single journal entry by hand. Allow me to show the results of the transactions we have just completed."*
> <sub>🇹🇭 ตลอดการสาธิตนี้ ไม่มีผู้ใดในฝ่ายบัญชีบันทึกรายการบัญชีด้วยมือเลยแม้แต่รายการเดียว ขออนุญาตแสดงผลของธุรกรรมที่เราเพิ่งดำเนินการครับ</sub>
>
> All menus below are in the **Invoicing** app.
> <sub>ทุกเมนูอยู่ในแอป "ออกใบแจ้งหนี้"</sub>

| Slide box<br><sub>กล่องในสไลด์</sub> | Menu<br><sub>เมนู</sub> | Then<br><sub>กดต่อ</sub> | What to say<br><sub>สิ่งที่ควรพูด</sub> |
|---|---|---|---|
| ⚡ Automatic posting<br><sub>ลงบัญชีอัตโนมัติ</sub> | **Accounting › Journals › Journal Items**<br><sub>การบัญชี › สมุดรายวัน › รายการบันทึก</sub> | Search the PO/SO numbers<br><sub>ค้นหาเลข PO/SO</sub> | *"Each entry here originates from a document we created today."*<br><sub>ทุกรายการที่นี่มาจากเอกสารที่เราสร้างในวันนี้ครับ</sub> |
| Chart of Accounts<br><sub>ผังบัญชี</sub> | **Configuration › Accounting › Chart of Accounts**<br><sub>การกำหนดค่า › การบัญชี › ผังบัญชี</sub> | Scroll<br><sub>เลื่อนดู</sub> | *"The chart of accounts follows Thai standards."*<br><sub>ผังบัญชีเป็นไปตามมาตรฐานไทยครับ</sub> |
| Journals<br><sub>สมุดรายวัน</sub> | **Configuration › Accounting › Journals**<br><sub>การกำหนดค่า › การบัญชี › สมุดรายวัน</sub> | Scroll | *"Separate journals for purchases, sales, cash, and bank."*<br><sub>แยกสมุดรายวันซื้อ ขาย เงินสด และธนาคารครับ</sub> |
| Bank Reconciliation<br><sub>กระทบยอดธนาคาร</sub> | Steps 33–35 · **Accounting › Actions › Reconcile** | | *"As shown earlier, bank lines are matched on screen."*<br><sub>ดังที่แสดงไปแล้ว การจับคู่รายการธนาคารทำบนหน้าจอครับ</sub> |
| Multi-Currency (trade)<br><sub>ซื้อขายต่างประเทศ</sub> | PO/SO with **Currency** = **USD**<br><sub>เปลี่ยนสกุลเงินเป็น USD</sub> | Normal flow to payment<br><sub>เดิน flow ปกติจนรับ/จ่ายเงิน</sub> | *"Foreign-currency orders are converted to baht, and exchange differences are recorded at payment."*<br><sub>คำสั่งสกุลต่างประเทศแปลงเป็นบาท และบันทึกผลต่างอัตราแลกเปลี่ยนเมื่อรับจ่ายเงินครับ</sub> |
| Multi-Currency (period end)<br><sub>ปรับมูลค่าสิ้นงวด</sub> | **Accounting › Generate Entries › การแปลงค่าเงินต่างประเทศ** *(Currency Revaluation)* | Date → **คำนวณรายการ** *(Compute)* → review → **บันทึกบัญชี** *(Post)* | *"At period end, open foreign-currency balances are revalued at the latest rate, with a preview before posting."*<br><sub>สิ้นงวด ยอดคงค้างสกุลต่างประเทศปรับมูลค่าตามอัตราล่าสุด พร้อมแสดงตัวอย่างก่อนบันทึกครับ</sub> |
| Trial Balance<br><sub>งบทดลอง</sub> | **Reporting › รายงานบัญชี (OCA) › งบทดลอง (Trial Balance)** | Date range<br><sub>เลือกช่วงวันที่</sub> | *"Available on screen, in PDF, or in Excel."*<br><sub>ดูได้บนจอ PDF หรือ Excel ครับ</sub> |
| Profit & Loss<br><sub>งบกำไรขาดทุน</sub> | **Reporting › MIS Reporting › MIS Reports** → **Profit & Loss** | Preview | *"Today's sales and costs are already reflected here."*<br><sub>ยอดขายและต้นทุนของวันนี้แสดงอยู่ที่นี่แล้วครับ</sub> |
| Balance Sheet<br><sub>งบดุล</sub> | **Reporting › MIS Reporting › MIS Reports** → **Balance Sheet** | Preview | *"Receivables, payables, and bank balances are up to date."*<br><sub>ลูกหนี้ เจ้าหนี้ และเงินฝากธนาคารเป็นปัจจุบันครับ</sub> |
| Tax reports<br><sub>รายงานภาษี</sub> | **รายงานภาษีซื้อ** *(Input VAT)* / **รายงานภาษีขาย** *(Output VAT)* / **สรุปภาษีหัก ณ ที่จ่าย** *(WHT Summary)* | Month<br><sub>เลือกเดือน</sub> | *"Prepared for the monthly P.P.30 and P.N.D. filings."*<br><sub>จัดเตรียมสำหรับการยื่น ภ.พ.30 และ ภ.ง.ด. รายเดือนครับ</sub> |
| General Ledger<br><sub>บัญชีแยกประเภท</sub> | **Reporting › รายงานบัญชี (OCA) › บัญชีแยกประเภททั่วไป (General Ledger)** | Date range / accounts | *"Every figure can be traced back to its source document."*<br><sub>ทุกตัวเลขตรวจสอบย้อนกลับถึงเอกสารต้นทางได้ครับ</sub> |

> 💬 **What just happened:** *"All of these reports draw on the same entries created during this demonstration. No separate data entry was required, and the figures are available whenever management needs them."*
> <sub>🇹🇭 รายงานทั้งหมดนี้ดึงจากรายการบัญชีชุดเดียวกับที่เกิดระหว่างการสาธิต ไม่ต้องบันทึกข้อมูลแยก และผู้บริหารเรียกดูตัวเลขได้ทุกเมื่อที่ต้องการครับ</sub>

### Operational reports (closing)
<sub>รายงานติดตามงาน (ปิดท้าย)</sub>

> 🎤 *"To conclude, these reports support day-to-day control for the purchasing, sales, and warehouse teams."*
> <sub>🇹🇭 ในตอนท้าย รายงานเหล่านี้ช่วยฝ่ายจัดซื้อ ฝ่ายขาย และคลังสินค้าในการควบคุมงานประจำวันครับ</sub>

| Report<br><sub>รายงาน</sub> | Menu<br><sub>เมนู</sub> | Question it answers<br><sub>คำถามที่ตอบได้</sub> |
|---|---|---|
| Outstanding purchase orders<br><sub>ค้างรับ</sub> | **Purchase › Reporting › รายงานค้างรับ (PO)** | *"Which goods are we still waiting to receive?"*<br><sub>ยังรอรับสินค้าใดอยู่</sub> |
| Outstanding sales orders<br><sub>ค้างส่ง</sub> | **Sales › Reporting › รายงานค้างส่ง (SO)** | *"Which customer orders are not yet fully delivered?"*<br><sub>คำสั่งของลูกค้าใดยังส่งไม่ครบ</sub> |
| Purchase / sales analysis<br><sub>วิเคราะห์การซื้อ / การขาย</sub> | **Purchase › Reporting › Purchase** · **Sales › Reporting › Sales** | Switch to **Pivot / Graph**, group by month<br><sub>สลับ Pivot / กราฟ จัดกลุ่มตามเดือน</sub> |
| Stock movement<br><sub>ความเคลื่อนไหวสินค้า</sub> | **Inventory › Reporting › Moves History** | *"What came in, went out, was produced, or was returned?"*<br><sub>มีอะไรรับเข้า จ่ายออก ผลิต หรือคืนบ้าง</sub> |
| Kit reservation report<br><sub>ค้างจองสินค้าชุด</sub> | **Inventory › Reporting › ค้างจองสินค้าชุด** *(Kit Reservation Report)* | *"Which kits cannot be shipped, and which component is missing?"*<br><sub>ชุดใดส่งไม่ได้ และขาดชิ้นส่วนใด</sub> |

---

## Closing remarks
<sub>กล่าวปิด</sub>

> 🎤 *"To summarise what we have seen today: purchase requisitions can be raised without a supplier; deposits can be handled in several instalments on both purchases and sales; product sets are tracked down to each component; and foreign-currency transactions are fully supported. Above all, information is entered once and flows through to the financial statements."*
> <sub>🇹🇭 สรุปสิ่งที่ได้ชมในวันนี้ครับ: ออกใบขอซื้อได้โดยไม่ต้องระบุผู้ขาย · รองรับเงินมัดจำหลายงวดทั้งด้านการซื้อและการขาย · สินค้าชุดติดตามได้ถึงระดับชิ้นส่วน · และรองรับธุรกรรมสกุลเงินต่างประเทศครบถ้วน ที่สำคัญที่สุดคือข้อมูลบันทึกเพียงครั้งเดียว และไหลต่อไปจนถึงงบการเงิน</sub>

> 🎤 *"I would like to be transparent about the nature of today's session. What you have seen is a demonstration prepared with sample data, intended to show how the system works in principle. It is not yet configured for your company's actual processes."*
> <sub>🇹🇭 ขออนุญาตเรียนตามตรงเกี่ยวกับการนำเสนอในวันนี้ครับ สิ่งที่ท่านได้ชมเป็นการสาธิตที่จัดเตรียมด้วยข้อมูลตัวอย่าง เพื่อแสดงหลักการทำงานของระบบ ยังไม่ได้ตั้งค่าให้ตรงกับกระบวนการจริงของบริษัทท่านครับ</sub>

> 🎤 *"We are the development team. Our strength lies in building and configuring the system, and we do not claim deep expertise in accounting. We have not brought an accounting specialist with us today, so we may not be able to answer detailed accounting questions on the spot. Any such questions will be noted and answered after we have consulted the appropriate specialist."*
> <sub>🇹🇭 ทีมของเราเป็นทีมพัฒนาระบบ ความถนัดของเราคือการพัฒนาและตั้งค่าระบบ และเราไม่ได้มีความเชี่ยวชาญเชิงลึกด้านบัญชี วันนี้เราไม่ได้นำทีมบัญชีเข้ามาด้วย จึงอาจยังไม่สามารถตอบคำถามเชิงลึกด้านบัญชีได้ทันที หากมีคำถามดังกล่าว เราจะจดบันทึกไว้ และตอบกลับหลังจากปรึกษาผู้เชี่ยวชาญที่เกี่ยวข้องแล้วครับ</sub>

> 🎤 *"The purpose of today's meeting is, first and foremost, to listen. We would like to hear your requirements and your views before going any further. We would be grateful if you could share how your team works today, which documents and reports you rely on, and any points where the demonstration differs from your practice."*
> <sub>🇹🇭 วัตถุประสงค์ของการประชุมวันนี้ คือการมารับฟังเป็นอันดับแรกครับ เราอยากรับทราบความต้องการและความคิดเห็นของท่านก่อนดำเนินการใดๆ ต่อ เราจะขอบพระคุณอย่างยิ่ง หากท่านกรุณาเล่าถึงวิธีการทำงานในปัจจุบัน เอกสารและรายงานที่ใช้เป็นประจำ และจุดใดที่การสาธิตยังไม่ตรงกับการปฏิบัติงานจริงของท่านครับ</sub>

> 🎤 *"Thank you very much for your time and attention. We would welcome your questions and comments now."*
> <sub>🇹🇭 ขอขอบพระคุณสำหรับเวลาและความสนใจครับ ขอเชิญท่านสอบถามหรือให้ความเห็นได้เลยครับ</sub>

### Requirement-gathering questions (to ask after the closing)
<sub>คำถามสำหรับรวบรวมความต้องการ (ถามหลังกล่าวปิด)</sub>

Ask politely and take notes. There is no need to cover every question; follow the customer's interests.
<sub>ถามอย่างสุภาพและจดบันทึก ไม่จำเป็นต้องถามครบทุกข้อ ให้ตามความสนใจของลูกค้า</sub>

| Topic<br><sub>หัวข้อ</sub> | Question<br><sub>คำถาม</sub> |
|---|---|
| Current process<br><sub>กระบวนการปัจจุบัน</sub> | *"Could you describe how a typical purchase and a typical sale are handled today, and who approves each step?"*<br><sub>รบกวนเล่าว่าการซื้อและการขายโดยทั่วไปในปัจจุบันดำเนินการอย่างไร และใครเป็นผู้อนุมัติในแต่ละขั้นครับ</sub> |
| Approvals<br><sub>การอนุมัติ</sub> | *"Are there approval limits, for example purchases above a certain amount that require management approval?"*<br><sub>มีวงเงินอนุมัติหรือไม่ เช่น การซื้อเกินจำนวนหนึ่งต้องให้ผู้บริหารอนุมัติครับ</sub> |
| Documents<br><sub>เอกสาร</sub> | *"Which documents must follow a specific format, such as tax invoices, receipts, or withholding tax certificates? Could we receive sample copies?"*<br><sub>เอกสารใดต้องใช้รูปแบบเฉพาะ เช่น ใบกำกับภาษี ใบเสร็จ หรือหนังสือรับรองการหักภาษี ณ ที่จ่าย และขอรับตัวอย่างได้หรือไม่ครับ</sub> |
| Accounting<br><sub>บัญชี</sub> | *"Does your accounting team have a preferred chart of accounts, and how do you currently close the books each month?"*<br><sub>ฝ่ายบัญชีมีผังบัญชีที่ใช้อยู่หรือไม่ และปัจจุบันปิดบัญชีรายเดือนอย่างไรครับ</sub> |
| Inventory accounting<br><sub>บัญชีสินค้าคงคลัง</sub> | *"Should inventory value be recorded in the accounts at the moment goods move, or at period end? Which costing method do you use?"*<br><sub>ต้องการให้บันทึกมูลค่าสินค้าคงคลังเข้าบัญชีทันทีที่สินค้าเคลื่อนไหว หรือ ณ สิ้นงวด และใช้วิธีคิดต้นทุนแบบใดครับ</sub> |
| Tax<br><sub>ภาษี</sub> | *"Which tax filings do you prepare each month, and are there cases such as service VAT recognised on payment?"*<br><sub>ยื่นแบบภาษีใดบ้างในแต่ละเดือน และมีกรณีพิเศษ เช่น ภาษีขายของงานบริการที่รับรู้เมื่อได้รับชำระหรือไม่ครับ</sub> |
| Deposits and instalments<br><sub>มัดจำและงวดชำระ</sub> | *"How are deposits handled with your suppliers and customers today, and how should they appear on the final invoice?"*<br><sub>ปัจจุบันจัดการเงินมัดจำกับผู้ขายและลูกค้าอย่างไร และต้องการให้แสดงในใบแจ้งหนี้สุดท้ายอย่างไรครับ</sub> |
| Currencies<br><sub>สกุลเงิน</sub> | *"Which foreign currencies do you trade in, and which exchange-rate source do you use?"*<br><sub>ซื้อขายด้วยสกุลเงินต่างประเทศใดบ้าง และใช้อัตราแลกเปลี่ยนจากแหล่งใดครับ</sub> |
| Reports<br><sub>รายงาน</sub> | *"Which reports does management review regularly? Could we receive examples of the current format?"*<br><sub>ผู้บริหารดูรายงานใดเป็นประจำ และขอรับตัวอย่างรูปแบบปัจจุบันได้หรือไม่ครับ</sub> |
| Users and data<br><sub>ผู้ใช้และข้อมูล</sub> | *"How many users and companies will use the system, and where is your existing data kept today?"*<br><sub>จะมีผู้ใช้และจำนวนบริษัทที่ใช้ระบบเท่าใด และข้อมูลเดิมจัดเก็บอยู่ที่ใดในปัจจุบันครับ</sub> |

> 🎤 *"Thank you. We will summarise today's discussion in writing and send it to you for confirmation before we proceed."*
> <sub>🇹🇭 ขอขอบพระคุณครับ เราจะสรุปประเด็นจากการหารือวันนี้เป็นลายลักษณ์อักษร และส่งให้ท่านยืนยันก่อนดำเนินการขั้นต่อไปครับ</sub>

### Company introduction (as promised at the opening)
<sub>แนะนำบริษัท (ตามที่เกริ่นไว้ตอนเปิด)</sub>

> 🎤 *"As mentioned at the beginning, allow me to take a few minutes to introduce Techallin, our approach to tailor-made software, and some of our previous work."*
> <sub>🇹🇭 ตามที่เกริ่นไว้ในตอนต้น ขออนุญาตใช้เวลาสักครู่แนะนำบริษัท Techallin แนวทางการพัฒนาซอฟต์แวร์แบบ Tailor-made และผลงานที่ผ่านมาของเราครับ</sub>

➡️ **Switch to the company profile** and present it.
<sub>สลับไปที่ company profile แล้วนำเสนอ</sub>

| Key differentiator<br><sub>จุดเด่น</sub> | Where it was shown<br><sub>แสดงไว้ที่</sub> |
|---|---|
| Requisition without a supplier<br><sub>ขอซื้อโดยไม่ระบุผู้ขาย</sub> | Step 12 |
| Multiple deposits<br><sub>มัดจำหลายครั้ง</sub> | Purchase 39–42 · Sales 68–72 |
| Kits tracked by component<br><sub>สินค้าชุดติดตามรายชิ้น</sub> | Steps 7, 54 + Kit Reservation Report |
| Multi-currency with FX gain/loss<br><sub>หลายสกุลเงิน + กำไรขาดทุนอัตราแลกเปลี่ยน</sub> | Part 7 |

---

## ⚠️ Statements to keep accurate (for the presenter only)
<sub>สิ่งที่ต้องพูดให้ตรงกับระบบ (สำหรับผู้นำเสนอเท่านั้น)</sub>

- **"Automatic invoicing"** means one action on **Create Bill**; the invoice is not created by itself when goods arrive.
  <sub>บิลอัตโนมัติ = กดปุ่มสร้างบิล 1 ครั้ง ไม่ได้เกิดเองตอนรับของ</sub>
- **Purchase deposits** divide the invoice by instalment; there is no deduction on the final invoice as on the sales side.
  <sub>มัดจำฝั่งซื้อ = แบ่งบิลตามงวด ไม่มีขั้นหักมัดจำแบบฝั่งขาย</sub>
- **Temporary delivery note** uses the standard **Delivery Slip** referencing the SO.
  <sub>ใบส่งสินค้าชั่วคราว = ใบส่งของมาตรฐานที่อ้างอิงเลข SO</sub>
- **Inventory value is not posted at receipt or delivery** (periodic valuation). Entries are created when invoices are confirmed. Real-time inventory accounting requires additional configuration.
  <sub>ตอนนี้ไม่ลงบัญชีสต็อกตอนรับ/ส่งของ รายการเกิดตอนยืนยันใบแจ้งหนี้ ถ้าต้องการแบบทันทีต้องตั้งค่าเพิ่ม</sub>
- **Currencies:** only THB and USD are active.
  <sub>สกุลเงินเปิดไว้แค่ THB และ USD</sub>
- **Bank reconciliation screen** is in English only (OCA).
  <sub>หน้ากระทบยอดธนาคารเป็นภาษาอังกฤษ</sub>
- **Custom menus and buttons** remain in Thai in the English interface.
  <sub>เมนูและปุ่มที่พัฒนาเพิ่มเป็นภาษาไทยเสมอ</sub>
- Amounts in this guide are based on current supplier and sales prices and will change if prices are edited.
  <sub>ตัวเลขยอดคิดจากราคาที่ตั้งไว้ตอนนี้ ถ้าแก้ราคา ยอดจะเปลี่ยน</sub>
