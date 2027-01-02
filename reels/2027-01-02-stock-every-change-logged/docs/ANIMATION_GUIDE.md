# Animation guide
- Canvas 1080×1920 at 30 fps. comp/index.html exposes a deterministic `window.seek(t)`; comp/render.js renders the transparent overlay (serve comp/ on :8765, `node render.js range ../out/frames 0 30 30`); tools/compose.sh composites it over ink and the two Higgsfield clips; tools/mix.py builds the audio.
- Tokens: --ink #070C1F, --jade #10B880, --jd #06805A, --jod #5FD6AC, --tint #E8F8F1, --txt #0B1220, --muted #6A7385; app status colours: orange #F97316/#C2410C, red #DC2626, blue pill #1D4ED8.
- Easing: quint-out glides (0.45–0.5 s), back-out 1.4 pops (0.3 s), cubic-in exits (0.2–0.25 s). Stock counter rolls over 0.4 s after each dispense chip.
- Components: Transaction Logs card (header, filter chips, rows: time, item + type pill, reason, by, qty, before → after), item Stock Levels card (badge, 4 level tiles, bar with Min/Reorder markers, "Below minimum"), Low Stock Alert card, Inventory Reports Low Stock tab (3 tiles, Low Stock Items row with Contact), Inventory Dashboard 6 tiles, CTA stack.
- Cut grid on the music's beats (docs/beats.md): 2.315, 6.935, 12.705, 17.325, 21.365, 23.085, 24.825.
- Safe zones: headlines from y=250; cards 560–1440; captions from y=1460, nothing essential below 1580; side margins 72 px.
- Gotchas: S() sets visibility hidden at opacity 0 (transparent screenshots); P2 rows grow with max-height 205 px (smaller clips the "by" line); CTA display:none after 29.65 s; loop tail 29.55–30 re-enters the hook log card.
