import html
import os

THEMES = {
    "light": {
        "card": "#FAFAFA",
        "border": "#E4E4E7",
        "text": "#09090B",
        "muted": "#52525B",
        "subtle": "#71717A",
        "accent": "#FF5500",
        "accent_bg": "#FFF3EC",
        "accent_border": "#FFD4BC",
        "pill_bg": "#F4F4F5",
        "pill_border": "#E4E4E7",
    },
    "dark": {
        "card": "#131316",
        "border": "#242429",
        "text": "#FAFAFA",
        "muted": "#A1A1AA",
        "subtle": "#71717A",
        "accent": "#FF5500",
        "accent_bg": "#261207",
        "accent_border": "#5C2409",
        "pill_bg": "#1B1B20",
        "pill_border": "#2A2A32",
    },
}

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def write_svg(rel_path: str, content: str) -> None:
    folder = os.path.dirname(rel_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(rel_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")


def make_hero() -> str:
    tags = ["Java", "Spring Boot", "Jakarta EE", "Laravel", "React & React Native", "Android", "MySQL"]
    pills = []
    x = 44
    for tag in tags:
        w = int(len(tag) * 7.8 + 26)
        pills.append(
            f'<rect x="{x}" y="236" width="{w}" height="30" rx="8" fill="#18181C" stroke="#2A2A32"/>'
            f'<text x="{x + w / 2}" y="255" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#D4D4D8">{esc(tag)}</text>'
        )
        x += w + 10

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 302" width="1200" height="302">
  <defs>
    <radialGradient id="glow" cx="92%" cy="15%" r="48%">
      <stop offset="0%" stop-color="#FF5500" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#0D0D0F" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="300" rx="20" fill="#0D0D0F" stroke="#26262C" stroke-width="1.5"/>
  <rect x="1" y="1" width="1198" height="300" rx="20" fill="url(#glow)"/>

  <rect x="44" y="34" width="440" height="28" rx="14" fill="#261207" stroke="#5C2409"/>
  <circle cx="62" cy="48" r="4.5" fill="#FF5500"/>
  <text x="272" y="52" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" letter-spacing="0.6" fill="#FF7A33">FULL-STACK DEVELOPER • SE UNDERGRADUATE</text>

  <text x="44" y="120" font-family="{FONT}" font-size="52" font-weight="800" letter-spacing="-1.3" fill="#FAFAFA">Kishan Chirantha</text>
  <text x="44" y="164" font-family="{FONT}" font-size="20" fill="#A1A1AA">I design and build enterprise Java backends, full-stack web platforms,</text>
  <text x="44" y="192" font-family="{FONT}" font-size="20" fill="#A1A1AA">cross-platform mobile apps, and production POS systems.</text>

  {''.join(pills)}
</svg>"""


def make_cta() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 128" width="1200" height="128">
  <defs>
    <radialGradient id="ctaGlow" cx="90%" cy="50%" r="45%">
      <stop offset="0%" stop-color="#FF5500" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#0D0D0F" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="126" rx="18" fill="#0D0D0F" stroke="#26262C" stroke-width="1.5"/>
  <rect x="1" y="1" width="1198" height="126" rx="18" fill="url(#ctaGlow)"/>
  <text x="42" y="55" font-family="{FONT}" font-size="25" font-weight="700" letter-spacing="-0.4" fill="#FAFAFA">Have a project or engineering role in mind?</text>
  <text x="42" y="88" font-family="{FONT}" font-size="15.5" fill="#A1A1AA">Let&apos;s build it together — kishanchirantha01@gmail.com</text>
  <rect x="942" y="41" width="216" height="46" rx="23" fill="#FF5500"/>
  <text x="1050" y="69" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="700" fill="#FFFFFF">Get in Touch →</text>
</svg>"""


def make_link_pill(t: dict, label: str) -> str:
    w = max(118, int(len(label) * 8.6 + 44))
    card = t["card"]
    border = t["border"]
    text = t["text"]
    accent = t["accent"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 40" width="{w}" height="40">
  <rect x="1" y="1" width="{w - 2}" height="38" rx="19" fill="{card}" stroke="{border}" stroke-width="1.3"/>
  <text x="{w / 2 - 6}" y="25" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="600" fill="{text}">{esc(label)}</text>
  <text x="{w - 20}" y="25" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{accent}">↗</text>
</svg>"""


def make_now(t: dict) -> str:
    card = t["card"]
    border = t["border"]
    accent = t["accent"]
    text = t["text"]
    muted = t["muted"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 64" width="1200" height="64">
  <rect x="1" y="1" width="1198" height="62" rx="14" fill="{card}" stroke="{border}" stroke-width="1.3"/>
  <circle cx="32" cy="32" r="6" fill="{accent}"/>
  <text x="52" y="37" font-family="{FONT}" font-size="15" font-weight="700" fill="{text}">Now:</text>
  <text x="95" y="37" font-family="{FONT}" font-size="15" fill="{muted}">Building full-stack &amp; enterprise Java systems, exploring scalable software architecture, and open for internships &amp; projects.</text>
</svg>"""


def make_section_header(t: dict, num: str, title: str) -> str:
    title_end = min(115 + len(title) * 13, 440)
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
  <text x="358" y="40" text-anchor="end" font-family="{FONT}" font-size="16" font-weight="700" fill="{accent}">↗</text>
  <text x="24" y="80" font-family="{FONT}" font-size="20" font-weight="700" letter-spacing="-0.3" fill="{text}">{esc(title)}</text>
  {''.join(line_els)}
  <line x1="24" y1="182" x2="362" y2="182" stroke="{border}" stroke-width="1"/>
  <text x="24" y="201" font-family="{MONO}" font-size="11.5" fill="{subtle}">{esc(footer)}</text>
</svg>"""


def make_stack(t: dict) -> str:
    categories = [
        ("LANGUAGES", ["Java", "JavaScript", "TypeScript", "PHP", "HTML5", "CSS3"]),
        ("BACKEND & ENTERPRISE", ["Spring Boot", "Hibernate", "Jakarta EE", "Laravel", "JPA", "EJB", "WebSockets", "Payara"]),
        ("FRONTEND & MOBILE", ["React", "React Native", "Android", "Electron", "Tailwind CSS"]),
        ("DATABASES & CLOUD", ["MySQL", "Firebase", "SQLite"]),
        ("TOOLS & PLATFORMS", ["Git", "GitHub", "Maven", "IntelliJ IDEA", "JasperReports", "Postman"]),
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


def build_all() -> None:
    write_svg("assets/hero.svg", make_hero())
    write_svg("assets/cta.svg", make_cta())

    links = {
        "l-linkedin.svg": "LinkedIn",
        "l-email.svg": "Email",
        "l-github.svg": "GitHub",
        "l-facebook.svg": "Facebook",
        "l-instagram.svg": "Instagram",
    }

    sections = {
        "s01.svg": ("01", "Products & systems I've built"),
        "s02.svg": ("02", "What I can do for you"),
        "s03.svg": ("03", "Selected engineering work"),
        "s04.svg": ("04", "Tools I ship with"),
        "s05.svg": ("05", "Building in public"),
    }

    products = {
        "p-carelink.svg": (
            "M-COMMERCE",
            "CareLink Pharmacy",
            ["Mobile pharmacy delivery Android app", "with prescription uploads, order", "tracking, and real-time chat."],
            "Java • Spring Boot • Android • Firebase",
        ),
        "p-trustway.svg": (
            "FULL-STACK",
            "TrustWay Platform",
            ["Industry web platform featuring a", "multi-step registration wizard and", "RESTful Eloquent ORM backend."],
            "React • Vite • Laravel • MySQL",
        ),
        "p-liveena.svg": (
            "DESKTOP POS",
            "Liveena Super Mart POS",
            ["Production grocery Point of Sale", "system with keyboard-driven checkout", "workflows and bill reopening."],
            "Electron • React • TypeScript",
        ),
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
            "Full-Stack Web Platforms",
            ["Responsive, end-to-end web apps", "combining React & Vite frontends", "with Java or Laravel backends."],
            "React • Laravel • JavaScript • PHP",
        ),
        "sv-mobile.svg": (
            "MOBILE",
            "Android & Cross-Platform",
            ["Native Android applications and", "cross-platform mobile experiences", "built with React Native & Firebase."],
            "Android • React Native • Firebase",
        ),
        "sv-pos.svg": (
            "DESKTOP",
            "POS & Retail Systems",
            ["Fast desktop billing, inventory", "tracking, and reporting software", "using Electron and Java Swing."],
            "Electron • Java Swing • JasperReports",
        ),
        "sv-database.svg": (
            "DATA LAYER",
            "Database Architecture",
            ["Normalized schemas, optimized SQL", "queries, and reliable persistence", "using JPA, Hibernate, and MySQL."],
            "MySQL • SQLite • Hibernate • JPA",
        ),
        "sv-realtime.svg": (
            "SYSTEMS",
            "Real-Time, IoT & Design",
            ["WebSocket communication, clean GoF", "design patterns, and ESP32 hardware", "control interfaces."],
            "WebSockets • OOP • ESP32",
        ),
    }

    work = {
        "w-smartcity.svg": (
            "ARCHITECTURE",
            "SmartCity360",
            ["Java software design-pattern system", "implementing Decorator, Composite,", "Flyweight, and Interpreter patterns."],
            "Java • Design Patterns • Web UI",
        ),
        "w-toko.svg": (
            "REAL-TIME",
            "Toko Chat Application",
            ["Real-time mobile chat platform with", "instant message delivery powered", "by WebSockets and TypeScript."],
            "React Native • TypeScript • WebSockets",
        ),
        "w-techmart.svg": (
            "JAKARTA EE",
            "TechMart Online",
            ["Enterprise e-commerce platform", "built with JMS messaging and", "optimistic locking on Payara."],
            "Jakarta EE • EJB • JMS • Payara",
        ),
        "w-cbcbank.svg": (
            "FINTECH",
            "CBC Banking System",
            ["Core banking management desktop", "application with account workflows", "and automated PDF reports."],
            "Java SE • MySQL • JasperReports",
        ),
        "w-smoothy.svg": (
            "RETAIL POS",
            "Mr. Smoothy POS",
            ["Desktop retail management system", "with fast billing, stock control,", "and daily sales analytics."],
            "Java Swing • JDBC • MySQL",
        ),
        "w-robotarm.svg": (
            "IOT & HARDWARE",
            "4-Motor Robotic Arm",
            ["Hardware prototype powered by ESP32", "and PCA9685 PWM driver controlled", "in real time via a React UI."],
            "ESP32 • Arduino • WebSockets • React",
        ),
    }

    for theme_name, palette in THEMES.items():
        write_svg(f"assets/{theme_name}/now.svg", make_now(palette))
        write_svg(f"assets/{theme_name}/stack.svg", make_stack(palette))

        for fname, label in links.items():
            write_svg(f"assets/{theme_name}/{fname}", make_link_pill(palette, label))

        for fname, (num, title) in sections.items():
            write_svg(f"assets/{theme_name}/{fname}", make_section_header(palette, num, title))

        for fname, (tag, title, lines, footer) in products.items():
            write_svg(f"assets/{theme_name}/{fname}", make_card(palette, tag, title, lines, footer))

        for fname, (tag, title, lines, footer) in services.items():
            write_svg(f"assets/{theme_name}/{fname}", make_card(palette, tag, title, lines, footer))

        for fname, (tag, title, lines, footer) in work.items():
            write_svg(f"assets/{theme_name}/{fname}", make_card(palette, tag, title, lines, footer))


if __name__ == "__main__":
    build_all()
    print("Generated Victor Studios themed SVGs in assets/")