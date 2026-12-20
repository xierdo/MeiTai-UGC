#!/usr/bin/env python3
"""Local-only FFmpeg helper; no third-party Python modules."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

def run(args, capture=False):
    return subprocess.run([str(a) for a in args], check=True, text=True,
                          capture_output=capture)

def local_video(value):
    p = Path(value).expanduser().resolve(strict=True)
    if not p.is_file():
        raise ValueError("Expected a local video file")
    return p

def analyze(source, output):
    source = local_video(source)
    output = Path(output).expanduser().resolve()
    output.mkdir(parents=True, exist_ok=False)
    raw = run(["ffprobe", "-v", "error", "-show_streams", "-show_format",
               "-of", "json", source], True).stdout
    meta = json.loads(raw)
    if not any(s.get("codec_type") == "video" for s in meta.get("streams", [])):
        raise ValueError("No video stream")
    (output / "probe.json").write_text(raw, encoding="utf-8")
    frames = output / "frames"
    frames.mkdir()
    run(["ffmpeg", "-nostdin", "-n", "-v", "error", "-i", source,
         "-map", "0:v:0", "-vf", "fps=2,scale=640:-2", "-q:v", "3",
         frames / "frame_%06d.jpg"])
    if any(s.get("codec_type") == "audio" for s in meta.get("streams", [])):
        run(["ffmpeg", "-nostdin", "-n", "-v", "error", "-i", source,
             "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "16000",
             "-c:a", "pcm_s16le", output / "audio.wav"])
    print(output)

def compare(reference, candidate, output):
    reference, candidate = local_video(reference), local_video(candidate)
    output = Path(output).expanduser().resolve()
    if output.suffix.lower() != ".mp4":
        raise ValueError("Comparison output must be .mp4")
    if output.exists():
        raise FileExistsError(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    norm = ("scale=540:960:force_original_aspect_ratio=decrease,"
            "pad=540:960:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,"
            "format=yuv420p,setpts=PTS-STARTPTS")
    graph = "[0:v:0]" + norm + "[left];[1:v:0]" + norm + "[right];[left][right]hstack=inputs=2:shortest=1[v]"
    run(["ffmpeg", "-nostdin", "-n", "-v", "error", "-i", reference,
         "-i", candidate, "-filter_complex_threads", "1", "-filter_complex", graph,
         "-map", "[v]", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
         "-movflags", "+faststart", output])
    print("Silent visual comparison (left reference, right candidate; shorter duration):", output)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    a = sub.add_parser("analyze")
    a.add_argument("source")
    a.add_argument("output")
    c = sub.add_parser("compare")
    c.add_argument("reference")
    c.add_argument("candidate")
    c.add_argument("output")
    args = parser.parse_args()
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            parser.error(tool + " is missing from PATH")
    try:
        if args.command == "analyze":
            analyze(args.source, args.output)
        else:
            compare(args.reference, args.candidate, args.output)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, str(exc) + "\n")

if __name__ == "__main__":
    main()
