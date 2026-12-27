"""Pure timeline and naming helpers for the Blender renderer."""
from __future__ import annotations

import re


def frame_at_ms(milliseconds: int, fps: int) -> int:
    """Convert milliseconds to a 1-based Blender frame."""
    if milliseconds < 0 or fps < 1:
        raise ValueError("milliseconds must be non-negative and fps must be positive")
    return max(1, round(milliseconds * fps / 1000) + 1)


def beat_frame_ranges(scene: dict, fps: int) -> list[tuple[dict, int, int]]:
    """Distribute untimed beats evenly across a scene without zero-frame spans."""
    beats = scene.get("beats", [])
    if not beats:
        raise ValueError(f"Scene {scene.get('id', '<unknown>')} has no beats")
    start = frame_at_ms(scene["start_ms"], fps)
    end_exclusive = frame_at_ms(scene["end_ms"], fps)
    total = end_exclusive - start
    if total < len(beats):
        raise ValueError(
            f"Scene {scene.get('id')} has {len(beats)} beats but only {total} frames"
        )
    result = []
    for index, beat in enumerate(beats):
        beat_start = start + round(index * total / len(beats))
        beat_end = start + round((index + 1) * total / len(beats)) - 1
        result.append((beat, beat_start, max(beat_start, beat_end)))
    return result


def caption_word(description: str) -> str:
    """Create a compact, deterministic visual label from a beat description."""
    words = re.findall(r"[\wÀ-ÿ'-]+", description.strip(), flags=re.UNICODE)
    return (words[0] if words else "REHN").upper()[:18]


def object_name(*parts: str) -> str:
    """Build stable, Blender-safe object names."""
    cleaned = [re.sub(r"[^A-Za-z0-9_-]+", "-", part).strip("-") for part in parts]
    return "-".join(part for part in cleaned if part)[:120]
