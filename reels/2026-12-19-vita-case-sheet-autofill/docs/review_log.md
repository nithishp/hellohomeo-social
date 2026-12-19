# Review log
## Round 0 (stills before the full render)
Problems: expanded review card and result card ran into the caption band (to y≈1480); ghost panel boxed the CTA logo; rail used acute section names for a chronic case. Fixed: tighter rows (cards end ≤1415), ghost hidden during CTA, chronic labels from page.jsx.
## Round 1 (first full render; frames every ~1.5 s at 360 px)
Scores: hook 8, readability at 360 px 7, product clarity 8, motion 8, composition 8, depth 8, sound sync 8, polish 8.
Gates: claims ✔ (sources.md); PII ✔ (no patient data anywhere; the one page view of the protected record was not captured or saved); garbled UI ✔ (all UI is live HTML); safe zones ✔.
Top problems: (1) UI text in cards too small at 360 px; (2) result headline "Your words, approved." was inaccurate (the words are Vita's draft); (3) true peak −1.0 dBTP after AAC, on the limit.
Fixes: UI type +8–10% (chips 34, rows 37, fields 41); headline → "Before you leave."; loudnorm TP −2.8.
## Round 2 (full render; frames at 0, 2, 5, 8.5, 12.5, 14, 16.9, 19.6, 22.3, 25.5, 29.95 and loop_check.mp4)
Scores: hook 8, readability 8, product clarity 9, motion 8, composition 8, depth 8, sound sync 8, polish 8.
Mix −14.5 LUFS integrated, −2.3 dBTP after AAC, music ducked under the VO. Last frame matches frame 0 (hook card, first chip, same headline). Shipped.
