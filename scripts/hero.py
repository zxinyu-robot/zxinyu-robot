#!/usr/bin/env python3
"""Render the profile hero banner (light + dark).

The right-hand motif reads as *one shared coordinate field, several constraint
layers, several embodied forms*:

  dashed outer ring   governing envelope (norms / right-of-way), with slot ticks
  solid mid arc       coordinated domain (shared reach), with a permission gap
  solid inner arc     individual reachable domain, with a permission gap
  centre person       the human the whole arrangement exists to protect
  four glyphs         humanoid · wheeled quadruped · carrier · rotorcraft
  thin spokes         negotiation channels back to the coordination layer

Each form owns a six-hour window, and the slot covering the *generation* hour is
drawn as active. A scheduled run keeps that within the hour, so the banner
tracks the clock without any client-side script.

Regenerate with: python3 scripts/hero.py
"""

from __future__ import annotations

import datetime as dt
import math
import pathlib
import re
import zoneinfo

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
TZ = zoneinfo.ZoneInfo("Asia/Shanghai")


def active_form(now: dt.datetime) -> str:
    """Which machine owns the current eight-hour window. The person is never scheduled."""
    hour = now.astimezone(TZ).hour
    if hour < 8:
        return "rotor"        # 00-08 air corridor
    if hour < 16:
        return "humanoid"     # 08-16
    return "quadruped"        # 16-24


def polar(radius: float, deg: float) -> tuple[float, float]:
    a = math.radians(deg)
    return CX + radius * math.cos(a), CY - radius * math.sin(a)


def arc(radius: float, start: float, end: float, sweep: int = 0) -> str:
    """Arc path between two angles (degrees, counter-clockwise)."""
    x1, y1 = polar(radius, start)
    x2, y2 = polar(radius, end)
    large = 1 if abs(end - start) > 180 else 0
    return f"M{x1:.2f} {y1:.2f} A{radius} {radius} 0 {large} {sweep} {x2:.2f} {y2:.2f}"


def glyph_person(x: float, y: float, color: str, w: float = 1.35, scale: float = 1.28) -> str:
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


def patrol(dist: float, dur: str, phase: float = 0.0) -> str:
    """Slide an element along its corridor and back, eased at both ends."""
    a, b = dist * (1 - phase), dist * (-1 + phase)
    return (
        f'<animateTransform attributeName="transform" type="translate" additive="sum" '
        f'values="0 0; {a:.1f} 0; {b:.1f} 0; 0 0" dur="{dur}" repeatCount="indefinite" '
        f'calcMode="spline" keySplines=".45 0 .55 1; .45 0 .55 1; .45 0 .55 1"/>'
    )


