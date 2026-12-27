# Quality Control and Delivery

## Two independent QC layers

### Automated checks
Use only checks that can be run and observed:
- JSON parsing and JSON Schema validation.
- Semantic reference and timing checks.
- Asset path and file-existence checks where requested.
- Render metadata inspection.
- Audio/video stream and duration inspection.
- Subtitle syntax and timing checks.

A successful automated check proves only the property it tested.

### Human review
A person must inspect:
- Source quality and whether evidence supports each factual claim.
- Script clarity, pacing, tone, and misleading omissions.
- Visual consistency, readability, continuity, and reconstruction disclosure.
- Voice intelligibility, clipping, music balance, sound design, and sync.
- Final playback and subtitle readability.

Never mark human review as passed unless it was actually performed.

## QC record

For each category (research, story, visual, audio, technical), record:
- Status: `not_checked`, `pass`, `fail`, or `needs_review`.
- What was inspected.
- Evidence or file/output inspected.
- Issues and corrective action.
- Reviewer or tool, when known.

Keep failed and needs-review items visible. Do not turn missing evidence into a pass.

## Delivery checklist

Before describing a video as final:
- Confirm the output file exists and is readable.
- Confirm MP4 container and expected H.264 video encoding.
- Confirm dimensions do not exceed the project's configured limit.
- Confirm 24 FPS unless the project contract has been deliberately revised.
- Confirm duration and audio/subtitle synchronization.
- Watch/listen to the actual output, not only metadata.
- Confirm asset licenses and attribution obligations.
- Confirm no unsupported historical detail is presented as fact.
- Keep a manifest of delivered files and known limitations.

## Final report

State separately:
1. What was drafted.
2. What files were created.
3. What automated checks ran and their results.
4. What was reviewed by a human.
5. What remains incomplete or uncertain.
6. Exact location of deliverables, only when verified.
