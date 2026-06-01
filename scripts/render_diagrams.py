from __future__ import annotations

import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT_DIR = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT_DIR / "docs" / "diagrams"
TARGET_DIR = ROOT_DIR / "output" / "diagrams"


def load_font(size: int):
    for name in ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/consola.ttf"):
        path = Path(name)
        if path.exists():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default()


def render_preview(source_path: Path, target_path: Path) -> None:
    title_font = load_font(34)
    body_font = load_font(22)
    mono_font = load_font(18)

    image = Image.new("RGB", (1600, 1000), "white")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((40, 40, 1560, 960), radius=24, outline="#2f3b4d", width=4, fill="#fbfbfb")
    draw.text((80, 80), source_path.stem.replace("_", " ").upper(), fill="#000000", font=title_font)
    draw.text((80, 140), f"Исходник: {source_path.name}", fill="#2f3b4d", font=body_font)
    draw.line((80, 190, 1520, 190), fill="#c4ccd8", width=2)

    code_text = source_path.read_text(encoding="utf-8").strip()
    lines: list[str] = []
    for raw_line in code_text.splitlines():
        wrapped = textwrap.wrap(raw_line, width=90) or [""]
        lines.extend(wrapped)

    y = 220
    for line in lines[:30]:
        draw.text((90, y), line, fill="#000000", font=mono_font)
        y += 24

    if len(lines) > 30:
        draw.text((90, y + 12), "...", fill="#4d5a70", font=body_font)

    target_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(target_path)


def main() -> None:
    rendered = []
    for source_path in sorted(SOURCE_DIR.glob("*")):
        if source_path.suffix.lower() not in {".mmd", ".puml"}:
            continue
        target_path = TARGET_DIR / f"{source_path.stem}.png"
        render_preview(source_path, target_path)
        rendered.append(target_path)

    for path in rendered:
        print(path)


if __name__ == "__main__":
    main()
