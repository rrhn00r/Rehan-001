"""Safely assemble a rendered video with optional voiceover and soft subtitles."""
from __future__ import annotations
import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def build_ffmpeg_command(ffmpeg: str, video: Path, output: Path,
                         voiceover: Path | None = None,
                         subtitles: Path | None = None) -> list[str]:
    command = [ffmpeg, "-hide_banner", "-n", "-i", str(video)]
    if voiceover:
        command.extend(["-i", str(voiceover)])
    if subtitles:
        command.extend(["-i", str(subtitles)])
    command.extend(["-map", "0:v:0"])
    command.extend(["-map", "1:a:0"] if voiceover else ["-map", "0:a?"])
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
             subtitles: Path | None = None, ffmpeg: str = "ffmpeg") -> None:
    for label, path in (("video", video), ("voiceover", voiceover), ("subtitle", subtitles)):
        if path is not None and not path.is_file():
            raise FileNotFoundError(f"File {label} tidak ditemukan: {path}")
    if output.exists():
        raise FileExistsError(f"Output sudah ada; tidak ditimpa: {output}")
    executable = shutil.which(ffmpeg)
    if executable is None:
        raise FileNotFoundError(f"Executable FFmpeg tidak ditemukan: {ffmpeg}")
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(build_ffmpeg_command(executable, video, output, voiceover, subtitles), check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Gabungkan video render dengan audio dan subtitle opsional.")
    parser.add_argument("--video", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--voiceover", type=Path)
    parser.add_argument("--subtitles", type=Path)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    try:
        assemble(args.video, args.output, args.voiceover, args.subtitles, args.ffmpeg)
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"ASSEMBLY FAILED: {exc}", file=sys.stderr)
        return 1
    print(f"ASSEMBLY COMPLETED: {args.output.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
