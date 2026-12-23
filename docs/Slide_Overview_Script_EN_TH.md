# Slide Overview Presentation Script (before the live demonstration)
<sub>สคริปต์นำเสนอภาพรวมจากสไลด์ (ก่อนการสาธิตระบบจริง)</sub>

> Slide: `erp-scope-slide-en.html` (English) · Thai version `erp-scope-slide.html`
> <sub>สไลด์ภาษาอังกฤษ · ฉบับภาษาไทยคือ `erp-scope-slide.html`</sub>
>
> Duration: approximately **7–8 minutes**, followed by `Demo_Live_Flow_EN_TH.md`
> <sub>ความยาวประมาณ 7–8 นาที จากนั้นต่อด้วยไฟล์สาธิตระบบ</sub>
>
> Format: 👆 **where to point** → 🎤 **what to say** → <sub>🇹🇭 Thai subtitle</sub>
> <sub>รูปแบบ: ชี้ตรงไหน → พูดอะไร → คำแปลภาษาไทย</sub>

### Presentation guidance
<sub>แนวทางการนำเสนอ</sub>

- **Speak at a measured pace and pause briefly after each section.** Invite questions politely, for example *"May I continue, or would you like me to clarify anything?"*
  <sub>พูดด้วยจังหวะสม่ำเสมอ เว้นช่วงสั้นๆ หลังจบแต่ละส่วน และเปิดโอกาสให้ซักถามอย่างสุภาพ</sub>
- **Use complete sentences and avoid casual expressions or contractions** (say "do not" rather than "don't").
  <sub>ใช้ประโยคสมบูรณ์ หลีกเลี่ยงภาษาพูดและคำย่อ</sub>
- **Refer to business terms the audience already uses**, such as purchase order, supplier invoice, and financial statements.
  <sub>ใช้ศัพท์ทางธุรกิจที่ผู้ฟังคุ้นเคย</sub>
- Display the slide in full screen (Cmd + Ctrl + F). Keep Odoo open in a separate tab, signed in as `admin`.
  <sub>เปิดสไลด์เต็มจอ และเปิด Odoo ค้างไว้อีกแท็บ ล็อกอินด้วย admin</sub>

| Section<br><sub>ช่วง</sub> | Slide area<br><sub>ส่วนของสไลด์</sub> | Time<br><sub>เวลา</sub> |
|---|---|---|
| 1. Greeting and introduction<br><sub>ทักทายและกล่าวนำ</sub> | Title<br><sub>หัวข้อ</sub> | 1:30 |
| 2. Procurement<br><sub>งานจัดซื้อ</sub> | Blue lane<br><sub>แถวสีน้ำเงิน</sub> | 1:15 |
| 3. Inventory<br><sub>คลังสินค้า</sub> | Orange lane<br><sub>แถวสีส้ม</sub> | 1:00 |
| 4. Sales<br><sub>งานขาย</sub> | Green lane<br><sub>แถวสีเขียว</sub> | 1:00 |
| 5. Accounting and finance<br><sub>บัญชีและการเงิน</sub> | Purple panel<br><sub>กล่องสีม่วง</sub> | 1:00 |
| 6. Reports and document attachments<br><sub>รายงานและการแนบเอกสาร</sub> | Bottom bar<br><sub>แถบล่าง</sub> | 0:30 |
| 7. Summary and transition to the demonstration<br><sub>สรุปและเข้าสู่การสาธิต</sub> | Footer<br><sub>บรรทัดล่างสุด</sub> | 0:45 |

---

## 1 · Greeting and introduction (1:30)
<sub>ทักทายและกล่าวนำ</sub>

👆 **Before showing the slide:** stand, face the audience, and greet everyone
<sub>ก่อนเปิดสไลด์: ยืนหันหน้าเข้าหาผู้ฟัง และกล่าวทักทาย</sub>

