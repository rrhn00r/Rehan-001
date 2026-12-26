"""Validate an Animated True Story Short project document.

Schema validation is followed by project-level checks that JSON Schema cannot
express conveniently (references, timeline bounds, and safe relative paths).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SCHEMA = REPOSITORY_ROOT / "schemas" / "project.schema.json"


def _pointer(path: Any) -> str:
    parts = [str(part).replace("~", "~0").replace("/", "~1") for part in path]
    return "/" + "/".join(parts) if parts else "/"


def _is_safe_relative_path(value: str) -> bool:
    if not value or "\\" in value or re.match(r"^[A-Za-z]:", value):
        return False
    path = PurePosixPath(value)
    return (
        bool(path.parts)
        and not path.is_absolute()
        and all(part not in ("", ".", "..") for part in path.parts)
    )


def _add_timing_errors(items: list[dict[str, Any]], label: str, duration: int, errors: list[str]) -> None:
    for index, item in enumerate(items):
        start = item.get("start_ms")
        end = item.get("end_ms")
        if not isinstance(start, int) or isinstance(start, bool):
            continue
        if not isinstance(end, int) or isinstance(end, bool):
            continue
        if end <= start:
            errors.append(f"{label}[{index}]: end_ms harus lebih besar dari start_ms.")
        if end > duration:
            errors.append(f"{label}[{index}]: end_ms melewati target_duration_ms ({duration}).")


def validate_project_data(
    data: dict[str, Any],
    schema: dict[str, Any],
    project_dir: Path | None = None,
    check_assets: bool = False,
) -> list[str]:
    """Return all schema and semantic validation errors; empty means valid."""
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = [
        f"Schema {_pointer(error.absolute_path)}: {error.message}"
        for error in validator.iter_errors(data)
    ]
    if errors:
        return sorted(errors)

    project = data["project"]
    duration = project["target_duration_ms"]
    research = data["research"]

    source_ids = [source["id"] for source in research["sources"]]
    claim_ids = [claim["id"] for claim in research["claims"]]
    source_id_set = set(source_ids)
    claim_id_set = set(claim_ids)

    for collection_name, ids in (
        ("research.sources", source_ids),
        ("research.claims", claim_ids),
        ("script.segments", [item["id"] for item in data["script"]["segments"]]),
        ("visual.scenes", [item["id"] for item in data["visual"]["scenes"]]),
        ("audio.tracks", [item["id"] for item in data["audio"]["tracks"]]),
        ("subtitles.cues", [item["id"] for item in data["subtitles"]["cues"]]),
        ("quality_control.items", [item["id"] for item in data["quality_control"]["items"]]),
    ):
        if len(ids) != len(set(ids)):
            errors.append(f"{collection_name}: ID harus unik dalam koleksi.")

    for claim in research["claims"]:
        for source_id in claim["source_ids"]:
            if source_id not in source_id_set:
                errors.append(f"Claim '{claim['id']}' merujuk source ID yang tidak ada: '{source_id}'.")
        if claim["status"] == "verified" and not claim["source_ids"]:
            errors.append(f"Claim '{claim['id']}' berstatus verified tetapi tidak memiliki sumber.")

    for segment in data["script"]["segments"]:
        for claim_id in segment["claim_ids"]:
            if claim_id not in claim_id_set:
                errors.append(f"Script segment '{segment['id']}' merujuk claim ID yang tidak ada: '{claim_id}'.")

    for scene in data["visual"]["scenes"]:
        for beat in scene["beats"]:
            for claim_id in beat.get("claim_ids", []):
                if claim_id not in claim_id_set:
                    errors.append(f"Visual beat '{beat['id']}' merujuk claim ID yang tidak ada: '{claim_id}'.")

    for track in data["audio"]["tracks"]:
        source_id = track.get("source_id")
        if source_id and source_id not in source_id_set:
            errors.append(f"Audio track '{track['id']}' merujuk source ID yang tidak ada: '{source_id}'.")

    _add_timing_errors(data["script"]["segments"], "script.segments", duration, errors)
    _add_timing_errors(data["visual"]["scenes"], "visual.scenes", duration, errors)
    _add_timing_errors(data["audio"]["tracks"], "audio.tracks", duration, errors)
    _add_timing_errors(data["subtitles"]["cues"], "subtitles.cues", duration, errors)

    paths: list[tuple[str, str]] = []
    for scene_index, scene in enumerate(data["visual"]["scenes"]):
        for path_index, asset_path in enumerate(scene.get("asset_paths", [])):
            paths.append((f"visual.scenes[{scene_index}].asset_paths[{path_index}]", asset_path))
    for track_index, track in enumerate(data["audio"]["tracks"]):
        paths.append((f"audio.tracks[{track_index}].asset_path", track["asset_path"]))
    paths.append(("render.output_path", data["render"]["output_path"]))

    for label, asset_path in paths:
        if not _is_safe_relative_path(asset_path):
            errors.append(f"{label}: gunakan path relatif yang aman; path absolut, drive Windows, dan '..' tidak diizinkan.")
            continue
        if check_assets and label != "render.output_path":
            base = project_dir or Path.cwd()
            candidate = (base / Path(*PurePosixPath(asset_path).parts)).resolve()
            try:
                candidate.relative_to(base.resolve())
            except ValueError:
                errors.append(f"{label}: path keluar dari direktori proyek.")
                continue
            if not candidate.is_file():
                errors.append(f"{label}: file aset tidak ditemukan: '{asset_path}'.")

    return sorted(errors)


def validate_file(
    project_path: Path,
    schema_path: Path = DEFAULT_SCHEMA,
    check_assets: bool = False,
) -> list[str]:
    try:
        data = json.loads(project_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Gagal membaca JSON proyek: {exc}"]
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Gagal membaca JSON Schema: {exc}"]
    if not isinstance(data, dict):
        return ["Dokumen proyek harus berupa object JSON."]
    return validate_project_data(data, schema, project_path.parent, check_assets)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validasi file proyek Animated True Story Short.")
    parser.add_argument("project", type=Path, help="Path ke file project JSON.")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA, help="Path ke JSON Schema.")
    parser.add_argument("--check-assets", action="store_true", help="Periksa apakah file aset lokal tersedia.")
    args = parser.parse_args()

    errors = validate_file(args.project, args.schema, args.check_assets)
    if errors:
        print("VALIDASI GAGAL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("VALIDASI LULUS: struktur, referensi, timeline, dan path konsisten.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
