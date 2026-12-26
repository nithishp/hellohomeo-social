# Review log
## Round 1 (16 overlay stills)
Problems: (1) captions overlapped the chat and appointment cards (cards ran to y≈1560); (2) the TimePicker popover hid the selected hour 11 and ran into the captions; (3) P1 toast sat on the dialog's buttons. Fixed: chat wall 700 px, appointments list 2 rows, picker moved up 90 px with 3 visible rows, toast at y 1330.
## Round 2 (first full render; frames at 0, 1.7, 3, 4.5, 6, 8.6, 9, 10.2, 12, 13.6, 15, 17.9, 19.8, 21, 22.4, 25, 27, 29.95)
Scores: hook 8, readability at 360 px 8, product clarity 9, motion 8, composition 8, depth 8, sound sync 8, polish 8.
Gates: claims ✔ (sources.md); PII ✔ (pseudonyms and placeholder phone only; captures pseudonymised before saving); garbled UI ✔ (all UI is live HTML; Higgsfield clips show no screens or readable text); safe zones ✔.
Top problems: (1) reason field blank for one frame before typing; (2) minute column used 15-min steps while the real TimePicker uses 5-min steps; (3) clips A and B show two different AI-generated doctors (no reference-matched retry, kept within the 3-clip cap).
Fixes: (1) placeholder held until typing starts; (2) minute column now 20/25/30 as in the capture; (3) accepted.
## Round 3 (final render + loop_check.mp4)
Scores unchanged (all ≥ 8). Mix −14.3 LUFS integrated, −1.2 dBTP after AAC, music ducked under the VO. Product acting in frame 1 (Time field typing "1", caret). Last frame matches frame 0. Shipped.
