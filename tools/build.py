"""Builds every graphic in the GitHub profile README in the Victor Studios aesthetic.

Self-contained: zero external fonts or local image paths required.
Run: python3 tools/build.py
Outputs go to assets/dark and assets/light (hero.svg and cta.svg are shared).
"""
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")

# Victor Studios palette
ORANGE = "#ff6a00"
INK = "#0b0c10"
CREAM = "#f7f0dc"
INDIGO_DEEP = "#1e1670"
PINK = "#f472b6"
VIOLET = "#a855f7"
CYAN = "#22d3ee"

THEMES = {
    "dark": dict(
        bg="#0e0f14",
        card="#13141b",
        card2="#181a23",
        line="rgba(255,255,255,0.09)",
        text="#f7f0dc",
        muted="#9aa0ad",
        chip="#1d1f2a",
        chiptext="#d9dbe2",
        tile="#1b1d27",
    ),
    "light": dict(
        bg="#fbf8f1",
        card="#ffffff",
        card2="#f6f1e4",
        line="rgba(11,12,16,0.10)",
        text="#0b0c10",
        muted="#5d6270",
        chip="#f2ecdd",
        chiptext="#2a2d36",
        tile="#f4efe3",
    ),
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def text_width(s, size, mono=False, spacing=0.0):
    factor = 0.60 if mono else 0.53
    w = 0.0
    for ch in s:
        if ch in "ilI.,'|:;! ":
            w += size * (0.34 if not mono else factor)
        elif ch in "MWmw@#%&":
            w += size * (0.78 if not mono else factor)
        elif ch.isupper():
            w += size * (0.64 if not mono else factor)
        else:
            w += size * factor
    return w + spacing * len(s)


def wrap(s, size, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_width(t, size) > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


class Svg:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.parts = []
        self.defs = []
        self.css = []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size, fill, weight=500, mono=False, anchor="start", spacing=0, extra="", cls=""):
        fam = FONT_MONO if mono else FONT_SANS
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        c = f' class="{cls}"' if cls else ""
        self.add(
            f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{ls}{c} {extra}>{escape(s)}</text>'
        )

    def render(self):
        style = f"<style>{''.join(self.css)}</style>" if self.css else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}">'
            f'<defs>{style}{"".join(self.defs)}</defs>'
            f'{"".join(self.parts)}</svg>'
        )


