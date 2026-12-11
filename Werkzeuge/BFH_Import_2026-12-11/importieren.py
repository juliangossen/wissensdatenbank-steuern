"""Reproduzierbare Übernahme der amtlichen BFH-Veröffentlichung V R 4/24 (EuGH-Vorlage vom 16.07.2026).

Grundlage ist die archivierte HTML-Seite der BFH-Entscheidungsdatenbank (STRE202610220). Jeder Textabsatz der
Entscheidungsseite wird genau einmal und in Originalreihenfolge mit Herkunftsmarker übernommen und nach dem
Rücklesen zeichenweise geprüft. Die amtliche PDF-Ausgabe derselben Seite dient als unabhängiger Wortfolgenabgleich.
Fundstelle und Seitenumbrüche der Druckfassung (DStR 2026, 2837) stammen aus einer manuellen Erhebung anhand vom
Nutzer bereitgestellter Fotos; der Text der Druckfassung wird nicht übernommen.

Der Konverter lädt nichts aus dem Internet und verändert keine fremden Dokumente. Erzeugte Text- und JSON-Dateien
werden plattformunabhängig mit CRLF geschrieben, damit die registrierten Prüfsummen unter Windows und Linux gleich
bleiben. Für den PDF-Abgleich wird `pdftotext` (Poppler) benötigt.
"""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
import argparse
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DATE = "2026-12-11"
VERSION = "Stand_" + DATE
AREA = Path("Steuerrecht/Rechtsprechung/Umsatzsteuer/BFH")
FOLDER = "V_R_4_24"
STRE = "STRE202610220"
HTML_NAME = STRE + ".html"
PDF_NAME = STRE + ".pdf"
SHA256_HTML = "bbc111976ac04909e16ae0bea899178189826eb4f2a96157dbf1f0432ff61767"
SHA256_PDF = "718908e1b0ef950cd90980b8cf3b954f8fe2d52f59d20d22749c173eb7ce31c3"
URL = "https://www.bundesfinanzhof.de/de/entscheidung/entscheidungen-online/detail/STRE202610220/"
MARKDOWN = FOLDER + ".md"
KUERZEL = "BFH V R 4/24"
ECLI = "ECLI:DE:BFH:2026:VE.160726.VR4.24.0"
GEGENSTAND = ("EuGH-Vorlage zur Steuerpflicht der Vermietung von Flächen zum Abstellen von Fahrzeugen "
              "im Rahmen eines Automarktes")
TITEL = f"{KUERZEL} vom 16.07.2026: {GEGENSTAND}"
BEREICH = "Steuerrecht / Rechtsprechung / Umsatzsteuer / BFH"
TYP = "Rechtsprechung (Webkopie)"
QUELLFORMAT = "Amtliche BFH-Webseite (HTML)"
FUNDSTELLE = "DStR 2026, 2837"
VEROEFFENTLICHT = "26.11.2026"
RANDNUMMERN = list(range(1, 44))
ABSCHNITTE = ["Leitsätze", "Tenor", "Tatbestand", "Entscheidungsgründe"]
ANKER = {"Leitsätze": "leitsaetze", "Tenor": "tenor", "Tatbestand": "tatbestand",
         "Entscheidungsgründe": "entscheidungsgruende", "I.": "teil-i", "II.": "teil-ii"}

# Erwartete Kopfangaben der amtlichen Seite (Leerraum zusammengefasst). Abweichungen brechen ab.
KOPF = [
    ("titel", "EuGH-Vorlage vom 16. Juli 2026, V R 4/24"),
    ("gegenstand", GEGENSTAND),
    ("ecli", ECLI),
    ("spruchkoerper", "BFH V. Senat"),
    ("normen", "§ 1 Abs 1 Nr 1 S 1 UStG, § 4 Nr 12 S 1 Buchst a UStG, § 4 Nr 12 S 2 UStG, "
               "Art 2 Abs 1 Buchst c EGRL 112/2006, Art 135 Abs 1 Buchst l EGRL 112/2006, "
               "Art 135 Abs 2 S 1 Buchst b EGRL 112/2006, UStG VZ 2013, UStG VZ 2014, UStG VZ 2015, "
               "UStG VZ 2016, UStG VZ 2017"),
    ("vorinstanz", "vorgehend FG München, 30. Januar 2024, Az: 5 K 1078/23"),
]