> 🎤 *"Good morning, everyone, and thank you very much for joining us today. My name is [your name], and I am here on behalf of Techallin."*
> <sub>🇹🇭 สวัสดีครับทุกท่าน ขอขอบพระคุณทุกท่านที่สละเวลามาร่วมประชุมในวันนี้ครับ ผมชื่อ [ชื่อของคุณ] มาจากบริษัท Techallin ครับ</sub>

> 🎤 *"Techallin is a software development company specialising in tailor-made solutions, designed around each client's specific way of working. I will introduce our company profile and past work in more detail at the end of today's presentation."*
> <sub>🇹🇭 Techallin เป็นบริษัทพัฒนาซอฟต์แวร์ที่เชี่ยวชาญการพัฒนาระบบแบบ Tailor-made ออกแบบให้เหมาะกับรูปแบบการทำงานเฉพาะของลูกค้าแต่ละราย ส่วนประวัติและผลงานของบริษัท ผมขออนุญาตแนะนำโดยละเอียดอีกครั้งหลังจบการนำเสนอในวันนี้ครับ</sub>

> 🎤 *"Today I would like to walk you through the business workflow of the Odoo system, covering four core modules: Purchasing, Sales, Inventory, and Accounting. I will first give a short overview on one slide, and then demonstrate the system live, so that you can see how each step works in practice."*
> <sub>🇹🇭 วันนี้ผมขอนำเสนอขั้นตอนการทำงานของระบบ Odoo ซึ่งครอบคลุม 4 โมดูลหลัก ได้แก่ งานจัดซื้อ งานขาย คลังสินค้า และบัญชีครับ โดยจะเริ่มจากภาพรวมในสไลด์หน้าเดียว แล้วจึงสาธิตการใช้งานระบบจริง เพื่อให้ทุกท่านเห็นว่าแต่ละขั้นตอนทำงานอย่างไรครับ</sub>

> 🎤 *"Please note that the workflow I will present is a preliminary scope that we have prepared as a starting point. It is not yet final. We would very much welcome your feedback today, so that we can refine it to match your actual business needs."*
> <sub>🇹🇭 ขออนุญาตเรียนให้ทราบว่า ขั้นตอนการทำงานที่จะนำเสนอนี้เป็นขอบเขตเบื้องต้นที่ทางเราจัดเตรียมมาเป็นจุดเริ่มต้นเท่านั้น ยังไม่ใช่ข้อสรุปสุดท้ายครับ ทางเรายินดีรับฟังความคิดเห็นของทุกท่านในวันนี้ เพื่อนำไปปรับให้ตรงกับความต้องการทางธุรกิจที่แท้จริงของท่านครับ</sub>

> 🎤 *"The session will take around [30] minutes, and you are very welcome to ask questions at any point. With your permission, may I begin?"*
> <sub>🇹🇭 การนำเสนอจะใช้เวลาประมาณ [30] นาที และทุกท่านสามารถสอบถามได้ตลอดเวลาครับ หากทุกท่านพร้อมแล้ว ขออนุญาตเริ่มเลยนะครับ</sub>

⏸️ **Pause** and wait for a nod or a reply before continuing.
<sub>หยุดรอให้ผู้ฟังพยักหน้าหรือตอบรับก่อนพูดต่อ</sub>

👆 **Point at:** the title
<sub>ชี้: หัวข้อสไลด์</sub>

> 🎤 *"Thank you. Allow me to start with a brief overview of the scope on a single page."*
> <sub>🇹🇭 ขอบคุณครับ ขออนุญาตเริ่มจากภาพรวมของขอบเขตงานในหน้าเดียวก่อนครับ</sub>

> 🎤 *"The system covers the four core functions of your business: procurement, inventory, sales, and accounting, together with management reporting."*
> <sub>🇹🇭 ระบบครอบคลุมงานหลัก 4 ด้านของธุรกิจท่าน ได้แก่ งานจัดซื้อ คลังสินค้า งานขาย และบัญชี พร้อมรายงานสำหรับผู้บริหารครับ</sub>

