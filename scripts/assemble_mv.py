#!/usr/bin/env python3
"""Assemble an AI character MV from generated video clips, BGM audio, and optional SRT subtitles.

Example:
    python3 assemble_mv.py \
        --manifest manifest.json \
        --audio bgm.mp3 \
        --srt lyrics.srt \
        --output final_mv.mp4 \
        --width 1080 --height 1920 --fps 24 --fade-out 1.2
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def check_ffmpeg() -> None:
    if shutil.which("ffmpeg") is None:
        sys.exit(
            "Error: ffmpeg is not installed or not on PATH. "
            "Install it first (e.g., sudo apt-get update && sudo apt-get install -y ffmpeg)."
        )


def probe_duration(path: Path) -> float:
    if shutil.which("ffprobe") is None:
        return 0.0
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    try:
        return float(res.stdout.strip())
    except ValueError:
        return 0.0


def run_cmd(cmd: list[str]) -> None:
    print("Running:", " ".join(cmd))
    res = subprocess.run(cmd, check=False)
    if res.returncode != 0:
        sys.exit(f"Command failed with exit code {res.returncode}")


def escape_srt_path(path: Path) -> str:
    # Escape characters special to FFmpeg's subtitles filter syntax.
    s = str(path.resolve())
    s = s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
    return s


def normalize_clip(
    src: Path,
    dst: Path,
    width: int,
    height: int,
    fps: int,
    start: float | None,
    duration: float | None,
) -> float:
    vf = (
        f"scale={width}:{height}:force_original_aspect_ratio=increase,"
        f"crop={width}:{height},"
        f"fps={fps},setsar=1,format=yuv420p"
    )
    cmd = ["ffmpeg", "-y"]
    if start is not None and start > 0:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(src)]
    if duration is not None and duration > 0:
        cmd += ["-t", f"{duration:.3f}"]
    cmd += [
        "-an",
        "-vf",
        vf,
        "-c:v",
        "libx264",
        "-preset",
        "medium",
        "-crf",
        "18",
        "-movflags",
        "+faststart",
        str(dst),
    ]
    run_cmd(cmd)
    return probe_duration(dst)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Assemble AI-generated video clips into a 9:16 MV with BGM and optional subtitles."
    )
    parser.add_argument("--manifest", required=True, help="Path to manifest JSON listing clips.")
    parser.add_argument("--audio", required=True, help="Path to BGM audio file (mp3/wav/m4a).")
    parser.add_argument("--output", required=True, help="Output MP4 file path.")
    parser.add_argument("--srt", default=None, help="Optional SRT subtitle file to burn in.")
    parser.add_argument("--width", type=int, default=1080, help="Output width (default: 1080).")
    parser.add_argument("--height", type=int, default=1920, help="Output height (default: 1920).")
    parser.add_argument("--fps", type=int, default=24, help="Output FPS (default: 24).")
    parser.add_argument(
        "--fade-out",
        type=float,
        default=1.2,
        help="Fade-to-black + audio fade-out duration in seconds (default: 1.2; 0 to disable).",
    )
    parser.add_argument(
        "--font-size",
        type=int,
        default=14,
        help="Burned-in subtitle font size for ASS force_style (default: 14).",
    )
    parser.add_argument(
        "--audio-start",
        type=float,
        default=0.0,
        help="Start offset into the BGM audio file in seconds (default: 0.0).",
    )
    args = parser.parse_args()

    check_ffmpeg()

    manifest_path = Path(args.manifest).resolve()
    audio_path = Path(args.audio).resolve()
    output_path = Path(args.output).resolve()
    srt_path = Path(args.srt).resolve() if args.srt else None

    if not manifest_path.is_file():
        sys.exit(f"Error: manifest not found: {manifest_path}")
    if not audio_path.is_file():
        sys.exit(f"Error: audio file not found: {audio_path}")
    if srt_path and not srt_path.is_file():
        sys.exit(f"Error: SRT file not found: {srt_path}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    clips = manifest.get("clips", [])
    if not clips:
        sys.exit("Error: manifest contains no clips.")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="mv_assemble_") as tmp:
        tmp_dir = Path(tmp)
        normalized_paths: list[Path] = []
        total_duration = 0.0

        for idx, entry in enumerate(clips, start=1):
            clip_path = Path(entry["path"])
            if not clip_path.is_absolute():
                clip_path = (manifest_path.parent / clip_path).resolve()
            if not clip_path.is_file():
                sys.exit(f"Error: clip #{idx} not found: {clip_path}")

            dst = tmp_dir / f"norm_{idx:03d}.mp4"
            dur = normalize_clip(
                src=clip_path,
                dst=dst,
                width=args.width,
                height=args.height,
                fps=args.fps,
                start=entry.get("start"),
                duration=entry.get("duration"),
            )
            normalized_paths.append(dst)
            total_duration += dur

        concat_file = tmp_dir / "concat.txt"
        concat_lines = [f"file '{p.as_posix()}'" for p in normalized_paths]
        concat_file.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

        merged_video = tmp_dir / "merged.mp4"
        run_cmd(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_file),
                "-c",
                "copy",
                str(merged_video),
            ]
        )

        actual_duration = probe_duration(merged_video) or total_duration
        vf_filters: list[str] = []
        af_filters: list[str] = []

        if srt_path:
            escaped_srt = escape_srt_path(srt_path)
            style = (
                f"FontSize={args.font_size},"
                "PrimaryColour=&H00FFFFFF,"
                "OutlineColour=&H80000000,"
                "BorderStyle=1,Outline=1,Shadow=0,"
                "Alignment=2,MarginV=85"
            )
            vf_filters.append(f"subtitles='{escaped_srt}':force_style='{style}'")

        if args.fade_out > 0 and actual_duration > args.fade_out:
            fade_start = max(0.0, actual_duration - args.fade_out)
            vf_filters.append(
                f"fade=t=out:st={fade_start:.3f}:d={args.fade_out:.3f}"
            )
            af_filters.append(
                f"afade=t=out:st={fade_start:.3f}:d={args.fade_out:.3f}"
            )

        final_cmd = ["ffmpeg", "-y", "-i", str(merged_video)]
        if args.audio_start > 0:
            final_cmd += ["-ss", f"{args.audio_start:.3f}"]
        final_cmd += ["-i", str(audio_path), "-map", "0:v:0", "-map", "1:a:0"]

        if vf_filters:
            final_cmd += ["-vf", ",".join(vf_filters), "-c:v", "libx264", "-preset", "medium", "-crf", "18"]
        else:
            final_cmd += ["-c:v", "copy"]

        if af_filters:
            final_cmd += ["-af", ",".join(af_filters)]
        final_cmd += [
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-t",
            f"{actual_duration:.3f}",
            "-movflags",
            "+faststart",
            str(output_path),
        ]
        run_cmd(final_cmd)

    print(f"\nDone! Assembled MV saved to: {output_path} ({actual_duration:.2f}s)")


if __name__ == "__main__":
    main()