# Manuelle Erhebung aus den Fotos der Druckfassung (nicht maschinell reproduzierbar, daher als Daten festgehalten).
DSTR = {
    "fundstelle": FUNDSTELLE,
    "heft": "DStR 49/2026",
    "seiten": [2837, 2838, 2839, 2840, 2841],
    "erhebung": ("Manuell abgelesen am 11.12.2026 aus fünf vom Nutzer im Chat bereitgestellten Fotos der Druckausgabe "
                 "(IMG_4346 bis IMG_4350, je eine Seite). Die Fotos sind wegen der Rechte des Verlags nicht im "
                 "öffentlichen Repository abgelegt; Größe und SHA-256 der im Chat übergebenen Dateien sind festgehalten. "
                 "Die App des Nutzers kann die Fotos vor dem Hochladen verkleinert haben."),
    "fotos": [
        {"name": "IMG_4346.jpeg", "seite": 2837, "bytes": 669412,
         "sha256": "6eabddda0880235d5bba6a2f7ef77cd039f3f74de75aa65d50715f9ab01921aa"},
        {"name": "IMG_4347.jpeg", "seite": 2838, "bytes": 897901,
         "sha256": "f5c396c757ab3001cd1feee7a20e804b85d00a74c8547d8f24673cd8578182cc"},
        {"name": "IMG_4348.jpeg", "seite": 2839, "bytes": 640701,
         "sha256": "9374f62fb4a1251ae9ea8bdb582e4a8c136b0e14522523404f384f699619090f"},
        {"name": "IMG_4349.jpeg", "seite": 2840, "bytes": 659231,
         "sha256": "7db0418f1de7b1a99ccac9ec87463cf105e2fe2825c5bb49f2e7b7a69fdb3693"},
        {"name": "IMG_4350.jpeg", "seite": 2841, "bytes": 596408,
         "sha256": "47896ee8174e28fa8fe972af0a50e82563f6e1ebeb8b4dad07d32888b102e568"},
    ],
    "angaben_der_druckfassung": {
        "rubrik": "Steuerrecht, Rechtsprechung, Umsatzsteuer",
        "entscheidungsart": "Beschluss",
        "entscheidungsdatum": "2026-07-16",
        "aktenzeichen": "V R 4/24",
        "vorinstanz": "FG München vom 30.01.2024, 5 K 1078/23, mit Fundstelle DStRE 2025, 26",
        "leitsaetze": "Die beiden Vorlagefragen, inhaltsgleich mit den amtlichen Leitsätzen",
    },
    "seitenkonkordanz": [
        {"seite": 2837, "beginn": "Titel, Leitsätze, Tenor", "randnummern": [1, 2, 3], "fortsetzung_von_rn": None},
        {"seite": 2838, "beginn": None, "randnummern": list(range(4, 23)), "fortsetzung_von_rn": 3},
        {"seite": 2839, "beginn": None, "randnummern": list(range(23, 28)), "fortsetzung_von_rn": 22},
        {"seite": 2840, "beginn": None, "randnummern": list(range(28, 37)), "fortsetzung_von_rn": None},
        {"seite": 2841, "beginn": None, "randnummern": list(range(37, 44)), "fortsetzung_von_rn": 36},
    ],
    "randnummernabgleich": ("Für jede Randnummer 1 bis 43 wurde der Textanfang der Druckfassung mit dem Anfang der "
                            "amtlichen Randnummer verglichen. Zählung, Reihenfolge und Zuordnung stimmen überein."),
    "beobachtete_abweichungen_der_druckfassung": [
        "Einleitungssatz der Leitsätze gekürzt; im Tenor ersetzt ein Verweis auf die Leitsätze die ausgeschriebenen "
        "Vorlagefragen.",
        "Rn. 9 und Rn. 12: Die zitierten Normtexte (Art. 2 Abs. 1 Buchst. c MwStSystRL, § 1 Abs. 1 Nr. 1 Satz 1 UStG) "
        "sind durch Auslassungszeichen ersetzt.",
        "Durchgehend Abkürzungen und Zitierweise der Zeitschrift, zum Beispiel iSv, S., iVm, u.a., ggf. sowie Rn. statt "
        "Rz; Datumsangaben ohne führende Null; Gedankenstriche statt der doppelten geschützten Bindestriche.",
        "Entscheidungszitate umgestellt und um Parallelfundstellen ergänzt (DStR, DStRE, MwStR, BeckRS).",
        "Rn. 1: seinen Pkw statt seinen Personenkraftwagen (Pkw); Rn. 3: nur die Abkürzung FA ohne die ausgeschriebene "
        "Bezeichnung Finanzamt.",
        "Bezeichnungen Sachverhalt und Gründe statt Tatbestand und Entscheidungsgründe; zwölf redaktionelle "
        "Zwischenüberschriften der Zeitschrift.",
        "Vorinstanz um die Fundstelle DStRE 2025, 26 ergänzt.",
    ],
    "redaktionelle_zwischenueberschriften_vor_rn": [16, 17, 18, 19, 21, 23, 25, 27, 30, 31, 33, 35],
    "nicht_uebernommene_inhalte_der_fotos": [
        "Seite 2837, linke Spalte: Schluss einer vorangehenden Entscheidung (Rn. 32 bis 36 zu Verfahrensrüge, Verzicht "
        "auf mündliche Verhandlung und Kostenentscheidung); Anfang und Aktenzeichen sind nicht fotografiert.",
        "Seite 2841: Beginn des BFH-Urteils vom 02.07.2026, V R 27/24 (ermäßigter Steuersatz bei Kuratierung und "
        "Durchführung einer Ausstellung durch eine gemeinnützige Körperschaft) mit Leitsatz, Tenor und Rn. 1 bis 4, "
        "unvollständig.",
        "Ränder der angrenzenden Seiten 2836 und 2842.",
    ],
    "grenze": ("Kein vollständiger Wortlautvergleich der Druckfassung. Abgeglichen sind Randnummern, Seitenumbrüche und "
               "Kopfangaben; der Text der Druckfassung ist nicht Bestandteil der Wissensdatenbank."),
}

# Bezüge im Bestand für die Fassungsübersicht (Anker werden vor dem Schreiben geprüft).
BEZUEGE = [
    ("UStG § 4 (Nr. 12 Satz 1 Buchst. a und Satz 2)",
     "Rechtsgebiete/Steuerrecht/Gesetze/Umsatzsteuer/UStG/Stand_2026-09-09/UStG.md", "ustg-4"),
    ("MwStSystRL Art. 135 (Abs. 1 Buchst. l, Abs. 2 Satz 1 Buchst. b)",
     "Rechtsgebiete/Steuerrecht/Richtlinien/Umsatzsteuer/MwStSystRL/Stand_2026-09-09/MwStSystRL.md", "art_135"),
    ("UStAE 4.12.2 Vermietung von Plätzen für das Abstellen von Fahrzeugen",
     "Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/UStAE/Stand_2026-09-09/UStAE.md", "abschnitt-4-12-2"),
    ("UStAE 4.12.5 Gemischte Verträge",
     "Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/UStAE/Stand_2026-09-09/UStAE.md", "abschnitt-4-12-5"),
    ("UStAE 4.12.6 Verträge besonderer Art",
     "Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/UStAE/Stand_2026-09-09/UStAE.md", "abschnitt-4-12-6"),
]