👆 **Point at:** the subtitle line
<sub>ชี้: บรรทัดคำโปรย</sub>

> 🎤 *"The central principle is that information is entered only once. When a purchase order or a sales order is created, the same information is carried through to the warehouse and to the accounts automatically. There is no need to record it again elsewhere."*
> <sub>🇹🇭 หลักการสำคัญคือข้อมูลจะถูกบันทึกเพียงครั้งเดียว เมื่อมีการสร้างใบสั่งซื้อหรือใบสั่งขาย ข้อมูลชุดเดียวกันจะส่งต่อไปยังคลังสินค้าและบัญชีโดยอัตโนมัติ ไม่จำเป็นต้องบันทึกซ้ำที่อื่นครับ</sub>

> 🎤 *"In addition, every figure in the accounts can be traced back to its original document. This supports both internal control and the audit process."*
> <sub>🇹🇭 นอกจากนี้ ตัวเลขทุกรายการในบัญชีสามารถตรวจสอบย้อนกลับไปถึงเอกสารต้นทางได้ ซึ่งช่วยทั้งด้านการควบคุมภายในและการตรวจสอบบัญชีครับ</sub>

👆 **Point at:** the five coloured labels (top right)
<sub>ชี้: ป้ายสี 5 อันมุมขวาบน</sub>

> 🎤 *"Each colour on this slide represents one function: blue for procurement, orange for inventory, green for sales, purple for accounting, and teal for reporting."*
> <sub>🇹🇭 แต่ละสีบนสไลด์แทนงานแต่ละด้าน: สีน้ำเงินคืองานจัดซื้อ สีส้มคือคลังสินค้า สีเขียวคืองานขาย สีม่วงคือบัญชี และสีฟ้าคือรายงานครับ</sub>

---

## 2 · Procurement — blue lane (1:15)
<sub>งานจัดซื้อ — แถวสีน้ำเงิน</sub>

👆 **Point at:** the first box (PR) and the red label
<sub>ชี้: กล่องแรก (PR) และป้ายสีแดง</sub>

> 🎤 *"Allow me to follow a single purchase from beginning to end. The process begins with a purchase requisition from the requesting department. At this stage, the requester is not required to specify a supplier. Supplier selection remains the responsibility of the procurement team."*
> <sub>🇹🇭 ขออนุญาตอธิบายการจัดซื้อ 1 รายการตั้งแต่ต้นจนจบครับ กระบวนการเริ่มจากใบขอซื้อของหน่วยงานผู้ขอ ซึ่งในขั้นนี้ยังไม่จำเป็นต้องระบุผู้ขาย การคัดเลือกผู้ขายยังคงเป็นหน้าที่ของฝ่ายจัดซื้อครับ</sub>

👆 **Point at:** PO
<sub>ชี้: PO</sub>

> 🎤 *"The procurement team then converts the requisition into a purchase order. Once a supplier is selected, the agreed price is applied automatically from the supplier price list."*
> <sub>🇹🇭 จากนั้นฝ่ายจัดซื้อแปลงใบขอซื้อเป็นใบสั่งซื้อ เมื่อเลือกผู้ขายแล้ว ระบบจะนำราคาที่ตกลงไว้จากรายการราคาผู้ขายมาใส่ให้โดยอัตโนมัติครับ</sub>

👆 **Point at:** RR (Goods Receipt)
<sub>ชี้: RR (รับสินค้า)</sub>

> 🎤 *"When the goods are delivered, the warehouse records the receipt against the purchase order. Should the supplier deliver only part of the order, the system retains the outstanding quantity until it is received."*
> <sub>🇹🇭 เมื่อสินค้ามาถึง คลังสินค้าบันทึกการรับตามใบสั่งซื้อ หากผู้ขายส่งมาไม่ครบ ระบบจะเก็บยอดคงค้างไว้จนกว่าจะได้รับครบครับ</sub>

