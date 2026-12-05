# Sources for every on-screen claim (nithishp/hellohomeo)
| on-screen | source |
|---|---|
| Your whole clinic day. One app. | documents/MARKETING_SUMMARY.md: "a single, end-to-end platform - covering every workflow from patient booking to pharmacy dispensing, lab testing, billing…" |
| Consultation, 8 sections (Patient Info … Prescription), "n/8 sections" | live doctor consultation page, captured 2026-12-05 (layout reference only; the capture was deleted unsaved because it showed an address) |
| My appointments, All/Pending/In progress/Completed, Start, Follow-up/Chronic tags | live capture footage-cache/2026-12-05/doctor-appointments.png; MARKETING_SUMMARY §1 (status tracking: pending, confirmed, in-progress, completed) |
| Repertory Search, "anxiety about health", Results (3), MIND - ANXIETY - health; about, See also…, Repertory Sheet | live search, captured 2026-12-05: footage-cache/2026-12-05/repertory-results-anxiety-health.png; MARKETING_SUMMARY §2 ("look up symptoms and remedies without leaving the consultation screen") |
| Prescription to the pharmacy queue → Dispensed | MARKETING_SUMMARY §5 "Prescription-driven dispensing - pharmacist sees exactly what to dispense per consultation" |
| Invoice from the completed visit, Paid · UPI | MARKETING_SUMMARY §7 "Auto-generated invoices from completed appointments"; "Multiple payment methods: Cash, Card, UPI…" |
| Follow-up → Scheduled; toast "Follow-up scheduled - patient notified 🎉" | app/c/[clinicSlug]/doctor/consultation/[id]/page.jsx (Schedule Follow-up button; toast text, line 1718) |
| Today's consultations / Completed today / Awaiting you / Patients tiles | live capture footage-cache/2026-12-05/doctor-dashboard.png (labels); the values (12, 9→12, 3→0, 31) are demo values |
| 30-day free trial. Full access to all features. | app/page.js FAQ: "Every new clinic gets a 30-day free trial with full access to all features." |
Patient names on screen are pseudonyms (Asha Rao, Vikram Iyer, Meera Nair). ₹450, the times and dates are illustrative demo values, not statistics.
