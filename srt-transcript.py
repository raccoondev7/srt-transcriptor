#!/usr/bin/env python3
import os
import re
import sys
from typing import List, Tuple

def parse_srt(path: str) -> List[Tuple[str, str, List[str]]]:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    blocks_raw = re.split(r"\n\s*\n", content.strip(), flags=re.MULTILINE)
    blocks = []
    for block in blocks_raw:
        lines = block.splitlines()
        if len(lines) < 2:
            continue
        index_line = lines[0].strip()
        timestamp_line = lines[1].strip()
        text_lines = [l.rstrip("\n") for l in lines[2:]]
        blocks.append((index_line, timestamp_line, text_lines))
    return blocks

def srt_time_to_ms(t: str) -> int:
    hh, mm, rest = t.split(":")
    ss, ms = rest.split(",")
    hh = int(hh)
    mm = int(mm)
    ss = int(ss)
    ms = int(ms)
    total_ms = ((hh * 60 + mm) * 60 + ss) * 1000 + ms
    return total_ms

def ms_to_srt_time(ms: int) -> str:
    if ms < 0:
        ms = 0
    total_seconds, ms = divmod(ms, 1000)
    hh, rem = divmod(total_seconds, 3600)
    mm, ss = divmod(rem, 60)
    return f"{hh:02d}:{mm:02d}:{ss:02d},{ms:03d}"

def get_total_duration_ms(blocks: List[Tuple[str, str, List[str]]]) -> int:
    max_end = 0
    for _, timestamp_line, _ in blocks:
        if "-->" not in timestamp_line:
            continue
        parts = [p.strip() for p in timestamp_line.split("-->")]
        if len(parts) != 2:
            continue
        end_str = parts[1]
        end_ms = srt_time_to_ms(end_str)
        if end_ms > max_end:
            max_end = end_ms
    return max_end

def srt_to_transcript_with_markers(
    blocks: List[Tuple[str, str, List[str]]],
    interval_ms: int,
) -> str:
    segments = []
    for _, timestamp_line, text_lines in blocks:
        if "-->" not in timestamp_line:
            continue
        parts = [p.strip() for p in timestamp_line.split("-->")]
        if len(parts) != 2:
            continue
        start_str = parts[0]
        try:
            start_ms = srt_time_to_ms(start_str)
        except ValueError:
            continue
        text = " ".join(line.strip() for line in text_lines if line.strip())
        if text:
            segments.append((start_ms, text))
    if not segments:
        return ""
    segments.sort(key=lambda x: x[0])
    duration_ms = get_total_duration_ms(blocks)
    if duration_ms <= 0:
        duration_ms = segments[-1][0]
    lines_out: List[str] = []
    next_marker = 0
    for start_ms, text in segments:
        while next_marker <= start_ms:
            label_time = ms_to_srt_time(next_marker)[:8]
            lines_out.append(f"[{label_time}]")
            lines_out.append("")
            next_marker += interval_ms
        lines_out.append(text)
        lines_out.append("")
    return "\n".join(lines_out).rstrip() + "\n"

def choose_srt_file() -> str:
    srt_files = [f for f in os.listdir(".") if f.lower().endswith(".srt")]
    if not srt_files:
        print("No .srt files found in the current directory.")
        sys.exit(1)
    print("\nFound .srt files:")
    for i, f in enumerate(srt_files, start=1):
        print(f"{i}: {f}")
    while True:
        choice = input("Select input file (number): ").strip()
        try:
            i
