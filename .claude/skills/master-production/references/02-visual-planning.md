# Visual Planning Protocol

## Identity

Follow `docs/visual-identity.md`: high-contrast minimalist 2D-on-3D, faceless simple characters, low-poly environments, dynamic but purposeful camera, and the black/white/red/yellow palette. Keep compositions readable on a phone screen.

## Scene breakdown

For each scene define:
- Stable scene ID and timing in milliseconds.
- Narrative purpose and linked script segment.
- Environment and essential props.
- Characters and their consistent visual traits.
- Camera framing, angle, movement, and focal subject.
- Visual beats with stable IDs and timing.
- Transition into/out of the scene.
- Required asset paths and provenance/license notes where relevant.
- Treatment: literal, illustrative, reconstructed, or abstract.

## Evidence-safe visualization

- Use literal depiction only when the visual detail is supported.
- Use illustrative or abstract imagery for concepts that cannot be shown literally.
- Mark reconstructed scenes clearly in project data and, where audience confusion is possible, in the finished video.
- Never fabricate archival-looking footage, documents, quotations, maps, or evidence.
- Avoid precise uniforms, locations, objects, gestures, or sequences unless supported by reliable sources.
- Do not use visual symbolism to imply guilt, intent, or causation not established by evidence.

## Animation and camera

Every movement should communicate a story beat or aid comprehension. Prefer a small number of deliberate motions over constant movement. Specify start/end state and timing for important motion. Keep screen direction, character proportions, and prop continuity consistent between shots.

## Output

Produce:
- Scene list with timing and narrative purpose.
- Per-scene environment, character, camera, and visual beats.
- Asset inventory with source/license/provenance status.
- Notes for reconstruction labels and factual review.
- A clear handoff to Blender only if Blender is actually available; otherwise provide implementation-ready scene specifications.