👆 **Point at:** AP (Vendor Bill)
<sub>ชี้: AP (บิลผู้ขาย)</sub>

> 🎤 *"The supplier invoice is then created from the purchase order with a single action. It is based on the quantity actually received, not the quantity ordered. This ensures that the company pays only for goods it has received."*
> <sub>🇹🇭 จากนั้นสร้างใบแจ้งหนี้ของผู้ขายจากใบสั่งซื้อได้ในขั้นตอนเดียว โดยอ้างอิงจำนวนที่รับจริง ไม่ใช่จำนวนที่สั่ง เพื่อให้มั่นใจว่าบริษัทชำระเงินเฉพาะสินค้าที่ได้รับแล้วเท่านั้นครับ</sub>

👆 **Point at:** PAY
<sub>ชี้: PAY</sub>

> 🎤 *"Finally, payment is recorded by cash, bank transfer, or cheque, in line with your current practice."*
> <sub>🇹🇭 ขั้นสุดท้ายคือการบันทึกการชำระเงิน ด้วยเงินสด เงินโอน หรือเช็ค ตามแนวปฏิบัติปัจจุบันของท่านครับ</sub>

👆 **Point at:** the three labels beneath the lane
<sub>ชี้: ป้าย 3 อันใต้แถว</sub>

> 🎤 *"The system also supports the exceptions that arise in practice. Defective goods may be returned to the supplier, and a credit note reduces the amount payable. Withholding tax and input VAT are handled at the time of payment. For larger orders, payment to the supplier may be arranged in several instalments under the same purchase order."*
> <sub>🇹🇭 ระบบยังรองรับกรณีพิเศษที่เกิดขึ้นในการปฏิบัติงานจริง สินค้าชำรุดสามารถส่งคืนผู้ขาย และออกใบลดหนี้เพื่อลดยอดค้างชำระ ภาษีหัก ณ ที่จ่ายและภาษีซื้อดำเนินการ ณ เวลาชำระเงิน สำหรับคำสั่งซื้อมูลค่าสูง สามารถแบ่งชำระเป็นหลายงวดภายใต้ใบสั่งซื้อเดียวกันได้ครับ</sub>

> 🎤 *"May I continue, or would you like me to clarify any part of the procurement process?"*
> <sub>🇹🇭 ขออนุญาตดำเนินการต่อ หรือมีส่วนใดของงานจัดซื้อที่ต้องการให้อธิบายเพิ่มเติมไหมครับ</sub>

---

## 3 · Inventory — orange lane (1:00)
<sub>คลังสินค้า — แถวสีส้ม</sub>

👆 **Point at:** the dotted arrow "Goods in", then "Goods out" below
<sub>ชี้: ลูกศรประ "Goods in" แล้วชี้ "Goods out" ด้านล่าง</sub>

> 🎤 *"Inventory is positioned at the centre of the process. Goods enter from procurement above and leave through sales below. As a result, stock balances are accurate and available at any time."*
> <sub>🇹🇭 คลังสินค้าอยู่ตรงกลางของกระบวนการ สินค้ารับเข้าจากงานจัดซื้อด้านบน และจ่ายออกผ่านงานขายด้านล่าง ยอดคงเหลือจึงถูกต้องและตรวจสอบได้ตลอดเวลาครับ</sub>

👆 **Point at:** the four boxes on the right
<sub>ชี้: 4 กล่องด้านขวา</sub>

> 🎤 *"The standard warehouse operations are all included: goods receipt, goods issue, internal transfers between locations, and inventory adjustments following a physical count."*
> <sub>🇹🇭 ครอบคลุมงานคลังสินค้ามาตรฐานทั้งหมด ได้แก่ การรับสินค้า การจ่ายสินค้า การโอนย้ายระหว่างสถานที่จัดเก็บ และการปรับปรุงยอดหลังการตรวจนับครับ</sub>

