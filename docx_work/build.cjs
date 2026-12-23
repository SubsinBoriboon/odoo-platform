const { Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell,
  WidthType, ShadingType, AlignmentType, BorderStyle } = require("docx");

const PAGE_W = 12240, PAGE_H = 15840; // US Letter

// ---------- helpers ----------
function h1(text) {
  return new Paragraph({ text, heading: HeadingLevel.HEADING_1, spacing: { before: 300, after: 150 } });
}
function h2(text) {
  return new Paragraph({ text, heading: HeadingLevel.HEADING_2, spacing: { before: 250, after: 120 } });
}
function body(text, opts = {}) {
  return new Paragraph({
    children: [new TextRun({ text, ...opts })],
    spacing: { after: 120 },
  });
}
function bullet(text) {
  return new Paragraph({
    text,
    bullet: { level: 0 },
    spacing: { after: 60 },
  });
}

const GREEN = "1E7B34";
const RED = "C0392B";
const AMBER = "B7791F";
const HEADER_FILL = "2F5496";
const ALT_FILL = "F2F2F2";

function statusRun(status) {
  let color = "000000", label = status;
  if (status.startsWith("STANDARD")) { color = GREEN; }
  else if (status.startsWith("CUSTOM")) { color = RED; }
  else if (status.startsWith("PARTIAL")) { color = AMBER; }
  return new TextRun({ text: label, bold: true, color });
}

function cell(text, { width, fill, header = false, statusTag = null } = {}) {
  const children = [];
  if (statusTag) {
    children.push(new Paragraph({ children: [statusRun(statusTag)] }));
    if (text) children.push(new Paragraph({ children: [new TextRun({ text, size: 18 })] }));
  } else {
    children.push(new Paragraph({
      children: [new TextRun({ text, bold: header, color: header ? "FFFFFF" : "000000", size: header ? 20 : 20 })],
    }));
  }
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    shading: fill ? { type: ShadingType.CLEAR, color: "auto", fill } : undefined,
    children,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
  });
}

// widths for a 4-column table across ~10200 DXA usable width
const COLW = [1600, 4200, 1900, 2500];
const TABLE_W = COLW.reduce((a, b) => a + b, 0);

function headerRow() {
  return new TableRow({
    tableHeader: true,
    children: [
      cell("หมวด", { width: COLW[0], fill: HEADER_FILL, header: true }),
      cell("รายการ", { width: COLW[1], fill: HEADER_FILL, header: true }),
      cell("สถานะ", { width: COLW[2], fill: HEADER_FILL, header: true }),
      cell("หมายเหตุ", { width: COLW[3], fill: HEADER_FILL, header: true }),
    ],
  });
}

function dataRow([category, item, status, note], idx) {
  const fill = idx % 2 === 1 ? ALT_FILL : undefined;
  let tag = "STANDARD";
  if (status.indexOf("Custom") === 0 || status.indexOf("🔴") >= 0) tag = "CUSTOM";
  else if (status.indexOf("🟡") >= 0) tag = "PARTIAL";
  return new TableRow({
    children: [
      cell(category, { width: COLW[0], fill }),
      cell(item, { width: COLW[1], fill }),
      cell(status.replace(/^[🟢🔴🟡]\s*/, ""), { width: COLW[2], fill, statusTag: tag }),
      cell(note, { width: COLW[3], fill }),
    ],
  });
}

// ---------- data ----------
const standardRows = [
  ["AR/AP", "Invoice, Credit Note, รับ/จ่ายชำระ (หลายช่องทาง/บางส่วน), ปิดหนี้", "🟢 Standard", "Core function"],
  ["AR/AP", "Purchase Requisition (PR) ไม่ต้องมีผู้ขายก่อน", "🟢 Standard", "module purchase_requisition"],
  ["AR/AP", "แนบเอกสารเพิ่มเติมในเอกสารได้", "🟢 Standard", "Chatter/Attachment core"],
  ["AR/AP", "แปลงค่าเงินตราต่างประเทศตอนปิดหนี้", "🟢 Standard", "Exchange gain/loss คำนวณอัตโนมัติ"],
  ["AR/AP", "อ้างอิงเอกสารมัดจำ >1 ใบ ฝั่งขาย", "🟢 Standard", "Down payment invoice หลายใบ/SO ได้อยู่แล้ว"],
  ["บัญชีกลาง", "Journal Entries, ผังบัญชี, สมุดรายวัน, ภาษี, สกุลเงิน", "🟢 Standard", "Core"],
  ["บัญชีกลาง", "Fixed Asset + ค่าเสื่อมราคาอัตโนมัติ", "🟢 Standard", "OCA account_asset_management"],
  ["บัญชีกลาง", "วงเงินสินเชื่อ / Credit Limit", "🟢 Standard", "OCA account_financial_risk"],
  ["บัญชีกลาง", "กระทบยอดธนาคาร", "🟢 Standard", "Community พื้นฐาน + OCA account_reconcile_oca, account_statement_import"],
  ["บัญชีกลาง", "Audit & Approval Workflow (อนุมัติ JV/Payment)", "🟢 Standard", "OCA base_tier_validation"],
  ["บัญชีกลาง", "ยกยอดบัญชีข้ามปี", "🟢 Standard", "Odoo ใช้ Continuous Accounting ยกยอดอัตโนมัติ"],
  ["บัญชีกลาง", "รายการรอตัดบัญชี (Deferred), Audit Trail", "🟢 Standard", "OCA account_cutoff_*, auditlog"],
  ["รายงานการเงิน", "งบดุล, งบกำไรขาดทุน, งบทดลอง, GL, สมุดคู่ค้า, Aging", "🟢 Standard", "OCA account_financial_report"],
  ["Multi-Entity", "Multi-company security, COA/ภาษี/เลขเอกสารรายบริษัท, Inter-Company Workflow", "🟢 Standard", "Core + OCA inter-company"],
  ["สินค้าคงคลัง", "คลังสินค้า, รับ-จ่าย, ประเมินมูลค่าถัวเฉลี่ย, สินค้าชุด (Kit)", "🟢 Standard", "Core Inventory + Kit BoM"],
  ["สินค้าคงคลัง", "รายงานซื้อ/ขาย/สต๊อกเคลื่อนไหว/ค้างรับ-ค้างส่ง", "🟢 Standard", "Core Reports"],
];

