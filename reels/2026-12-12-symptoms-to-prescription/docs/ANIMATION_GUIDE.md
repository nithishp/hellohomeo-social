# Animation guide
- Canvas 1080×1920 at 30 fps. comp/index.html exposes a deterministic `window.seek(t)`; comp/render.js renders the transparent overlay; tools/compose.sh composites it over ink and the two Higgsfield clips.
- Tokens: --ink #070C1F, --jade #10B880, --jd #06805A, --jod #5FD6AC, --tint #E8F8F1, --txt #0B1220, remedy bar blue #3B82F6, amber #B45309.
- Easing: quint-out for glides (0.5 s), back-out 1.4 for pops (0.3 s), cubic-in for exits (0.22–0.25 s). Bars fill over 1.2 s with 0.18 s stagger.
- Components: Repertory Sheet + Remedy Analysis card (#an, shared by the hook, payoff 2 and the loop tail), Repertory Search card, Prescription Items card, Consultation rail card, CTA stack.
- Safe zones: headlines from y=250; cards 528–1435; captions from y=1455; nothing essential below 1580; side margins 72 px.
- Gotcha: elements faded to opacity 0 can still paint in transparent screenshots; set visibility hidden (set()) and display:none the CTA after 29.65 s.
