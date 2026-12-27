# Data Contract and Production Handoff

## Canonical contract
Use latest supplied `schemas/project.schema.json`, `schemas/example-project.json`, `docs/data-contract.md`, `docs/validation-rules.md`, and `src/validation/validate_project.py`. Read actual schema and confirm version before writing JSON. Never invent fields, loosen constraints, create a parallel format, or hide unknown values. Placeholders are allowed only if contract permits and they are clearly marked.

## Data discipline
Current top-level sections: `schema_version`, `project`, `research`, `script`, `visual`, `audio`, `subtitles`, `render`, `quality_control`. Use accepted stable IDs, integer milliseconds, project-relative paths, source→claim→script/visual traceability, and allowed statuses. Never mark a claim verified without source IDs. Do not invent sources, licenses, timestamps, or asset paths. Preserve uncertainty and open questions.

## Validation sequence
When a real local Python environment and repository are available, and installation is approved if needed:
1. Confirm Python version and working directory.
2. Install pinned dependency only if needed/approved: `python -m pip install -r requirements-validation.txt`.
3. Run `python -m src.validation.validate_project PATH_TO_PROJECT.json`.
4. Add `--check-assets` only when assets are present and expected.
5. Run `python -m unittest discover -s tests -v` when checking repository tests.
Report exact command, environment, exit status, and visible counts. If unavailable, provide commands and say not run. JSON parsing is not schema validation; schema validation is not fact-checking.

## Blender
If unavailable, provide implementation brief/script draft only. If available, confirm version/path, inspect scripts, use disposable project directory/no network/no secrets/least privilege/resource limits, execute only with approval, and inspect output. If safe isolation is unavailable, do not recommend risky execution.

## Audio
Specify language, voice, pronunciation, pacing, pauses, loudness if known, separate tracks, source, and license. Script/prompt is not an audio file.

## FFmpeg
If unavailable, prepare an unexecuted command plan. If available, inspect command, inputs, codecs, overwrite behavior, and output path; execute only with approval. Verify actual container, streams, duration, frame rate, resolution, subtitle timing, and playback.

## Side-effect boundary
No installation, overwrite, deletion, external upload, repository write, commit, merge, publication, or deployment without explicit scoped approval. Never expose credentials or access unrelated private files.
