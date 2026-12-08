#!/usr/bin/env python3
"""Baut Artikel- und Anhangkarten aus der deutschen AI-Act-Explorer-Fassung.

Quelle: https://artificialintelligenceact.eu/de/ai-act-explorer/
(konsolidiert, inkl. Digital-Omnibus ab 27.7.2026)
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "_build" / "source-explorer.md"
OUT = ROOT / "_references"
STATUS = ROOT / "_build" / "extract-status.json"

EXPLORER = "https://artificialintelligenceact.eu/de/ai-act-explorer/"
ARTICLE_URL = "https://artificialintelligenceact.eu/de/article/{slug}/"
ANNEX_URL = "https://artificialintelligenceact.eu/de/annex/{n}/"
EURLEX = "https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32024R1689"

HEAD_RE = re.compile(
    r"^## (Artikel|Anhang) ([0-9]+[a-z]?|[IVX]+): (.+)$",
    re.M,
)
CHROME = re.compile(
    r"\s*(Als Seite öffnen|In Seitenleiste öffnen|Den Assistenten dazu fragen|Copy link)\s*"
)
GILT_RE = re.compile(r"^Gilt ab .+$", re.M)
OMNIBUS_MARK = re.compile(r"\s*Vor der Änderung nicht vorhanden\.?\s*")

# Längere Begriffe zuerst — Explorer injiziert Tooltips als „Term Term Definition Article n(m)“.
TOOLTIP_TERMS = sorted(
    {
        "KI-Modell mit allgemeinem Verwendungszweck",
        "besondere Kategorien personenbezogener Daten",
        "biometrische Fernidentifizierungssysteme",
        "biometrische Echtzeit-Fernidentifizierungssysteme",
        "Marktüberwachungsbehörde",
        "Konformitätsbewertung",
        "wesentliche Veränderung",
        "Sicherheitsbauteil",
        "Zweckbestimmung",
        "Inverkehrbringen",
        "Inbetriebnahme",
        "harmonisierte Norm",
        "Hochrisiko-KI-System",
        "KI-System",
        "Anbieter",
        "Betreiber",
        "Einführer",
        "Händler",
        "Bevollmächtigter",
        "Profiling",
        "Strafverfolgung",
        "biometrische Daten",
        "Deepfake",
        "Emotionserkennungssystem",
        "notifizierte Stelle",
        "Akteur",
        "Risiko",
        "KMU",
        "Büro für Künstliche Intelligenz",
    },
    key=len,
    reverse=True,
)

SHORT_FALLBACKS = {
    ("Artikel", "87"): (
        "Für die Meldung von Verstößen gegen diese Verordnung und den Schutz von Personen, "
        "die solche Verstöße melden, gilt die Richtlinie (EU) 2019/1937."
    ),
    ("Artikel", "94"): (
        "Unbeschadet der in dieser Verordnung enthaltenen spezifischeren Verfahrensrechte gilt "
        "für die Anbieter des KI-Modells mit allgemeinem Verwendungszweck Artikel 18 der "
        "Verordnung (EU) 2019/1020 sinngemäß."
    ),
}

CHAPTERS: list[tuple[str, str, str, list[str]]] = [
    ("I", "Allgemeine Bestimmungen", "Arts. 1–4a", ["1", "2", "3", "4", "4a"]),
    ("II", "Verbotene Praktiken im KI-Bereich", "Art. 5", ["5"]),
    ("III", "Hochrisiko-KI-Systeme", "Arts. 6–49", [str(n) for n in range(6, 50)]),
    ("IV", "Transparenzpflichten", "Art. 50", ["50"]),
    ("V", "KI-Modelle mit allgemeinem Verwendungszweck", "Arts. 51–56", [str(n) for n in range(51, 57)]),
    ("VI", "Maßnahmen zur Innovationsförderung", "Arts. 57–63", ["57", "58", "59", "60", "60a", "61", "62", "63"]),
    ("VII", "Governance", "Arts. 64–70", [str(n) for n in range(64, 71)]),
    ("VIII", "EU-Datenbank für Hochrisiko-KI-Systeme", "Art. 71", ["71"]),
    (
        "IX",
        "Beobachtung nach dem Inverkehrbringen, Informationsaustausch und Marktüberwachung",
        "Arts. 72–94",
        [str(n) for n in range(72, 76)]
        + ["75a", "75b", "75c", "75d"]
        + [str(n) for n in range(76, 95)],
    ),
    ("X", "Verhaltenskodizes und Leitlinien", "Arts. 95–96", ["95", "96"]),
    ("XI", "Befugnisübertragung und Ausschussverfahren", "Arts. 97–98", ["97", "98"]),
    ("XII", "Sanktionen", "Arts. 99–101", ["99", "100", "101"]),
    ("XIII", "Schlussbestimmungen", "Arts. 102–113", [str(n) for n in range(102, 114)]),
]

CHAPTER_III_SECTIONS = [
    ("1", "Einstufung von KI-Systemen als Hochrisiko-KI-Systeme", ["6", "7"]),
    ("2", "Anforderungen an Hochrisiko-KI-Systeme", [str(n) for n in range(8, 16)]),
    ("3", "Pflichten der Anbieter und Betreiber und anderer Akteure", [str(n) for n in range(16, 28)]),
    ("4", "Notifizierende Behörden und notifizierte Stellen", [str(n) for n in range(28, 40)]),
    ("5", "Normen, Konformität, Bescheinigungen, Registrierung", [str(n) for n in range(40, 50)]),
]


def roman_to_int(s: str) -> int:
    vals = {"I": 1, "V": 5, "X": 10, "L": 50}
    n = 0
    prev = 0
    for ch in reversed(s):
        v = vals[ch]
        n = n - v if v < prev else n + v
        prev = v
    return n


def slug_article(num: str) -> str:
    return num


def card_name(kind: str, num: str) -> str:
    if kind == "Anhang":
        return f"anhang-{roman_to_int(num):02d}.md"
    m = re.match(r"^(\d+)([a-z]*)$", num)
    if not m:
        return f"artikel-{num}.md"
    return f"artikel-{int(m.group(1)):02d}{m.group(2)}.md"


_ART_REF = re.compile(r"Article \d+\(\d+[a-z]?\)")
_PAIR_RES = [
    (term, re.compile(re.escape(term) + r"\s+" + re.escape(term)))
    for term in TOOLTIP_TERMS
]


def _strip_one_tooltip(text: str) -> str | None:
    for art in _ART_REF.finditer(text):
        before = text[: art.start()]
        best: tuple[int, int, str] | None = None
        for term, pair_re in _PAIR_RES:
            for sm in pair_re.finditer(before):
                if _ART_REF.search(before[sm.end() :]):
                    continue
                cand = (sm.start(), art.end(), term)
                if best is None or sm.start() > best[0]:
                    best = cand
        if best:
            start, end, term = best
            return text[:start] + term + text[end:]
    return None


def strip_tooltips(text: str) -> str:
    text = CHROME.sub(" ", text)
    text = text.replace("Hochrisiko- KI-System", "Hochrisiko-KI-System")
    for _ in range(400):
        nxt = _strip_one_tooltip(text)
        if nxt is None:
            break
        text = nxt
    text = re.sub(r"\s+Article \d+\(\d+[a-z]?\)", "", text)
    text = re.sub(r"\s+GDPR Art\. \d+\(\d+\)", "", text)
    text = OMNIBUS_MARK.sub("\n", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def split_geltung(body: str) -> tuple[str | None, str]:
    gilt: list[str] = []
    rest: list[str] = []
    for line in body.splitlines():
        if GILT_RE.match(line.strip()):
            gilt.append(line.strip())
        else:
            rest.append(line)
    uniq: list[str] = []
    for g in gilt:
        if g not in uniq:
            uniq.append(g)
    g = "; ".join(uniq) if uniq else None
    return g, "\n".join(rest).strip()


def parse(src: str) -> list[dict]:
    matches = list(HEAD_RE.finditer(src))
    items: list[dict] = []
    for i, m in enumerate(matches):
        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            next_h2 = re.search(r"^## ", src[m.end() :], re.M)
            end = m.end() + next_h2.start() if next_h2 else len(src)
        kind, num, title = m.group(1), m.group(2), m.group(3)
        title = CHROME.sub("", title).strip()
        raw = src[m.end() : end]
        geltung, body = split_geltung(strip_tooltips(raw))
        if not body:
            body = SHORT_FALLBACKS.get((kind, num), "")
        items.append(
            {
                "kind": kind,
                "num": num,
                "title": title,
                "geltung": geltung,
                "text": body,
            }
        )
    return items


def render_card(item: dict) -> str:
    kind, num, title = item["kind"], item["num"], item["title"]
    if kind == "Artikel":
        heading = f"### Art. {num} — {title}"
        url = ARTICLE_URL.format(slug=slug_article(num))
        label = f"Art. {num}"
    else:
        heading = f"### Anhang {num} — {title}"
        url = ANNEX_URL.format(n=roman_to_int(num))
        label = f"Anhang {num}"
    geltung = f"\n**Geltung (Explorer):** {item['geltung']}\n" if item["geltung"] else "\n"
    return (
        f"{heading}\n\n"
        f"**Rechtsakt:** Verordnung (EU) 2024/1689, konsolidierte deutsche Explorer-Fassung "
        f"(Digital-Omnibus-Änderungen gelten seit 27.7.2026).\n"
        f"**Karte:** [{label}]({url})\n"
        f"**Explorer:** {EXPLORER}\n"
        f"**EUR-Lex (ursprüngliche ABl.-Fassung 12.7.2024):** {EURLEX}\n"
        f"{geltung}"
        f"**Text (Explorer, Tooltips entfernt):**\n\n"
        f"{item['text']}\n"
    )


def write_readme(items: list[dict]) -> None:
    by_art = {i["num"]: i for i in items if i["kind"] == "Artikel"}
    by_anh = {i["num"]: i for i in items if i["kind"] == "Anhang"}
    lines = [
        "# Karten-Index — KI-VO (Explorer-Fassung)",
        "",
        f"Navigation: Anliegen → Karte. **Pflichten und Verbote nur wörtlich** aus den Karten zitieren.",
        f"Konsolidierte Quelle: [{EXPLORER}]({EXPLORER})",
        "Amtliche Ursprungsfassung: OJ L 2024/1689, CELEX 32024R1689.",
        "Laden: `ki-vo/_references/artikel-NN.md` bzw. `anhang-NN.md`.",
        "",
    ]
    for chap, title, span, nums in CHAPTERS:
        lines.append(f"## Kapitel {chap} — {title}")
        lines.append("")
        lines.append(f"_{span}_")
        lines.append("")
        if chap == "III":
            for sec, stitle, snums in CHAPTER_III_SECTIONS:
                lines.append(f"### Abschnitt {sec} — {stitle}")
                lines.append("")
                for n in snums:
                    rec = by_art.get(n)
                    fname = card_name("Artikel", n)
                    t = rec["title"] if rec else ""
                    lines.append(f"- **Art. {n}** — [{t}]({fname})")
                lines.append("")
            continue
        for n in nums:
            rec = by_art.get(n)
            fname = card_name("Artikel", n)
            t = rec["title"] if rec else ""
            lines.append(f"- **Art. {n}** — [{t}]({fname})")
        lines.append("")
    lines += ["## Anhänge", ""]
    for num in sorted(by_anh, key=lambda x: roman_to_int(x)):
        rec = by_anh[num]
        fname = card_name("Anhang", num)
        lines.append(f"- **Anhang {num}** — [{rec['title']}]({fname})")
    lines += [
        "",
        "## Hinweise",
        "",
        "- Explorer-Karten enthalten die konsolidierte Fassung inkl. Art. 4a, 60a, 75a–75d.",
        "- Erwägungsgründe: Explorer-Volltext `_build/source-explorer.md` (nicht paraphrasieren).",
        "- Neu extrahieren: `python3 ki-vo/_build/extract.py`",
        "",
    ]
    (OUT / "README.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    src = SRC.read_text(encoding="utf-8")
    items = parse(src)
    if not items:
        raise SystemExit("Keine Artikel/Anhänge gefunden")
    OUT.mkdir(parents=True, exist_ok=True)
    for old in list(OUT.glob("artikel-*.md")) + list(OUT.glob("anhang-*.md")):
        old.unlink()
    written = []
    empty = []
    for item in items:
        fname = OUT / card_name(item["kind"], item["num"])
        fname.write_text(render_card(item), encoding="utf-8")
        written.append(fname.name)
        if not item["text"].strip():
            empty.append(f"{item['kind']} {item['num']}")
    write_readme(items)
    arts = [i["num"] for i in items if i["kind"] == "Artikel"]
    anhs = [i["num"] for i in items if i["kind"] == "Anhang"]
    STATUS.write_text(
        json.dumps(
            {
                "source": EXPLORER,
                "articles": arts,
                "annexes": anhs,
                "written": len(written),
                "empty": empty,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Karten: {len(written)}; Artikel: {len(arts)}; Anhänge: {len(anhs)}; leer: {empty}")


if __name__ == "__main__":
    main()