👆 **Point at:** the kit diagram (SET → Item A, B, C)
<sub>ชี้: แผนภาพสินค้าชุด</sub>

> 🎤 *"I would like to draw your attention to product sets. Certain products are sold as a set under a single product code, for example a repair kit containing three components. When one set is sold, the system deducts each component from stock automatically."*
> <sub>🇹🇭 ขอเรียนให้ท่านสังเกตเรื่องสินค้าชุดครับ สินค้าบางรายการขายเป็นชุดภายใต้รหัสเดียว เช่น ชุดซ่อมที่ประกอบด้วย 3 ชิ้นส่วน เมื่อขาย 1 ชุด ระบบจะตัดสต็อกแต่ละชิ้นส่วนให้โดยอัตโนมัติครับ</sub>

> 🎤 *"Where a set cannot be delivered, a dedicated report identifies precisely which component is unavailable."*
> <sub>🇹🇭 หากสินค้าชุดใดยังไม่สามารถส่งมอบได้ จะมีรายงานเฉพาะที่ระบุได้อย่างชัดเจนว่าชิ้นส่วนใดขาดอยู่ครับ</sub>

---

## 4 · Sales — green lane (1:00)
<sub>งานขาย — แถวสีเขียว</sub>

👆 **Point at:** QT → SO
<sub>ชี้: QT → SO</sub>

> 🎤 *"The sales process mirrors procurement. A quotation is issued to the customer, and upon the customer's acceptance it is confirmed as a sales order. The document number remains the same and no information needs to be re-entered."*
> <sub>🇹🇭 กระบวนการขายมีลักษณะเดียวกับงานจัดซื้อ เริ่มจากออกใบเสนอราคาให้ลูกค้า เมื่อลูกค้าตอบรับ จะยืนยันเป็นใบสั่งขาย โดยใช้เลขที่เอกสารเดิม และไม่ต้องบันทึกข้อมูลซ้ำครับ</sub>

👆 **Point at:** DO
<sub>ชี้: DO</sub>

> 🎤 *"The warehouse receives the order immediately, prepares the goods, and issues a delivery note referencing the sales order."*
> <sub>🇹🇭 คลังสินค้าได้รับคำสั่งทันที จัดเตรียมสินค้า และออกใบส่งสินค้าที่อ้างอิงเลขที่ใบสั่งขายครับ</sub>

👆 **Point at:** INV → RV
<sub>ชี้: INV → RV</sub>

> 🎤 *"The tax invoice is then issued based on the quantity delivered, with output VAT calculated automatically. Upon receipt of payment, whether by cash, bank transfer, or cheque, the invoice is settled."*
> <sub>🇹🇭 จากนั้นออกใบกำกับภาษีตามจำนวนที่ส่งมอบจริง โดยคำนวณภาษีขายให้อัตโนมัติ เมื่อได้รับชำระเงิน ไม่ว่าจะเป็นเงินสด เงินโอน หรือเช็ค ใบแจ้งหนี้จะถูกปิดยอดครับ</sub>

👆 **Point at:** the labels beneath the green lane
<sub>ชี้: ป้ายใต้แถวสีเขียว</sub>

> 🎤 *"Customer returns are supported through credit notes. For project sales, the customer may pay several deposits under the same order. On the final invoice, the system deducts all deposits automatically, which prevents any duplicate charge."*
> <sub>🇹🇭 รองรับการรับคืนสินค้าจากลูกค้าผ่านใบลดหนี้ สำหรับงานขายแบบโครงการ ลูกค้าสามารถชำระเงินมัดจำได้หลายครั้งภายใต้ใบสั่งขายเดียว ในใบแจ้งหนี้งวดสุดท้าย ระบบจะหักเงินมัดจำทั้งหมดให้อัตโนมัติ เพื่อป้องกันการเรียกเก็บซ้ำครับ</sub>

