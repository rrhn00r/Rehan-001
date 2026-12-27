# Quality Control and Delivery Protocol

## Principle
Automated checks and human review are separate. A check proves only what it tested. Missing evidence is not a pass.

## QC record
For research, story, visual, audio, and technical categories, record status (`not_checked`, `pass`, `fail`, `needs_review`), exact item inspected, evidence, issue/correction, reviewer/tool, and date. Use project `quality_control.items` or `templates/phase-report.md`.

## Automated checks
When tools/files are actually available: JSON parse/schema validation; semantic IDs/references/timing/path checks; asset existence/metadata; render metadata; audio/video streams and duration; subtitle syntax/timing. Record command and actual result. CI does not prove source truth, visual/audio quality, or Claude.ai runtime behavior.

## Human review
A person must inspect:
- Research: source credibility, evidence support, conflicts, uncertainty.
- Story: factual wording, omissions, clarity, pacing, hook/payoff, duration.
- Visual: composition, continuity, readability, motion, reconstruction disclosure.
- Audio: intelligibility, clipping, balance, masking, sound design, sync.
- Technical: actual playback, subtitle legibility, delivery compatibility.
Never mark review passed unless a person actually inspected it. A script alone cannot receive visual/audio QC.

## Final video checklist
Confirm exact output exists and opens; MP4/H.264; configured dimensions and FPS (24 by default); duration and audio/subtitle sync; watch/listen to actual output; asset license/attribution; no unsupported details presented as fact; delivery manifest. Metadata alone is not playback review. Exit code zero alone is insufficient.

## Delivery report
Separate drafted content, created/verified files, automated checks and exact results, human review, failures/open questions, limitations, and manifest.

## Release gate
Do not call project complete/publish-ready while critical research, safety, technical, or human-review items fail or remain unresolved. Report and request approval for corrective action.
