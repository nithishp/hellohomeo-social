# Style guide — 2026-W51 "Vita drafts. You approve." (Vita case-sheet auto-fill)
- Surfaces: ink #070C1F with the faint jade dot grid and ghost panel (parallax 6 px/s and 14 px/s); white UI cards, radius 32, green-tinted shadow + jade ring (design.md tokens).
- Accent: jade #10B880; deep jade #06805A / #0B7A56 for green text on white; #5FD6AC on dark. Amber (#B45309 text, amber-500 tints) only for Vita's pending review card, red only for Reject / excluded field, exactly as VitaChatSheet.jsx colours them.
- Type: Inter 800 88 px headlines (−2.5 px), kinetic lines Inter 800 104 px; Poppins 400–600 for UI (31–41 px); captions Poppins 500 42 px.
- Motion: cards glide up 120 px and snap (quint-out 0.5 s), 7 px/s card drift against 3 px/s headlines; chips, ticks and the untick pop (back-out 1.4); one 1.2% push-in (hook). No screenshot zooms, glitches, blob gradients, logo stings or fades from black.
- People and places: two Higgsfield documentary clips (Indian homeopathy clinic: doctor writing case files after closing; doctor closing the laptop and leaving in afternoon light). No app screens in generated video; nobody is presented as a user.
- UI: rebuilt live HTML from the app's own component source (VitaChatSheet.jsx review card, consultation rail labels and toast text). No patient name, phone, email or ID anywhere.
