# Sources for every on-screen claim
| Claim / element | Source |
|---|---|
| Vita can auto-fill the case sheet | app/page.js FAQ ("auto-fill the entire case sheet"); app/components/VitaAISection.jsx ("Case Sheet Auto-fill … Fills individual fields or the whole case sheet") |
| "Vita drafts. You approve." / nothing reaches the form until Apply | lib/docs/content/doctor/vita-ai.js ("it proposes rather than writes. Nothing reaches your form until you press Apply") |
| Drafts from the documented case | app/page.js FAQ ("grounded strictly in the patient's documented history"); vita-ai.js ("Vita is instructed to use only what is in the record") |
| Untick a field (Exclude this field) | vita-ai.js steps; VitaChatSheet.jsx toggleFieldSelection |
| "N fields ready to fill", "Review/Hide", "Currently empty", Reject/Apply, "N fields applied - click a field to review" | VitaChatSheet.jsx (pending review card and accepted badge) |
| "Filling consultation form…" | VitaChatSheet.jsx VITA_TOOL_LABELS.fill_consultation_form |
| Toast "Vita filled 3 fields - click any field below to review." | app/c/[clinicSlug]/doctor/consultation/[id]/page.jsx:4416 |
| Field labels (Chief Complaints, Modalities, Mental & Emotional State, Past History) | VitaChatSheet.jsx VITA_FIELD_LABELS (all valid for a Chronic first visit per vita-ai.js) |
| Chronic rail sections, "N/8 sections", Complete | consultation page.jsx (chronic section list); public/docs/doctor-consultation.webp |
| Example case text (anxiety, palpitations worse at night, desire for company, past grief) | app/components/VitaAISection.jsx — the site's own Vita example case. Illustrative, not a patient. |
| 30-day free trial, full access to all features | app/page.js FAQ ("30-day free trial with full access to all features") |
Note: UI is a rebuild of the real components (FALLBACK). Live capture was not used: every in-progress consultation in the demo clinic, including d45fa349…, belongs to the protected real patient, so Vita autofill could not be run without touching that record.
