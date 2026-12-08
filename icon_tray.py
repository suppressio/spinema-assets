"""
icon_tray.py — Spinema's icon: the holographic disc of the retrowave loader,
cut by the stripes of a retrowave sun, with a thin dark outline that keeps it
visible on a light panel. Drawn from scratch with Pillow, no images of anyone
else.

    python3 icon_tray.py <output folder>

writes spinema.png (256 px, for Linux and pystray) and spinema.ico (16-256 px,
for Windows), each size drawn on its own so the outline stays one pixel thin.
The tray colours it by state at run time (grey when Spinema is stopped, a dot
for the disc's state): one image to keep in step with the loader.
"""
import math
import sys
from itertools import pairwise
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

# the loader's disc (loader_retrowave.py: disc(), its "pastel" radial ramp)
PASTEL = [(0.0, (0.55, 0.95, 0.95)), (0.17, (0.95, 0.6, 0.9)), (0.33, (0.6, 0.7, 1.0)),
          (0.5, (0.6, 1.0, 0.8)), (0.67, (0.95, 0.65, 0.9)), (0.83, (0.55, 0.85, 1.0)),
          (1.0, (0.55, 0.95, 0.95))]
HUB = (0.55, 0.55, 0.7)
HUB_RING = (0.25, 0.22, 0.4)
RIM = (0.8, 0.85, 1.0)
OUTLINE = (16, 10, 28)                   # the loader's sky, nearly black

ICO_SIZES = (16, 24, 32, 48, 64, 128, 256)
PLAIN_UP_TO = 16                         # the stripes blur into the disc this small
SUPERSAMPLE = 8


def rgb(color: tuple[float, float, float]) -> tuple[int, int, int]:
    r, g, b = (round(c * 255) for c in color)
    return r, g, b


def pastel(t: float) -> tuple[int, int, int]:
    for (p0, c0), (p1, c1) in pairwise(PASTEL):
        if p0 <= t <= p1:
            u = (t - p0) / (p1 - p0)
            r, g, b = (a + (b - a) * u for a, b in zip(c0, c1, strict=True))
            return rgb((r, g, b))
    return rgb(PASTEL[-1][1])


def stripes(center: float, radius: float) -> list[tuple[float, float]]:
    """The sun's gaps: below the hub, wider and closer towards the bottom."""
    gaps: list[tuple[float, float]] = []
    y, gap, step = center + radius * 0.40, radius * 0.05, radius * 0.17
    while y < center + radius:
        gaps.append((y, y + gap))
        y += step
        gap += radius * 0.03
        step -= radius * 0.015
    return gaps


def disc(size: int) -> Image.Image:
    """The disc without outline, drawn large and scaled down (smooth edges)."""
    big = size * SUPERSAMPLE
    margin = max(1, size // 32) * SUPERSAMPLE      # room for the outline
    center = big / 2
    radius = big / 2 - margin
    image = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    slices = 180
    for i in range(slices):                        # the angular pastel sweep
        draw.pieslice((center - radius, center - radius, center + radius, center + radius),
                      360 * i / slices, 360 * (i + 1.5) / slices, fill=pastel(i / slices))
    rim = max(SUPERSAMPLE, big // 64)
    draw.ellipse((center - radius, center - radius, center + radius, center + radius),
                 outline=rgb(RIM), width=rim)
    for r, color in ((0.34, HUB), (0.25, HUB_RING)):
        draw.ellipse((center - radius * r, center - radius * r,
                      center + radius * r, center + radius * r), fill=rgb(color))
    hole = radius * 0.13
    draw.ellipse((center - hole, center - hole, center + hole, center + hole), fill=(0, 0, 0, 0))
    for top, bottom in stripes(center, radius) if size > PLAIN_UP_TO else []:
        draw.rectangle((0, math.floor(top), big, math.ceil(bottom)), fill=(0, 0, 0, 0))
    return image.resize((size, size), Image.Resampling.LANCZOS)


def icon(size: int) -> Image.Image:
    """The disc with a one-pixel dark outline wherever it meets transparency."""
    front = disc(size)
    alpha = front.getchannel("A")
    width = max(1, size // 64)
    grown = alpha.filter(ImageFilter.MaxFilter(2 * width + 1))
    outline = Image.new("RGBA", (size, size), (*OUTLINE, 0))
    outline.putalpha(grown.point(lambda v: round(v * 0.85)))
    return Image.alpha_composite(outline, front)


def main(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    icons = {size: icon(size) for size in ICO_SIZES}
    icons[256].save(folder / "spinema.png")
    icons[256].save(folder / "spinema.ico", sizes=[(s, s) for s in ICO_SIZES],
                    append_images=[icons[s] for s in ICO_SIZES if s != 256])
    sys.stdout.write(f"wrote {folder / 'spinema.png'} and {folder / 'spinema.ico'}\n")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
