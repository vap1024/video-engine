"""Timing and subtitle helpers extracted from the production pipeline.

Pure functions, no I/O beyond string formatting, fully unit-tested.
"""
from __future__ import annotations
import math


def _valid_timestamp(value: object) -> bool:
    return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(value)


def fmt_srt(t: float) -> str:
    """Format seconds as an SRT timestamp HH:MM:SS,mmm."""
    if not _valid_timestamp(t):
        raise ValueError("timestamp must be a finite number")
    if t < 0:
        raise ValueError("timestamp must be >= 0")
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    if ms == 1000:  # rounding carry
        ms = 0
        s += 1
        if s == 60:
            s = 0
            m += 1
            if m == 60:
                m = 0
                h += 1
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def render_srt(segments: list[dict]) -> str:
    """Render segments [{start, end, text}] as an SRT document."""
    blocks = []
    for i, seg in enumerate(segments, 1):
        if not isinstance(seg, dict):
            raise ValueError(f"segment {i}: must be a dict")
        missing = [key for key in ("start", "end", "text") if key not in seg]
        if missing:
            raise ValueError(f"segment {i}: missing {', '.join(missing)}")
        for key in ("start", "end"):
            if not _valid_timestamp(seg[key]):
                raise ValueError(f"segment {i}: {key} must be a finite number")
            if seg[key] < 0:
                raise ValueError(f"segment {i}: {key} must be >= 0")
        if not isinstance(seg["text"], str):
            raise ValueError(f"segment {i}: text must be a string")
        if seg["end"] < seg["start"]:
            raise ValueError(f"segment {i}: end before start")
        blocks.append(f"{i}\n{fmt_srt(seg['start'])} --> {fmt_srt(seg['end'])}\n{seg['text'].strip()}\n")
    return "\n".join(blocks)


def filter_window(segments: list[dict], start: float, end: float) -> list[dict]:
    """Keep segments fully relevant to [start, end): end > start and start < end."""
    for name, value in (("start", start), ("end", end)):
        if not _valid_timestamp(value):
            raise ValueError(f"{name} must be a finite number")
        if value < 0:
            raise ValueError(f"{name} must be >= 0")
    return [s for s in segments if isinstance(s, dict)
            and _valid_timestamp(s.get("start")) and _valid_timestamp(s.get("end"))
            and s["end"] > start and s["start"] < end]
