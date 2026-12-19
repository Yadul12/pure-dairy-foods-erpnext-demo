# Pure Dairy Foods — ERPNext v16 Operations Showcase

Interactive read-only showcase of an end-to-end **ERPNext v16.64.0** (`Frappe v16.66.0`) implementation for **Frostline Ice Cream Private Limited (`FIC`)** — covering master data, 3 submitted Bills of Materials, opening stock reconciliation, packaging procurement with Delhi GST, mango ice cream manufacturing with batch/expiry traceability, distributor billing, and full General Ledger reconciliation.

**Live Showcase:** https://yadul12.github.io/pure-dairy-foods-erpnext-demo/

> **Note:** GitHub Pages hosts a static, read-only snapshot generated directly from the verified ERPNext audit export (`data/sanitized_erpnext_snapshot.json`) plus 13 UI screenshots. The full Frappe/ERPNext Python + MariaDB + Redis stack runs locally via [`frappe/frappe_docker`](https://github.com/frappe/frappe_docker).

## What You Can Explore
- **Overview & Flow:** KPI summary, 6-stage connected factory pipeline, closing inventory chart, and Mango 4L unit economics / GST chart.
- **BOM & Work Order Simulator:** Switch across Vanilla (`₹358`), Mango (`₹378`), and Chocolate (`₹370`) BOMs, scale batch size (`1–60` tubs), and inspect real-time stock sufficiency (`allow_negative_stock = 0`).
- **Stock & Batch Traceability:** Filterable Closing Stock Balance (`₹10,688.00`), 30-row chronological Stock Ledger, and batch lineage for `PULP-001` and `MNG-001` across all 6 `Serial and Batch Bundle` records.
- **GST, GL & Master Data:** Side-by-side Purchase (`₹531.00`) and Sales (`₹3,540.00`) invoices, net GST offset (`₹459.00`), balanced Trial Balance (`Dr ₹17,333.00 == Cr ₹17,333.00`), 11-item master (`0402`/`0405` HSN preserved), Delhi parties, and `Distributor` price list.
- **Evidence Gallery:** All 13 screenshots captured directly from the live `ERPNext v16.64.0` instance with a click-to-zoom lightbox.

## Verified Workflow Highlights (`17 Dec 2026`)
| Document | ID | Result |
|---|---|---|
| Opening Stock | `MAT-RECO-2026-00001` | 8 rows, Batch `PULP-001`, **`₹11,750.00`** |
| Packaging Purchase | `ACC-PINV-2026-00001` | 30 tubs + 30 lids + 9% CGST/SGST = **`₹531.00`** |
| Work Order | `MFG-WO-2026-00001` | `Completed` — 10 tubs `FG-MNG-4L` (`MAT-STE-2026-00001`, `MAT-STE-2026-00002`, Batch `MNG-001`) |
| Distributor Sale | `ACC-SINV-2026-00001` | 4 tubs × `₹750` + 9% CGST/SGST = **`₹3,540.00`** |
| Closing Stock | Stock Balance | Sugar `4 Kg`, Pulp `5 Kg`, Tubs `40`, Mango `6 Nos` (**`₹10,688.00`**) |
