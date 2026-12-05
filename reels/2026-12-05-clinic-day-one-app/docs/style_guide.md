# Style guide — 2026-W49 "Your whole clinic day. One app." (the clinic day end-to-end)
- Surfaces: ink #070C1F with a faint jade dot grid (rgba(95,214,172,.10)) and a ghost panel (parallax 14 px/s over 6 px/s); white UI cards, radius 32, green-tinted shadow + 2px jade ring (design.md tokens).
- Accent: jade #10B880 (headline line 2, buttons, ticks); deep jade #06805A for green text on white; #5FD6AC jade on dark; amber #B45309 only for "Pending"/"Unpaid" states and blue #1D4ED8 for "In progress", as the app uses them.
- Type: Inter 800 at 88 px for headlines, tight (-2.5 px); kinetic lines Inter 800 at 104 px. Poppins 400–600 for UI text, 30–44 px inside cards; captions Poppins 500 at 40 px.
- Motion: cards glide up 120 px and snap (quint-out, 0.5 s); pills and the + button pop with a slight overshoot (back-out 1.4); state changes swap instantly on ticks; at most one slow push-in per shot (hook 1.2%). No screenshot zooms, glitches, blob gradients or fades from black.
- People and places: only the two Higgsfield documentary shots (Indian homeopathy clinic, warm daylight). No app screens in generated video. No generated person is presented as a user.
- UI on screen: rebuilt live HTML from today's captures. Patients are pseudonyms; the doctor is the demo "Doctor"; tile numbers are demo values.
