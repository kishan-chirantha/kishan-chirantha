import html
import os

THEMES = {
    "light": {
        "bg": "#FFFFFF",
        "card": "#FAFAFA",
        "card_alt": "#F4F4F5",
        "border": "#E4E4E7",
        "text": "#09090B",
        "muted": "#52525B",
        "subtle": "#71717A",
        "accent": "#2563EB",
        "accent_bg": "#EFF6FF",
        "accent_border": "#BFDBFE",
        "pill_bg": "#F4F4F5",
        "pill_border": "#E4E4E7",
        "green": "#16A34A",
        "cta_bg": "#09090B",
        "cta_text": "#FFFFFF",
        "cta_sub": "#A1A1AA",
        "btn_bg": "#2563EB",
        "btn_text": "#FFFFFF",
    },
    "dark": {
        "bg": "#0D1117",
        "card": "#131820",
        "card_alt": "#161B22",
        "border": "#262C36",
        "text": "#F4F4F5",
        "muted": "#A1A1AA",
        "subtle": "#71717A",
        "accent": "#38BDF8",
        "accent_bg": "#0C2D48",
        "accent_border": "#1E3A5F",
        "pill_bg": "#1C2128",
        "pill_border": "#30363D",
        "green": "#22C55E",
        "cta_bg": "#131820",
        "cta_text": "#F4F4F5",
        "cta_sub": "#A1A1AA",
        "btn_bg": "#38BDF8",
        "btn_text": "#09090B",
    },
}

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def write_svg(theme: str, filename: str, content: str) -> None:
    out_dir = os.path.join("assets", theme)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, filename), "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")


def make_hero(t: dict) -> str:
    tags = ["Java", "Spring Boot", "Jakarta EE", "React & React Native", "Android", "MySQL & Firebase"]
    pill_bg = t["pill_bg"]
    pill_border = t["pill_border"]
    muted = t["muted"]
    card = t["card"]
    border = t["border"]
    accent_bg = t["accent_bg"]
    accent_border = t["accent_border"]
    accent = t["accent"]
    text = t["text"]

    pills = []
    x = 44
    for tag in tags:
        w = int(len(tag) * 7.8 + 26)
        pills.append(
            f'<rect x="{x}" y="232" width="{w}" height="30" rx="8" fill="{pill_bg}" stroke="{pill_border}"/>'
            f'<text x="{x + w / 2}" y="251" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{muted}">{esc(tag)}</text>'
        )
        x += w + 10

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 296" width="1200" height="296">
  <rect x="1" y="1" width="1198" height="294" rx="20" fill="{card}" stroke="{border}" stroke-width="1.5"/>
  <rect x="44" y="34" width="445" height="28" rx="14" fill="{accent_bg}" stroke="{accent_border}"/>
  <text x="266.5" y="52" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" letter-spacing="0.6" fill="{accent}">FULL-STACK DEVELOPER • SE UNDERGRADUATE</text>

  <text x="44" y="118" font-family="{FONT}" font-size="50" font-weight="800" letter-spacing="-1.2" fill="{text}">Kishan Chirantha</text>
  <text x="44" y="162" font-family="{FONT}" font-size="20" fill="{muted}">Building practical, maintainable, and scalable software solutions with</text>
  <text x="44" y="190" font-family="{FONT}" font-size="20" fill="{muted}">clean code, thoughtful architecture, and modern technologies.</text>

  {''.join(pills)}
</svg>"""


def make_link_pill(t: dict, label: str) -> str:
    w = max(116, int(len(label) * 8.5 + 42))
    card = t["card"]
    border = t["border"]
    text = t["text"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 40" width="{w}" height="40">
  <rect x="1" y="1" width="{w - 2}" height="38" rx="19" fill="{card}" stroke="{border}" stroke-width="1.3"/>
  <text x="{w / 2}" y="25" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="600" fill="{text}">{esc(label)} ↗</text>
</svg>"""


