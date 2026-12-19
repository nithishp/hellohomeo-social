# 2026-W51 Reel — Vita drafts. You approve. (Vita case-sheet auto-fill)
30 s, 1080×1920, 30 fps. Clinic closed, case sheets still open → ask Vita "Fill the case sheet" → review card, untick a field → Apply, the case sheet fills → consultation done → out on time.
- comp/index.html: deterministic composition (`seek(t)`). Serve comp/ on :8765 and run `node render.js range ../out/frames 0 30 30`. comp/story.html is the story teaser.
- tools/compose.sh 2.4: ink base + Higgsfield clip A (reel 2.315–6.935) and clip B (src 2.4 → reel 21.355–23.665), overlay frames and the mix.
- Audio: ElevenLabs VO take 1 (eleven_v4, Amit) placed by phrase on the beat grid (tools/mix.py); ElevenLabs music (eleven_music_v2_5) ducked under the VO; ElevenLabs whoosh + chime, local tick; −14.5 LUFS, −2.3 dBTP.
- Footage: FALLBACK. The demo clinic's only in-progress consultations (incl. d45fa349…) belong to the protected real patient, so a live Vita autofill could not be captured. UI rebuilt from the app's component source (VitaChatSheet.jsx, consultation page.jsx) with the website's own Vita example case; layout from public/docs/doctor-consultation.webp and doctor-vita.webp.
