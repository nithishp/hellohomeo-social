# Animation guide
- Canvas 1080×1920 at 30 fps. comp/index.html has a deterministic `window.seek(t)`; the overlay renders transparent (comp/render.js) and ffmpeg composites it over ink plus the Higgsfield clips (tools/compose.sh).
- Tokens: --ink #070C1F, --jade #10B880, --jd #06805A, --jod #5FD6AC, --tint #E8F8F1, --txt #0B1220, amber #B45309.
- Easing: quint-out for glides (0.5 s), back-out 1.4 for pops (0.3 s), cubic-in for exits (0.2–0.3 s). Counters step on ticks.
- Durations: entrances 0.5 s, staggers 0.1–0.15 s, exits 0.2–0.25 s before each cut.
- Components: Consultation section rail (#cs, shared by the hook and the loop tail as a match), My appointments list, Repertory Search card, Pharmacy/Bill/Follow-up rows with the real toast, dashboard stat tiles, CTA stack.
- Safe zones: nothing essential above y=250 or below y=1580. Headlines sit at y=250, cards between 560 and 1400, captions at y=1450, side margins 72 px.
