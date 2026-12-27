# Data Contract and Production Handoff

## Canonical data

Use:
- Schema: `schemas/project.schema.json`
- Example: `schemas/example-project.json`
- Contract notes: `docs/data-contract.md`
- Validator: `src/validation/validate_project.py`

Read the current files before generating project data. Never assume this reference remains current if the schema version changes.

## Required project structure

Populate the current top-level sections exactly as required by the schema:
`schema_version`, `project`, `research`, `script`, `visual`, `audio`, `subtitles`, `render`, and `quality_control`.

Use integer milliseconds for all timeline values. Use stable IDs. Keep asset paths relative to the project directory. Preserve source-to-claim-to-script/visual traceability.

Do not invent required values. If the schema requires a value that is not known, ask the user or use an explicitly documented neutral placeholder only if the contract permits it. Never make a placeholder look like real research.

## Validation

When a local Python environment is actually available:
1. Confirm Python version and working directory.
2. Install only the declared validation dependency if permitted: `python -m pip install -r requirements-validation.txt`.
3. Run `python -m src.validation.validate_project PATH_TO_PROJECT.json`.
4. If local assets should be checked, add `--check-assets`.
5. Run tests with `python -m unittest discover -s tests -v` when the repository test suite is available.

Report the exact command, exit status, and test count. Do not state tests passed if they were not executed. Do not silently skip validation errors.

## Blender handoff

If Blender is not available, produce a written scene implementation brief; do not claim a .blend file or render exists.

If Blender is available:
- Check version and executable path.
- Inspect generated Python scripts before execution.
- Prefer a disposable working directory, no network, no secrets, restricted filesystem access, and resource/time limits.
- Do not run scripts from untrusted sources or with unnecessary privileges.
- Save outputs to a project-scoped directory and inspect the resulting file.

## Audio handoff

Record voiceover requirements, pronunciation notes, language, pacing, pauses, music/ambience/foley/effect layers, timing, and asset licensing. Do not imply generated audio exists when only a script or prompt has been prepared.

## FFmpeg handoff

If FFmpeg is unavailable, prepare a command plan and explain it is unexecuted. If available, inspect the command and input paths before execution. Verify the output container, video/audio streams, duration, frame rate, resolution, subtitle timing, and playback before reporting completion.

## No silent side effects

Do not install software, overwrite assets, delete files, access unrelated directories, upload assets, commit, publish, or deploy without the relevant user approval.
