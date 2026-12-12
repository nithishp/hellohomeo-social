# 2026-W50 Reel — Symptoms to prescription. One screen. (repertory → rubrics → prescription)
30 s, 1080×1920, 30 fps. The patient's words typed into the repertory → three rubrics on the Repertory Sheet → the app's Remedy Analysis → a structured prescription sent to the pharmacy queue → consultation complete → out the door on time.
- comp/index.html: deterministic composition (`seek(t)`). Serve comp/ on :8765 and run `node render.js range ../out/frames 0 30 30`. comp/story.html is the story teaser.
- tools/compose.sh 0.8: ink base + Higgsfield clip A (reel 2.705–7.93, slowed 1.045×) and clip B (src 0.8 → reel 23.02–25.92), overlay frames and the mix.
- Audio: ElevenLabs VO take 1 (eleven_v4, Amit) split at its silences onto the cut grid (tools/mix.py); ElevenLabs music (eleven_music_v2_5) ducked under the VO; ElevenLabs SFX + local pop; −14.5 LUFS, −1.4 dBTP.
- Footage: CAPTURED live on 2026-12-12 (demo-clinic doctor, seeded with --reset; all non-GET API calls stubbed except Vita; tour stubbed; names, emails and phones pseudonymised from the doctor appointments roster). Real repertory searches and the real Remedy Analysis; UI rebuilt in HTML to match.
