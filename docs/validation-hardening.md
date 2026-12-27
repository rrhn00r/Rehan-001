# Validation Hardening

## Mandatory production gate

Both production entry points validate the complete project JSON against the repository JSON Schema and semantic rules before consuming project metadata:

- Blender: `src/production/blender_scene.py`
- FFmpeg project mode: `src/production/assemble_video.py --project ...`

Validation includes checks for referenced local assets. A failed validation stops production before rendering or assembly.

## Path boundaries

- Project-referenced media assets must be relative to the project JSON directory.
- Parent traversal, absolute paths, Windows drive paths, backslashes, and symlink escapes are rejected.
- New production outputs must resolve inside the current working directory (the workspace).
- Existing output files are never overwritten.

The manual FFmpeg mode accepts explicitly supplied input media paths. Its output remains confined to the workspace.

## Run checks

```bash
python -m src.validation.validate_project schemas/example-project.json --check-assets
python -m unittest discover -s tests -v
```

These checks validate input handling and command preparation. They do not execute Blender or FFmpeg or prove media quality.
