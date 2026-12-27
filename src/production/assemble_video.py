"""Assemble a rendered video using either explicit assets or project JSON metadata."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from src.validation.runtime import (
    resolve_output_path, resolve_project_asset, validate_project_or_raise,
)


def srt_timestamp(milliseconds: int) -> str:
    hours, remainder = divmod(milliseconds, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    seconds, millis = divmod(remainder, 1_000)
    return f"{hours:02}:{minutes:02}:{seconds:02},{millis:03}"


def write_srt(cues: list[dict], destination: Path) -> None:
    ordered = sorted(cues, key=lambda cue: (cue["start_ms"], cue["end_ms"]))
    blocks = []
    for index, cue in enumerate(ordered, start=1):
        if cue["end_ms"] <= cue["start_ms"]:
            raise ValueError(f"Subtitle cue {cue.get('id', index)} memiliki rentang waktu tidak valid.")
        blocks.append(
            f"{index}\n{srt_timestamp(cue['start_ms'])} --> "
            f"{srt_timestamp(cue['end_ms'])}\n{cue['text']}"
        )
    destination.write_text("\n\n".join(blocks) + ("\n" if blocks else ""), encoding="utf-8")


def project_assets(project_path: Path) -> tuple[Path | None, list[dict]]:
    project_path = validate_project_or_raise(project_path, check_assets=True)
    project = json.loads(project_path.read_text(encoding="utf-8"))
    tracks = project.get("audio", {}).get("tracks", [])
    voice_tracks = [track for track in tracks if track.get("kind") == "voiceover"]
    unsupported = [track for track in tracks if track.get("kind") != "voiceover"]
    if unsupported:
        kinds = ", ".join(sorted({track.get("kind", "unknown") for track in unsupported}))
        raise ValueError(f"Jenis audio belum didukung oleh starter pipeline: {kinds}.")
    if len(voice_tracks) > 1:
        raise ValueError("Starter pipeline mendukung maksimal satu track voiceover.")
    voiceover = None
    if voice_tracks:
        voiceover = resolve_project_asset(project_path, voice_tracks[0]["asset_path"])
    subtitle_data = project.get("subtitles", {})
    cues = subtitle_data.get("cues", []) if subtitle_data.get("enabled", False) else []
    return voiceover, cues


def build_ffmpeg_command(ffmpeg: str, video: Path, output: Path,
                         voiceover: Path | None = None,
                         subtitles: Path | None = None,
                         voice_start_ms: int = 0,
                         voice_end_ms: int | None = None,
                         voice_gain_db: float = 0.0) -> list[str]:
    command = [ffmpeg, "-hide_banner", "-n", "-i", str(video)]
    if voiceover:
        command.extend(["-i", str(voiceover)])
    if subtitles:
        command.extend(["-i", str(subtitles)])
    command.extend(["-map", "0:v:0"])
    if voiceover:
        duration_filter = f",atrim=duration={(voice_end_ms - voice_start_ms) / 1000:.3f}" if voice_end_ms is not None else ""
        delay = max(0, int(voice_start_ms))
        command.extend([
            "-filter_complex",
            f"[1:a]asetpts=PTS-STARTPTS{duration_filter},adelay={delay}|{delay},volume={voice_gain_db}dB[voice]",
            "-map", "[voice]",
        ])
    else:
        command.extend(["-map", "0:a?"])
    if subtitles:
        subtitle_index = 2 if voiceover else 1
        command.extend(["-map", f"{subtitle_index}:s:0", "-c:s", "mov_text"])
    else:
        command.append("-sn")
    command.extend(["-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k"])
    if not voiceover:
        command.extend(["-af", "aresample=async=1:first_pts=0"])
    command.extend(["-movflags", "+faststart", str(output)])
    return command


def assemble(video: Path, output: Path, voiceover: Path | None = None,
             subtitles: Path | None = None, ffmpeg: str = "ffmpeg",
             voice_start_ms: int = 0, voice_end_ms: int | None = None,
             voice_gain_db: float = 0.0) -> None:
    output = resolve_output_path(output)
    for label, path in (("video", video), ("voiceover", voiceover), ("subtitle", subtitles)):
        if path is not None and not path.is_file():
            raise FileNotFoundError(f"File {label} tidak ditemukan: {path}")
    if output.exists():
        raise FileExistsError(f"Output sudah ada; tidak ditimpa: {output}")
    if voice_start_ms < 0 or (voice_end_ms is not None and voice_end_ms <= voice_start_ms):
        raise ValueError("Rentang voiceover tidak valid.")
    if not -60 <= voice_gain_db <= 12:
        raise ValueError("Gain voiceover harus berada pada rentang -60 sampai 12 dB.")
    executable = shutil.which(ffmpeg)
    if executable is None:
        raise FileNotFoundError(f"Executable FFmpeg tidak ditemukan: {ffmpeg}")
    output.parent.mkdir(parents=True, exist_ok=True)
    command = build_ffmpeg_command(executable, video, output, voiceover, subtitles,
                                   voice_start_ms, voice_end_ms, voice_gain_db)
    subprocess.run(command, check=True)


def assemble_project(video: Path, output: Path, project_path: Path,
                     ffmpeg: str = "ffmpeg") -> None:
    project_path = validate_project_or_raise(project_path, check_assets=True)
    output = resolve_output_path(output)
    voiceover, cues = project_assets(project_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary_subtitle = None
    try:
        subtitle_path = None
        if cues:
            with tempfile.NamedTemporaryFile(
                mode="w", suffix=".srt", prefix="rehn-", dir=output.parent,
                encoding="utf-8", delete=False
            ) as handle:
                temporary_subtitle = Path(handle.name)
            write_srt(cues, temporary_subtitle)
            subtitle_path = temporary_subtitle

        track = None
        if voiceover:
            data = json.loads(project_path.read_text(encoding="utf-8"))
            track = next(item for item in data["audio"]["tracks"] if item["kind"] == "voiceover")
        assemble(
            video, output, voiceover, subtitle_path, ffmpeg,
            int(track.get("start_ms", 0)) if track else 0,
            int(track["end_ms"]) if track else None,
            float(track.get("gain_db", 0)) if track else 0.0,
        )
    finally:
        if temporary_subtitle and temporary_subtitle.exists():
            temporary_subtitle.unlink()


def main() -> int:
    parser = argparse.ArgumentParser(description="Gabungkan video dengan audio/subtitle manual atau dari project JSON.")
    parser.add_argument("--video", required=True, type=Path, help="Video hasil render Blender.")
    parser.add_argument("--output", required=True, type=Path, help="File MP4 keluaran baru.")
    parser.add_argument("--project", type=Path, help="Ambil track voiceover dan subtitle dari project JSON.")
    parser.add_argument("--voiceover", type=Path, help="File audio narasi opsional (mode manual).")
    parser.add_argument("--subtitles", type=Path, help="File SRT opsional (mode manual).")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    try:
        if args.project:
            if args.voiceover or args.subtitles:
                raise ValueError("--project tidak dapat digabung dengan --voiceover/--subtitles.")
            assemble_project(args.video, args.output, args.project, args.ffmpeg)
        else:
            assemble(args.video, args.output, args.voiceover, args.subtitles, args.ffmpeg)
    except (OSError, ValueError, KeyError, json.JSONDecodeError, subprocess.CalledProcessError) as exc:
        print(f"ASSEMBLY FAILED: {exc}", file=sys.stderr)
        return 1
    print(f"ASSEMBLY COMPLETED: {args.output.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
