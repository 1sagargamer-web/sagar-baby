# Confident English Kit: ad video editor (channel 3 of Sagar Mishra)

Talk to Sagar in simple Hinglish. Never change channel 1 (`../../CLAUDE.md`) or channel 2 files; reuse shared tools.
Product: **Confident English Kit**, PDF, Rs 99 one time, 3 books (Interview ke Sawal-Jawab + 2 FREE bonus books).
Brief: Sagar's "interview master prompt" (Section 8 "bilkul nahi karna" stays in force: no guarantees, no fake urgency,
no fake proof/customer numbers, no struck MRP, no refund promise, no Meta/Instagram name or logo, only what is in the product).

## Workflow
- Voice: Sagar makes it in ElevenLabs and sends the mp3 (private, `voices/` is gitignored; never commit recordings/exports).
- `tools/assemble_cek.py` (snap cuts to quiet points, tempo, gaps) -> `voices/<x>/voice.wav` + `timeline.json`.
- `tools/build_cek2.py projects/cek2/ad.json` builds the premium Sheru-style ad (HTML in `tools/cek2_template.html`; the
  builder READS the template file, edit the template). `tools/build_cek.py` = plain v1 (kept).
- Then HyperFrames `check` (read `runtime`; read newest report by mtime), `snapshot` (LOOK at frames), `render --quality looks
  --fps 30` (run_in_background), loudnorm -14, silence/black checks, new version file every time.
- Premium rules Sagar wants: very fast pattern interrupts, slam text, flash/streak on every cut, rays, 3D-ish cards, hand-cursor
  tap on the Download button, big glowing captions at y~1170, safe zone top 250 / bottom 340.