const customRows = [
  ["AP", "3-Way Matching (PO→รับของ→Invoice) + จัดการ Discrepancy", "🔴 Custom", "ไม่มี exception/control report สำเร็จรูป"],
  ["AP", "Vendor Deposit ฝั่งจัดซื้อ (มัดจำหลายใบ)", "🔴 Custom", "ไม่มี native/OCA รองรับ ต้องพัฒนาใหม่"],
  ["บัญชีกลาง", "เชื่อมต่อ E-Tax Invoice", "🔴 Custom", "Local requirement ไทย ไม่มีทั้ง Community/OCA"],
  ["ตรวจสอบภายใน", "ติดตามใบแจ้งหนี้มีปัญหา + วิเคราะห์เครดิตลูกค้า", "🔴 Custom", "ไม่มี module สำเร็จรูป"],
  ["ตรวจสอบภายใน", "Flow จัดการสินทรัพย์เฉพาะองค์กร", "🔴 Custom", "ระบุในเอกสารเองว่าต้อง customize"],
  ["รายงานการเงิน", "งบกระแสเงินสด (Cash Flow Statement)", "🔴 Custom", "ยังไม่มี module ครอบคลุมสมบูรณ์"],
  ["รายงานการเงิน", "รายงานภาษีไทยเฉพาะ (WHT Cert / ภ.พ.30)", "🔴 Custom", "Enterprise l10n_th เท่านั้น ควรเช็คเวอร์ชันล่าสุด"],
  ["ตั้งค่าระบบ", "แยกเลขที่เอกสาร Odoo vs K-Connect", "🔴 Custom", "Requirement เฉพาะ ระบุในเอกสารเอง"],
  ["Multi-Entity", "ผูกไฟล์สแกนกับ PO/Invoice โดยตรง (ปริมาณมาก)", "🔴 Custom", "OCA dms คนละสถาปัตยกรรม ต้องพัฒนาการผูกเพิ่ม"],
  ["สินค้าคงคลัง", "รายงานค้างจองสินค้าชุด (drill-down) + ปรับ flow คลังเชื่อมบัญชี", "🔴 Custom", "Kit BoM standard แต่รายงาน/flow เฉพาะต้องพัฒนา"],
  ["เอกสาร", "Report Template เอกสารพิมพ์ (ใบเบิก/ใบส่งสินค้า/ใบกำกับภาษี)", "🟡 Custom เล็กน้อย", "Cosmetic — ทุกโปรเจกต์ต้องปรับฟอร์มให้ตรงของจริง"],
];

const effortRows = [
  ["1", "E-Tax Invoice", "สูง (ต่อ API ภายนอก)"],
  ["2", "3-Way Matching + Discrepancy Control", "กลาง-สูง"],
  ["3", "Vendor Deposit ฝั่งจัดซื้อ (มัดจำหลายใบ)", "กลาง"],
  ["4", "Cash Flow Statement", "กลาง"],
  ["5", "รายงานภาษีไทยเฉพาะ (WHT Cert / ภ.พ.30)", "กลาง-สูง"],
  ["6", "แยกเลขที่เอกสาร Odoo vs K-Connect", "ต่ำ-กลาง"],
  ["7", "ผูกไฟล์สแกนกับ PO/Invoice โดยตรง", "กลาง"],
  ["8", "ติดตามใบแจ้งหนี้มีปัญหา + วิเคราะห์เครดิต", "กลาง"],
  ["9", "Flow สินทรัพย์เฉพาะองค์กร", "ต่ำ-กลาง"],
  ["10", "รายงานค้างจองสินค้าชุด + ปรับ flow คลังเชื่อมบัญชี", "กลาง"],
  ["11", "ปรับ Report Template เอกสารพิมพ์", "ต่ำ (แต่มีทุกโปรเจกต์)"],
];