---

## 5 · Accounting and finance — purple panel (1:00)
<sub>บัญชีและการเงิน — กล่องสีม่วง</sub>

👆 **Point at:** the three purple arrows leading into the panel
<sub>ชี้: ลูกศรสีม่วง 3 เส้นที่ชี้เข้ากล่อง</sub>

> 🎤 *"All three operational areas feed into accounting. Supplier invoices, customer invoices, and payments are recorded in the accounts automatically. The role of the accounting team therefore shifts from data entry to review and control."*
> <sub>🇹🇭 งานทั้ง 3 ด้านส่งข้อมูลเข้าสู่ระบบบัญชี ใบแจ้งหนี้ผู้ขาย ใบแจ้งหนี้ลูกค้า และการรับจ่ายเงิน ถูกบันทึกบัญชีโดยอัตโนมัติ บทบาทของฝ่ายบัญชีจึงเปลี่ยนจากการบันทึกข้อมูล เป็นการตรวจสอบและควบคุมครับ</sub>

👆 **Point at:** Chart of Accounts & Journals
<sub>ชี้: ผังบัญชีและสมุดรายวัน</sub>

> 🎤 *"The system is configured with a standard Thai chart of accounts and journals."*
> <sub>🇹🇭 ระบบตั้งค่าผังบัญชีและสมุดรายวันตามมาตรฐานไทยไว้เรียบร้อยแล้วครับ</sub>

👆 **Point at:** Bank Reconciliation
<sub>ชี้: กระทบยอดธนาคาร</sub>

> 🎤 *"For bank reconciliation, the bank statement is compared with the recorded payments on screen, and the system proposes the matching entries."*
> <sub>🇹🇭 การกระทบยอดธนาคารทำบนหน้าจอ โดยเปรียบเทียบรายการเดินบัญชีธนาคารกับการรับจ่ายที่บันทึกไว้ และระบบจะเสนอรายการที่ตรงกันให้ครับ</sub>

👆 **Point at:** Multi-Currency
<sub>ชี้: หลายสกุลเงิน</sub>

> 🎤 *"For transactions in foreign currencies, the system converts the amounts into Thai baht and records the resulting exchange gains or losses."*
> <sub>🇹🇭 สำหรับธุรกรรมสกุลเงินต่างประเทศ ระบบแปลงมูลค่าเป็นเงินบาท และบันทึกกำไรหรือขาดทุนจากอัตราแลกเปลี่ยนให้ครับ</sub>

👆 **Point at:** Financial Statements
<sub>ชี้: กล่องงบการเงิน</sub>

> 🎤 *"The resulting financial statements, namely the profit and loss statement, balance sheet, trial balance, general ledger, and Thai tax reports, are available at any time, not only at month end."*
> <sub>🇹🇭 งบการเงินที่ได้ ได้แก่ งบกำไรขาดทุน งบดุล งบทดลอง บัญชีแยกประเภท และรายงานภาษีไทย สามารถเรียกดูได้ตลอดเวลา ไม่จำเป็นต้องรอสิ้นเดือนครับ</sub>

---

## 6 · Reports and document attachments — bottom bar (0:30)
<sub>รายงานและการแนบเอกสาร — แถบล่าง</sub>

👆 **Point at:** the report labels
<sub>ชี้: ป้ายรายงาน</sub>

> 🎤 *"For operational follow-up, reports are available for outstanding purchase orders, outstanding deliveries to customers, purchase and sales analysis, and stock movements."*
> <sub>🇹🇭 สำหรับการติดตามงาน มีรายงานใบสั่งซื้อค้างรับ รายการค้างส่งลูกค้า การวิเคราะห์การซื้อและการขาย และความเคลื่อนไหวของสินค้าครับ</sub>

👆 **Point at:** the document icons with paperclips
<sub>ชี้: ไอคอนเอกสารที่มีคลิปหนีบ</sub>

