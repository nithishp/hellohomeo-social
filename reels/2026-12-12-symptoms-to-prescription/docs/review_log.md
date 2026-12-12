# Review log
## Round 1 (stills every ~1.4 s from the first full render)
Scores: hook 8, readability at 360 px 8, product clarity 9, motion 8, composition 8, depth 7, sound sync 8, polish 8.
Gates: claims ✔ (sources.md); PII ✔ (no patient on screen; captures pseudonymised, cached ones contain none); garbled UI ✔ (all UI is live HTML); safe zones ✔ after the fix below.
Top problems: (1) the analysis and consultation cards first ran to y≈1500–1560, into the caption band; (2) the CTA stack still painted over the loop card at 29.95 s although its opacity was 0; (3) depth flat on payoff cards, and the first tick landed at frame 4.
Fixes: tighter card rows (cards now end ≤1435); visibility hidden + CTA display:none after 29.65; 7 px/s card drift against 3 px/s headlines; first tick at 0.04 s.
## Round 2 (full render; frames at 0, 0.1, 9, 14, 29.95 at 360 px, and the loop pair)
Scores: hook 8, readability 8, product clarity 9, motion 8, composition 8, depth 8, sound sync 8, polish 8.
Mix −14.5 LUFS integrated, true peak −1.4 dBTP after AAC, music ducked under the VO. Last frame matches frame 0 (same card, 1/3 ticked, empty bars, same headline). Shipped.
