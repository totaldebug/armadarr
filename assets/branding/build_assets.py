#!/usr/bin/env python3
"""
Build Armadarr branding PNGs at the sizes a HACS/HA integration needs.

Usage:
    uv run python assets/branding/build_assets.py
Requires:
    Pillow (included in the project's dev environment via Home Assistant)
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

BRANDING_DIR = Path(__file__).resolve().parent
REPO_ROOT = BRANDING_DIR.parent.parent
DEFAULT_BRAND_DIR = REPO_ROOT / "custom_components" / "armadarr" / "brand"

ICON_SIZES = (48, 64, 128, 256, 512)


def _save_resized(
    source: Image.Image, destination: Path, size: tuple[int, int]
) -> None:
    """Resize an image to the target dimensions and write it as an optimized PNG."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    resized = (
        source if source.size == size else source.resize(size, Image.Resampling.LANCZOS)
    )
    resized.save(destination, format="PNG", optimize=True)


def build_assets(
    branding_dir: Path = BRANDING_DIR,
    brand_dir: Path = DEFAULT_BRAND_DIR,
) -> None:
    """Generate branding assets from source PNGs and update the HA brand folder."""
    out_dir = branding_dir / "assets"
    out_dir.mkdir(parents=True, exist_ok=True)
    brand_dir.mkdir(parents=True, exist_ok=True)

    icon_source = branding_dir / "armadarr-icon-dark.png"
    wordmark_dark_source = branding_dir / "armadarr-wordmark-dark.png"
    wordmark_light_source = branding_dir / "armadarr-wordmark-light.png"

    with Image.open(icon_source) as icon_img:
        icon_rgba = icon_img.convert("RGBA")

        # Square icon sizes - HA brands uses icon.png (256) and icon@2x.png (512)
        for size in ICON_SIZES:
            _save_resized(icon_rgba, out_dir / f"icon-{size}.png", (size, size))

        _save_resized(icon_rgba, out_dir / "icon.png", (256, 256))
        _save_resized(icon_rgba, out_dir / "icon@2x.png", (512, 512))

        # Home Assistant local brand directory (custom_components/armadarr/brand/)
        _save_resized(icon_rgba, brand_dir / "icon.png", (256, 256))
        _save_resized(icon_rgba, brand_dir / "icon@2x.png", (512, 512))
        if not wordmark_light_source.exists():
            _save_resized(icon_rgba, brand_dir / "logo.png", (256, 256))
            _save_resized(icon_rgba, brand_dir / "logo@2x.png", (512, 512))

    # Wordmarks for README / HACS / HA local brand usage.
    # HA brands convention: logo.png is light theme, dark_logo.png is dark theme,
    # with shortest side 128-256px (1x) and 256-512px (@2x).
    if wordmark_dark_source.exists():
        with Image.open(wordmark_dark_source) as wordmark_dark_img:
            wordmark_dark_rgba = wordmark_dark_img.convert("RGBA")
            _save_resized(wordmark_dark_rgba, out_dir / "logo.png", (900, 260))
            _save_resized(wordmark_dark_rgba, out_dir / "logo@2x.png", (1800, 520))
            _save_resized(wordmark_dark_rgba, brand_dir / "dark_logo.png", (450, 130))
            _save_resized(
                wordmark_dark_rgba, brand_dir / "dark_logo@2x.png", (900, 260)
            )

    if wordmark_light_source.exists():
        with Image.open(wordmark_light_source) as wordmark_light_img:
            wordmark_light_rgba = wordmark_light_img.convert("RGBA")
            _save_resized(wordmark_light_rgba, out_dir / "logo-light.png", (900, 260))
            _save_resized(wordmark_light_rgba, brand_dir / "logo.png", (450, 130))
            _save_resized(wordmark_light_rgba, brand_dir / "logo@2x.png", (900, 260))

    sys.stdout.write(f"Wrote assets to {out_dir} and {brand_dir}\n")


if __name__ == "__main__":
    build_assets()
