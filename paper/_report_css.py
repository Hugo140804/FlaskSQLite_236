CSS = """
@page { size: A4; margin: 16mm 14mm 16mm 14mm; }
@page :first { margin: 0; }
* { box-sizing: border-box; }
body { font-family: "Segoe UI", Calibri, Arial, sans-serif; font-size: 10.5pt;
       color: #1f2937; line-height: 1.5; margin: 0; }
h1 { font-size: 20pt; color: #0F766E; margin: 0 0 6px; }
h2 { font-size: 14pt; color: #0F766E; border-bottom: 2px solid #0F766E;
     padding-bottom: 4px; margin: 0 0 10px; page-break-after: avoid; }
h3 { font-size: 11.5pt; color: #115E59; margin: 14px 0 6px; page-break-after: avoid; }
p, li { margin: 4px 0; }
code { font-family: Consolas, "Courier New", monospace; font-size: 9pt;
       background: #f1f5f9; padding: 1px 4px; border-radius: 3px; }
.section { page-break-before: always; }
.section:first-of-type { page-break-before: auto; }

/* ---------- cover ---------- */
.cover { height: 297mm; padding: 28mm 20mm; background: #fff; position: relative; }
.cover-band { position: absolute; inset: 0 0 auto 0; height: 14mm; background: #0F766E; }
.cover-band2 { position: absolute; inset: auto 0 0 0; height: 6mm; background: #0F766E; }
.cover h1 { font-size: 26pt; margin-bottom: 0; }
.cover .sub { color: #64748b; font-size: 11pt; margin-bottom: 22px; }
.cover .lines div { margin: 1px 0; }
.cover .badge { display: inline-block; background: #ccfbf1; color: #115E59;
                border-radius: 999px; padding: 3px 12px; font-size: 9pt;
                margin: 10px 6px 0 0; }
.cover .repo { font-size: 10pt; word-break: break-all; }
.idcard { border: 1px solid #d1d5db; border-radius: 8px; padding: 16px 20px;
          margin: 26px 0; background: #f8fafc; }
.idcard table { width: 100%; border-collapse: collapse; }
.idcard td { padding: 5px 6px; vertical-align: top; font-size: 10.5pt; }
.idcard td:first-child { width: 34%; color: #475569; }
.idcard td:last-child { font-weight: 600; }
.toc { margin-top: 18px; }
.toc li { margin: 3px 0; }

/* ---------- code ---------- */
.file { margin: 8px 0 14px; page-break-inside: avoid; border: 1px solid #e2e8f0;
        border-radius: 6px; overflow: hidden; }
.file .fname { background: #0F766E; color: #fff; font-family: Consolas, monospace;
               font-size: 9pt; padding: 5px 10px; }
pre.code { margin: 0; padding: 10px 12px; background: #f8fafc; font-family: Consolas,
           "Courier New", monospace; font-size: 7.9pt; line-height: 1.42;
           white-space: pre-wrap; word-break: break-word; }

/* ---------- figures ---------- */
figure { margin: 10px 0 16px; page-break-inside: avoid; text-align: center; }
figure img { border: 1px solid #cbd5e1; border-radius: 5px; }
figcaption { font-size: 8.8pt; color: #64748b; margin-top: 5px; }
.term { background: #0f172a; color: #e2e8f0; font-family: Consolas, monospace;
        font-size: 8.4pt; text-align: left; padding: 10px 12px; border-radius: 5px;
        white-space: pre-wrap; line-height: 1.45; }

/* ---------- placeholder ---------- */
.ph { border: 2px dashed #f59e0b; background: #fffbeb; border-radius: 6px;
      padding: 12px 14px; margin: 12px 0; page-break-inside: avoid; }
.ph-title { font-weight: 700; color: #b45309; font-size: 11pt; }
.ph-note { font-size: 9pt; color: #92400e; margin: 4px 0 6px; }
.ph-steps { font-size: 9pt; margin: 0 0 8px 16px; padding: 0; }
.ph-blank { border: 1px dashed #d97706; border-radius: 4px; height: 60px;
            display: flex; align-items: center; justify-content: center;
            color: #b45309; font-size: 9pt; background: #fffdf5; }

/* ---------- tables ---------- */
table.grid { width: 100%; border-collapse: collapse; font-size: 9.5pt; margin: 8px 0 14px; }
table.grid th { background: #0F766E; color: #fff; text-align: left; padding: 6px 8px; }
table.grid td { border-bottom: 1px solid #e5e7eb; padding: 5px 8px; }
table.grid code { font-size: 8.4pt; }
.note { background: #ecfdf5; border-left: 4px solid #10b981; padding: 9px 12px;
        font-size: 9.5pt; border-radius: 0 4px 4px 0; margin: 10px 0; }
.warn { background: #fef2f2; border-left: 4px solid #ef4444; padding: 9px 12px;
        font-size: 9.5pt; border-radius: 0 4px 4px 0; margin: 10px 0; }
.ok { color: #15803d; font-weight: 700; }
"""
