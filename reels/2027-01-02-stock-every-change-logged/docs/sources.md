# Sources for every on-screen claim
| Claim / element | Source |
|---|---|
| "Transaction Logs" / "Full audit trail of all stock movements"; columns Date & Time, Item, Batch, Type, Qty Change, Before, After, Reason, Performed By; types Sale, Dispensed, Adjustment (+)/(−) | public/docs/inventory-transactions.webp; lib/docs/content/pharmacy/inventory.js ("every movement of every item, never edited, never deleted") |
| "Every stock change, logged." / "What moved. Why. Who did it." | inventory.js lead: "writes down every single change with a reason and a name against it" |
| Reasons "Received stock", "Damaged goods"; "Sold via invoice (…"; "Dispensed for prescription" | inventory.js (Adjust Stock reasons); inventory-transactions.webp; lib/actions/inventory.actions.js (dispense movement reason) |
| Stock comes down as you dispense | MARKETING_SUMMARY.md §5 (prescription-driven dispensing with inventory tracking); inventory.actions.js dispense deduction |
| Stock Levels panel (Minimum, Reorder, Current, Maximum, bar), orange badge at/below minimum, "Below minimum" | inventory.js (item page, Stock Levels; badge colours) |
| Low-stock alert raised automatically; "Low Stock Alert"; 'Item "Nux Vomica" has low stock. Current: 58, Minimum: 60' | inventory.js ("raised for you automatically the moment stock crosses the line"); supabase/migrations/003 (title), 080 (message format) |
| Low Stock report = reorder list with supplier phone; tiles Out of Stock / Low Stock / Reorder Needed; row "58 / 60 ml", "Contact:" | inventory.js Reports table; app/c/[clinicSlug]/admin/inventory/reports/page.jsx |
| Inventory Dashboard tiles (Total Items, Low Stock, Out of Stock, Expiring Soon, Expired Stock, Active Alerts) | inventory.js; public/docs/inventory-dashboard.webp |
| Item data: Nux Vomica 200C, SKU DS-729E-006, Dilutions, min 60, reorder 96, 78 ml; 52 items | live GET /api/inventory/items 2027-01-02 (seeded demo-clinic, doctor login); stock movements after 78 ml are illustrative |
| "30-day free trial", "Full access to all features." | app/page.js FAQ "Is there a free trial?" |
| Not claimed | Purchase orders / receiving and batch creation (documented as not working yet in inventory.js) |