LIMITATION = (
    "Erfasst ist der Vorlagebeschluss in der amtlichen Fassung der BFH-Entscheidungsdatenbank (veröffentlicht am "
    f"{VEROEFFENTLICHT}). Spätere Verfahrensschritte, insbesondere Aktenzeichen und Entscheidung des EuGH sowie die "
    "Fortsetzung des Revisionsverfahrens, sind nicht erfasst. Die Druckfassung DStR 2026, 2837 wurde nur hinsichtlich "
    "Randnummern, Seitenumbrüchen und Kopfangaben abgeglichen; ihr Text ist nicht übernommen."
)

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
INLINE = {"strong", "span"}
WHITESPACE = re.compile(r"[ \t\r\n\f]+")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\r\n") as handle:
        handle.write(text)


def write_json(path, value):
    write_text(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def collapse(text):
    return WHITESPACE.sub(" ", text).strip()


def zahl(value):
    return f"{value:,}".replace(",", ".")


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.children = tag, dict(attrs), parent, []

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def text(self):
        return "".join(child if isinstance(child, str) else child.text() for child in self.children)

    def ancestor_classes(self):
        result, node = set(), self.parent
        while node is not None:
            result.update(node.classes())
            node = node.parent
        return result


class TreeBuilder(HTMLParser):
    """Kleiner Baumaufbau ohne Zusatzpakete; nicht geschlossene Elemente brechen ab."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [], None)
        self.current = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.current.children.append(Node(tag, attrs, self.current))

    def handle_endtag(self, tag):
        assert self.current.tag == tag, f"Unerwartetes Endtag </{tag}> in <{self.current.tag}>"
        self.current = self.current.parent

    def handle_data(self, data):
        self.current.children.append(data)


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


class Block:
    def __init__(self, number, element, role, text, inner, rn, zitat):
        self.number, self.element, self.role, self.text = number, element, role, text
        self.inner, self.rn, self.zitat = inner, rn, zitat


def decision_fragment(html):
    start_marker, end_marker = '<div class="m-article__header">', '<div class="m-article__footer'
    assert html.count(start_marker) == 1 and html.count(end_marker) == 1, "Entscheidungsbereich nicht eindeutig"
    builder = TreeBuilder()
    builder.feed(html[html.index(start_marker):html.index(end_marker)])
    builder.close()
    assert builder.current is builder.root, "Entscheidungsbereich nicht vollständig geschlossen"
    return builder.root


def inline_html(node):
    """Inhalt eines Absatzes als HTML; erlaubt sind nur Text, <strong> und <span>."""
    parts = []
    for child in node.children:
        if isinstance(child, str):
            parts.append(escape(child, quote=False))
        else:
            assert child.tag in INLINE, f"Unerwartetes Element <{child.tag}> in einem Absatz"
            inner = inline_html(child)
            parts.append(f"<strong>{inner}</strong>" if child.tag == "strong" else inner)
    return "".join(parts)


def extract_blocks(root):
    blocks = []

    def role_of(node):
        if node.tag == "h1":
            return "titel"
        if node.tag == "h2":
            return "abschnitt"
        if node.tag == "h3":
            return "teil"
        for name in ("ecli", "spruchkoerper", "norms", "vorinstanz"):
            if name in node.classes():
                return "normen" if name == "norms" else name
        if "m-article__intro" in node.ancestor_classes():
            return "gegenstand"
        return "absatz"

    def visit(node, rn, zitat):
        for child in node.children:
            if isinstance(child, str):
                assert not child.strip(), f"Text außerhalb eines Absatzes: {child.strip()[:60]!r}"
                continue
            if child.tag in ("h1", "h2", "h3", "p"):
                text = collapse(child.text())
                assert text, "Leerer Absatz"
                assert unicodedata.is_normalized("NFC", text), "Text nicht in NFC"
                role = role_of(child)
                inner = collapse(inline_html(child))
                blocks.append(Block(len(blocks) + 1, child.tag, role, text, inner, rn, zitat))
                continue
            if child.tag == "li":
                assert "data-rd" in child.attrs, "Listeneintrag ohne Randnummer"
                visit(child, int(child.attrs["data-rd"]), zitat)
            else:
                visit(child, rn, zitat or child.tag == "table")

    visit(root, None, False)
    return blocks


def check_structure(blocks):
    head = [(b.role, b.text) for b in blocks[:len(KOPF)]]
    assert head == KOPF, ("Kopfangaben weichen ab", head)
    sections = [b.text for b in blocks if b.role == "abschnitt"]
    assert sections == ABSCHNITTE, ("Abschnitte weichen ab", sections)
    parts = [b.text for b in blocks if b.role == "teil"]
    assert parts == ["I.", "II."], ("Gliederung weicht ab", parts)
    order, seen = [], set()
    for block in blocks:
        if block.rn is not None and block.rn not in seen:
            order.append(block.rn)
            seen.add(block.rn)
    assert order == RANDNUMMERN, "Randnummernfolge weicht ab"
    for block in blocks:
        if block.role == "absatz" and block.rn is None:
            assert block.text and not block.zitat
        if block.role in ("abschnitt", "teil"):
            assert not re.search(r"[<>&*_\[\]`#\\]", block.text), "Überschrift mit Markdown-Sonderzeichen"
        assert "](" not in block.text, "Markdown-Linkmuster im Quelltext"
    section = None
    for block in blocks:
        if block.role == "abschnitt":
            section = block.text
        block.section = section
    assert {b.section for b in blocks if b.rn is not None and b.rn <= 5} == {"Tatbestand"}
    assert {b.section for b in blocks if b.rn is not None and b.rn >= 6} == {"Entscheidungsgründe"}
    pages = DSTR["seitenkonkordanz"]
    assert [rn for page in pages for rn in page["randnummern"]] == RANDNUMMERN, "Seitenkonkordanz unvollständig"
    assert [page["seite"] for page in pages] == DSTR["seiten"] == [photo["seite"] for photo in DSTR["fotos"]]


def pdf_check(pdf_path, blocks):
    """Wortfolge der Entscheidung gegen die amtliche PDF-Ausgabe derselben Seite."""
    try:
        output = subprocess.run(["pdftotext", "-enc", "UTF-8", "-layout", str(pdf_path), "-"],
                                capture_output=True, check=True).stdout.decode("utf-8")
    except FileNotFoundError as error:
        raise SystemExit("pdftotext (Poppler) wird für den PDF-Abgleich benötigt.") from error
    lines = output.splitlines()
    footers = [line for line in lines if re.fullmatch(r"Seite \d+ von \d+", line.strip())]
    notes = [line for line in lines if line.strip() == "Quelle: www.bundesfinanzhof.de"]
    kept = [line for line in lines if line not in footers and line not in notes]

    def join_hyphens(text):
        # Zeilenumbrüche nach Bindestrichen beidseitig zusammenführen.
        return re.sub(r"-\s+", "-", text)

    html_words, seen = [], set()
    for block in blocks:
        if block.rn is not None and block.rn not in seen:
            html_words.append(str(block.rn))
            seen.add(block.rn)
        html_words.extend(block.text.split())
    html_words = join_hyphens(" ".join(html_words)).split()
    pdf_words = join_hyphens(" ".join(kept)).split()
    matcher = difflib.SequenceMatcher(a=html_words, b=pdf_words, autojunk=False)
    differences = [op for op in matcher.get_opcodes() if op[0] != "equal"]
    assert not differences, ("PDF-Wortfolge weicht ab", differences[:5])
    return {
        "werkzeug": "pdftotext -layout (Poppler)",
        "woerter_html": len(html_words),
        "woerter_pdf": len(pdf_words),
        "abweichungen": 0,
        "nur_in_der_pdf": [f"Seitenfuß „Seite N von 7“ ({len(footers)})", f"Quellenhinweis „Quelle: www.bundesfinanzhof.de“ ({len(notes)})"],
        "methode": ("Wortfolge aller Textabsätze einschließlich der Randnummern gegen die PDF-Textausgabe; "
                    "Seitenfüße und Quellenhinweis der PDF ausgenommen, Zeilenumbrüche nach Bindestrichen "
                    "beidseitig zusammengeführt."),
    }


def block_markdown(block):
    if block.role == "abschnitt":
        inner = "## " + block.text
    elif block.role == "teil":
        inner = "### " + block.text
    elif block.zitat:
        inner = f"<blockquote><p>{block.inner}</p></blockquote>"
    else:
        inner = f"<p>{block.inner}</p>"
    return f"<!-- quelle:absatz-{block.number} -->\n{inner}\n<!-- /quelle:absatz-{block.number} -->"


def concordance_rows():
    rows = ["| DStR-Seite | Beginnende Randnummern | Fortsetzung von der Vorseite |", "| ---: | --- | --- |"]
    for page in DSTR["seitenkonkordanz"]:
        first, last = page["randnummern"][0], page["randnummern"][-1]
        start = f"Rn. {first} bis {last}"
        if page["beginn"]:
            start = page["beginn"] + ", " + start
        carried = f"Rn. {page['fortsetzung_von_rn']}" if page["fortsetzung_von_rn"] else "keine"
        rows.append(f"| {page['seite']} | {start} | {carried} |")
    return "\n".join(rows)


def render(blocks):
    margins = " · ".join(f"[{rn}](#rn-{rn})" for rn in RANDNUMMERN)
    parts = [
        "\n".join([
            "---",
            f'titel: "{TITEL}"',
            'dokumenttyp: "Rechtsprechung / BFH / EuGH-Vorlage (amtliche Veröffentlichung)"',
            'rechtsgebiet: "Steuerrecht / Umsatzsteuer"',
            'gericht: "Bundesfinanzhof, V. Senat"',
            'aktenzeichen: "V R 4/24"',
            'entscheidungsart: "EuGH-Vorlage (Beschluss)"',
            'entscheidungsdatum: "2026-07-16"',
            'veroeffentlicht: "2026-11-26"',
            f'ecli: "{ECLI}"',
            'vorinstanz: "FG München vom 30.01.2024, 5 K 1078/23"',
            f'fundstelle: "{FUNDSTELLE}"',
            f'quellenabgleich: "{DATE}"',
            f'quelle: "{URL}"',
            "---",
        ]),
        "# BFH V R 4/24: EuGH-Vorlage vom 16.07.2026",
        GEGENSTAND,
        f"**Amtliche Fassung: BFH-Entscheidungsdatenbank, {STRE}, veröffentlicht am {VEROEFFENTLICHT} · Fundstelle: "
        f"{FUNDSTELLE} · Erfassung und Quellenprüfung: 11.12.2026.**",
        "Quelle ist die amtliche Veröffentlichung in der Entscheidungsdatenbank des Bundesfinanzhofs, am 11.12.2026 "
        "unverändert gesichert. Kopfdaten, Leitsätze, Tenor, Tatbestand und Entscheidungsgründe sind vollständig und in "
        "Originalreihenfolge übernommen; jeder Absatz der amtlichen Seite steht genau einmal mit Herkunftsmarker im "
        "Dokument. Die Überschriften „Rn.“ sind redaktionelle Navigationshilfen. Anlass der Aufnahme waren vom Nutzer "
        "bereitgestellte Fotos der Druckfassung (DStR 49/2026, S. 2837 bis 2841); deren Text ist nicht übernommen.",
        "**Verfahrensstand:** Vorlagebeschluss an den Gerichtshof der Europäischen Union; das Revisionsverfahren ist bis "
        "zu dessen Entscheidung ausgesetzt (Tenor II.). Spätere Verfahrensschritte, insbesondere Aktenzeichen und "
        "Entscheidung des EuGH, sind nicht erfasst.",
        f"**Druckfassung:** BFH, Beschluss vom 16.07.2026, V R 4/24, {FUNDSTELLE}. Die Randnummern der Druckfassung "
        "entsprechen den amtlichen Randnummern 1 bis 43 (anhand der Fotos abgeglichen):",
        concordance_rows(),
        f"[Amtliche BFH-Seite]({URL}) · [Archivierte BFH-Seite](Quellen/{HTML_NAME}) · "
        f"[Amtliche PDF-Ausgabe](Quellen/{PDF_NAME}) · [Prüfbericht](Pruefung/Pruefbericht.md) · "
        "[DStR-Abgleich](Pruefung/DStR_Abgleich.json)",
        "## Navigation",
        "\n".join([
            "- [Kopfdaten der amtlichen Seite](#kopfdaten)",
            "- [Leitsätze](#leitsaetze)",
            "- [Tenor](#tenor)",
            "- [Tatbestand](#tatbestand)",
            "- [Entscheidungsgründe](#entscheidungsgruende)",
        ]) + "\n\nRandnummern: " + margins,
        "---",
        '<a id="kopfdaten"></a>\n\n## Kopfdaten der amtlichen Seite',
    ]
    current_rn = None
    for block in blocks:
        if block.role in ("abschnitt", "teil"):
            parts.append(f'<a id="{ANKER[block.text]}"></a>')
        elif block.rn is not None and block.rn != current_rn:
            current_rn = block.rn
            parts.append(f'<a id="rn-{block.rn}"></a>\n\n#### Rn. {block.rn}')
        parts.append(block_markdown(block))
    return "\n\n".join(parts) + "\n"


def verify(markdown_path, blocks):
    actual = markdown_path.read_text(encoding="utf-8")
    found = re.findall(r"<!-- quelle:absatz-(\d+) -->\n(.*?)\n<!-- /quelle:absatz-\1 -->", actual, re.S)
    assert [int(number) for number, _ in found] == [b.number for b in blocks], "Absätze nicht genau einmal in Reihenfolge"
    for (_, body), block in zip(found, blocks):
        heading = re.fullmatch(r"(#{2,3}) (.+)", body)
        if heading:
            assert block.role == ("abschnitt" if len(heading.group(1)) == 2 else "teil"), block.number
            visible = heading.group(2)
        else:
            assert block.role not in ("abschnitt", "teil"), block.number
            parser = VisibleText()
            parser.feed(body)
            parser.close()
            visible = collapse("".join(parser.parts))
        assert visible == block.text, f"Textabweichung in Absatz {block.number}"
    assert len(re.findall(r"<!-- /?quelle:", actual)) == 2 * len(blocks), "Zusätzliche Herkunftsmarker"
    anchors = re.findall(r'<a id="([^"]+)"></a>', actual)
    assert len(anchors) == len(set(anchors)), "Doppelte Sprungmarken"
    assert [a for a in anchors if a.startswith("rn-")] == [f"rn-{rn}" for rn in RANDNUMMERN]
    for target in re.findall(r"\]\(#([^)]+)\)", actual):
        assert target in anchors, f"Sprungziel fehlt: #{target}"
    return len(found)


def check_links(base):
    """Alle relativen Dateiverweise der erzeugten Markdown-Dateien müssen auf vorhandene Dateien zeigen."""
    for path in [base / MARKDOWN, base / "README.md", base / "Pruefung/Pruefbericht.md", base.parent / "README.md"]:
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if target.startswith(("http://", "https://", "#")):
                continue
            file_part, _, anchor = target.partition("#")
            linked = (path.parent / file_part).resolve()
            assert linked.is_file(), f"Verlinkte Datei fehlt in {path.name}: {target}"
            if anchor:
                assert f'<a id="{anchor}"></a>' in linked.read_text(encoding="utf-8-sig"), f"Anker fehlt: {target}"


def check_parser(entry, blocks):
    """Prüft mit dem Rechercheparser, dass jede Randnummer genau ihre eigenen Absätze enthält."""
    sys.path.insert(0, str(ROOT / "Werkzeuge/Recherche"))
    import parser as recherche_parser
    candidate = dict(entry, bearbeitungsstatus="in_markdown_umgewandelt", titel=entry["dokument"])
    document, provisions, assets = recherche_parser._parse_document(ROOT, candidate, {})
    by_reference = {p["reference"]: p for p in provisions}
    for rn in RANDNUMMERN:
        provision = by_reference[f"Rn. {rn}"]
        own = [b.number for b in blocks if b.rn == rn]
        markers = [int(n) for n in re.findall(r"<!-- quelle:absatz-(\d+) -->", provision["markdown"])]
        assert markers == own, (rn, markers, own)
        for block in blocks:
            if block.rn == rn:
                # Der Suchtext des Parsers ersetzt geschützte Leerzeichen durch normale Leerzeichen.
                searchable = re.sub(r"[\t  ]+", " ", unicodedata.normalize("NFC", block.text))
                assert searchable in provision["search_text"], f"Rn. {rn}: Absatz {block.number} fehlt im Suchtext"
    leitsaetze = next(p for p in provisions if p.get("source_anchor") == "leitsaetze")
    assert "Vorabentscheidung vorgelegt" in leitsaetze["search_text"]
    return {
        "parser_version": recherche_parser.PARSER_VERSION,
        "dokumentkennung": document["doc_id"],
        "fundstellen_und_dokumentteile": len(provisions),
        "randnummern_einzeln_abrufbar": len(RANDNUMMERN),
        "dateien_im_standordner": len(assets),
    }


def relative_link(target, anchor, base):
    path = ROOT / target
    text = path.read_text(encoding="utf-8-sig")
    assert f'<a id="{anchor}"></a>' in text, f"Anker fehlt: {target}#{anchor}"
    return Path(os.path.relpath(path, base)).as_posix() + "#" + anchor


def write_readmes(base):
    links = "\n".join(f"- [{label}]({relative_link(target, anchor, base)})" for label, target, anchor in BEZUEGE)
    write_text(base / "README.md", "\n\n".join([
        "# BFH V R 4/24: EuGH-Vorlage vom 16.07.2026",
        f"[Markdown-Volltext]({MARKDOWN}) · [Archivierte BFH-Seite](Quellen/{HTML_NAME}) · "
        f"[Amtliche PDF-Ausgabe](Quellen/{PDF_NAME}) · [Prüfbericht](Pruefung/Pruefbericht.md) · "
        "[Maschinenlesbare Prüfung](Pruefung/Vollstaendigkeitspruefung.json) · [DStR-Abgleich](Pruefung/DStR_Abgleich.json)",
        f"EuGH-Vorlage des V. Senats vom **16. Juli 2026** ({ECLI}), veröffentlicht am {VEROEFFENTLICHT}; "
        f"Fundstelle {FUNDSTELLE}. Erfasst und quellengeprüft am **11. Dezember 2026** aus der amtlichen Veröffentlichung "
        "des Bundesfinanzhofs; Vorinstanz FG München vom 30.01.2024, 5 K 1078/23.",
        "## Gegenstand",
        "Der Senat legt dem EuGH zwei Fragen zur Auslegung der MwStSystRL vor: ob ein Automarktveranstalter, der "
        "Verkäufern gegen Standgebühr Stellplätze zum Anbieten von Fahrzeugen einräumt, Grundstücke im Sinne von "
        "Art. 135 Abs. 1 Buchst. l MwStSystRL vermietet oder einen steuerpflichtigen Zugang zu einem Marktplatz "
        "gewährt, und falls eine Vermietung vorliegt, ob sie als Vermietung von Plätzen für das Abstellen von "
        "Fahrzeugen nach Art. 135 Abs. 2 Satz 1 Buchst. b MwStSystRL von der Befreiung ausgeschlossen ist. Streitjahre "
        "sind 2013 bis 2017; das Revisionsverfahren ist bis zur Entscheidung des EuGH ausgesetzt.",
        "## Bezüge im Bestand",
        links,
        "## Übertragungsgrenzen",
        LIMITATION,
        "## Reproduzierbare Prüfung",
        "Voraussetzung: Python 3 und `pdftotext` (Poppler). Die Konvertierung arbeitet ausschließlich mit der archivierten "
        "HTML-Seite und der gesicherten PDF-Ausgabe.",
        "```powershell\npy Werkzeuge/BFH_Import_2026-12-11/importieren.py\n```",
    ]) + "\n")
    write_text(base.parent / "README.md", "\n\n".join([
        f"# {KUERZEL}",
        GEGENSTAND,
        f"[Erfassung vom 11.12.2026]({VERSION}/README.md)",
    ]) + "\n")


def write_report(base, entry, blocks, pdf_result, parser_result, manifest):
    html_receipt = next(item for item in manifest if item["file"] == HTML_NAME)
    pdf_receipt = next(item for item in manifest if item["file"] == PDF_NAME)
    quotes = sum(1 for b in blocks if b.zitat)
    count = {role: sum(1 for b in blocks if b.role == role) for role in ("abschnitt", "teil", "absatz")}
    head = len(blocks) - sum(count.values())
    photo_rows = "\n".join(
        f"| {photo['seite']} | {photo['name']} | {zahl(photo['bytes'])} | `{photo['sha256']}` |"
        for photo in DSTR["fotos"])
    parser_section = []
    if parser_result:
        parser_section = [
            "## Rechercheparser",
            f"Mit `Werkzeuge/Recherche/parser.py` ({parser_result['parser_version']}) ergibt das Dokument "
            f"{parser_result['fundstellen_und_dokumentteile']} Fundstellen und Dokumentteile. Jede der 43 Randnummern ist "
            "als eigene Fundstelle „Rn. N“ abrufbar und enthält genau die Absätze ihrer amtlichen Randnummer, einschließlich "
            "zitierter Normtexte. Kopfdaten, Leitsätze und Tenor sind als Dokumentteile durchsuchbar.",
        ]
    write_text(base / "Pruefung/Pruefbericht.md", "\n\n".join([
        f"# Prüfnachweis: {KUERZEL}",
        "Prüfung am 11.12.2026. Die vollständige und zeichengetreue Übertragung der amtlichen Veröffentlichung wurde bestätigt.",
        entry["vollstaendigkeit"],
        "## Quelle und Abruf",
        f"Amtliche Entscheidungsseite des Bundesfinanzhofs ({URL}), abgerufen am {html_receipt['retrieved_at_utc']} "
        f"(HTTP {html_receipt['http_status']}, {html_receipt['content_type']}, {zahl(html_receipt['size_bytes'])} Byte, "
        f"SHA-256 `{SHA256_HTML}`). Die Datei ist unverändert im Web-Archiv des Erfassungstags und als Quellenkopie im "
        f"Standordner abgelegt. Laut Entscheidungsliste der BFH-Datenbank wurde die Entscheidung am {VEROEFFENTLICHT} "
        "veröffentlicht. Die PDF-Ausgabe derselben Seite "
        f"(erzeugt am 26.11.2026, {pdf_receipt['pdf_seiten']} Seiten, {zahl(pdf_receipt['size_bytes'])} Byte, "
        f"SHA-256 `{SHA256_PDF}`) ist als Vergleichsbeleg gesichert. Abrufdaten: [Abrufmanifest](../Quellen/Abrufmanifest.json).",
        "## Übertragungsprüfung",
        f"Der Konverter liest den Entscheidungsbereich der archivierten HTML-Seite vom Seitenkopf bis zum Seitenfuß und "
        f"übernimmt {len(blocks)} Textabsätze: {head} Kopfangaben, {count['abschnitt']} Abschnittsüberschriften, "
        f"{count['teil']} Gliederungsziffern und {count['absatz']} Absätze aus Leitsätzen, Tenor, Tatbestand und "
        f"Entscheidungsgründen, davon {quotes} Absätze zitierter Normtexte. Jeder Absatz steht genau einmal und in "
        "Originalreihenfolge zwischen Herkunftsmarkern. Nach dem "
        "Rücklesen des erzeugten Dokuments wurde der sichtbare Text jedes Absatzes zeichenweise mit dem Absatztext der Quelle "
        "verglichen (HTML-Entitäten aufgelöst, Leerraumfolgen zu einem Leerzeichen zusammengefasst). Die doppelten "
        "geschützten Bindestriche der amtlichen Fassung bleiben erhalten. Außerhalb der Absätze enthält der "
        "Entscheidungsbereich nur Leerraum. Die Randnummern 1 bis 43 sind lückenlos; Rn. 1 bis 5 gehören zum Tatbestand, "
        "Rn. 6 bis 43 zu den Entscheidungsgründen.",
        "## Abgleich mit der amtlichen PDF-Ausgabe",
        f"Die Wortfolge aller Absätze einschließlich der Randnummern ({zahl(pdf_result['woerter_html'])} Wörter) stimmt mit der "
        "Textausgabe der amtlichen PDF ohne Abweichung überein. Die PDF enthält zusätzlich Seitenfüße und den "
        "Quellenhinweis „Quelle: www.bundesfinanzhof.de“. Zeilenumbrüche nach Bindestrichen wurden in beiden Fassungen "
        "zusammengeführt.",
        "## Druckfassung DStR 2026, 2837",
        "Anlass der Aufnahme waren vom Nutzer bereitgestellte Fotos der Druckfassung in DStR 49/2026, S. 2837 bis 2841. "
        "Für jede Randnummer 1 bis 43 wurde der Textanfang der Druckfassung mit dem Anfang der amtlichen Randnummer "
        "verglichen; Zählung, Reihenfolge und Zuordnung stimmen überein. Die Seitenumbrüche ergeben folgende Konkordanz:",
        concordance_rows(),
        "Beobachtete redaktionelle Abweichungen der Druckfassung, die nicht übernommen wurden:",
        "\n".join("- " + item for item in DSTR["beobachtete_abweichungen_der_druckfassung"]),
        "Die Fotos enthalten außerdem Inhalte, die nicht zu dieser Entscheidung gehören und nicht übernommen wurden:",
        "\n".join("- " + item for item in DSTR["nicht_uebernommene_inhalte_der_fotos"]),
        "Die Fotos sind wegen der Rechte des Verlags nicht im öffentlichen Repository abgelegt. Festgehalten sind die im Chat "
        "übergebenen Dateien; die App des Nutzers kann sie vor dem Hochladen verkleinert haben.",
        "| DStR-Seite | Foto | Byte | SHA-256 |\n| ---: | --- | ---: | --- |\n" + photo_rows,
        DSTR["grenze"] + " Maschinenlesbar: [DStR-Abgleich](DStR_Abgleich.json).",
        *parser_section,
        "## Abgrenzung",
        LIMITATION + " Schreibweisen der amtlichen Fassung wurden nicht berichtigt, etwa das Zitat „1) Der Umsatzsteuer "
        "unterliegen“ in Rn. 12. Die Übernahme bestätigt keine spätere Rechtsentwicklung.",
        "## Reproduktion",
        "Im Projektordner: `Werkzeuge/Recherche/.venv/Scripts/python.exe -B Werkzeuge/BFH_Import_2026-12-11/importieren.py`. "
        "Der Konverter verwendet beim Wiederholungslauf die archivierte HTML-Seite und die gesicherte PDF-Ausgabe und benötigt "
        "`pdftotext` (Poppler). Anschließend `Werkzeuge/web_archiv_index_erstellen.py` und `Werkzeuge/bestand_erstellen.py` "
        "ausführen.",
        "[Maschinenlesbare Prüfung](Vollstaendigkeitspruefung.json)",
    ]) + "\n")


def archive_source(eingang):
    archive = ROOT / "Web_Archiv/02_In_Markdown_umgewandelt" / VERSION / AREA / FOLDER / HTML_NAME
    archive.parent.mkdir(parents=True, exist_ok=True)
    if eingang:
        incoming = Path(eingang)
        assert digest(incoming) == SHA256_HTML, "Eingangsdatei weicht von der registrierten HTML-Seite ab"
        if archive.exists():
            assert incoming.read_bytes() == archive.read_bytes(), "Archivquelle weicht vom Eingang ab"
        else:
            shutil.copyfile(incoming, archive)
    assert archive.is_file(), f"Archivierte Quelle fehlt: {archive}"
    assert digest(archive) == SHA256_HTML, "Archivierte Quelle wurde verändert"
    return archive


def main():
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument("--eingang", help="Pfad der abgerufenen HTML-Seite beim Erstimport")
    options = arguments.parse_args()

    archive = archive_source(options.eingang)
    pdf_source = HERE / "quellen" / PDF_NAME
    assert digest(pdf_source) == SHA256_PDF, "Gesicherte PDF-Ausgabe wurde verändert"
    manifest = json.loads((HERE / "quellen/abrufmanifest.json").read_text(encoding="utf-8-sig"))
    assert {item["file"]: item["sha256"] for item in manifest} == {HTML_NAME: SHA256_HTML, PDF_NAME: SHA256_PDF}

    base = ROOT / "Rechtsgebiete" / AREA / FOLDER / VERSION
    (base / "Quellen").mkdir(parents=True, exist_ok=True)
    (base / "Pruefung").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(archive, base / "Quellen" / HTML_NAME)
    shutil.copyfile(pdf_source, base / "Quellen" / PDF_NAME)
    assert digest(base / "Quellen" / HTML_NAME) == SHA256_HTML and digest(base / "Quellen" / PDF_NAME) == SHA256_PDF
    write_json(base / "Quellen/Abrufmanifest.json", manifest)

    blocks = extract_blocks(decision_fragment(archive.read_text(encoding="utf-8")))
    check_structure(blocks)
    pdf_result = pdf_check(pdf_source, blocks)

    markdown = base / MARKDOWN
    write_text(markdown, render(blocks))
    transferred = verify(markdown, blocks)
    quotes = sum(1 for b in blocks if b.zitat)

    completeness = (f"Alle {transferred} Textabsätze der amtlichen Seite (Kopfangaben, Leitsätze, Tenor, Tatbestand und "
                    f"Entscheidungsgründe einschließlich {quotes} Absätzen zitierter Normtexte) vollständig und zeichengetreu "
                    "übertragen; 43 Randnummern mit Sprungmarken. Wortfolge mit der amtlichen PDF-Ausgabe derselben Seite "
                    "ohne Abweichung abgeglichen. Randnummern und Seitenumbrüche der Druckfassung DStR 2026, 2837 anhand "
                    "vom Nutzer bereitgestellter Fotos abgeglichen; der Text der Druckfassung ist nicht übernommen.")
    stand = [
        f"BFH, EuGH-Vorlage (Beschluss) vom 16.07.2026, V R 4/24, {ECLI}; amtliche Veröffentlichung vom {VEROEFFENTLICHT} "
        f"in der BFH-Entscheidungsdatenbank ({STRE}), am 11.12.2026 gesichert.",
        "Druckfassung DStR 2026, 2837 (Heft 49/2026, S. 2837 bis 2841): Randnummern 1 bis 43 und Seitenumbrüche anhand "
        "vom Nutzer bereitgestellter Fotos abgeglichen; kein vollständiger Wortlautvergleich der Druckfassung.",
        "Vorlagebeschluss, Revisionsverfahren bis zur Entscheidung des EuGH ausgesetzt; spätere Verfahrensschritte sind "
        "nicht erfasst.",
    ]
    entry = {
        "dokument": TITEL, "kuerzel": KUERZEL, "bereich": BEREICH, "typ": TYP,
        "urspruenglicher_dateiname": HTML_NAME, "status": "in_markdown_umgewandelt", "archivversion": VERSION,
        "erfasst_am": DATE, "quellenabgleich": DATE, "quellenstand": stand, "quellformat": QUELLFORMAT,
        "original_quelle": archive.relative_to(ROOT).as_posix(), "markdown": markdown.relative_to(ROOT).as_posix(),
        "pruefbericht": (base / "Pruefung/Pruefbericht.md").relative_to(ROOT).as_posix(),
        "sha256_original_quelle": digest(archive), "sha256_markdown": digest(markdown),
        "quelle": URL, "vollstaendigkeit": completeness, "randnummern": len(RANDNUMMERN),
    }

    dstr = dict(DSTR, randnummer_zu_seite={str(rn): page["seite"] for page in DSTR["seitenkonkordanz"]
                                           for rn in page["randnummern"]})
    write_json(base / "Pruefung/DStR_Abgleich.json", dstr)

    def write_check(parser_result):
        write_json(base / "Pruefung/Vollstaendigkeitspruefung.json", {
            "pruefung_erfolgreich": True,
            "sha256_original_quelle": entry["sha256_original_quelle"],
            "sha256_markdown": entry["sha256_markdown"],
            "sha256_pdf_vergleich": SHA256_PDF,
            "textabsaetze": len(blocks),
            "absaetze": [{"nr": b.number, "element": b.element, "rolle": b.role, "abschnitt": b.section, "rn": b.rn,
                          "zitat": b.zitat, "zeichen": len(b.text)} for b in blocks],
            "randnummern": RANDNUMMERN,
            "pdf_abgleich": pdf_result,
            "parserpruefung": parser_result,
            "druckfassung": {"fundstelle": FUNDSTELLE, "abgleich": "Pruefung/DStR_Abgleich.json"},
            "methode": ("Entscheidungsbereich der archivierten HTML-Seite in Dokumentreihenfolge; jeder Textabsatz "
                        "(h1, h2, h3, p) genau einmal zwischen Herkunftsmarkern, sichtbarer Text nach Rücklesen "
                        "zeichenidentisch zum Quelltext (Leerraumfolgen zusammengefasst); kein Text außerhalb der Absätze; "
                        "Kopfangaben, Abschnitte und Randnummernfolge gegen den erwarteten Aufbau geprüft; Wortfolge gegen "
                        "die amtliche PDF-Ausgabe geprüft; Abrufbarkeit jeder Randnummer mit dem Rechercheparser geprüft."),
            "einschraenkung": LIMITATION,
        })

    # Alle Begleitdateien vor der Parserprüfung schreiben: Der Parser liest sämtliche Dateien des Standordners,
    # daher bleibt der Dateibestand zwischen Erst- und Wiederholungslauf gleich.
    write_readmes(base)
    write_report(base, entry, blocks, pdf_result, None, manifest)
    write_check(None)
    parser_result = check_parser(entry, blocks)
    write_report(base, entry, blocks, pdf_result, parser_result, manifest)
    write_check(parser_result)
    check_links(base)

    register_path = ROOT / "Web_Archiv/Archivregister.json"
    register = json.loads(register_path.read_text(encoding="utf-8-sig"))
    register["eintraege"] = [e for e in register["eintraege"] if e["original_quelle"] != entry["original_quelle"]] + [entry]
    write_json(register_path, register)
    print(json.dumps({"dokument": KUERZEL, "textabsaetze": transferred, "randnummern": len(RANDNUMMERN),
                      "pdf_abweichungen": pdf_result["abweichungen"],
                      "fundstellen": parser_result["fundstellen_und_dokumentteile"], "pruefung_erfolgreich": True},
                     ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
