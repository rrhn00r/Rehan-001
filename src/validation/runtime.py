"""Runtime guards shared by production entry points."""
from __future__ import annotations

from pathlib import Path, PurePosixPath

from src.validation.validate_project import DEFAULT_SCHEMA, validate_file


def validate_project_or_raise(project_path: Path, schema_path: Path = DEFAULT_SCHEMA,
                              check_assets: bool = True) -> Path:
    """Validate the full contract before production tools consume project data."""
    resolved = project_path.expanduser().resolve()
    errors = validate_file(resolved, schema_path=schema_path, check_assets=check_assets)
    if errors:
        details = "\n".join(f"- {error}" for error in errors)
        raise ValueError(f"Project validation failed:\n{details}")
    return resolved


def resolve_project_asset(project_path: Path, asset_path: str) -> Path:
    """Resolve an existing project-relative asset and reject symlink escapes."""
    if not isinstance(asset_path, str) or not asset_path or "\\" in asset_path:
        raise ValueError("Asset path must be a non-empty safe relative path.")
    if any(part in ("", ".", "..") for part in asset_path.split("/")):
        raise ValueError(f"Unsafe project asset path: {asset_path!r}")
    relative = PurePosixPath(asset_path)
    if relative.is_absolute():
        raise ValueError(f"Unsafe project asset path: {asset_path!r}")
    root = project_path.resolve().parent
    candidate = (root / Path(*relative.parts)).resolve(strict=True)
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"Project asset escapes project directory: {asset_path!r}") from exc
    if not candidate.is_file():
        raise FileNotFoundError(f"Project asset is not a file: {asset_path!r}")
    return candidate


def resolve_output_path(output_path: Path, workspace_root: Path | None = None) -> Path:
    """Resolve a new output path confined to the current workspace."""
    root = (workspace_root or Path.cwd()).expanduser().resolve()
    candidate = output_path.expanduser()
    if not candidate.is_absolute():
        candidate = root / candidate
    candidate = candidate.resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"Output path must stay inside workspace {root}: {output_path}") from exc
    if candidate.exists():
        raise FileExistsError(f"Output already exists; refusing to overwrite: {candidate}")
    return candidate