function buildMainTable(rows) {
  return new Table({
    width: { size: TABLE_W, type: WidthType.DXA },
    columnWidths: COLW,
    rows: [headerRow(), ...rows.map((r, i) => dataRow(r, i))],
  });
}

function buildEffortTable(rows) {
  const w = [900, 5700, 3600];
  const header = new TableRow({
    tableHeader: true,
    children: [
      cell("#", { width: w[0], fill: HEADER_FILL, header: true }),
      cell("รายการ Custom", { width: w[1], fill: HEADER_FILL, header: true }),
      cell("Effort โดยประมาณ", { width: w[2], fill: HEADER_FILL, header: true }),
    ],
  });
  const body = rows.map((r, i) => new TableRow({
    children: [
      cell(r[0], { width: w[0], fill: i % 2 === 1 ? ALT_FILL : undefined }),
      cell(r[1], { width: w[1], fill: i % 2 === 1 ? ALT_FILL : undefined }),
      cell(r[2], { width: w[2], fill: i % 2 === 1 ? ALT_FILL : undefined }),
    ],
  }));
  return new Table({
    width: { size: w.reduce((a, b) => a + b, 0), type: WidthType.DXA },
    columnWidths: w,
    rows: [header, ...body],
  });
}

const doc = new Document({
  sections: [
    {
      properties: { page: { size: { width: PAGE_W, height: PAGE_H }, margin: { top: 1000, bottom: 1000, left: 1000, right: 1000 } } },
      children: [
        new Paragraph({
          children: [new TextRun({ text: "สรุปการวิเคราะห์ระบบ Odoo", bold: true, size: 40, color: HEADER_FILL })],
          alignment: AlignmentType.CENTER,
          spacing: { after: 80 },
        }),
        new Paragraph({
          children: [new TextRun({ text: "Standard (Community + OCA) vs จุดที่ต้อง Customize", size: 26, color: "555555" })],
          alignment: AlignmentType.CENTER,
          spacing: { after: 60 },
        }),
        new Paragraph({
          children: [new TextRun({ text: "รวมจาก: Requirement ระบบบัญชี Multi-Entity + PDF Flow ซื้อ-ขาย-สต๊อก", italics: true, size: 20, color: "777777" })],
          alignment: AlignmentType.CENTER,
          spacing: { after: 300 },
          border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "CCCCCC", space: 10 } },
        }),

        h1("1. ภาพรวม"),
        body("เอกสารนี้สรุปผลการวิเคราะห์ความต้องการของลูกค้าเทียบกับความสามารถมาตรฐานของ Odoo (Community Edition) ร่วมกับโมดูลเสริมจาก OCA (Odoo Community Association) โดยแบ่งเป็น 2 กลุ่มหลัก:"),
        bullet("Standard — ใช้งานได้ด้วย Odoo Community + OCA module โดยไม่ต้องพัฒนาเพิ่ม (ใช้การ config/ติดตั้ง module)"),
        bullet("Custom — ไม่มีทั้งใน Community และ OCA ต้องพัฒนาเพิ่มเติมเฉพาะโครงการ"),

        h1("2. รายการที่เป็น Standard (Community + OCA)"),
        buildMainTable(standardRows),

        new Paragraph({ children: [new TextRun({ text: "" })], spacing: { after: 200 } }),

        h1("3. รายการที่ต้อง Customize"),
        buildMainTable(customRows),

        h1("4. สรุประดับ Effort ของงาน Custom"),
        buildEffortTable(effortRows),

        h1("5. บทสรุป"),
        body("โครงสร้างหลักของระบบ — บริหารลูกหนี้/เจ้าหนี้ (AR/AP), บัญชีแยกประเภทหลัก, รายงานการเงินหลัก, โครงสร้าง Multi-Company และการบริหารสินค้าคงคลัง — เป็นฟังก์ชันมาตรฐานของ Odoo Community ร่วมกับโมดูลจาก OCA เกือบทั้งหมด ไม่จำเป็นต้องพัฒนาเพิ่ม"),
        body("ส่วนที่ต้อง Customize ส่วนใหญ่เป็น local requirement เฉพาะของประเทศไทย (ระบบภาษี, E-Tax Invoice) และ business flow เฉพาะขององค์กร (ระบบมัดจำฝั่งจัดซื้อ, การแยกเลขที่เอกสาร, การตรวจสอบ 3 ทาง, การผูกเอกสารแนบ) ซึ่งเป็นเรื่องปกติที่พบได้ในโครงการ implement ERP ในประเทศไทยทุกโครงการ"),
      ],
    },
  ],
});

Packer.toBuffer(doc).then((buf) => {
  require("fs").writeFileSync("/Users/guide/Desktop/odoo/docx_work/odoo_gap_analysis.docx", buf);
  console.log("done");
});
