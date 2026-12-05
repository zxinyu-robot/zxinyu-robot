#!/usr/bin/env python3
"""Render the profile hero banner (light + dark).

The right-hand motif reads as *one shared coordinate field, several constraint
layers, several embodied forms*:

  dashed outer ring   governing envelope (norms / right-of-way), with slot ticks
  solid mid arc       coordinated domain (shared reach), with a permission gap
  solid inner arc     individual reachable domain, with a permission gap
  centre square       coordination / governance layer, not a single agent
  four glyphs         humanoid · wheeled quadruped · carrier · rotorcraft
  thin spokes         negotiation channels back to the coordination layer

Regenerate with: python3 scripts/hero.py
"""

from __future__ import annotations

import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "brand"
FONT = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

THEMES = {
    "light": {
        "text": "#1f2328", "muted": "#57606a", "line": "#d8dee4",
        "accent": "#0d7f76", "accent2": "#2563eb", "dot": "#c8d1d9",
    },
    "dark": {
        "text": "#e6edf3", "muted": "#9198a1", "line": "#30363d",
        "accent": "#5eead4", "accent2": "#93c5fd", "dot": "#2b3440",
    },
}

CX, CY = 742.0, 112.0


def polar(radius: float, deg: float) -> tuple[float, float]:
    a = math.radians(deg)
    return CX + radius * math.cos(a), CY - radius * math.sin(a)


def arc(radius: float, start: float, end: float, sweep: int = 0) -> str:
    """Arc path between two angles (degrees, counter-clockwise)."""
    x1, y1 = polar(radius, start)
    x2, y2 = polar(radius, end)
    large = 1 if abs(end - start) > 180 else 0
    return f"M{x1:.2f} {y1:.2f} A{radius} {radius} 0 {large} {sweep} {x2:.2f} {y2:.2f}"


def glyph_humanoid(x: float, y: float, color: str, w: float = 1.35, scale: float = 1.28) -> str:
    s = f'stroke="{color}" stroke-width="{w}" stroke-linecap="round" fill="none"'
    return (
        f'<g transform="translate({x:.1f} {y:.1f}) scale({scale})">'
        f'<circle cx="0" cy="-7.6" r="2.1" {s}/>'
        f'<line x1="0" y1="-5.4" x2="0" y2="0.4" {s}/>'
        f'<line x1="-3.2" y1="-2.8" x2="3.2" y2="-2.8" {s}/>'
        f'<line x1="0" y1="0.4" x2="-2.4" y2="5.2" {s}/>'
        f'<line x1="0" y1="0.4" x2="2.4" y2="5.2" {s}/>'
        f"</g>"
    )


def glyph_wheeled(x: float, y: float, color: str, w: float = 1.35, scale: float = 1.28) -> str:
    s = f'stroke="{color}" stroke-width="{w}" stroke-linecap="round" fill="none"'
    return (
        f'<g transform="translate({x:.1f} {y:.1f}) scale({scale})">'
        f'<line x1="-4.6" y1="-1.2" x2="4.6" y2="-1.2" {s}/>'
        f'<line x1="-4.6" y1="-1.2" x2="-4.6" y2="-4.6" {s}/>'
        f'<line x1="4.6" y1="-1.2" x2="4.6" y2="-4.6" {s}/>'
        f'<circle cx="-3.2" cy="2.2" r="2.1" {s}/>'
        f'<circle cx="3.2" cy="2.2" r="2.1" {s}/>'
        f"</g>"
    )


def glyph_carrier(x: float, y: float, color: str, w: float = 1.35, scale: float = 1.28) -> str:
    s = f'stroke="{color}" stroke-width="{w}" stroke-linecap="round" fill="none"'
    return (
        f'<g transform="translate({x:.1f} {y:.1f}) scale({scale})">'
        f'<rect x="-4" y="-6" width="8" height="5.4" rx="1" {s}/>'
        f'<line x1="-4" y1="-0.6" x2="4" y2="-0.6" {s}/>'
        f'<circle cx="-2.1" cy="2.2" r="1.9" {s}/>'
        f'<circle cx="2.1" cy="2.2" r="1.9" {s}/>'
        f"</g>"
    )


def glyph_rotor(x: float, y: float, color: str, w: float = 1.35, scale: float = 1.28) -> str:
    s = f'stroke="{color}" stroke-width="{w}" stroke-linecap="round" fill="none"'
    arms = "".join(
        f'<line x1="0" y1="0" x2="{dx}" y2="{dy}" {s}/>'
        f'<circle cx="{dx}" cy="{dy}" r="1.7" {s}/>'
        for dx, dy in ((4.6, -2.9), (-4.6, -2.9), (4.6, 2.9), (-4.6, 2.9))
    )
    return (
        f'<g transform="translate({x:.1f} {y:.1f}) scale({scale})">'
        f'<circle cx="0" cy="0" r="1.5" {s}/>{arms}</g>'
    )