def make_now(t: dict) -> str:
    card = t["card"]
    border = t["border"]
    green = t["green"]
    text = t["text"]
    muted = t["muted"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 64" width="1200" height="64">
  <rect x="1" y="1" width="1198" height="62" rx="14" fill="{card}" stroke="{border}" stroke-width="1.3"/>
  <circle cx="32" cy="32" r="6" fill="{green}"/>
  <text x="52" y="37" font-family="{FONT}" font-size="15" font-weight="600" fill="{text}">Now:</text>
  <text x="94" y="37" font-family="{FONT}" font-size="15" fill="{muted}">Developing full-stack &amp; enterprise Java applications, exploring scalable system architectures, and open to collaborations.</text>
</svg>"""


def make_section_header(t: dict, num: str, title: str) -> str:
    title_end = min(115 + len(title) * 13, 420)
    accent_bg = t["accent_bg"]
    accent_border = t["accent_border"]
    accent = t["accent"]
    text = t["text"]
    border = t["border"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 52" width="1200" height="52">
  <rect x="2" y="12" width="42" height="26" rx="7" fill="{accent_bg}" stroke="{accent_border}"/>
  <text x="23" y="29" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="{accent}">{esc(num)}</text>
  <text x="58" y="32" font-family="{FONT}" font-size="22" font-weight="700" letter-spacing="-0.4" fill="{text}">{esc(title)}</text>
  <line x1="{title_end}" y1="26" x2="1198" y2="26" stroke="{border}" stroke-width="1.2"/>
</svg>"""


def make_card(t: dict, tag: str, title: str, lines: list[str], footer: str) -> str:
    tag_w = int(len(tag) * 7.6 + 24)
    card = t["card"]
    border = t["border"]
    accent_bg = t["accent_bg"]
    accent_border = t["accent_border"]
    accent = t["accent"]
    text = t["text"]
    muted = t["muted"]
    subtle = t["subtle"]

    line_els = []
    for idx, line in enumerate(lines[:3]):
        y = 116 + idx * 23
        line_els.append(
            f'<text x="24" y="{y}" font-family="{FONT}" font-size="14" fill="{muted}">{esc(line)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 386 218" width="386" height="218">
  <rect x="1" y="1" width="384" height="216" rx="16" fill="{card}" stroke="{border}" stroke-width="1.4"/>
  <rect x="24" y="22" width="{tag_w}" height="24" rx="6" fill="{accent_bg}" stroke="{accent_border}"/>
  <text x="{24 + tag_w / 2}" y="38" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="600" fill="{accent}">{esc(tag)}</text>
  <text x="24" y="80" font-family="{FONT}" font-size="20" font-weight="700" letter-spacing="-0.3" fill="{text}">{esc(title)}</text>
  {''.join(line_els)}
  <line x1="24" y1="182" x2="362" y2="182" stroke="{border}" stroke-width="1"/>
  <text x="24" y="201" font-family="{MONO}" font-size="11.5" fill="{subtle}">{esc(footer)}</text>
</svg>"""


def make_stack(t: dict) -> str:
    categories = [
        ("LANGUAGES", ["Java", "JavaScript", "HTML5", "CSS3"]),
        ("BACKEND & ENTERPRISE", ["Spring Boot", "Hibernate", "Jakarta EE", "JPA", "EJB", "Servlets", "JSP", "WebSockets", "Payara Server"]),
        ("FRONTEND & MOBILE", ["React", "React Native", "Android (Native)"]),
        ("DATABASES & CLOUD", ["MySQL", "Firebase", "SQLite"]),
        ("TOOLS & PLATFORMS", ["Git", "GitHub", "Maven", "IntelliJ IDEA", "Postman"]),
    ]

    card = t["card"]
    border = t["border"]
    subtle = t["subtle"]
    pill_bg = t["pill_bg"]
    pill_border = t["pill_border"]
    text = t["text"]

    rows = []
    y = 26
    for cat, items in categories:
        rows.append(
            f'<text x="32" y="{y + 21}" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="0.5" fill="{subtle}">{esc(cat)}</text>'
        )
        px = 235
        for item in items:
            pw = int(len(item) * 8.1 + 26)
            rows.append(
                f'<rect x="{px}" y="{y}" width="{pw}" height="32" rx="8" fill="{pill_bg}" stroke="{pill_border}"/>'
                f'<text x="{px + pw / 2}" y="{y + 20}" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="500" fill="{text}">{esc(item)}</text>'
            )
            px += pw + 10
        if cat != categories[-1][0]:
            rows.append(
                f'<line x1="32" y1="{y + 46}" x2="1168" y2="{y + 46}" stroke="{border}" stroke-width="1"/>'
            )
        y += 60

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 326" width="1200" height="326">
  <rect x="1" y="1" width="1198" height="324" rx="18" fill="{card}" stroke="{border}" stroke-width="1.4"/>
  {''.join(rows)}
</svg>"""


def make_cta(t: dict) -> str:
    cta_bg = t["cta_bg"]
    border = t["border"]
    cta_text = t["cta_text"]
    cta_sub = t["cta_sub"]
    btn_bg = t["btn_bg"]
    btn_text = t["btn_text"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 124" width="1200" height="124">
  <rect x="1" y="1" width="1198" height="122" rx="18" fill="{cta_bg}" stroke="{border}" stroke-width="1.4"/>
  <text x="42" y="54" font-family="{FONT}" font-size="24" font-weight="700" letter-spacing="-0.4" fill="{cta_text}">Have a project or engineering role in mind?</text>
  <text x="42" y="86" font-family="{FONT}" font-size="15.5" fill="{cta_sub}">Let&apos;s connect and build something reliable together — kishanchirantha01@gmail.com</text>
  <rect x="942" y="39" width="216" height="46" rx="23" fill="{btn_bg}"/>
  <text x="1050" y="67" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="700" fill="{btn_text}">Get in Touch →</text>
</svg>"""


def build_all() -> None:
    links = {
        "l-linkedin.svg": "LinkedIn",
        "l-email.svg": "Email",
        "l-github.svg": "GitHub",
        "l-facebook.svg": "Facebook",
        "l-instagram.svg": "Instagram",
    }

    sections = {
        "s01.svg": ("01", "What I build"),
        "s02.svg": ("02", "Featured projects"),
        "s03.svg": ("03", "Tools & stack I ship with"),
        "s04.svg": ("04", "Building in public"),
    }

    services = {
        "sv-backend.svg": (
            "BACKEND",
            "Enterprise Java & APIs",
            ["Scalable RESTful APIs and backend", "services built with Java, Spring Boot,", "Hibernate, and Jakarta EE."],
            "Java • Spring Boot • Jakarta EE",
        ),
        "sv-fullstack.svg": (
            "WEB APPS",
            "Full-Stack Applications",
            ["Responsive, end-to-end web apps", "combining clean React frontends", "with robust Java backends."],
            "React • JavaScript • HTML5 • CSS3",
        ),
        "sv-mobile.svg": (
            "MOBILE",
            "Android & Cross-Platform",
            ["Native Android apps and modern", "cross-platform mobile experiences", "built with React Native."],
            "Android • React Native • Firebase",
        ),
        "sv-database.svg": (
            "DATA LAYER",
            "Database Management",
            ["Normalized schemas, optimized SQL", "queries, and reliable persistence", "using JPA, Hibernate, and MySQL."],
            "MySQL • SQLite • Hibernate • JPA",
        ),
        "sv-realtime.svg": (
            "REAL-TIME",
            "WebSockets & Integrations",
            ["Event-driven features, live updates,", "and third-party service integrations", "for interactive applications."],
            "WebSockets • REST • Payara",
        ),
        "sv-arch.svg": (
            "ARCHITECTURE",
            "Clean System Design",
            ["Maintainable, modular codebases", "engineered around solid OOP and", "real-world software principles."],
            "Clean Code • Maven • Git",
        ),
    }

    projects = {
        "p-01.svg": (
            "FULL-STACK",
            "Enterprise Web Platform",
            ["End-to-end management system built", "with Spring Boot, RESTful APIs,", "and a responsive React frontend."],
            "Spring Boot • React • MySQL",
        ),
        "p-02.svg": (
            "MOBILE APP",
            "Android & React Native App",
            ["Mobile application featuring real-time", "sync, local SQLite storage, and", "Firebase authentication."],
            "React Native • Android • Firebase",
        ),
        "p-03.svg": (
            "JAVA EE",
            "Distributed Backend System",
            ["Multi-tier enterprise application", "leveraging Jakarta EE, EJB, JPA,", "and WebSockets on Payara Server."],
            "Jakarta EE • EJB • Payara",
        ),
    }

    for theme_name, palette in THEMES.items():
        write_svg(theme_name, "hero.svg", make_hero(palette))
        write_svg(theme_name, "now.svg", make_now(palette))
        write_svg(theme_name, "stack.svg", make_stack(palette))
        write_svg(theme_name, "cta.svg", make_cta(palette))

        for fname, label in links.items():
            write_svg(theme_name, fname, make_link_pill(palette, label))

        for fname, (num, title) in sections.items():
            write_svg(theme_name, fname, make_section_header(palette, num, title))

        for fname, (tag, title, lines, footer) in services.items():
            write_svg(theme_name, fname, make_card(palette, tag, title, lines, footer))

        for fname, (tag, title, lines, footer) in projects.items():
            write_svg(theme_name, fname, make_card(palette, tag, title, lines, footer))


if __name__ == "__main__":
    build_all()
    print("Generated all light & dark SVGs in assets/")