def glyph_robot(x: float, y: float, color: str, w: float = 1.35, scale: float = 1.28) -> str:
    """Humanoid machine: boxed head with antenna, plated torso, jointed limbs."""
    s = f'stroke="{color}" stroke-width="{w}" stroke-linecap="round" fill="none"'
    return (
        f'<g transform="translate({x:.1f} {y:.1f}) scale({scale})">'
        f'<circle cx="0" cy="-12.4" r="0.9" fill="{color}" stroke="none"/>'
        f'<line x1="0" y1="-11.6" x2="0" y2="-9" {s}/>'
        f'<rect x="-3.4" y="-9" width="6.8" height="4.6" rx="1.1" {s}/>'
        f'<rect x="-4" y="-3.6" width="8" height="6.4" rx="1.2" {s}/>'
        f'<line x1="-4" y1="-1.9" x2="-6.4" y2="1.4" {s}/>'
        f'<line x1="4" y1="-1.9" x2="6.4" y2="1.4" {s}/>'
        f'<line x1="-2" y1="2.8" x2="-2" y2="6.4" {s}/>'
        f'<line x1="2" y1="2.8" x2="2" y2="6.4" {s}/>'
        f'<line x1="-3.4" y1="6.6" x2="-1.4" y2="6.6" {s}/>'
        f'<line x1="1.4" y1="6.6" x2="3.4" y2="6.6" {s}/>'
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


def hero(theme: dict, now: dt.datetime) -> str:
    """Two stacked corridors: air above, ground below, a person on the ground.

    The air corridor carries the rotorcraft; the ground corridor carries the
    humanoid and the quadruped, standing at the same level as the person.
    Each machine taps in through a gate on its corridor, and each owns an
    eight-hour window. The person is never scheduled.
    """
    c = theme
    active = active_form(now)

    windows = {
        "rotor": "00–08",
        "humanoid": "08–16",
        "quadruped": "16–24",
    }

    # ---- field ----
    dots = "".join(
        f'<circle cx="{556 + i * 22}" cy="{16 + j * 24}" r="1.4" fill="{c["dot"]}"/>'
        for i in range(14) for j in range(9)
        if not (576 - 8 <= 556 + i * 22 <= 856 + 8 and 26 - 8 <= 16 + j * 24 <= 216 + 8)
    )
    field = (
        f'<rect x="576" y="26" width="280" height="190" rx="30" '
        f'stroke="{c["accent"]}" stroke-width="1" stroke-opacity=".32" stroke-dasharray="2 5" fill="none"/>'
    )

    # ---- corridors ----
    air_y, ground_y = 78.0, 206.0
    air = (
        f'<line x1="620" y1="{air_y}" x2="790" y2="{air_y}" stroke="{c["accent"]}" '
        f'stroke-width="1.2" stroke-opacity=".45" stroke-dasharray="4 5"/>'
    )
    ground = (
        f'<line x1="600" y1="{ground_y}" x2="830" y2="{ground_y}" '
        f'stroke="{c["line"]}" stroke-width="1.4" stroke-opacity=".9"/>'
        + "".join(
            f'<line x1="{x}" y1="{ground_y}" x2="{x - 4}" y2="{ground_y + 5}" '
            f'stroke="{c["line"]}" stroke-width="1" stroke-opacity=".7"/>'
            for x in range(606, 830, 14)
        )
    )

    # ---- the person, unscheduled, at ground level ----
    px, py = 706.0, ground_y - 6.6 * 2.0
    person = (
        f'<g>{glyph_person(px, py, c["accent"], w=1.6, scale=2.0)}'
        f'<animateTransform attributeName="transform" type="translate" additive="sum" '
        f'values="0 0; 0 -1.2; 0 0" dur="6.5s" repeatCount="indefinite" calcMode="spline" '
        f'keySplines=".45 0 .55 1; .45 0 .55 1"/></g>'
    )

    # ---- machines ----
    machines = [
        ("humanoid", 620.0, 1.5),
        ("quadruped", 800.0, 1.5),
    ]
    glyph_for = {"humanoid": glyph_robot, "quadruped": glyph_wheeled, "rotor": glyph_rotor}
    ground_drop = {"humanoid": 6.6, "quadruped": 5.7, "rotor": 0.0}

    parts = []
    for kind, mx, sc in machines:
        my = ground_y - ground_drop[kind] * sc
        travel = 26.0 if kind == "humanoid" else 22.0
        dur = "7s" if kind == "humanoid" else "8.5s"
        parts.append(
            f'<g>{glyph_for[kind](mx, my, c["accent"], scale=sc)}'
            f'{patrol(travel, dur, phase=0.5 if kind == "quadruped" else 0.0)}</g>'
        )
        parts.append(
            f'<rect x="{mx - 2.8:.1f}" y="{ground_y - 2.8:.1f}" width="5.6" height="5.6" '
            f'fill="{c["accent"] if kind == active else "none"}" stroke="{c["accent"]}" '
            f'stroke-width="1.2" stroke-opacity=".9"/>'
        )
        label_fill = c["accent"] if kind == active else c["muted"]
        parts.append(
            f'<text x="{mx:.1f}" y="{ground_y + 15:.1f}" font-family="{FONT}" font-size="9" '
            f'font-weight="700" fill="{label_fill}" text-anchor="middle" letter-spacing=".3">'
            f'{windows[kind]}</text>'
        )

    # ---- rotorcraft, above the ground layer ----
    rx_, ry_ = 706.0, 50.0
    parts.append(
        f'<g>{patrol(44.0, "11s")}'
        f'<g>{glyph_rotor(rx_, ry_, c["accent"], scale=1.5)}'
        f'<animateTransform attributeName="transform" type="translate" additive="sum" '
        f'values="0 0; 0 -3; 0 0" dur="3.6s" repeatCount="indefinite" calcMode="spline" '
        f'keySplines=".45 0 .55 1; .45 0 .55 1"/></g></g>'
    )
    parts.append(
        f'<rect x="{rx_ - 2.8:.1f}" y="{air_y - 2.8:.1f}" width="5.6" height="5.6" '
        f'fill="{c["accent"] if "rotor" == active else "none"}" stroke="{c["accent"]}" '
        f'stroke-width="1.2" stroke-opacity=".9"/>'
    )
    parts.append(
        f'<text x="{rx_:.1f}" y="34" font-family="{FONT}" font-size="9" font-weight="700" '
        f'fill="{c["accent"] if "rotor" == active else c["muted"]}" text-anchor="middle" '
        f'letter-spacing=".3">{windows["rotor"]}</text>'
    )
    parts.append(
        f'<line x1="{rx_:.1f}" y1="{air_y}" x2="{rx_:.1f}" y2="{ground_y - 22}" '
        f'stroke="{c["accent"]}" stroke-width="1" stroke-opacity=".22" stroke-dasharray="2 5"/>'
    )

    # ---- negotiation channel: the person is linked to every machine ----
    for mx in (620.0, 800.0):
        parts.append(
            f'<line x1="{px:.1f}" y1="{ground_y}" x2="{mx:.1f}" y2="{ground_y}" '
            f'stroke="{c["accent"]}" stroke-width="1" stroke-opacity=".2"/>'
        )

    # ---- unallocated airspace, still being negotiated ----
    parts.append(
        f'<path d="M756 {air_y} L790 {air_y}" stroke="{c["accent2"]}" stroke-width="3" '
        f'stroke-opacity=".7" stroke-linecap="round" stroke-dasharray="4 5" fill="none">'
        f'<animate attributeName="stroke-dashoffset" values="0;-18" dur="2.4s" repeatCount="indefinite"/>'
        f'</path>'
    )

    # ---- the active machine gets a floor glow ----
    glow_map = {"humanoid": (620.0, ground_y), "quadruped": (800.0, ground_y), "rotor": (rx_, air_y)}
    gx, gy = glow_map[active]
    pulse = (
        f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="4" fill="none" stroke="{c["accent"]}" stroke-width="1.4">'
        f'<animate attributeName="r" values="4;16;16" dur="2.8s" repeatCount="indefinite"/>'
        f'<animate attributeName="stroke-opacity" values=".55;0;0" dur="2.8s" repeatCount="indefinite"/>'
        f'</circle>'
    )
    glow = (
        f'<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="26" ry="5" fill="{c["accent"]}">'
        f'<animate attributeName="fill-opacity" values=".08;.26;.08" dur="3.2s" repeatCount="indefinite"/>'
        f'</ellipse>'
    )

    return f"""<svg width="880" height="230" viewBox="0 0 880 230" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Xinyu Zeng — cross-form autonomous coordination: a person on the ground layer, humanoid and quadruped beside them, rotorcraft above, each machine admitted through a gated time window (currently {active})">
  <defs>
    <linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{c["accent"]}"/>
      <stop offset="1" stop-color="{c["accent2"]}"/>
    </linearGradient>
  </defs>

  {dots}
  {field}
  {air}
  {ground}
  {''.join(parts)}
  {person}
  {glow}
  {pulse}

  <text x="26" y="48" font-family="{FONT}" font-size="13" font-weight="700" letter-spacing="4.2" fill="{c['accent']}">HELLO, I AM</text>
  <text x="24" y="98" font-family="{FONT}" font-size="42" font-weight="800" fill="{c['text']}">Xinyu Zeng</text>
  <text x="26" y="130" font-family="{FONT}" font-size="16" font-weight="700" fill="{c['text']}">Spatial Intelligence Representation AI</text>
  <text x="26" y="152" font-family="{FONT}" font-size="15" font-weight="500" fill="{c['muted']}">Human-Robot Collaborative Partnership</text>
  <rect x="24" y="162" width="96" height="2" rx="1" fill="url(#rule)"/>
{''.join(f'<rect x="{x:.1f}" y="172" width="{13 + len(t) * 7.2:.1f}" height="26" rx="13" fill="none" stroke="{c["line"]}"/>'
          f'<text x="{x + (13 + len(t) * 7.2) / 2:.1f}" y="189" font-family="{FONT}" font-size="11" fill="{c["muted"]}" text-anchor="middle">{t}</text>'
          for x, t in _chip_positions(["C++ / Python", "Voxel / Hash", "Edge Inference"]))}
</svg>
"""


def _chip_positions(labels: list[str]):
    x = 26.0
    for label in labels:
        width = 13 + len(label) * 7.2
        yield x, label
        x += width + 9


def bump_versions(stamp: str) -> None:
    for name in ("README.md", "README.en.md"):
        path = ROOT / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        new = re.sub(r"\?v=\d+", f"?v={stamp}", text)
        if new != text:
            path.write_text(new, encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc)
    changed = False
    for name, theme in THEMES.items():
        path = OUT / f"hero-{name}.svg"
        rendered = hero(theme, now)
        if path.exists() and path.read_text(encoding="utf-8") == rendered:
            continue
        path.write_text(rendered, encoding="utf-8")
        changed = True
        print(f"wrote {path.relative_to(ROOT)} ({len(rendered)} bytes)")

    if changed:
        bump_versions(now.astimezone(TZ).strftime("%Y%m%d%H%M"))
        print(f"active window: {active_form(now)} at {now.astimezone(TZ):%H:%M %Z}")
    else:
        print(f"hero unchanged (active: {active_form(now)})")


if __name__ == "__main__":
    main()