def save(svg, *path):
    p = os.path.join(OUT, *path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    data = svg.render() if isinstance(svg, Svg) else svg
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(data)
    return len(data)


# ---------------------------------------------------------------- crisp 24x24 vector icons

ICONS = {
    "globe": "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm6.9 6h-2.95a15.7 15.7 0 0 0-1.38-3.56A8.03 8.03 0 0 1 18.9 8ZM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96ZM4.26 14a8.2 8.2 0 0 1 0-4h3.38a16.5 16.5 0 0 0 0 4H4.26Zm.84 2h2.95c.32 1.25.78 2.45 1.38 3.56A7.99 7.99 0 0 1 5.1 16Zm2.95-8H5.1a7.99 7.99 0 0 1 4.33-3.56A15.7 15.7 0 0 0 8.05 8ZM12 19.96A14.1 14.1 0 0 1 10.09 16h3.82A14.1 14.1 0 0 1 12 19.96ZM14.34 14H9.66a14.7 14.7 0 0 1 0-4h4.68a14.7 14.7 0 0 1 0 4Zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95a8.03 8.03 0 0 1-4.33 3.56ZM16.36 14a16.5 16.5 0 0 0 0-4h3.38a8.2 8.2 0 0 1 0 4h-3.38Z",
    "linkedin": "M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77Z",
    "mail": "M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z",
    "github": "M12 2A10 10 0 0 0 2 12c0 4.42 2.87 8.17 6.84 9.5.5.08.66-.23.66-.5v-1.69c-2.77.6-3.36-1.34-3.36-1.34-.46-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.87 1.52 2.34 1.07 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.92 0-1.11.38-2 1.03-2.71-.1-.25-.45-1.29.1-2.64 0 0 .84-.27 2.75 1.02.79-.22 1.65-.33 2.5-.33.85 0 1.71.11 2.5.33 1.91-1.29 2.75-1.02 2.75-1.02.55 1.35.2 2.39.1 2.64.65.71 1.03 1.6 1.03 2.71 0 3.82-2.34 4.66-4.57 4.91.36.31.69.92.69 1.85V21c0 .27.16.59.67.5C19.14 20.16 22 16.42 22 12A10 10 0 0 0 12 2Z",
    "facebook": "M12 2.04c-5.5 0-10 4.49-10 10.02 0 5 3.66 9.15 8.44 9.9v-7H7.9v-2.9h2.54V9.85c0-2.51 1.49-3.89 3.78-3.89 1.09 0 2.23.19 2.23.19v2.47h-1.26c-1.24 0-1.63.77-1.63 1.56v1.88h2.78l-.45 2.9h-2.33v7a10 10 0 0 0 8.44-9.9c0-5.53-4.5-10.02-10-10.02Z",
    "instagram": "M7.8 2h8.4C19.4 2 22 4.6 22 7.8v8.4a5.8 5.8 0 0 1-5.8 5.8H7.8C4.6 22 2 19.4 2 16.2V7.8A5.8 5.8 0 0 1 7.8 2m-.2 2A3.6 3.6 0 0 0 4 7.6v8.8C4 18.39 5.61 20 7.6 20h8.8a3.6 3.6 0 0 0 3.6-3.6V7.6C20 5.61 18.39 4 16.4 4H7.6m9.65 1.5a1.25 1.25 0 0 1 1.25 1.25A1.25 1.25 0 0 1 17.25 8 1.25 1.25 0 0 1 16 6.75a1.25 1.25 0 0 1 1.25-1.25M12 7a5 5 0 0 1 5 5 5 5 0 0 1-5 5 5 5 0 0 1-5-5 5 5 0 0 1 5-5m0 2a3 3 0 0 0-3 3 3 3 0 0 0 3 3 3 3 0 0 0 3-3 3 3 0 0 0-3-3Z",
    "java": "M8.85 17.6s-1.08.63.77.84c2.24.25 3.39.22 5.86-.25 0 0 .65.41 1.56.76-5.54 2.38-12.54-.14-8.19-1.35zm-.68-3.1s-1.21.9.64 1.09c2.4.25 4.29.27 7.57-.36 0 0 .45.46 1.16.71-6.7 1.96-14.16.15-9.37-1.44zm5.26-5.17c1.37 1.58-.36 3-.36 3s3.48-1.8 1.88-4.05c-1.49-2.1-2.64-3.14 3.56-6.73 0 0-9.73 2.43-5.08 7.78zm6.72 10.61s.8.66-.88 1.17c-3.2.97-13.32 1.26-16.13.04-1.01-.44.89-1.05 1.49-1.18.62-.13.98-.11.98-.11-1.13-.8-7.3 1.56-3.13 2.24 11.36 1.84 20.71-.83 17.67-2.16zM9.4 11.31s-5.15 1.22-1.82 1.67c1.4.19 4.2.15 6.8-.07 2.13-.18 4.27-.56 4.27-.56s-.75.32-1.3.7c-5.23 1.38-15.34.74-12.43-.67 2.46-1.19 4.48-1.07 4.48-1.07zm9.23 5.15c5.32-2.76 2.86-5.42 1.14-5.06-.42.09-.61.17-.61.17s.16-.25.46-.35c3.41-1.2 6.03 3.54-1.1 5.42 0 0 .08-.07.11-.18zM14.66 2s2.95 2.95-2.8 7.49c-4.61 3.64-1.05 5.72 0 8.09-2.69-2.43-4.67-4.57-3.34-6.56 1.95-2.92 7.34-4.33 6.14-9.02z",
    "spring": "M20.2 3.8c-.6 1.4-1.5 2.5-2.6 3.3A9.5 9.5 0 0 0 4.3 18.2l-.8.8 1.4 1.4.8-.8A9.5 9.5 0 0 0 21 12c0-3.1-.3-5.8-.8-8.2zM8.5 17.5c-1.8-1.8-1.3-5.3 1.2-7.8 2.2-2.2 5.4-3.1 8.1-2.5-.5 2.7-1.6 5.6-3.8 7.8-2.1 2.1-4.2 2.9-5.5 2.5z",
    "code": "M8.7 16.6 4.1 12l4.6-4.6L7.3 6l-6 6 6 6 1.4-1.4zm6.6 0 4.6-4.6-4.6-4.6L16.7 6l6 6-6 6-1.4-1.4z",
    "server": "M4 4h16a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm0 10h16a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2zm2-7v2h2V7H6zm0 10v2h2v-2H6z",
    "mobile": "M16 1H8C6.34 1 5 2.34 5 4v16c0 1.66 1.34 3 3 3h8c1.66 0 3-1.34 3-3V4c0-1.66-1.34-3-3-3zm-4 20c-.83 0-1.5-.67-1.5-1.5S11.17 18 12 18s1.5.67 1.5 1.5S12.83 21 12 21zm5-4H7V4h10v13z",
    "desktop": "M21 3H3c-1.1 0-2 .9-2 2v11c0 1.1.9 2 2 2h7l-2 3v1h8v-1l-2-3h7c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm0 13H3V5h18v11z",
    "db": "M12 3C7.58 3 4 4.79 4 7v10c0 2.21 3.58 4 8 4s8-1.79 8-4V7c0-2.21-3.58-4-8-4zm0 2c3.87 0 6 1.5 6 2s-2.13 2-6 2-6-1.5-6-2 2.13-2 6-2zm0 14c-3.87 0-6-1.5-6-2v-2.23c1.61.78 3.72 1.23 6 1.23s4.39-.45 6-1.23V17c0 .5-2.13 2-6 2zm0-5c-3.87 0-6-1.5-6-2V9.77C7.61 10.55 9.72 11 12 11s4.39-.45 6-1.23V12c0 .5-2.13 2-6 2z",
    "bolt": "M11 21h-1l1-7H7.5c-.88 0-.33-.75-.31-.78C8.48 10.94 10.42 7.54 13.01 3h1l-1 7h3.51c.4 0 .62.19.4.66C12.97 17.55 11 21 11 21z",
    "layers": "M11.99 18.54 4.62 12.81 3 14.07l9 7 9-7-1.63-1.27-7.38 5.74zM12 16l7.36-5.73L21 9l-9-7-9 7 1.63 1.27L12 16z",
    "react": "M12 10.11c1.03 0 1.87.84 1.87 1.89 0 1-.84 1.85-1.87 1.85S10.13 13 10.13 12c0-1.05.84-1.89 1.87-1.89M7.37 20c.63.38 2.01-.2 3.6-1.7-.52-.59-1.03-1.23-1.51-1.9a22.7 22.7 0 0 1-2.4-.36c-.51 2.14-.32 3.61.31 3.96m.71-5.74-.29-.51c-.11.29-.22.58-.29.86.27.06.57.11.88.16l-.3-.51m6.54-.76.81-1.5-.81-1.5c-.3-.53-.62-1-.91-1.47C13.17 9 12.6 9 12 9s-1.17 0-1.71.03c-.29.47-.61.94-.91 1.47L8.57 12l.81 1.5c.3.53.62 1 .91 1.47.54.03 1.11.03 1.71.03s1.17 0 1.71-.03c.29-.47.61-.94.91-1.47M12 6.78c-.19.22-.39.45-.59.72h1.18c-.2-.27-.4-.5-.59-.72m0 10.44c.19-.22.39-.45.59-.72h-1.18c.2.27.4.5.59.72M16.62 4c-.62-.38-2 .2-3.59 1.7.52.59 1.03 1.23 1.51 1.9.82.08 1.63.2 2.4.36.51-2.14.32-3.61-.32-3.96m-.7 5.74.29.51c.11-.29.22-.58.29-.86-.27-.06-.57-.11-.88-.16l.3.51m1.45-7.05c1.47.84 1.63 3.05 1.01 5.63 2.54.75 4.37 1.99 4.37 3.68s-1.83 2.93-4.37 3.68c.62 2.58.46 4.79-1.01 5.63-1.46.84-3.45-.12-5.37-1.95-1.92 1.83-3.91 2.79-5.38 1.95-1.46-.84-1.62-3.05-1-5.63-2.54-.75-4.37-1.99-4.37-3.68s1.83-2.93 4.37-3.68c-.62-2.58-.46-4.79 1-5.63 1.47-.84 3.46.12 5.38 1.95 1.92-1.83 3.91-2.79 5.37-1.95Z",
    "android": "M17.6 9.48l1.84-3.18c.16-.31.04-.69-.26-.85a.637.637 0 0 0-.83.22l-1.88 3.24a11.43 11.43 0 0 0-8.94 0L5.65 5.67a.643.643 0 0 0-.87-.2c-.28.18-.37.54-.22.83L6.4 9.48A10.81 10.81 0 0 0 1 18h22a10.81 10.81 0 0 0-5.4-8.52zM7 15.25a1.25 1.25 0 1 1 0-2.5 1.25 1.25 0 0 1 0 2.5zm10 0a1.25 1.25 0 1 1 0-2.5 1.25 1.25 0 0 1 0 2.5z",
    "git": "M21.62 11.11l-8.73-8.73a1.31 1.31 0 0 0-1.85 0L9.22 4.2l2.3 2.3a1.55 1.55 0 0 1 1.97 1.98l2.22 2.22a1.56 1.56 0 1 1-.93.88l-2.07-2.07v5.45a1.56 1.56 0 1 1-1.28-.04V9.37a1.56 1.56 0 0 1-.85-2.05L8.31 5.05l-5.93 5.93a1.31 1.31 0 0 0 0 1.85l8.73 8.73c.51.51 1.34.51 1.85 0l8.66-8.66c.51-.51.51-1.34 0-1.79z",
    "chip": "M9 3v2H7a2 2 0 0 0-2 2v2H3v2h2v2H3v2h2v2a2 2 0 0 0 2 2h2v2h2v-2h2v2h2v-2h2a2 2 0 0 0 2-2v-2h2v-2h-2v-2h2V9h-2V7a2 2 0 0 0-2-2h-2V3h-2v2h-2V3H9zm0 6h6v6H9V9z",
}


def draw_icon(name, x, y, size, fill):
    d = ICONS.get(name, ICONS["code"])
    s = size / 24.0
    return f'<path transform="translate({x} {y}) scale({s:.4f})" d="{d}" fill="{fill}"/>'


# ---------------------------------------------------------------- hero (shared)

def hero():
    W, H = 1280, 560
    s = Svg(W, H)
    s.defs.append(f'''
<clipPath id="frame"><rect width="{W}" height="{H}" rx="28"/></clipPath>
<radialGradient id="gIndigo" cx="0.22" cy="0.05" r="0.75">
  <stop offset="0" stop-color="#3b22b8" stop-opacity="0.95"/>
  <stop offset="0.45" stop-color="{INDIGO_DEEP}" stop-opacity="0.55"/>
  <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
</radialGradient>
<radialGradient id="gOrange" cx="0.68" cy="1.05" r="0.58">
  <stop offset="0" stop-color="{ORANGE}" stop-opacity="0.75"/>
  <stop offset="0.5" stop-color="#b8430a" stop-opacity="0.25"/>
  <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
</radialGradient>
<radialGradient id="gHalo" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="{ORANGE}" stop-opacity="0.50"/>
  <stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="gName" x1="0" x2="1">
  <stop offset="0" stop-color="{ORANGE}"/>
  <stop offset="0.55" stop-color="{PINK}"/>
  <stop offset="1" stop-color="{VIOLET}"/>
</linearGradient>
<pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse">
  <path d="M48 0H0V48" fill="none" stroke="#ffffff" stroke-opacity="0.045"/>
</pattern>''')

    s.css.append('''
.up{opacity:0;animation:up .9s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.float{animation:float 6s ease-in-out infinite}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
.pulse{animation:pulse 2s ease-out infinite;transform-origin:center;transform-box:fill-box}
@keyframes pulse{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(2.6)}}
''')

    s.add('<g clip-path="url(#frame)">')
    s.add(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    s.add(f'<rect width="{W}" height="{H}" fill="url(#grid)"/>')
    s.add(f'<rect width="{W}" height="{H}" fill="url(#gIndigo)"/>')
    s.add(f'<rect width="{W}" height="{H}" fill="url(#gOrange)"/>')

    # Right-side glow + modern architecture/code window
    s.add('<circle cx="1020" cy="310" r="260" fill="url(#gHalo)"/>')
    s.add('<rect x="815" y="138" width="410" height="310" rx="22" fill="#12131a" fill-opacity="0.92" stroke="#ffffff" stroke-opacity="0.14"/>')
    s.add('<circle cx="842" cy="162" r="5" fill="#ff5f56"/><circle cx="860" cy="162" r="5" fill="#ffbd2e"/><circle cx="878" cy="162" r="5" fill="#27c93f"/>')
    s.text(1202, 166, "SystemArchitecture.java", 12, "#9aa0ad", weight=500, mono=True, anchor="end")
    s.add('<line x1="815" y1="184" x2="1225" y2="184" stroke="#ffffff" stroke-opacity="0.08"/>')

    code_lines = [
        ("@SpringBootApplication", "#ff7a33"),
        ("public class KishanEngine {", "#f7f0dc"),
        ("  stack = [Java, React, Android];", "#22d3ee"),
        ("  focus = \"Scalable Systems\";", "#a855f7"),
        ("  status = State.READY_TO_SHIP;", "#4ade80"),
        ("}", "#f7f0dc"),
    ]
    for idx, (cl, col) in enumerate(code_lines):
        s.text(840, 218 + idx * 28, cl, 14, col, weight=500, mono=True)

    # Metrics mini-cards inside right terminal
    s.add('<rect x="838" y="384" width="174" height="44" rx="12" fill="#ffffff" fill-opacity="0.05" stroke="#ffffff" stroke-opacity="0.1"/>')
    s.text(852, 411, "REST + WebSockets", 12, CREAM, weight=600, mono=True)
    s.add('<rect x="1024" y="384" width="178" height="44" rx="12" fill="#ffffff" fill-opacity="0.05" stroke="#ffffff" stroke-opacity="0.1"/>')
    s.text(1038, 411, "Clean Architecture", 12, ORANGE, weight=600, mono=True)

    # Floating chips around the right panel
    chips = [
        ("Spring Boot", "spring", 755, 114, 0),
        ("React Native", "react", 1075, 108, 1.5),
        ("Jakarta EE", "java", 752, 422, 3),
        ("Android", "android", 1102, 464, 4.5),
    ]
    for label, ic, x, y, d in chips:
        w = int(text_width(label, 16) + 56)
        s.add(
            f'<g class="float" style="animation-delay:-{d}s">'
            f'<rect x="{x}" y="{y}" width="{w}" height="42" rx="21" fill="#171822" fill-opacity="0.92" stroke="#ffffff" stroke-opacity="0.18"/>'
            + draw_icon(ic, x + 15, y + 11, 20, ORANGE)
        )
        s.text(x + 42, y + 26, label, 16, CREAM, weight=600)
        s.add("</g>")

    # Top bar
    s.add(f'<rect x="48" y="40" width="48" height="48" rx="14" fill="{ORANGE}"/>')
    s.text(72, 72, "KC", 22, "#ffffff", weight=800, anchor="middle")
    s.text(112, 61, "KISHAN CHIRANTHA", 15, CREAM, weight=600, mono=True, spacing=3)
    s.text(112, 82, "github.com/kishan-chirantha", 13, "#b9b3c9", weight=500, mono=True)

    s.add('<g><rect x="928" y="44" width="304" height="40" rx="20" fill="#000" fill-opacity="0.38" stroke="#ffffff" stroke-opacity="0.16"/>')
    s.add('<circle cx="952" cy="64" r="5" fill="#25d366"/><circle class="pulse" cx="952" cy="64" r="5" fill="#25d366"/></g>')
    s.text(968, 69, "Open for internships &amp; projects", 15, CREAM, weight=500)

    # Headline
    s.add('<g class="up" style="animation-delay:.1s">')
    s.text(56, 158, "FULL-STACK + ENTERPRISE ENGINEERING", 15, ORANGE, weight=600, mono=True, spacing=3)
    s.add('</g><g class="up" style="animation-delay:.25s">')
    s.text(52, 260, "Hi, I'm", 98, CREAM, weight=800, spacing=-3)
    mx = 52 + text_width("Hi, I'm ", 98, spacing=-3)
    s.text(mx, 260, "Kishan", 98, "url(#gName)", weight=800, spacing=-3)
    s.add("</g>")

    # Typewriter line
    prefix = "I design &amp; build "
    s.text(56, 322, "I design & build ", 31, "#d6d2e4", weight=500)
    px = 56 + text_width("I design & build ", 31)
    phrases = [
        "enterprise Java backends",
        "full-stack web platforms",
        "Android & React Native apps",
        "production POS systems",
    ]
    period, slot = 16, 4
    for i, ph in enumerate(phrases):
        widths = [text_width(ph[:k], 31) for k in range(len(ph) + 1)]
        n = len(ph)
        t_type, t_hold, t_del = 1.6, 3.0, 3.6
        vals, keys = [], []
        for k in range(n + 1):
            vals.append(widths[k])
            keys.append(t_type * k / n)
        vals.append(widths[n])
        keys.append(t_hold)
        for k in range(n, -1, -1):
            vals.append(widths[k])
            keys.append(t_hold + (t_del - t_hold) * (n - k) / n)
        vals.append(0)
        keys.append(period)
        kt = ";".join(f"{k / period:.4f}" for k in keys)
        vv = ";".join(f"{v:.1f}" for v in vals)
        s.defs.append(
            f'<clipPath id="tw{i}"><rect x="{px:.1f}" y="290" height="44" width="0">'
            f'<animate attributeName="width" values="{vv}" keyTimes="{kt}" calcMode="discrete" dur="{period}s" begin="{i * slot}s" repeatCount="indefinite"/></rect></clipPath>'
        )
        s.add(f'<g clip-path="url(#tw{i})">')
        s.text(px, 322, ph, 31, ORANGE, weight=600)
        s.add("</g>")
        cx = ";".join(f"{px + v + 3:.1f}" for v in vals)
        s.add(
            f'<rect x="-20" y="296" width="3" height="34" fill="{ORANGE}" opacity="0">'
            f'<animate attributeName="x" values="{cx}" keyTimes="{kt}" calcMode="discrete" dur="{period}s" begin="{i * slot}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{t_del / period:.4f};{t_del / period + 0.001:.4f};1" calcMode="discrete" dur="{period}s" begin="{i * slot}s" repeatCount="indefinite"/></rect>'
        )

    # Intro
    for j, ln in enumerate([
        "Software Engineering undergraduate building practical, scalable",
        "web, mobile, and enterprise applications with clean architecture.",
    ]):
        s.text(56, 374 + j * 30, ln, 20, "#b9b3c9", weight=400)

    # Stats boxes
    stats = [("4+", "YEARS CODING"), ("18+", "REPOSITORIES"), ("10+", "FULL-STACK APPS"), ("B.ENG", "SE UNDERGRAD")]
    for k, (n, lab) in enumerate(stats):
        x = 56 + k * 168
        s.add(f'<g class="up" style="animation-delay:{.5 + k * .12:.2f}s">')
        s.add(f'<rect x="{x}" y="446" width="152" height="80" rx="16" fill="#ffffff" fill-opacity="0.06" stroke="#ffffff" stroke-opacity="0.12"/>')
        s.text(x + 18, 488, n, 32, CREAM, weight=800)
        s.text(x + 18, 512, lab, 11, "#b9b3c9", weight=500, mono=True, spacing=1.5)
        s.add("</g>")

    s.add("</g>")
    s.add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="28" fill="none" stroke="#ffffff" stroke-opacity="0.10"/>')
    return s


# ---------------------------------------------------------------- themed pieces

def section(t, num, label, title, note):
    W, H = 1280, 116
    s = Svg(W, H)
    s.defs.append(
        f'<linearGradient id="ln" x1="0" x2="1">'
        f'<stop offset="0" stop-color="{ORANGE}"/>'
        f'<stop offset="0.35" stop-color="{ORANGE}" stop-opacity="0.25"/>'
        f'<stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/></linearGradient>'
    )
    s.text(4, 34, f"{num} / {label}", 15, ORANGE, weight=600, mono=True, spacing=3)
    s.text(0, 86, title, 44, t["text"], weight=800, spacing=-1)
    s.text(W - 4, 86, note, 18, t["muted"], weight=400, anchor="end")
    s.add(f'<rect x="0" y="108" width="{W}" height="2" fill="url(#ln)"/>')
    return s


def card_frame(s, t, w, h, r=24):
    s.defs.append(f'<clipPath id="cf"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>')
    s.add(f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{r}" fill="{t["card"]}" stroke="{t["line"]}"/>')


def chip_row(s, t, x, y, items, size=13):
    for it in items:
        w = int(text_width(it, size, mono=True) + 22)
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="14" fill="{t["chip"]}"/>')
        s.text(x + 11, y + 19, it, size, t["chiptext"], weight=500, mono=True)
        x += w + 8
    return x


def draw_preview_art(s, kind, w, h, accent):
    """Draws rich UI mockup previews inside product and work cards."""
    s.add(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#0e0f15"/>')
    s.defs.append(
        f'<radialGradient id="pvGlow" cx="0.8" cy="0.2" r="0.8">'
        f'<stop offset="0" stop-color="{accent}" stop-opacity="0.35"/>'
        f'<stop offset="1" stop-color="#0e0f15" stop-opacity="0"/></radialGradient>'
    )
    s.add(f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#pvGlow)"/>')

    if kind == "carelink":
        # Mobile pharmacy UI mockup
        s.add('<rect x="116" y="24" width="180" height="270" rx="24" fill="#171923" stroke="#ffffff" stroke-opacity="0.16" stroke-width="1.5"/>')
        s.add(f'<rect x="132" y="46" width="148" height="58" rx="12" fill="{accent}" fill-opacity="0.22" stroke="{accent}" stroke-opacity="0.5"/>')
        s.text(144, 70, "CareLink Rx", 13, CREAM, weight=700)
        s.text(144, 90, "Order #204 • In Transit", 10, "#9aa0ad", mono=True)
        for row in range(3):
            ry = 118 + row * 48
            s.add(f'<rect x="132" y="{ry}" width="148" height="38" rx="10" fill="#ffffff" fill-opacity="0.06"/>')
            s.add(f'<circle cx="150" cy="{ry + 19}" r="8" fill="{accent}"/>')
            s.add(f'<rect x="166" y="{ry + 12}" width="72" height="6" rx="3" fill="#f7f0dc" fill-opacity="0.7"/>')
            s.add(f'<rect x="166" y="{ry + 23}" width="46" height="5" rx="2.5" fill="#9aa0ad" fill-opacity="0.5"/>')

    elif kind == "trustway":
        # Multi-step web platform mockup
        s.add('<rect x="34" y="34" width="344" height="240" rx="16" fill="#161822" stroke="#ffffff" stroke-opacity="0.14"/>')
        s.add('<circle cx="52" cy="52" r="4" fill="#ff5f56"/><circle cx="66" cy="52" r="4" fill="#ffbd2e"/><circle cx="80" cy="52" r="4" fill="#27c93f"/>')
        for step in range(4):
            sx = 62 + step * 76
            col = accent if step < 3 else "#2a2d3a"
            s.add(f'<rect x="{sx}" y="76" width="58" height="6" rx="3" fill="{col}"/>')
        s.text(62, 114, "Overseas Candidate Profile", 14, CREAM, weight=700)
        s.add('<rect x="62" y="130" width="288" height="34" rx="8" fill="#ffffff" fill-opacity="0.06"/>')
        s.add('<rect x="62" y="174" width="180" height="34" rx="8" fill="#ffffff" fill-opacity="0.06"/>')
        s.add(f'<rect x="254" y="174" width="96" height="34" rx="8" fill="{accent}"/>')
        s.text(302, 195, "Verify →", 12, "#0b0c10", weight=700, anchor="middle")

    elif kind == "liveena":
        # Desktop POS checkout mockup
        s.add('<rect x="28" y="30" width="356" height="248" rx="14" fill="#151720" stroke="#ffffff" stroke-opacity="0.14"/>')
        s.add('<rect x="44" y="48" width="204" height="212" rx="10" fill="#ffffff" fill-opacity="0.04"/>')
        for r in range(4):
            ry = 64 + r * 38
            s.add(f'<rect x="56" y="{ry}" width="110" height="8" rx="4" fill="#f7f0dc" fill-opacity="0.65"/>')
            s.add(f'<rect x="192" y="{ry}" width="42" height="8" rx="4" fill="{accent}"/>')
        s.add(f'<rect x="260" y="48" width="108" height="96" rx="10" fill="{accent}" fill-opacity="0.2" stroke="{accent}" stroke-opacity="0.5"/>')
        s.text(314, 84, "TOTAL", 10, "#9aa0ad", mono=True, anchor="middle")
        s.text(314, 114, "Rs 4,850", 16, CREAM, weight=800, anchor="middle")
        s.add(f'<rect x="260" y="156" width="108" height="44" rx="10" fill="{accent}"/>')
        s.text(314, 182, "F2 • PAY", 12, "#ffffff", weight=700, mono=True, anchor="middle")

    else:
        # Clean architecture / schematic preview for Selected Work cards
        s.add('<rect x="34" y="28" width="344" height="210" rx="14" fill="#161822" stroke="#ffffff" stroke-opacity="0.13"/>')
        s.add(f'<rect x="56" y="50" width="116" height="32" rx="8" fill="{accent}" fill-opacity="0.2" stroke="{accent}" stroke-opacity="0.5"/>')
        s.text(114, 70, kind.upper(), 11, CREAM, weight=700, mono=True, anchor="middle")
        s.add('<rect x="56" y="102" width="136" height="52" rx="10" fill="#ffffff" fill-opacity="0.05" stroke="#ffffff" stroke-opacity="0.1"/>')
        s.add('<rect x="218" y="102" width="136" height="52" rx="10" fill="#ffffff" fill-opacity="0.05" stroke="#ffffff" stroke-opacity="0.1"/>')
        s.add(f'<line x1="192" y1="128" x2="218" y2="128" stroke="{accent}" stroke-width="2"/>')
        s.add('<rect x="56" y="170" width="298" height="44" rx="10" fill="#ffffff" fill-opacity="0.04"/>')
        s.add(f'<circle cx="78" cy="192" r="6" fill="{accent}"/>')
        s.add('<rect x="96" y="188" width="160" height="8" rx="4" fill="#f7f0dc" fill-opacity="0.55"/>')


def product_card(t, name, art_kind, tagline, chips, url_label, accent):
    W, H = 412, 560
    s = Svg(W, H)
    card_frame(s, t, W, H)
    s.add('<g clip-path="url(#cf)">')
    draw_preview_art(s, art_kind, W, 309, accent)
    s.add("</g>")
    s.add(f'<rect x="0" y="309" width="{W}" height="1" fill="{t["line"]}"/>')
    s.add(f'<rect x="28" y="336" width="8" height="30" rx="4" fill="{accent}"/>')
    s.text(48, 362, name, 30, t["text"], weight=800, spacing=0.5)
    for j, ln in enumerate(wrap(tagline, 17, W - 56)[:3]):
        s.text(28, 398 + j * 25, ln, 17, t["muted"], weight=400)
    chip_row(s, t, 28, 470, chips)
    s.text(28, 532, url_label, 17, ORANGE, weight=600)
    s.add(f'<path d="M{W - 50} 520 l12 0 m0 0 l0 12 m0 -12 l-14 14" stroke="{ORANGE}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    return s


def service_card(t, title, desc, icons, foot):
    W, H = 412, 236
    s = Svg(W, H)
    card_frame(s, t, W, H, 22)
    x = 26
    for ic in icons:
        s.add(f'<rect x="{x}" y="26" width="52" height="52" rx="14" fill="{t["tile"]}" stroke="{t["line"]}"/>')
        s.add(draw_icon(ic, x + 14, 40, 24, ORANGE))
        x += 62
    s.text(26, 116, title, 22, t["text"], weight=700)
    for j, ln in enumerate(wrap(desc, 16, W - 52)[:2]):
        s.text(26, 146 + j * 23, ln, 16, t["muted"], weight=400)
    s.add(f'<rect x="26" y="188" width="{W - 52}" height="1" fill="{t["line"]}"/>')
    s.text(26, 216, foot, 13, ORANGE, weight=600, mono=True, spacing=1)
    s.add(f'<path d="M{W - 42} 202 l9 0 m0 0 l0 9 m0 -9 l-11 11" stroke="{ORANGE}" stroke-width="2" fill="none" stroke-linecap="round"/>')
    return s


def work_card(t, title, kind, tag_key):
    W, H = 412, 336
    s = Svg(W, H)
    card_frame(s, t, W, H, 22)
    s.add('<g clip-path="url(#cf)">')
    draw_preview_art(s, tag_key, W, 266, ORANGE)
    s.add("</g>")
    s.add(f'<rect x="0" y="266" width="{W}" height="1" fill="{t["line"]}"/>')
    s.text(24, 306, title, 20, t["text"], weight=700)
    s.text(W - 24, 306, kind, 12, t["muted"], weight=500, mono=True, anchor="end", spacing=1)
    return s


def pill(t, label, ic):
    w = int(text_width(label, 16) + 66)
    s = Svg(w, 46)
    s.add(f'<rect x="0.5" y="0.5" width="{w - 1}" height="45" rx="23" fill="{t["card"]}" stroke="{t["line"]}"/>')
    s.add(draw_icon(ic, 18, 13, 20, ORANGE))
    s.text(46, 29, label, 16, t["text"], weight=600)
    return s


def now_strip(t):
    W, H = 1280, 76
    s = Svg(W, H)
    s.css.append(
        ".pulse{animation:pulse 2s ease-out infinite;transform-origin:center;transform-box:fill-box}"
        "@keyframes pulse{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(2.6)}}"
    )
    s.add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="38" fill="{t["card"]}" stroke="{t["line"]}"/>')
    s.add(f'<rect x="14" y="14" width="96" height="48" rx="24" fill="{ORANGE}"/>')
    s.text(62, 44, "NOW", 16, "#ffffff", weight=700, mono=True, anchor="middle", spacing=3)
    s.add('<circle cx="140" cy="38" r="5" fill="#25d366"/><circle class="pulse" cx="140" cy="38" r="5" fill="#25d366"/>')
    msg = "Building enterprise Java & full-stack systems. Open for Software Engineering internships & projects."
    s.text(160, 44, msg, 18, t["text"], weight=500)
    return s


def stack(t):
    W, H = 1280, 150
    items = [
        ("java", "Java"),
        ("spring", "Spring Boot"),
        ("layers", "Hibernate"),
        ("server", "Jakarta EE"),
        ("code", "Laravel"),
        ("code", "JavaScript"),
        ("code", "TypeScript"),
        ("react", "React"),
        ("react", "React Native"),
        ("android", "Android"),
        ("desktop", "Electron"),
        ("db", "MySQL"),
        ("bolt", "Firebase"),
        ("db", "SQLite"),
        ("git", "Git"),
        ("github", "GitHub"),
        ("chip", "ESP32"),
    ]
    step = 132
    span = step * len(items)
    s = Svg(W, H)
    s.defs.append(
        f'<clipPath id="sc"><rect width="{W}" height="{H}" rx="24"/></clipPath>'
        f'<linearGradient id="edge" x1="0" x2="1">'
        f'<stop offset="0" stop-color="{t["card"]}"/>'
        f'<stop offset="0.07" stop-color="{t["card"]}" stop-opacity="0"/>'
        f'<stop offset="0.93" stop-color="{t["card"]}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{t["card"]}"/></linearGradient>'
    )
    s.css.append(f".mq{{animation:mq 36s linear infinite}}@keyframes mq{{from{{transform:translateX(0)}}to{{transform:translateX(-{span}px)}}}}")
    s.add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="24" fill="{t["card"]}" stroke="{t["line"]}"/>')
    s.add('<g clip-path="url(#sc)"><g class="mq">')
    for rep in range(2):
        for k, (ic, lab) in enumerate(items):
            x = 30 + rep * span + k * step
            s.add(f'<rect x="{x}" y="26" width="64" height="64" rx="18" fill="{t["tile"]}" stroke="{t["line"]}"/>')
            s.add(draw_icon(ic, x + 18, 44, 28, ORANGE))
            s.text(x + 32, 120, lab, 13, t["muted"], weight=500, mono=True, anchor="middle")
    s.add("</g></g>")
    s.add(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="24" fill="url(#edge)"/>')
    return s


def cta():
    W, H = 1280, 300
    s = Svg(W, H)
    s.defs.append(f'''
<clipPath id="cc"><rect width="{W}" height="{H}" rx="28"/></clipPath>
<radialGradient id="ca" cx="0.15" cy="0" r="0.8">
  <stop offset="0" stop-color="#3b22b8" stop-opacity="0.9"/>
  <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
</radialGradient>
<radialGradient id="cb" cx="0.85" cy="1.1" r="0.7">
  <stop offset="0" stop-color="{ORANGE}" stop-opacity="0.8"/>
  <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
</radialGradient>
<pattern id="cg" width="48" height="48" patternUnits="userSpaceOnUse">
  <path d="M48 0H0V48" fill="none" stroke="#fff" stroke-opacity="0.045"/>
</pattern>
<linearGradient id="cn" x1="0" x2="1">
  <stop offset="0" stop-color="{ORANGE}"/>
  <stop offset="0.55" stop-color="{PINK}"/>
  <stop offset="1" stop-color="{VIOLET}"/>
</linearGradient>''')
    s.css.append(".sh{animation:sh 3.2s ease-in-out infinite}@keyframes sh{0%,100%{transform:translateX(0)}50%{transform:translateX(6px)}}")
    s.add(
        f'<g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="{INK}"/><rect width="{W}" height="{H}" fill="url(#cg)"/>'
        f'<rect width="{W}" height="{H}" fill="url(#ca)"/><rect width="{W}" height="{H}" fill="url(#cb)"/></g>'
    )
    s.text(64, 92, "HAVE A PROJECT OR ROLE IN MIND?", 16, ORANGE, weight=600, mono=True, spacing=3)
    s.text(60, 168, "Let's build it", 72, CREAM, weight=800, spacing=-2)
    s.text(60 + text_width("Let's build it ", 72, spacing=-2), 168, "together.", 72, "url(#cn)", weight=800, spacing=-2)
    s.text(64, 222, "Enterprise Java backends, full-stack web platforms, mobile apps, and POS systems.", 20, "#c9c3d8", weight=400)
    bx, by = 960, 196
    s.add(f'<g class="sh"><rect x="{bx}" y="{by}" width="256" height="60" rx="30" fill="{ORANGE}"/>')
    s.text(bx + 34, by + 38, "Get in touch", 21, "#ffffff", weight=600)
    s.add(f'<path d="M{bx + 206} {by + 24} l12 0 m0 0 l0 12 m0 -12 l-14 14" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>')
    s.text(1216, 92, "kishanchirantha01@gmail.com", 15, "#c9c3d8", weight=500, mono=True, anchor="end")
    s.add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="28" fill="none" stroke="#fff" stroke-opacity="0.1"/>')
    return s


# ---------------------------------------------------------------- content

PRODUCTS = [
    (
        "carelink",
        "CARELINK",
        "carelink",
        "M-commerce pharmacy delivery Android app with prescription uploads, live tracking, and chat.",
        ["Java", "Spring Boot", "Android", "Firebase"],
        "View on GitHub",
        "#3b82f6",
    ),
    (
        "trustway",
        "TRUSTWAY",
        "trustway",
        "Industry web platform with multi-step registration workflows and a RESTful Eloquent backend.",
        ["React", "Vite", "Laravel", "MySQL"],
        "View on GitHub",
        "#4ade80",
    ),
    (
        "liveena",
        "LIVEENA POS",
        "liveena",
        "Production grocery Point of Sale desktop app with keyboard-driven checkout and bill reopening.",
        ["Electron", "React", "TypeScript"],
        "View on GitHub",
        PINK,
    ),
]

SERVICES = [
    ("backend", "Enterprise Java & APIs", "Scalable RESTful APIs and backend services built with Java, Spring Boot, Hibernate, and Jakarta EE.", ["java", "spring"]),
    ("fullstack", "Full-stack web platforms", "End-to-end responsive web applications combining React frontends with Java or Laravel backends.", ["react", "code"]),
    ("mobile", "Android & mobile apps", "Native Android applications and cross-platform mobile apps built with React Native and Firebase.", ["android", "mobile"]),
    ("pos", "POS & desktop software", "High-speed retail billing, inventory management, and reporting software using Electron and Java.", ["desktop", "layers"]),
    ("database", "Database engineering", "Normalized schemas, optimized SQL queries, and reliable persistence with MySQL, JPA, and Hibernate.", ["db", "server"]),
    ("realtime", "Real-time & IoT systems", "WebSocket communication, GoF design patterns, and ESP32 microcontroller control interfaces.", ["bolt", "chip"]),
]

WORK = [
    ("smartcity", "SmartCity360", "DESIGN PATTERNS", "GoF Architecture"),
    ("toko", "Toko Chat App", "REAL-TIME MOBILE", "WebSockets"),
    ("techmart", "TechMart Online", "JAKARTA EE", "JMS + Payara"),
    ("cbcbank", "CBC Banking System", "FINTECH DESKTOP", "JasperReports"),
    ("smoothy", "Mr. Smoothy POS", "RETAIL SYSTEM", "Java Swing"),
    ("robotarm", "4-Motor Robotic Arm", "IOT & HARDWARE", "ESP32 + React"),
]

PILLS = [
    ("linkedin", "LinkedIn", "linkedin"),
    ("email", "Email", "mail"),
    ("github", "GitHub", "github"),
    ("facebook", "Facebook", "facebook"),
    ("instagram", "Instagram", "instagram"),
]


def main():
    sizes = {}
    sizes["hero.svg"] = save(hero(), "hero.svg")
    sizes["cta.svg"] = save(cta(), "cta.svg")
    for name, t in THEMES.items():
        sizes[f"{name}/now"] = save(now_strip(t), name, "now.svg")
        for key, label, title, note in [
            ("01", "PRODUCTS", "Products & systems I've built", "Designed, built and shipped"),
            ("02", "SERVICES", "What I can do for you", "Backend, web, mobile & desktop"),
            ("03", "SELECTED WORK", "Selected engineering work", "Source code & case studies on GitHub"),
            ("04", "STACK", "Tools I ship with", "Languages, frameworks & databases"),
            ("05", "ACTIVITY", "Building in public", "Updated daily by GitHub Actions"),
        ]:
            sizes[f"{name}/s{key}"] = save(section(t, key, label, title, note), name, f"s{key}.svg")
        for slug, nm, art, tag, chips, url, acc in PRODUCTS:
            sizes[f"{name}/p-{slug}"] = save(product_card(t, nm, art, tag, chips, url, acc), name, f"p-{slug}.svg")
        for slug, title, desc, icons in SERVICES:
            sizes[f"{name}/sv-{slug}"] = save(service_card(t, title, desc, icons, "GET IN TOUCH"), name, f"sv-{slug}.svg")
        for slug, title, kind, tag_key in WORK:
            sizes[f"{name}/w-{slug}"] = save(work_card(t, title, kind, tag_key), name, f"w-{slug}.svg")
        for slug, label, ic in PILLS:
            sizes[f"{name}/l-{slug}"] = save(pill(t, label, ic), name, f"l-{slug}.svg")
        sizes[f"{name}/stack"] = save(stack(t), name, "stack.svg")
    total = sum(sizes.values())
    print(f"Generated {len(sizes)} SVGs ({total / 1024:.1f} KB total) in assets/")


if __name__ == "__main__":
    main()