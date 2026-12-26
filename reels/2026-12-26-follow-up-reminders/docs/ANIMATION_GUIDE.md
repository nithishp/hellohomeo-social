# Animation guide
- Canvas 1080×1920 at 30 fps. comp/index.html exposes a deterministic `window.seek(t)`; comp/render.js renders the transparent overlay (serve comp/ on :8765, `node render.js range ../out/frames 0 30 30`); tools/compose.sh composites it over ink and the two Higgsfield clips; tools/mix.py builds the audio.
- Tokens: --ink #070C1F, --jade #10B880, --jd #06805A, --jod #5FD6AC, --tint #E8F8F1, --txt #0B1220; WhatsApp neutrals #075E54/#ECE5DD/#D9FDD3; Pending amber #B45309.
- Easing: quint-out glides (0.5 s), back-out 1.4 pops (0.25–0.3 s), cubic-in exits (0.22–0.25 s). Typing 11 cps (time field), 55 cps (reason).
- Components: Schedule Follow-up modal (date/time/reason/buttons), TimePicker popover, toast, reminder chips, WhatsApp chat (header, day pills, in/out bubbles, bottom-anchored feed), appointment cards, CTA stack.
- Cut grid on the music's beats (docs/beats.md): 2.315, 6.925, 10.975, 14.435, 19.045, 21.355, 23.665.
- Safe zones: headlines from y=250; cards 560–1440; captions from y=1460, nothing essential below 1580; side margins 72 px.
- Gotchas: opacity-0 elements still paint in transparent screenshots, so S() sets visibility hidden; the CTA is display:none after 29.65 s; the loop tail (29.55–30) re-enters the hook dialog at its frame-0 state.
