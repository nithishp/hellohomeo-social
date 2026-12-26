# Sources for every on-screen claim
| Claim / element | Source |
|---|---|
| "Schedule Follow-up" dialog: "Book the next visit for … They will get a confirmation and reminders automatically.", Date / Time / "Reason / notes (optional)", Cancel / Schedule Follow-up | app/c/[clinicSlug]/doctor/consultation/[id]/page.jsx (modal); live capture 2026-12-26 |
| TimePicker popover (HOUR / MIN / AM/PM, 5-minute steps, Done) | components/ui/TimePicker.jsx; live capture 2026-12-26 |
| Toast "Follow-up scheduled - patient notified 🎉" | page.jsx handleScheduleFollowUp; live capture (follow-up POST stubbed, nothing booked) |
| WhatsApp reminders 24 h and 1 h before | app/features/page.jsx ("appointment reminders (24h & 1h)"); dispatcher runs every 5 min since commit 1cbb697 (2026-12-11) |
| 24 h reminder text (title, "Hi …, this is a reminder that you have an appointment tomorrow.", Date, Time, "Reply "status" for details or "reschedule" to change the time.") | lib/whatsapp/templates.js appointmentReminder24h (Doctor/Mode lines and arrival tips left out for space) |
| 1 h reminder text ("⏰ Appointment in 1 Hour … 📍 Please make your way to the clinic.") | templates.js appointmentReminder1h |
| Reschedule over WhatsApp: askDate "📅 Please enter your preferred new date in DD/MM/YYYY format.", "✅ Appointment Rescheduled! … Our team will review the change and confirm shortly." | app/page.js FAQ ("check appointment status, cancel, or reschedule"); templates.js askDate, rescheduleSuccess (appointment-picker step skipped for time) |
| "My appointments", "Every consultation assigned to you.", Follow-up tag, Pending | live capture doctor-appointments.png (2026-12-26) |
| 30-day free trial, full access to all features | app/page.js FAQ "Is there a free trial?" |
| "No register. No reminder calls. Home on time." | narrative line (no number or guarantee); not a product claim |
Patient names are pseudonyms (Meera Nair, Rohan Menon) from the capture's pseudonymisation; no real patient data. The clinic phone number in the templates is not shown.
