#!/usr/bin/env python3
"""Generate three explanatory diagrams and rasterize the talk's ten SVGs."""

from html import escape
from pathlib import Path
import shutil
import subprocess
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parent
GRAPHICS = ROOT / "graphics"
EXPORT = ROOT / "export" / "graphics"
FG = "#eef2ff"
MUTED = "#a6b3cf"
GREEN = "#5ee6ae"
RED = "#fb6f7a"
PURPLE = "#c5acff"
BLUE = "#79aaff"
ORANGE = "#ffba83"


def text(x, y, value, size=29, color=FG, bold=False, anchor="start"):
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
        f'font-weight="{700 if bold else 400}" text-anchor="{anchor}">'
        f"{escape(value)}</text>"
    )


def comparisons(name, kicker, rows, footer):
    """Compare concrete inputs, transformations and results on two rows."""
    body = [text(72, 83, kicker, 23, "#8794b3", True)]
    for i, row in enumerate(rows):
        y = 227 + i * 290
        for j, (title, lines, accent) in enumerate(row):
            x = 72 + j * 528
            body.extend(
                [
                    f'<rect x="{x}" y="{y}" width="400" height="202" '
                    'rx="24" fill="url(#panel)" stroke="#2d354d" stroke-width="2"/>',
                    text(x + 26, y + 63, title, 29, accent, True),
                ]
            )
            for k, line in enumerate(lines):
                body.append(text(x + 26, y + 115 + 41 * k, line, 26, MUTED))
            if j < 2:
                body.append(
                    f'<path d="M{x + 418} {y + 101}H{x + 504}m-11-9 11 9-11 9" '
                    'fill="none" stroke="#65718f" stroke-width="3"/>'
                )
    body.append(text(800, 814, footer, 25, MUTED, anchor="middle"))
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="860" '
        'viewBox="0 0 1600 860">'
        f"<title>{escape(kicker)}</title>"
        '<defs><linearGradient id="panel" x2="0" y2="1">'
        '<stop stop-color="#202940"/><stop offset="1" stop-color="#111728"/>'
        "</linearGradient></defs>"
        '<rect width="1600" height="860" fill="#080b16"/>'
        '<g font-family="Helvetica Neue, Helvetica, Arial, sans-serif">'
        + "".join(body)
        + "</g></svg>\n"
    )
    ET.fromstring(svg)
    (GRAPHICS / f"{name}.svg").write_text(svg)


def main():
    if not shutil.which("sips"):
        raise SystemExit(
            "Zum Rendern wird macOS sips benötigt; fertige PNGs sind bereits eingebunden."
        )
    GRAPHICS.mkdir(exist_ok=True)
    EXPORT.mkdir(parents=True, exist_ok=True)

    comparisons(
        "uebernahme",
        "EIN KONTEXT HAT NICHT EINFACH ALLE RECHTE BEIDER PERSONEN.",
        [
            [
                ("Qualifikation qes", ["Person: ja", "Vertretener VB: nein"], BLUE),
                (
                    "Schnittmenge",
                    ["Nur gemeinsame Werte", "Eingeschränkte Übernahme"],
                    PURPLE,
                ),
                (
                    "qes nicht übernommen",
                    ["Keine gemeinsame QES", "für diesen regulären Wert"],
                    ORANGE,
                ),
            ],
            [
                ("Sperrvermerk inv", ["Person: ja", "Vertretener VB: nein"], BLUE),
                (
                    "Vereinigung",
                    ["Eine Seite genügt", "Quellunabhängige Übernahme"],
                    PURPLE,
                ),
                (
                    "inv bleibt erhalten",
                    ["Der Kontext muss die Sperre", "weiterhin berücksichtigen"],
                    RED,
                ),
            ],
        ],
        "Fachlicher Vertrag der Bereitstellung, kein Algorithmus im PolicyProcessor.",
    )

    comparisons(
        "mapping",
        "DIE AUTH-LIB BILDET TRANSPORTDATEN AUF DAS MODELL AB.",
        [
            [
                ("realm_access.roles", ["vb", "+ unbekannte Rolle"], BLUE),
                (
                    "Modellrollen filtern",
                    ["Schnittmenge mit Katalog", "Unbekanntes entfällt"],
                    PURPLE,
                ),
                (
                    "Rollen: {vb}",
                    ["Bekannte Engine-Eingabe", "für die Auswertung"],
                    GREEN,
                ),
            ],
            [
                ("groups", ["derl-qes"], BLUE),
                (
                    "Präfix + Wertoption",
                    ["derl → Attributname", "qes → zulässiger Wert"],
                    PURPLE,
                ),
                ("dvag-erlaubnisse", ["{qes}", "als Attributmenge"], GREEN),
            ],
        ],
        "Kennungen werden zusätzlich aus Claims ergänzt; unbekannte Werte sind keine Modellfakten.",
    )

    comparisons(
        "dpl-sperre",
        "AKTUELLER ABSCHLUSS: SPERRPOLICY MIT ANY-OF.",
        [
            [
                ("Rolle: vb", ["sperrvermerke = {inv}"], BLUE),
                (
                    "ANY-OF [inv]",
                    ["Vergleich erfüllt", "Passende Rolle liegt vor"],
                    PURPLE,
                ),
                (
                    "Sperrpolicy vorhanden",
                    ["Anwendung prüft zusätzlich", "die betroffene Gesellschaft"],
                    RED,
                ),
            ],
            [
                ("Rolle: vb", ["sperrvermerke = {bank}"], BLUE),
                (
                    "ANY-OF [inv]",
                    ["Vergleich nicht erfüllt", "Keine inv-Übereinstimmung"],
                    PURPLE,
                ),
                (
                    "Keine inv-Sperrpolicy",
                    ["Kein pauschaler Freibrief", "Andere Prüfungen bleiben"],
                    ORANGE,
                ),
            ],
        ],
        "Eine erlaubte Sperrpolicy ist ein positives Signal für eine Einschränkung.",
    )

    for svg in sorted(GRAPHICS.glob("*.svg")):
        ET.parse(svg)
        subprocess.run(
            [
                "sips",
                "-s",
                "format",
                "png",
                str(svg),
                "--out",
                str(EXPORT / f"{svg.stem}.png"),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
    print(
        f"{len(list(GRAPHICS.glob('*.svg')))} Schaubilder nach export/graphics gerendert."
    )


if __name__ == "__main__":
    main()