> 🎤 *"Supporting documents, such as a supplier quotation or photographs of damaged goods, may be attached to any requisition, order, or invoice. The evidence is therefore kept together with the related transaction."*
> <sub>🇹🇭 เอกสารประกอบ เช่น ใบเสนอราคาของผู้ขาย หรือภาพถ่ายสินค้าชำรุด สามารถแนบไว้กับใบขอซื้อ ใบสั่ง หรือใบแจ้งหนี้ได้ทุกฉบับ หลักฐานจึงจัดเก็บไว้ร่วมกับรายการที่เกี่ยวข้องครับ</sub>

---

## 7 · Summary and transition to the demonstration (0:45)
<sub>สรุปและเข้าสู่การสาธิต</sub>

👆 **Point at:** the footer labels, one at a time
<sub>ชี้: ป้ายบรรทัดล่างสุด ทีละอัน</sub>

> 🎤 *"To summarise, I would like to highlight four key features of this solution."*
> <sub>🇹🇭 โดยสรุป ขออนุญาตเน้นจุดเด่นสำคัญ 4 ประการของระบบนี้ครับ</sub>

> 🎤 *"First, purchase requisitions may be raised without specifying a supplier. Second, multiple deposits are supported for both purchases and sales. Third, product sets are tracked down to each individual component. Fourth, transactions in foreign currencies are fully supported, including exchange gains and losses."*
> <sub>🇹🇭 ประการแรก สามารถออกใบขอซื้อโดยยังไม่ต้องระบุผู้ขาย · ประการที่สอง รองรับเงินมัดจำหลายครั้งทั้งด้านการซื้อและการขาย · ประการที่สาม สินค้าชุดติดตามได้ถึงระดับชิ้นส่วน · ประการที่สี่ รองรับธุรกรรมสกุลเงินต่างประเทศอย่างครบถ้วน รวมถึงกำไรขาดทุนจากอัตราแลกเปลี่ยนครับ</sub>

### Transition to the live demonstration
<sub>ส่งต่อไปยังการสาธิตระบบจริง</sub>

> 🎤 *"That concludes the overview. With your permission, I will now move from the slide to the live system, so that you can see these steps in practice."*
> <sub>🇹🇭 ภาพรวมก็มีเพียงเท่านี้ครับ หากท่านอนุญาต ผมขอเปลี่ยนจากสไลด์ไปยังระบบจริง เพื่อให้ทุกท่านเห็นขั้นตอนเหล่านี้ในการใช้งานจริงครับ</sub>

> 🎤 *"To make it easy to follow, I will use a single business scenario with sample data. We will play the role of a company that sells conference tables and air-conditioner repair kits. We will purchase materials, assemble the tables, sell them to a customer, and finally review the results in the financial reports."*
> <sub>🇹🇭 เพื่อให้ติดตามได้ง่าย ผมจะใช้สถานการณ์ทางธุรกิจเดียวพร้อมข้อมูลตัวอย่าง โดยสมมติเป็นบริษัทที่จำหน่ายโต๊ะประชุมและชุดซ่อมเครื่องปรับอากาศ เราจะจัดซื้อวัตถุดิบ ประกอบโต๊ะ ขายให้ลูกค้า และปิดท้ายด้วยการดูผลในรายงานทางการเงินครับ</sub>

> 🎤 *"The demonstration follows the same path as the slide: first products, then purchasing, manufacturing, sales, and finally accounting. If you would like me to pause or repeat any step, please do not hesitate to stop me."*
> <sub>🇹🇭 การสาธิตจะเดินตามลำดับเดียวกับสไลด์ คือ เริ่มจากสินค้า ต่อด้วยงานจัดซื้อ การผลิต งานขาย และปิดท้ายด้วยบัญชีครับ หากท่านต้องการให้หยุดหรือแสดงขั้นตอนใดซ้ำ ขอเชิญทักท้วงได้ตลอดเวลาครับ</sub>

