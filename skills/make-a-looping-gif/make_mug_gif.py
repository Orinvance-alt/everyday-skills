"""Animate a transparent PNG using Anthropic's slack-gif-creator utilities."""

import argparse
import json
import math
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description="Make a small, gently wobbling GIF")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--skill-dir", required=True, type=Path)
    parser.add_argument("--output", type=Path, default=Path("mug-loop.gif"))
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output already exists. Choose a new filename.")
    if not (args.skill_dir / "core" / "gif_builder.py").is_file():
        parser.error("Point --skill-dir to the installed slack-gif-creator folder.")
    sys.path.insert(0, str(args.skill_dir.resolve()))
    from core.gif_builder import GIFBuilder
    from PIL import Image, ImageDraw, ImageFont

    size, frame_count, fps = 600, 48, 20
    source = Image.open(args.input).convert("RGBA")
    visible = source.getchannel("A").point(lambda a: 255 if a >= 8 else 0).getbbox()
    if visible is None:
        parser.error("Input has no visible subject.")
    subject = source.crop(visible)
    subject.thumbnail((394, 350), Image.Resampling.LANCZOS)
    title_font = ImageFont.load_default(size=32)
    sub_font = ImageFont.load_default(size=22)
    label_font = ImageFont.load_default(size=18)
    credit_font = ImageFont.load_default(size=13)
    builder = GIFBuilder(width=size, height=size, fps=fps)
    source_bounds = []

    for index in range(frame_count):
        phase = 2 * math.pi * index / frame_count
        angle = 3.5 * math.sin(phase)
        frame = Image.new("RGBA", (size, size), "#F7E9D5")
        draw = ImageDraw.Draw(frame)
        draw.text((38, 32), "Turn a photo into a GIF", font=title_font, fill="#203F50")
        draw.text((38, 78), "A gentle loop from one PNG", font=sub_font, fill="#6C482D")
        draw.rounded_rectangle((38, 114, 106, 119), radius=2, fill="#CC7D45")
        draw.ellipse((90, 132, 510, 532), fill="#244B59")
        rotated = subject.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
        x = round(300 - rotated.width / 2 + 3 * math.sin(phase))
        y = round(334 - rotated.height / 2)
        frame.alpha_composite(rotated, (x, y))
        bounds = rotated.getchannel("A").point(lambda a: 255 if a >= 8 else 0).getbbox()
        source_bounds.append([x + bounds[0], y + bounds[1], x + bounds[2], y + bounds[3]])
        draw = ImageDraw.Draw(frame)
        draw.text((38, 548), "slack-gif-creator", font=label_font, fill="#203F50")
        draw.text((562, 548), "Orin Vance", font=label_font, fill="#203F50", anchor="ra")
        draw.text((38, 579), "Photo by Kurt Kaiser (CC0). AI-edited source", font=credit_font, fill="#654E3E")
        builder.add_frame(frame.convert("RGB"))
        if index == 0:
            frame.convert("RGB").save(args.output.with_suffix(".png"))

    builder.save(args.output, num_colors=128, remove_duplicates=False)
    with Image.open(args.output) as result:
        durations = []
        for index in range(result.n_frames):
            result.seek(index)
            durations.append(result.info.get("duration", 0))
        info = {
            "filename": args.output.name,
            "width": result.width,
            "height": result.height,
            "frames_on_disk": result.n_frames,
            "duration_ms": sum(durations),
            "frame_durations_ms": durations,
            "loop": result.info.get("loop"),
            "bytes": args.output.stat().st_size,
            "subject_bounds_each_frame": source_bounds,
            "source_changed_by_image_model_in_this_step": False,
        }
    args.output.with_suffix(".json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in info.items() if key != "subject_bounds_each_frame"}, indent=2))


if __name__ == "__main__":
    main()
