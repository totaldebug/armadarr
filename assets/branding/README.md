# Armadarr - Brand & Logo Assets

The Armadarr mark features a minimalist armored armadillo wearing a `*arr` pirate tricorn hat with the Home Assistant house emblem and firing a cyan media play-button burst - bringing together smart-home control, the `*arr` ecosystem, and firepower for your media empire.

## Colours

### Core Surfaces & Accents

| Role | Hex | RGB | Usage |
| --- | --- | --- | --- |
| Deep Navy (Dark Panel) | `#192531` | `rgb(25, 37, 49)` | Icon background, dark wordmark panel, light-theme wordmark primary text |
| Light Panel | `#f4f7fa` | `rgb(244, 247, 250)` | Light wordmark banner background |
| Light Panel Border | `#dde5ed` | `rgb(221, 229, 237)` | Subtle 1-2px light banner outline on white backgrounds |
| Firepower Cyan (Primary) | `#39bbed` | `rgb(57, 187, 237)` | Armor accent bands, play-button burst, accent rule, dark-theme `ARR` highlight |
| Firepower Cyan (Highlight) | `#8fdcf6` | `rgb(143, 220, 246)` | Upper armor cyan sheen / glow highlights |
| Firepower Cyan (Shade) | `#32a5d4` | `rgb(50, 165, 212)` | Lower armor cyan shading |
| Firepower Cyan (Light Text) | `#1998ce` | `rgb(25, 152, 206)` | High-contrast `ARR` highlight on light surfaces |

### Mascot & Typography Neutrals

| Role | Hex | RGB | Usage |
| --- | --- | --- | --- |
| Text Primary (Dark BG) | `#edf2f7` | `rgb(237, 242, 247)` | `ARMAD` wordmark on dark backgrounds |
| Subtitle (Dark BG) | `#9fb0bd` | `rgb(159, 176, 189)` | Tagline text on dark backgrounds |
| Subtitle (Light BG) | `#4d6073` | `rgb(77, 96, 115)` | Tagline text on light backgrounds |
| Armor Silver (Light) | `#d9dde6` | `rgb(217, 221, 230)` | Primary armored shell plates and highlights |
| Armor Silver (Mid) | `#95a5b4` | `rgb(149, 165, 180)` | Secondary armor shading and blaster barrel |
| Snout & Detail Slate | `#7c8d9d` | `rgb(124, 141, 157)` | Snout, blaster grip, and muted metallic shadows |
| Tricorn Slate | `#2e4054` | `rgb(46, 64, 84)` | Pirate tricorn hat body |

## Typography & Geometry

- **Wordmark**: Bold uppercase geometric sans-serif (`ARMAD` in primary text colour, `ARR` in Firepower Cyan), tracked slightly open.
- **Tagline**: `Providing the firepower for your media empire.`
- **Accent Rule**: Rounded horizontal pill bar in `#39bbed` aligned beneath the start of the wordmark.
- **Corner Radii**:
  - Square icon (`512x512`): `104px` (~20% squircle radius) with transparent outer corners.
  - Horizontal wordmark (`900x260` / `1800x520`): `18px` / `36px` rounded corners with transparent outer corners.

## Files

| File | Use |
| --- | --- |
| `armadarr-icon-dark.png` | Square app/integration icon source (`512x512`) |
| `armadarr-wordmark-dark.png` | Horizontal wordmark + tagline source for dark backgrounds (`1800x520`) |
| `armadarr-wordmark-light.png` | Horizontal wordmark + tagline source for light backgrounds (`1800x520`) |
| `assets/icon.png`, `assets/icon@2x.png` | `256x256` / `512x512` - Home Assistant brands convention |
| `assets/icon-{48,64,128,256,512}.png` | Favicon and multi-size raster icons |
| `assets/logo.png`, `assets/logo@2x.png` | Wordmark raster for dark backgrounds (`900x260` / `1800x520`) |
| `assets/logo-light.png` | Wordmark raster for light backgrounds (`900x260`) |
| `custom_components/armadarr/brand/*.png` | Local Home Assistant integration brand assets (`icon.png`, `icon@2x.png`, `logo.png`, `logo@2x.png`, `dark_logo.png`, `dark_logo@2x.png`) |
| `build_assets.py` | Regenerates all PNGs in `assets/` and `custom_components/armadarr/brand/` using Pillow |

## Rebuilding Assets

Run the build script from anywhere in the repository using the project's dev environment:

```bash
uv run python assets/branding/build_assets.py
```

## Home Assistant Brands

Armadarr ships local brand images under `custom_components/armadarr/brand/` for Home Assistant's built-in custom integration branding support (`icon.png`, `icon@2x.png`, `logo.png`, `logo@2x.png`, `dark_logo.png`, and `dark_logo@2x.png`).
The `icon.png` / `icon@2x.png` and `logo.png` / `logo@2x.png` outputs in `assets/` also follow the `home-assistant/brands` repository conventions for `custom_integrations/armadarr/`.
