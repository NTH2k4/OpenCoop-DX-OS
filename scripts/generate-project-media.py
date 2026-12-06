#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Deterministically generate project-owned raster illustrations and demo clips.

Zero external image inputs or network requests are used. Every illustration in the
web and mobile apps is rendered mathematically via Pillow from OpenCoop palette tokens
at its exact target dimensions, colour mode, and file format.
"""

from __future__ import annotations

import argparse
import math
import os
import subprocess
from pathlib import Path
from typing import Callable

from PIL import Image, ImageDraw, ImageFilter

REPO_ROOT = Path(__file__).resolve().parent.parent

# Palette constants shared across landscape and vector illustrations.
FOREST_DEEP = (15, 42, 32)
FOREST_MID = (23, 108, 75)
FOREST_BRIGHT = (52, 168, 114)
SAGE_LIGHT = (167, 214, 186)
MINT_SOFT = (220, 242, 229)
AMBER_WARM = (217, 152, 56)
AMBER_LIGHT = (247, 212, 134)
CREAM = (246, 247, 244)
SLATE_DARK = (25, 38, 56)
SLATE_MID = (77, 100, 139)
SLATE_SOFT = (182, 201, 236)
WHITE = (255, 255, 255)


def _lerp_color(a: tuple[int, ...], b: tuple[int, ...], t: float) -> tuple[int, ...]:
    t = max(0.0, min(1.0, t))
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(len(a)))


def _vertical_gradient(
    width: int,
    height: int,
    stops: list[tuple[float, tuple[int, int, int]]],
) -> Image.Image:
    """Create a smooth multi-stop vertical RGB gradient."""
    img = Image.new("RGB", (width, height))
    px = img.load()
    for y in range(height):
        pos = y / max(1, height - 1)
        color = stops[-1][1]
        for idx in range(len(stops) - 1):
            p0, c0 = stops[idx]
            p1, c1 = stops[idx + 1]
            if p0 <= pos <= p1:
                span = max(1e-6, p1 - p0)
                color = _lerp_color(c0, c1, (pos - p0) / span)
                break
        for x in range(width):
            px[x, y] = color
    return img


def _draw_tea_hills(
    width: int,
    height: int,
    sky_stops: list[tuple[float, tuple[int, int, int]]],
    ridge_colors: list[tuple[float, float, float, float, tuple[int, int, int]]],
    sun: tuple[float, float, float, tuple[int, int, int]] | None = None,
    mist: bool = False,
    rain: bool = False,
    terraces: bool = True,
) -> Image.Image:
    """Render layered rolling tea-hill landscapes with optional sun, mist, or rain."""
    base = _vertical_gradient(width, height, sky_stops).convert("RGBA")

    if sun is not None:
        sx, sy, sr, scolor = sun
        cx, cy = int(width * sx), int(height * sy)
        rad = int(min(width, height) * sr)
        glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        gdraw = ImageDraw.Draw(glow)
        for step in range(5, 0, -1):
            r = int(rad * (0.4 + step * 0.45))
            alpha = int(42 / step)
            gdraw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*scolor, alpha))
        gdraw.ellipse((cx - rad // 2, cy - rad // 2, cx + rad // 2, cy + rad // 2), fill=(*WHITE, 195))
        base = Image.alpha_composite(base, glow.filter(ImageFilter.GaussianBlur(radius=max(2, rad // 10))))

    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    steps = max(48, width // 12)

    for idx, (base_y, amp1, amp2, phase, color) in enumerate(ridge_colors):
        pts: list[tuple[float, float]] = []
        for s in range(steps + 1):
            x = (width * s) / steps
            nx = s / steps
            y = height * (
                base_y
                + amp1 * math.sin(nx * math.pi * 2.0 + phase)
                + amp2 * math.cos(nx * math.pi * 4.3 + phase * 1.4)
            )
            pts.append((x, y))
        poly = [(0, height)] + pts + [(width, height)]
        draw.polygon(poly, fill=(*color, 255))

        if terraces and idx >= len(ridge_colors) - 2:
            # Subtle terraced crop contour lines along the foreground hills
            line_col = _lerp_color(color, WHITE, 0.22)
            for t_row in range(1, 5):
                offset = height * 0.032 * t_row
                contour = [(px_x, px_y + offset + 3 * math.sin(px_x * 0.02 + t_row)) for px_x, px_y in pts]
                draw.line(contour, fill=(*line_col, 95), width=max(1, height // 240))

    if mist:
        mist_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        mdraw = ImageDraw.Draw(mist_layer)
        for band in range(3):
            y0 = int(height * (0.42 + band * 0.14))
            bh = max(8, int(height * 0.09))
            mdraw.ellipse((-width * 0.1, y0, width * 0.85, y0 + bh), fill=(232, 241, 236, 95))
            mdraw.ellipse((width * 0.2, y0 + bh // 3, width * 1.1, y0 + bh + bh // 2), fill=(224, 236, 231, 85))
        mist_layer = mist_layer.filter(ImageFilter.GaussianBlur(radius=max(3, height // 24)))
        overlay = Image.alpha_composite(overlay, mist_layer)

    if rain:
        rain_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        rdraw = ImageDraw.Draw(rain_layer)
        count = max(40, width // 18)
        for i in range(count):
            rx = int(((i * 97 + 31) % 997) / 997.0 * width)
            ry = int(((i * 193 + 17) % 887) / 887.0 * height * 0.85)
            length = max(14, height // 14)
            rdraw.line((rx, ry, rx - length // 3, ry + length), fill=(208, 224, 235, 70), width=max(1, width // 900))
        overlay = Image.alpha_composite(overlay, rain_layer)

    return Image.alpha_composite(base, overlay).convert("RGB")


def _draw_leaf_shape(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    rx: float,
    ry: float,
    angle_deg: float,
    fill: tuple[int, ...],
    outline: tuple[int, ...] | None = None,
    vein: tuple[int, ...] | None = None,
    width: int = 2,
) -> None:
    """Draw a rotated smooth tea leaf using parametric Bézier-like points."""
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    pts: list[tuple[float, float]] = []
    for k in range(36):
        t = (k / 36.0) * math.pi * 2.0
        lx = rx * math.cos(t)
        # Taper tip smoothly
        taper = 0.85 + 0.25 * math.cos(t)
        ly = ry * math.sin(t) * max(0.25, taper)
        px = cx + lx * ca - ly * sa
        py = cy + lx * sa + ly * ca
        pts.append((px, py))
    draw.polygon(pts, fill=fill, outline=outline)
    if vein is not None:
        tip_x = cx + rx * 0.82 * ca
        tip_y = cy + rx * 0.82 * sa
        base_x = cx - rx * 0.88 * ca
        base_y = cy - rx * 0.88 * sa
        draw.line((base_x, base_y, tip_x, tip_y), fill=vein, width=max(1, width))


def _make_landscape_assets(out_root: Path) -> None:
    sunrise_sky = [(0.0, (244, 198, 128)), (0.45, (214, 231, 214)), (1.0, (140, 188, 160))]
    sunrise_ridges = [
        (0.50, 0.05, 0.02, 0.2, (74, 126, 102)),
        (0.62, 0.06, 0.02, 1.3, (41, 104, 77)),
        (0.76, 0.05, 0.015, 2.4, FOREST_MID),
        (0.88, 0.03, 0.01, 0.7, FOREST_DEEP),
    ]
    mist_sky = [(0.0, (194, 216, 212)), (0.55, (226, 236, 232)), (1.0, (162, 196, 179))]
    mist_ridges = [
        (0.48, 0.05, 0.02, 0.9, (92, 134, 118)),
        (0.63, 0.06, 0.02, 2.1, (48, 102, 82)),
        (0.79, 0.04, 0.015, 0.4, (22, 76, 56)),
    ]
    rain_sky = [(0.0, (26, 44, 52)), (0.5, (48, 74, 82)), (1.0, (34, 62, 58))]
    rain_ridges = [
        (0.46, 0.05, 0.02, 1.6, (39, 72, 68)),
        (0.62, 0.06, 0.025, 0.3, (27, 58, 50)),
        (0.78, 0.04, 0.015, 2.5, (15, 40, 33)),
    ]
    panorama_sky = [(0.0, (23, 56, 45)), (0.5, (38, 105, 76)), (1.0, (124, 178, 136))]
    panorama_ridges = [
        (0.46, 0.06, 0.025, 0.4, (36, 102, 74)),
        (0.64, 0.05, 0.02, 1.8, (24, 80, 57)),
        (0.81, 0.04, 0.015, 3.0, (16, 54, 39)),
    ]

    specs: list[tuple[str, tuple[int, int], str, dict]] = [
        ("apps/hub-mobile/assets/images/hero.jpg", (770, 328), "JPEG", dict(sky_stops=sunrise_sky, ridge_colors=sunrise_ridges, sun=(0.76, 0.25, 0.18, (255, 232, 165)), mist=True)),
        ("apps/hub-mobile/assets/images/dest.jpg", (705, 183), "JPEG", dict(sky_stops=mist_sky, ridge_colors=mist_ridges, sun=(0.24, 0.26, 0.16, (255, 236, 190)), mist=True)),
        ("apps/hub-mobile/assets/images/hero2.jpg", (402, 400), "JPEG", dict(sky_stops=panorama_sky, ridge_colors=panorama_ridges, sun=(0.72, 0.24, 0.20, (252, 224, 148)), mist=True)),
        ("apps/web/public/images/tea-hills-sunrise.jpg", (655, 288), "JPEG", dict(sky_stops=sunrise_sky, ridge_colors=sunrise_ridges, sun=(0.78, 0.24, 0.18, (255, 228, 150)), mist=True)),
        ("apps/web/public/images/tea-hills-mist.jpg", (594, 319), "JPEG", dict(sky_stops=mist_sky, ridge_colors=mist_ridges, mist=True)),
        ("apps/web/public/images/tea-hills-rain.jpg", (2089, 753), "JPEG", dict(sky_stops=rain_sky, ridge_colors=rain_ridges, mist=True, rain=True)),
        ("apps/web/public/images/officer/tour-farmer-day.jpg", (655, 288), "JPEG", dict(sky_stops=sunrise_sky, ridge_colors=panorama_ridges, sun=(0.22, 0.26, 0.17, (255, 228, 160)))),
        ("apps/web/public/images/officer/tour-picking.jpg", (540, 960), "JPEG", dict(sky_stops=sunrise_sky, ridge_colors=sunrise_ridges, sun=(0.68, 0.20, 0.18, (255, 224, 145)), mist=True)),
        ("apps/web/public/images/officer/tour-tea-on-the-hill.jpg", (594, 319), "JPEG", dict(sky_stops=panorama_sky, ridge_colors=mist_ridges, sun=(0.74, 0.24, 0.15, (250, 232, 175)), mist=True)),
        ("apps/web/src/app/manager/dashboard/tea-garden.webp", (1432, 85), "WEBP", dict(sky_stops=panorama_sky, ridge_colors=panorama_ridges, sun=(0.86, 0.30, 0.24, (248, 224, 142)))),
        ("apps/web/src/app/manager/dashboard/tea-panorama.webp", (2172, 278), "WEBP", dict(sky_stops=panorama_sky, ridge_colors=sunrise_ridges, sun=(0.82, 0.26, 0.22, (255, 228, 150)), mist=True)),
        ("apps/web/src/app/manager/journal-approve/_components/journal-landscape.webp", (1672, 941), "WEBP", dict(sky_stops=mist_sky, ridge_colors=mist_ridges, sun=(0.78, 0.22, 0.16, (255, 236, 185)), mist=True)),
        ("apps/web/src/components/features/schedule/harvest-landscape.webp", (1672, 941), "WEBP", dict(sky_stops=sunrise_sky, ridge_colors=sunrise_ridges, sun=(0.74, 0.22, 0.17, (255, 226, 155)), mist=True)),
    ]

    for rel, (w, h), fmt, kwargs in specs:
        out = out_root / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        img = _draw_tea_hills(w, h, **kwargs)
        save_kw = {"quality": 86, "optimize": True} if fmt == "JPEG" else {"quality": 86}
        img.save(out, format=fmt, **save_kw)


def _make_special_rgb_assets(out_root: Path) -> None:
    # 1. sign-wood.webp (14x19 RGB warm wood grain)
    wood = Image.new("RGB", (14, 19), (122, 82, 48))
    wpx = wood.load()
    for y in range(19):
        for x in range(14):
            grain = int(12 * math.sin(y * 0.7 + x * 0.25))
            wpx[x, y] = (
                max(0, min(255, 126 + grain)),
                max(0, min(255, 84 + grain // 2)),
                max(0, min(255, 50 + grain // 3)),
            )
    wood_path = out_root / "apps/web/src/app/manager/dashboard/sign-wood.webp"
    wood_path.parent.mkdir(parents=True, exist_ok=True)
    wood.save(wood_path, format="WEBP", quality=90)

    # 2. tea-picker.webp (146x185 RGB stylised conical-hat tea picker in green hills)
    picker = _draw_tea_hills(
        146,
        185,
        sky_stops=[(0.0, (206, 228, 217)), (1.0, (124, 178, 146))],
        ridge_colors=[(0.55, 0.05, 0.02, 0.4, (45, 118, 84)), (0.76, 0.04, 0.015, 1.5, FOREST_MID)],
    ).convert("RGBA")
    pdraw = ImageDraw.Draw(picker)
    # Conical hat (nón lá) + tunic silhouette
    pdraw.polygon([(73, 62), (38, 92), (108, 92)], fill=AMBER_LIGHT, outline=AMBER_WARM)
    pdraw.ellipse((62, 90, 84, 110), fill=(235, 206, 178))
    pdraw.polygon([(48, 110), (98, 110), (106, 165), (40, 165)], fill=(41, 92, 112))
    pdraw.rounded_rectangle((78, 122, 110, 156), radius=6, fill=(160, 112, 64), outline=(104, 68, 36), width=2)
    _draw_leaf_shape(pdraw, 94, 118, 14, 6, -35, FOREST_BRIGHT, vein=MINT_SOFT, width=1)
    picker_path = out_root / "apps/web/src/app/manager/dashboard/tea-picker.webp"
    picker_path.parent.mkdir(parents=True, exist_ok=True)
    picker.convert("RGB").save(picker_path, format="WEBP", quality=88)

    # 3. tea-shoot.jpg (640x260 RGB close-up botanical tea shoot: 1 bud + 2 leaves)
    shoot = _vertical_gradient(640, 260, [(0.0, (22, 62, 46)), (1.0, (13, 38, 28))]).convert("RGBA")
    sdraw = ImageDraw.Draw(shoot)
    sdraw.ellipse((220, -40, 600, 240), fill=(48, 128, 90, 55))
    shoot = shoot.filter(ImageFilter.GaussianBlur(radius=14))
    sdraw = ImageDraw.Draw(shoot)
    # Main stem & shoot leaves
    sdraw.line((180, 235, 345, 125), fill=(88, 168, 110), width=7)
    _draw_leaf_shape(sdraw, 250, 165, 68, 24, -148, FOREST_BRIGHT, outline=(28, 92, 62), vein=MINT_SOFT, width=2)
    _draw_leaf_shape(sdraw, 355, 155, 76, 26, -20, (66, 184, 126), outline=(28, 92, 62), vein=MINT_SOFT, width=2)
    _draw_leaf_shape(sdraw, 352, 82, 44, 14, -76, (148, 224, 154), outline=(52, 138, 86), vein=WHITE, width=2)
    shoot_path = out_root / "apps/web/src/components/features/bulletin/tea-shoot.jpg"
    shoot_path.parent.mkdir(parents=True, exist_ok=True)
    shoot.convert("RGB").save(shoot_path, format="JPEG", quality=88, optimize=True)


def _make_handbook_pest_diagrams(out_root: Path) -> None:
    """Render four 70x60 pest-symptom botanical diagrams matching Handbook.tsx text."""
    specs = {
        "ray-xanh.jpg": "leafhopper",
        "bo-xit-muoi.jpg": "mosquito",
        "than-thu.jpg": "anthracnose",
        "phong-la.jpg": "blister",
    }
    for filename, kind in specs.items():
        # Render 2x at 140x120 then downsample smoothly to 70x60
        img = _vertical_gradient(140, 120, [(0.0, (232, 242, 235)), (1.0, (206, 226, 214))])
        draw = ImageDraw.Draw(img)
        _draw_leaf_shape(draw, 70, 62, 50, 24, -22, FOREST_BRIGHT, outline=FOREST_DEEP, vein=MINT_SOFT, width=2)
        if kind == "leafhopper":
            # Curled tip & brown scorched margin
            draw.arc((24, 34, 114, 92), start=320, end=45, fill=(148, 72, 28), width=6)
            draw.ellipse((92, 34, 114, 52), fill=(184, 110, 42))
        elif kind == "mosquito":
            # Black pinpoint feeding lesions on bud
            for bx, by in [(56, 56), (72, 52), (82, 64), (66, 68), (94, 52)]:
                draw.ellipse((bx - 4, by - 4, bx + 4, by + 4), fill=(42, 24, 18))
        elif kind == "anthracnose":
            # Concentric brown ring with yellow halo
            draw.ellipse((52, 42, 92, 78), fill=(235, 198, 72))
            draw.ellipse((58, 48, 86, 72), fill=(122, 64, 34))
        elif kind == "blister":
            # Pale raised blister spots
            for bx, by, r in [(54, 56, 11), (82, 52, 13)]:
                draw.ellipse((bx - r, by - r, bx + r, by + r), fill=(242, 247, 236), outline=(146, 184, 154), width=2)
        out = out_root / "apps/web/public/images/handbook" / filename
        out.parent.mkdir(parents=True, exist_ok=True)
        img.resize((70, 60), Image.Resampling.LANCZOS).save(out, format="JPEG", quality=90, optimize=True)


def _draw_rgba_supersampled(
    out_path: Path,
    size: tuple[int, int],
    painter: Callable[[ImageDraw.ImageDraw, int, int], None],
) -> None:
    """Draw vector illustration at 2x resolution on transparent RGBA and downsample."""
    w, h = size
    sw, sh = w * 2, h * 2
    canvas = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    painter(draw, sw, sh)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.resize((w, h), Image.Resampling.LANCZOS).save(out_path, format="WEBP", quality=90)


def _paint_sprig(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.line((w * 0.25, h * 0.85, w * 0.72, h * 0.28), fill=(*FOREST_MID, 255), width=max(4, w // 42))
    _draw_leaf_shape(d, w * 0.36, h * 0.62, w * 0.14, h * 0.08, -135, (*FOREST_BRIGHT, 255), vein=(*MINT_SOFT, 255), width=4)
    _draw_leaf_shape(d, w * 0.56, h * 0.55, w * 0.16, h * 0.09, -15, (*FOREST_MID, 255), vein=(*MINT_SOFT, 255), width=4)
    _draw_leaf_shape(d, w * 0.68, h * 0.26, w * 0.11, h * 0.055, -62, (*SAGE_LIGHT, 255), vein=(*WHITE, 230), width=3)


def _paint_certificate_doc(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    pad_x, pad_y = w * 0.14, h * 0.10
    d.rounded_rectangle((pad_x, pad_y, w - pad_x, h - pad_y), radius=24, fill=(*CREAM, 245), outline=(*SLATE_MID, 255), width=5)
    for row in range(3):
        yy = h * (0.30 + row * 0.16)
        d.rounded_rectangle((w * 0.22, yy, w * (0.64 - row * 0.06), yy + h * 0.05), radius=6, fill=(*SLATE_SOFT, 220))
    cx, cy, r = w * 0.74, h * 0.56, min(w, h) * 0.16
    d.polygon([(cx - r * 0.4, cy + r * 0.5), (cx - r * 0.6, cy + r * 1.4), (cx - r * 0.1, cy + r * 1.15)], fill=(*FOREST_MID, 255))
    d.polygon([(cx + r * 0.4, cy + r * 0.5), (cx + r * 0.6, cy + r * 1.4), (cx + r * 0.1, cy + r * 1.15)], fill=(*FOREST_DEEP, 255))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*AMBER_WARM, 255), outline=(*WHITE, 255), width=4)


def _paint_medal(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    cx, cy, r = w * 0.5, h * 0.46, min(w, h) * 0.25
    d.polygon([(cx - r * 0.65, cy - r * 1.2), (cx - r * 0.15, cy - r * 1.2), (cx, cy), (cx - r * 0.4, cy)], fill=(*FOREST_MID, 255))
    d.polygon([(cx + r * 0.65, cy - r * 1.2), (cx + r * 0.15, cy - r * 1.2), (cx, cy), (cx + r * 0.4, cy)], fill=(*SLATE_MID, 255))
    d.ellipse((cx - r, cy - r * 0.4, cx + r, cy + r * 1.6), fill=(*AMBER_WARM, 255), outline=(*AMBER_LIGHT, 255), width=6)
    d.ellipse((cx - r * 0.55, cy + r * 0.05, cx + r * 0.55, cy + r * 1.15), fill=(*AMBER_LIGHT, 255))


def _paint_zone_picker(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.rounded_rectangle((w * 0.12, h * 0.22, w * 0.88, h * 0.84), radius=28, fill=(*MINT_SOFT, 235), outline=(*FOREST_MID, 255), width=5)
    d.polygon([(w * 0.16, h * 0.52), (w * 0.48, h * 0.36), (w * 0.84, h * 0.48), (w * 0.84, h * 0.78), (w * 0.16, h * 0.78)], fill=(*SAGE_LIGHT, 230))
    d.line((w * 0.18, h * 0.62, w * 0.82, h * 0.42), fill=(*FOREST_MID, 210), width=5)
    cx, cy, r = w * 0.52, h * 0.36, w * 0.12
    d.polygon([(cx, cy + r * 1.7), (cx - r * 0.85, cy + r * 0.2), (cx + r * 0.85, cy + r * 0.2)], fill=(*FOREST_MID, 255))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*FOREST_BRIGHT, 255), outline=(*WHITE, 255), width=4)
    d.ellipse((cx - r * 0.38, cy - r * 0.38, cx + r * 0.38, cy + r * 0.38), fill=(*WHITE, 255))


def _paint_crate(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.rounded_rectangle((w * 0.18, h * 0.24, w * 0.82, h * 0.84), radius=20, fill=(*AMBER_LIGHT, 245), outline=(*AMBER_WARM, 255), width=5)
    d.line((w * 0.18, h * 0.44, w * 0.82, h * 0.44), fill=(*AMBER_WARM, 255), width=5)
    d.line((w * 0.18, h * 0.64, w * 0.82, h * 0.64), fill=(*AMBER_WARM, 255), width=5)
    d.rounded_rectangle((w * 0.38, h * 0.48, w * 0.62, h * 0.72), radius=8, fill=(*WHITE, 245), outline=(*SLATE_MID, 255), width=3)
    _draw_leaf_shape(d, w * 0.68, h * 0.22, w * 0.11, h * 0.09, -30, (*FOREST_BRIGHT, 255), vein=(*WHITE, 230), width=3)


def _paint_payment_coins(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.rounded_rectangle((w * 0.12, h * 0.20, w * 0.62, h * 0.82), radius=14, fill=(*CREAM, 245), outline=(*SLATE_MID, 255), width=4)
    for row in range(3):
        yy = h * (0.34 + row * 0.15)
        d.line((w * 0.20, yy, w * 0.52, yy), fill=(*SLATE_MID, 180), width=4)
    for step in range(3):
        yy = h * (0.64 - step * 0.12)
        d.ellipse((w * 0.52, yy, w * 0.86, yy + h * 0.22), fill=(*AMBER_LIGHT, 255), outline=(*AMBER_WARM, 255), width=4)


def _paint_baskets_and_hills(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.chord((w * 0.05, h * 0.40, w * 0.95, h * 1.25), start=180, end=360, fill=(*SAGE_LIGHT, 180))
    for bx in (w * 0.34, w * 0.64):
        bw, bh = min(w, h) * 0.24, min(w, h) * 0.20
        d.polygon([(bx - bw, h * 0.54), (bx + bw, h * 0.54), (bx + bw * 0.72, h * 0.54 + bh), (bx - bw * 0.72, h * 0.54 + bh)], fill=(*AMBER_LIGHT, 245), outline=(*AMBER_WARM, 255))
        _draw_leaf_shape(d, bx - bw * 0.25, h * 0.48, bw * 0.45, bh * 0.3, -25, (*FOREST_BRIGHT, 255), vein=(*MINT_SOFT, 255), width=2)
        _draw_leaf_shape(d, bx + bw * 0.25, h * 0.46, bw * 0.42, bh * 0.28, 22, (*FOREST_MID, 255), vein=(*MINT_SOFT, 255), width=2)


def _paint_clipboard(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.rounded_rectangle((w * 0.20, h * 0.16, w * 0.80, h * 0.90), radius=20, fill=(*CREAM, 245), outline=(*SLATE_MID, 255), width=5)
    d.rounded_rectangle((w * 0.35, h * 0.08, w * 0.65, h * 0.22), radius=10, fill=(*FOREST_MID, 255))
    for row in range(3):
        yy = h * (0.34 + row * 0.16)
        d.rounded_rectangle((w * 0.28, yy, w * 0.36, yy + h * 0.08), radius=4, fill=(*FOREST_BRIGHT, 255))
        d.rounded_rectangle((w * 0.41, yy + h * 0.02, w * 0.72, yy + h * 0.06), radius=4, fill=(*SLATE_SOFT, 240))


def _paint_reviewer_magnifier(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    _paint_clipboard(d, w, h)
    cx, cy, r = w * 0.64, h * 0.64, min(w, h) * 0.17
    d.line((cx + r * 0.7, cy + r * 0.7, cx + r * 1.4, cy + r * 1.4), fill=(*FOREST_DEEP, 255), width=12)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*MINT_SOFT, 225), outline=(*FOREST_MID, 255), width=8)


def _paint_scale(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.rounded_rectangle((w * 0.24, h * 0.56, w * 0.76, h * 0.86), radius=18, fill=(*SLATE_DARK, 245), outline=(*SLATE_SOFT, 255), width=4)
    d.ellipse((w * 0.36, h * 0.58, w * 0.64, h * 0.84), fill=(*CREAM, 255), outline=(*FOREST_MID, 255), width=4)
    d.line((w * 0.50, h * 0.71, w * 0.58, h * 0.63), fill=(*AMBER_WARM, 255), width=5)
    d.line((w * 0.50, h * 0.42, w * 0.50, h * 0.56), fill=(*SLATE_MID, 255), width=8)
    d.rounded_rectangle((w * 0.18, h * 0.34, w * 0.82, h * 0.44), radius=8, fill=(*FOREST_MID, 255))
    _draw_leaf_shape(d, w * 0.50, h * 0.24, w * 0.14, h * 0.08, -18, (*FOREST_BRIGHT, 255), vein=(*MINT_SOFT, 255), width=3)


def _paint_warehouse(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.polygon([(w * 0.12, h * 0.44), (w * 0.50, h * 0.16), (w * 0.88, h * 0.44)], fill=(*FOREST_MID, 245), outline=(*FOREST_DEEP, 255))
    d.rounded_rectangle((w * 0.16, h * 0.42, w * 0.84, h * 0.86), radius=12, fill=(*CREAM, 235), outline=(*SLATE_MID, 255), width=4)
    for col in range(3):
        cx = w * (0.24 + col * 0.19)
        d.rounded_rectangle((cx, h * 0.54, cx + w * 0.14, h * 0.78), radius=8, fill=(*AMBER_LIGHT, 255), outline=(*AMBER_WARM, 255), width=3)


def _paint_members(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    positions = [(0.30, 0.48), (0.50, 0.36), (0.70, 0.48)]
    d.line((w * 0.30, h * 0.56, w * 0.50, h * 0.44), fill=(*FOREST_BRIGHT, 200), width=5)
    d.line((w * 0.50, h * 0.44, w * 0.70, h * 0.56), fill=(*FOREST_BRIGHT, 200), width=5)
    for idx, (px, py) in enumerate(positions):
        r = min(w, h) * (0.11 if idx == 1 else 0.09)
        cx, cy = w * px, h * py
        color = FOREST_MID if idx == 1 else SLATE_MID
        d.chord((cx - r * 1.4, cy + r * 0.8, cx + r * 1.4, cy + r * 3.0), start=180, end=360, fill=(*color, 235))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*MINT_SOFT, 255), outline=(*color, 255), width=4)


def _paint_bottle(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.rounded_rectangle((w * 0.42, h * 0.14, w * 0.58, h * 0.28), radius=6, fill=(*SLATE_MID, 255))
    d.rounded_rectangle((w * 0.32, h * 0.26, w * 0.68, h * 0.86), radius=24, fill=(*MINT_SOFT, 240), outline=(*FOREST_MID, 255), width=5)
    d.rounded_rectangle((w * 0.36, h * 0.44, w * 0.64, h * 0.72), radius=10, fill=(*WHITE, 255))
    _draw_leaf_shape(d, w * 0.50, h * 0.58, w * 0.09, h * 0.07, -30, (*FOREST_BRIGHT, 255), vein=(*WHITE, 230), width=2)


def _paint_roaster(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.rounded_rectangle((w * 0.20, h * 0.32, w * 0.78, h * 0.74), radius=34, fill=(*SLATE_DARK, 245), outline=(*SLATE_SOFT, 255), width=5)
    d.ellipse((w * 0.58, h * 0.36, w * 0.82, h * 0.70), fill=(*AMBER_WARM, 255), outline=(*AMBER_LIGHT, 255), width=4)
    d.rectangle((w * 0.28, h * 0.74, w * 0.36, h * 0.88), fill=(*SLATE_MID, 255))
    d.rectangle((w * 0.62, h * 0.74, w * 0.70, h * 0.88), fill=(*SLATE_MID, 255))


def _paint_chart(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.rounded_rectangle((w * 0.12, h * 0.14, w * 0.88, h * 0.86), radius=24, fill=(*CREAM, 235), outline=(*SLATE_MID, 255), width=4)
    bars = [0.36, 0.56, 0.44, 0.72, 0.64]
    for i, bh in enumerate(bars):
        x0 = w * (0.20 + i * 0.125)
        y0 = h * (0.76 - bh * 0.52)
        color = FOREST_BRIGHT if i % 2 == 0 else SLATE_MID
        d.rounded_rectangle((x0, y0, x0 + w * 0.08, h * 0.76), radius=8, fill=(*color, 245))
    pts = [(w * (0.24 + i * 0.125), h * (0.72 - bh * 0.56)) for i, bh in enumerate(bars)]
    d.line(pts, fill=(*AMBER_WARM, 255), width=5)


def _paint_soft_hills_strip(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    steps = max(48, w // 12)
    for base_y, color, alpha in [(0.45, FOREST_MID, 145), (0.66, FOREST_BRIGHT, 190)]:
        pts = [(w * s / steps, h * (base_y + 0.16 * math.sin(s / steps * math.pi * 2.5))) for s in range(steps + 1)]
        d.polygon([(0, h)] + pts + [(w, h)], fill=(*color, alpha))


def _paint_harvest_icon(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.ellipse((w * 0.08, h * 0.08, w * 0.92, h * 0.92), fill=(*FOREST_MID, 240), outline=(*MINT_SOFT, 255), width=4)
    _draw_leaf_shape(d, w * 0.50, h * 0.50, w * 0.24, h * 0.14, -38, (*AMBER_LIGHT, 255), vein=(*FOREST_DEEP, 255), width=3)


def _paint_tea_basket(d: ImageDraw.ImageDraw, w: int, h: int) -> None:
    d.polygon([(w * 0.16, h * 0.42), (w * 0.84, h * 0.42), (w * 0.72, h * 0.86), (w * 0.28, h * 0.86)], fill=(*AMBER_LIGHT, 250), outline=(*AMBER_WARM, 255))
    d.arc((w * 0.28, h * 0.14, w * 0.72, h * 0.68), start=180, end=360, fill=(*AMBER_WARM, 255), width=6)
    _draw_leaf_shape(d, w * 0.42, h * 0.36, w * 0.11, h * 0.09, -20, (*FOREST_BRIGHT, 255), vein=(*MINT_SOFT, 255), width=2)
    _draw_leaf_shape(d, w * 0.58, h * 0.34, w * 0.12, h * 0.09, 25, (*FOREST_MID, 255), vein=(*MINT_SOFT, 255), width=2)


def _make_rgba_webp_assets(out_root: Path) -> None:
    items: list[tuple[str, tuple[int, int], Callable[[ImageDraw.ImageDraw, int, int], None]]] = [
        ("apps/web/src/app/_components/home-tea-sprig.webp", (420, 280), _paint_sprig),
        ("apps/web/src/app/manager/certificates/certificate-document.webp", (640, 228), _paint_certificate_doc),
        ("apps/web/src/app/manager/certificates/certificate-medal.webp", (240, 180), _paint_medal),
        ("apps/web/src/app/manager/farm-zones/_components/zone-picker.webp", (320, 370), _paint_zone_picker),
        ("apps/web/src/app/manager/inputs/supply-kit.webp", (280, 274), _paint_crate),
        ("apps/web/src/app/manager/inputs/supply-payment.webp", (200, 110), _paint_payment_coins),
        ("apps/web/src/app/manager/inputs/supply-pickers.webp", (430, 195), _paint_baskets_and_hills),
        ("apps/web/src/app/manager/journal-approve/_components/journal-clipboard.webp", (232, 232), _paint_clipboard),
        ("apps/web/src/app/manager/journal-approve/_components/journal-reviewer.webp", (400, 380), _paint_reviewer_magnifier),
        ("apps/web/src/app/manager/leaf-prices/price-coins.webp", (220, 153), _paint_payment_coins),
        ("apps/web/src/app/manager/leaf-tickets/ticket-harvest.webp", (800, 331), _paint_baskets_and_hills),
        ("apps/web/src/app/manager/leaf-tickets/ticket-scale.webp", (220, 192), _paint_scale),
        ("apps/web/src/app/manager/lots/lot-crate.webp", (320, 214), _paint_crate),
        ("apps/web/src/app/manager/lots/lot-warehouse.webp", (570, 292), _paint_warehouse),
        ("apps/web/src/app/manager/members/members-register.webp", (480, 320), _paint_clipboard),
        ("apps/web/src/app/manager/members/members-team.webp", (650, 325), _paint_members),
        ("apps/web/src/app/manager/pesticides/catalogue-basket.webp", (460, 189), _paint_baskets_and_hills),
        ("apps/web/src/app/manager/pesticides/catalogue-bottle.webp", (240, 181), _paint_bottle),
        ("apps/web/src/app/manager/processing/workshop-building.webp", (560, 183), _paint_warehouse),
        ("apps/web/src/app/manager/processing/workshop-roaster.webp", (256, 170), _paint_roaster),
        ("apps/web/src/app/manager/profile/profile-landscape.webp", (1320, 315), _paint_soft_hills_strip),
        ("apps/web/src/app/manager/settlements/settlement-calculator.webp", (650, 495), _paint_chart),
        ("apps/web/src/app/manager/settlements/settlement-clipboard.webp", (240, 179), _paint_clipboard),
        ("apps/web/src/components/features/report/report-chart.webp", (520, 287), _paint_chart),
        ("apps/web/src/components/features/schedule/harvest-hills.webp", (804, 78), _paint_soft_hills_strip),
        ("apps/web/src/components/features/schedule/harvest-icon.webp", (56, 56), _paint_harvest_icon),
        ("apps/web/src/components/features/schedule/tea-basket.webp", (297, 109), _paint_tea_basket),
    ]
    for rel, size, painter in items:
        _draw_rgba_supersampled(out_root / rel, size, painter)


def _generate_videos(out_root: Path) -> None:
    """Regenerate short-1..12.mp4 and short-1..12.jpg posters from project images."""
    img_dir = out_root / "apps/hub-mobile/assets/images"
    vid_dir = out_root / "apps/hub-mobile/assets/videos"
    sources = [
        img_dir / "hero.jpg",
        img_dir / "dest.jpg",
        img_dir / "hero2.jpg",
        img_dir / "products/prod-01.jpg",
        img_dir / "products/prod-02.jpg",
        img_dir / "products/prod-03.jpg",
        img_dir / "products/prod-04.jpg",
        img_dir / "products/prod-05.jpg",
    ]
    vid_dir.mkdir(parents=True, exist_ok=True)
    for idx in range(1, 13):
        src = sources[(idx - 1) % len(sources)]
        mp4 = vid_dir / f"short-{idx}.mp4"
        jpg = vid_dir / f"short-{idx}.jpg"
        pan_x = "iw/2-(iw/zoom/2)" if idx % 2 == 1 else "iw/2-(iw/zoom/2)+on*0.4"
        vf = (
            "scale=1080:1920:force_original_aspect_ratio=increase,"
            "crop=1080:1920,"
            f"zoompan=z='min(zoom+0.0012,1.15)':x='{pan_x}':y='ih/2-(ih/zoom/2)':"
            "d=150:s=540x960:fps=25,format=yuv420p"
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error",
                "-loop", "1", "-i", str(src), "-t", "6",
                "-vf", vf,
                "-c:v", "libx264", "-profile:v", "baseline", "-crf", "30",
                "-movflags", "+faststart", "-bitexact", "-an",
                str(mp4),
            ],
            check=True,
        )
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", str(mp4), "-frames:v", "1", "-q:v", "4",
                str(jpg),
            ],
            check=True,
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--videos", action="store_true", help="Also regenerate short-1..12 mp4 and poster files with ffmpeg")
    args = parser.parse_args()

    _make_landscape_assets(REPO_ROOT)
    _make_special_rgb_assets(REPO_ROOT)
    _make_handbook_pest_diagrams(REPO_ROOT)
    _make_rgba_webp_assets(REPO_ROOT)
    if args.videos:
        _generate_videos(REPO_ROOT)
    print(f"OK: generated 47 project illustrations{' and 24 demo clips/posters' if args.videos else ''}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