def hero(theme: dict) -> str:
    """Compose the banner: shared field, governing envelope, allocated slots."""
    c = theme
    # (angle, form, allocated window) — the clockwise sweep reads as a schedule
    angles = [
        (128, "humanoid", "06–09"),
        (52, "wheeled", "09–12"),
        (305, "rotor", "12–15"),
        (214, "carrier", "15–18"),
    ]
    radius_env, radius_agent = 104, 74

    # dot field: keep it outside the envelope so the diagram stays legible
    dots = []
    for i in range(16):
        for j in range(9):
            x, y = 560 + i * 21, 18 + j * 24
            if math.hypot(x - CX, y - CY) > radius_env + 14:
                dots.append(f'<circle cx="{x}" cy="{y}" r="1.4" fill="{c["dot"]}"/>')

    # each form owns a bounded slot on the envelope
    slots, ticks, spokes, gates, glyphs, windows = [], [], [], [], [], []
    for deg, kind, window in angles:
        slots.append(
            f'<path d="{arc(radius_env, deg - 11, deg + 11, sweep=1)}" stroke="{c["accent"]}" '
            f'stroke-width="3.2" stroke-opacity=".75" stroke-linecap="round" fill="none"/>'
        )
        ax, ay = polar(radius_agent, deg)
        gx, gy = polar(radius_env, deg)
        sx, sy = polar(radius_env, deg)
        spokes.append(
            f'<line x1="{CX}" y1="{CY}" x2="{sx:.1f}" y2="{sy:.1f}" '
            f'stroke="{c["accent"]}" stroke-width="1" stroke-opacity=".18"/>'
        )
        gates.append(
            f'<rect x="{gx - 2.8:.1f}" y="{gy - 2.8:.1f}" width="5.6" height="5.6" '
            f'fill="none" stroke="{c["accent"]}" stroke-width="1.2" stroke-opacity=".9"/>'
        )
        glyph = {
            "humanoid": glyph_humanoid,
            "wheeled": glyph_wheeled,
            "rotor": glyph_rotor,
            "carrier": glyph_carrier,
        }[kind]
        glyphs.append(glyph(ax, ay, c["accent"]))

        wx, wy = polar(radius_env + 13, deg)
        windows.append(
            f'<text x="{wx:.1f}" y="{wy + 3:.1f}" font-family="{FONT}" font-size="9" font-weight="700" '
            f'fill="{c["muted"]}" text-anchor="middle" letter-spacing=".3">{window}</text>'
        )

    graduations = "".join(
        f'<line x1="{polar(radius_env - 4, d)[0]:.1f}" y1="{polar(radius_env - 4, d)[1]:.1f}" '
        f'x2="{polar(radius_env + 2, d)[0]:.1f}" y2="{polar(radius_env + 2, d)[1]:.1f}" '
        f'stroke="{c["muted"]}" stroke-width="1" stroke-opacity=".28"/>'
        for d in range(0, 360, 15)
    )
    # an occupancy still being negotiated: dashed, between two allocated slots
    pending = (
        f'<path d="{arc(radius_env, 254, 276, sweep=1)}" stroke="{c["accent2"]}" stroke-width="3" '
        f'stroke-opacity=".75" stroke-linecap="round" stroke-dasharray="4 4" fill="none"/>'
    )

    return f"""<svg width="880" height="230" viewBox="0 0 880 230" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Xinyu Zeng — cross-form autonomous coordination: one shared field, labelled right-of-way windows per form, and one occupancy still under negotiation">
  <defs>
    <linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{c["accent"]}"/>
      <stop offset="1" stop-color="{c["accent2"]}"/>
    </linearGradient>
  </defs>

  {''.join(dots)}

  <line x1="{CX - 132}" y1="{CY}" x2="{CX + 132}" y2="{CY}" stroke="{c["line"]}" stroke-width="1" stroke-opacity=".45"/>
  <line x1="{CX}" y1="{CY - 132}" x2="{CX}" y2="{CY + 132}" stroke="{c["line"]}" stroke-width="1" stroke-opacity=".45"/>

  <circle cx="{CX}" cy="{CY}" r="{radius_env}" stroke="{c["accent"]}" stroke-width="1"
          stroke-opacity=".38" stroke-dasharray="2 5" fill="none"/>
  {graduations}

  {''.join(spokes)}
  {''.join(slots)}
  {pending}
  {''.join(ticks)}
  {''.join(windows)}
  {''.join(gates)}
  {''.join(glyphs)}

  <rect x="{CX - 7}" y="{CY - 7}" width="14" height="14" rx="2.5"
        stroke="{c["accent"]}" stroke-width="1.5" fill="none"/>
  <circle cx="{CX}" cy="{CY}" r="2" fill="{c["accent"]}"/>

  <text x="26" y="48" font-family="{FONT}" font-size="13" font-weight="700" letter-spacing="4.2" fill="{c['accent']}">HELLO, I AM</text>
  <text x="24" y="98" font-family="{FONT}" font-size="42" font-weight="800" fill="{c['text']}">Xinyu Zeng</text>
  <text x="26" y="132" font-family="{FONT}" font-size="16" font-weight="600" fill="{c['text']}">Cross-form autonomous coordination · Spatial intelligence · Reliable autonomy</text>
  <text x="26" y="156" font-family="{FONT}" font-size="13" fill="{c['muted']}">Shared spatial state, permission-bounded collaboration, and runtimes that stay explainable under failure.</text>
  <rect x="24" y="166" width="120" height="2" rx="1" fill="url(#rule)"/>
{''.join(f'<rect x="{x:.1f}" y="176" width="{13 + len(t) * 7.2:.1f}" height="26" rx="13" fill="none" stroke="{c["line"]}"/>'
          f'<text x="{x + (13 + len(t) * 7.2) / 2:.1f}" y="193" font-family="{FONT}" font-size="11" fill="{c["muted"]}" text-anchor="middle">{t}</text>'
          for x, t in _chip_positions(["ROS 2", "C++ / Python", "LiDAR–IMU SLAM", "Edge AI", "Policy Learning"]))}
</svg>
"""


def _chip_positions(labels: list[str]):
    x = 26.0
    for label in labels:
        width = 13 + len(label) * 7.2
        yield x, label
        x += width + 9


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        path = OUT / f"hero-{name}.svg"
        path.write_text(hero(theme), encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