➡️ **Switch to the Odoo tab** (or share the Odoo screen).
<sub>สลับไปแท็บ Odoo (หรือแชร์หน้าจอ Odoo)</sub>

> 🎤 *"Can everyone see the screen clearly? … Thank you. Let us begin with the product information."*
> <sub>🇹🇭 ทุกท่านมองเห็นหน้าจอชัดเจนไหมครับ … ขอบคุณครับ เรามาเริ่มจากข้อมูลสินค้ากันครับ</sub>

➡️ Continue with `Demo_Live_Flow_EN_TH.md` at **Part 1 · Products**. (The scenario line at the top of that file has already been said here; skip it.)
<sub>ต่อด้วยไฟล์สาธิตที่ภาค 1 · สินค้า (ประโยคเล่าสถานการณ์ต้นไฟล์สาธิตพูดไปแล้วที่นี่ ให้ข้ามได้)</sub>

---

## Questions the customer may raise during the overview
<sub>คำถามที่ลูกค้าอาจถามระหว่างการนำเสนอภาพรวม</sub>

| Question<br><sub>คำถาม</sub> | Suggested response<br><sub>คำตอบที่แนะนำ</sub> |
|---|---|
| *"Is the supplier invoice created automatically?"*<br><sub>ใบแจ้งหนี้ผู้ขายสร้างอัตโนมัติหรือไม่</sub> | *"It is created from the purchase order with a single action, based on the quantity actually received. I will demonstrate this shortly."*<br><sub>สร้างจากใบสั่งซื้อได้ในขั้นตอนเดียว โดยอ้างอิงจำนวนที่รับจริง ผมจะสาธิตให้ชมในลำดับถัดไปครับ</sub> |
| *"Are deposits handled in the same way for purchases?"*<br><sub>เงินมัดจำด้านการซื้อจัดการเหมือนด้านการขายหรือไม่</sub> | *"There is a small difference. For purchases, the supplier invoice is divided into instalments. For sales, deposits are deducted on the final invoice."*<br><sub>มีความแตกต่างเล็กน้อยครับ ด้านการซื้อจะแบ่งใบแจ้งหนี้เป็นงวด ด้านการขายจะหักเงินมัดจำในใบแจ้งหนี้งวดสุดท้าย</sub> |
| *"Is the inventory value recorded in the accounts immediately?"*<br><sub>มูลค่าสินค้าคงคลังบันทึกบัญชีทันทีหรือไม่</sub> | *"In the current configuration, entries are recorded when invoices are confirmed. Real-time inventory accounting can be enabled if required."*<br><sub>ในการตั้งค่าปัจจุบัน บันทึกบัญชีเมื่อยืนยันใบแจ้งหนี้ หากต้องการบันทึกทันทีที่สินค้าเคลื่อนไหว สามารถเปิดใช้งานเพิ่มเติมได้ครับ</sub> |
| *"Which currencies are supported?"*<br><sub>รองรับสกุลเงินใดบ้าง</sub> | *"Any currency may be activated as required. For today's demonstration, Thai baht and US dollars are enabled."*<br><sub>สามารถเปิดใช้งานได้ทุกสกุลตามความต้องการ สำหรับการสาธิตวันนี้เปิดใช้เงินบาทและดอลลาร์สหรัฐครับ</sub> |
| *"May our staff use the system in English?"*<br><sub>พนักงานใช้ระบบเป็นภาษาอังกฤษได้หรือไม่</sub> | *"Certainly. Each user may select their preferred language. Certain Thai tax features are presented in Thai."*<br><sub>ได้แน่นอนครับ ผู้ใช้แต่ละท่านเลือกภาษาได้เอง ฟีเจอร์ด้านภาษีของไทยบางส่วนจะแสดงเป็นภาษาไทยครับ</sub> |
