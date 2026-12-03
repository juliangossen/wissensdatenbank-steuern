"""Reproduzierbare, zeilengetreue Übernahme der gelieferten Textkopie des BMF-Schreibens vom 15.10.2024 (E-Rechnung).

Der Konverter arbeitet ausschließlich mit der archivierten TXT-Kopie und den bereits archivierten
Vergleichsquellen im Bestand. Er lädt nichts aus dem Internet und verändert keine fremden Dokumente.
Erzeugte Text- und JSON-Dateien werden plattformunabhängig mit CRLF geschrieben, damit die
registrierten Prüfsummen unter Windows und Linux gleich bleiben.
"""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
import argparse
import hashlib
import json
import re
import shutil
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
DATE = "2026-12-03"
VERSION = "Stand_" + DATE
AREA = Path("Steuerrecht/Verwaltungsanweisungen/E_Rechnung")
NAME = "2024-10-15-einfuehrung-e-rechnung-nwb-kopie.txt"
CHAT_NAME = "685e2607-attachment.txt"
SHA256_KOPIE = "9788f99909ea58f1a0f212ab8b1dea0fcf8bd147458a2ecd3414f3f859ade3cf"
MARKDOWN = "2024-10-15-obligatorische-elektronische-rechnung.md"
KUERZEL = "E-Rechnung BMF 15.10.2024"
BETREFF = ("Ausstellung von Rechnungen nach § 14 UStG; Einführung der obligatorischen elektronischen "
           "Rechnung bei Umsätzen zwischen inländischen Unternehmern ab dem 1. Januar 2025")
TITEL = BETREFF + " (BMF-Schreiben vom 15.10.2024)"
BEREICH = "Steuerrecht / Verwaltungsanweisungen / E-Rechnung"
TYP = "Verwaltungsanweisung (Webkopie)"
GZ = "III C 2 - S 7287-a/23/10001 :007"
FUNDSTELLE = "BStBl 2024 I S. 1320"
NWB = "NWB KAAAJ-68891"
GZ_2025 = "III C 2 - S 7287-a/00019/007/243"

# Erwarteter Aufbau der gelieferten Kopie (Zeilennummern ab 1). Abweichungen brechen ab.
KOPF = [1, 2, 3, 5]
SEITENELEMENTE = {7: "Anzeige", 9: "Warum sehen Sie Werbung?"}
UEBERSCHRIFTEN = [10, 17, 18, 22, 23, 24, 38, 42, 43, 62, 102, 118, 125, 142, 149, 159, 166, 167,
                  171, 196, 206, 213, 223, 233, 249, 256, 269, 273]
FUSS_AB = 280
RANDNUMMERN = list(range(1, 69))

DOKUMENT_2026 = ROOT / "Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-11-03/2026-10-15-obligatorische-elektronische-rechnung.md"
USTAE = ROOT / "Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/UStAE/Stand_2026-09-09/UStAE.md"
# Zitate dieses Schreibens in bereits archivierten Quellen und die erwartete Entsprechung in der Kopie.
ZITATE = [
    {"quelle": DOKUMENT_2026, "zitat": "Rn. 48 des BMF-Schreibens vom 15. Oktober 2024",
     "randnummern": [48], "abschnitt": "3.4.", "textmerkmal": "31. Dezember 2027"},
    {"quelle": DOKUMENT_2026, "zitat": "Rn. 51 des BMF-Schreibens vom 15. Oktober 2024",
     "randnummern": [51], "abschnitt": "3.5.", "textmerkmal": "Änderung der Bemessungsgrundlage"},
    {"quelle": DOKUMENT_2026, "zitat": "Rn. 55 bis 59 des BMF-Schreibens vom 15. Oktober 2024",
     "randnummern": [55, 56, 57, 58, 59], "abschnitt": "4.", "textmerkmal": None},
    {"quelle": DOKUMENT_2026, "zitat": "BMF-Schreiben vom 15. Oktober 2024, BStBl I S. 1320, Rn. 62 bis 65",
     "randnummern": [62, 63, 64, 65], "abschnitt": "III.", "textmerkmal": None},
    {"quelle": USTAE, "zitat": "BMF v. 15.10.2024, BStBl. I, 1320, Rn. 62–65",
     "randnummern": [62, 63, 64, 65], "abschnitt": "III.", "textmerkmal": None},
]

HEADING_PATTERN = re.compile(r"(?:[IVX]+\.|\d+\.(?:\d+\.?)*) \S")
UNSAFE_HEADING = re.compile(r"[<>&*_\[\]`#\\]")

LIMITATION = (
    "Die Kopie enthält Rn. 1 bis 68 mit 28 Gliederungsüberschriften, einen Fundstellenkopf der Datenbank, zwei Seitenelemente "
    "der Webseite („Anzeige“, „Warum sehen Sie Werbung?“) und den Fundstellennachweis; Seitenelemente und Nachweis sind "
    "gekennzeichnet und nicht Teil des Schreibens. Aufzählungszeichen und Gliederungsbuchstaben fehlen in der Kopie; in Rn. 8 "
    "fehlen die Buchstaben, auf die Rn. 8, 19 und 21 verweisen. Sie werden nicht ergänzt. Briefkopf und Inhaltsübersicht "
    "sind in der Kopie nicht enthalten."
)
OFFICIAL_NOTE = (
    "Kein amtlicher Wortlautvergleich: Die BMF-Website war aus der Erfassungsumgebung am 03.12.2026 nicht abrufbar. "
    "Randnummernfolge 1 bis 68 und Gliederung innerhalb der Kopie geprüft; die Zuordnung der Rn. 48, 51, 55 bis 59 und "
    "62 bis 65 stimmt mit den Zitaten im archivierten UStAE (Stand 02.06.2026) und im BMF-Schreiben vom 15.10.2026 überein."
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\r\n") as handle:
        handle.write(text)


def write_json(path, value):
    write_text(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def normalize(text):
    return re.sub(r"[\t  ]+", " ", unicodedata.normalize("NFC", text)).strip()


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def heading_level(text):
    if re.match(r"[IVX]+\. ", text):
        return 2
    number = re.match(r"(\d+(?:\.\d+)*)\.? ", text).group(1)
    return 2 + number.count(".") + 1


def block(line_no, inner):
    return f"<!-- quelle:z{line_no}-{line_no} -->\n{inner}\n<!-- /quelle:z{line_no}-{line_no} -->"


def archive_source(eingang):
    archive = ROOT / "Web_Archiv/02_In_Markdown_umgewandelt" / VERSION / AREA / NAME
    archive.parent.mkdir(parents=True, exist_ok=True)
    if eingang:
        incoming = Path(eingang)
        assert digest(incoming) == SHA256_KOPIE, "Eingangsdatei weicht von der registrierten Kopie ab"
        if archive.exists():
            assert incoming.read_bytes() == archive.read_bytes(), "Archivquelle weicht vom Eingang ab"
        else:
            shutil.copyfile(incoming, archive)
    assert archive.is_file(), f"Archivierte Quelle fehlt: {archive}"
    assert digest(archive) == SHA256_KOPIE, "Archivierte Quelle wurde verändert"
    return archive


def check_structure(lines):
    nonempty = [i for i, line in enumerate(lines, 1) if line.strip()]
    headings = [i for i in nonempty if HEADING_PATTERN.match(lines[i - 1])]
    assert headings == UEBERSCHRIFTEN, ("Gliederung weicht ab", headings)
    for i in headings:
        assert not UNSAFE_HEADING.search(lines[i - 1]), f"Überschrift mit Markdown-Sonderzeichen: Zeile {i}"
    margins = [i for i in nonempty if re.fullmatch(r"\d+", lines[i - 1])]
    assert [int(lines[i - 1]) for i in margins] == RANDNUMMERN, "Randnummernfolge weicht ab"
    assert [i for i in nonempty if i < UEBERSCHRIFTEN[0]] == KOPF + list(SEITENELEMENTE), "Dokumentkopf weicht ab"
    assert all(lines[i - 1] == text for i, text in SEITENELEMENTE.items()), "Seitenelemente weichen ab"
    assert margins[-1] < FUSS_AB and lines[FUSS_AB - 1].startswith("BMF v. 15.10.2024 - " + GZ), "Fußbereich weicht ab"
    assert lines[-1] == NWB and FUNDSTELLE in lines[0] and lines[1] == BETREFF, "Kopfangaben weichen ab"
    return nonempty, headings, margins


def margin_contexts(lines, nonempty, headings, margins):
    """Text und Abschnitt jeder Randnummer innerhalb der Kopie."""
    result = {}
    section = None
    current = None
    for i in nonempty:
        if i >= FUSS_AB:
            break
        if i in headings:
            section = lines[i - 1]
            current = None
        elif i in margins:
            current = int(lines[i - 1])
            result[current] = {"abschnitt": section, "zeilen": []}
        elif current is not None:
            result[current]["zeilen"].append(i)
    assert sorted(result) == RANDNUMMERN and all(result[rn]["zeilen"] for rn in RANDNUMMERN)
    return result


def check_citations(lines, contexts):
    findings = []
    for item in ZITATE:
        cited = re.sub(r"\s+", " ", item["quelle"].read_text(encoding="utf-8-sig"))
        assert item["zitat"] in cited, f"Zitat fehlt in {item['quelle']}: {item['zitat']}"
        sections = {contexts[rn]["abschnitt"] for rn in item["randnummern"]}
        assert len(sections) == 1, (item["zitat"], sections)
        target = sections.pop()
        assert target.startswith(item["abschnitt"]), (item["zitat"], target)
        if item["textmerkmal"]:
            for rn in item["randnummern"]:
                text = " ".join(lines[i - 1] for i in contexts[rn]["zeilen"])
                assert item["textmerkmal"] in text, (rn, item["textmerkmal"])
        findings.append({
            "quelle": item["quelle"].relative_to(ROOT).as_posix(),
            "sha256_quelle": digest(item["quelle"]),
            "zitat": item["zitat"],
            "randnummern": item["randnummern"],
            "befund": f"In der Kopie unter „{target}“" + (f"; Textmerkmal „{item['textmerkmal']}“ vorhanden." if item["textmerkmal"] else "."),
        })
    return findings


def navigation(lines, headings):
    entries = ["- [Dokumentkopf der Kopie](#dokumentkopf)", "- [Seitenelemente der Webseite](#seitenelemente)"]
    for index, i in enumerate(headings, 1):
        text = lines[i - 1]
        entries.append("  " * (heading_level(text) - 2) + f"- [{text}](#abschnitt-{index})")
    entries.append("- [Fundstellennachweis der Kopie](#fundstellennachweis)")
    margins = " · ".join(f"[{rn}](#rn-{rn})" for rn in RANDNUMMERN)
    return "\n".join(entries) + "\n\nRandnummern: " + margins


def render(lines, nonempty, headings, margins):
    parts = [
        "\n".join([
            "---",
            f'titel: "{TITEL}"',
            'dokumenttyp: "Verwaltungsanweisung / BMF-Schreiben (Webkopie)"',
            'rechtsgebiet: "Steuerrecht / Umsatzsteuer / E-Rechnung"',
            f'quellenabgleich: "{DATE}"',
            'schreiben_vom: "2024-10-15"',
            'fassung: "Originalschreiben; nicht konsolidiert"',
            f'geschaeftszeichen: "{GZ}"',
            f'fundstelle: "{FUNDSTELLE}"',
            f'quelle: "Textkopie aus der NWB-Datenbank ({NWB}), vom Nutzer bereitgestellt"',
            "---",
        ]),
        "# E-Rechnung: BMF-Schreiben vom 15. Oktober 2024",
        BETREFF,
        f"**Fundstelle: {FUNDSTELLE} · GZ {GZ} · Erfassung: 03.12.2026.**",
        f"Quelle ist eine vom Nutzer bereitgestellte Textkopie aus der NWB-Datenbank ({NWB}); Ausgangs-URL und Abrufdatum "
        "sind nicht mitkopiert. Sämtliche nichtleeren Zeilen der Kopie werden unverändert und in Originalreihenfolge übertragen, "
        "einschließlich zweier Seitenelemente der Webseite und des Fundstellennachweises der Datenbank. Die Gliederungsüberschriften "
        "der Kopie erscheinen als Markdown-Überschriften; die Randnummern erhalten zusätzlich redaktionelle Navigationsüberschriften „Rn.“.",
        f"**Fassung:** Originalschreiben vom 15.10.2024, nicht konsolidiert. Das BMF-Schreiben vom 15.10.2025 ({GZ_2025}, "
        "BStBl I 2025 S. 1806) ändert bzw. ergänzt dieses Schreiben in einzelnen Randnummern und Zwischenüberschriften und passt "
        "den UStAE an; das BMF-Schreiben vom 15.10.2026 ergänzt beide Schreiben. Diese Änderungen sind hier nicht eingearbeitet. "
        "Verknüpfungen stehen in der [Fassungsübersicht](README.md).",
        "**Übertragungsgrenzen:** Aufzählungszeichen und Gliederungsbuchstaben fehlen in der Kopie; Listenpunkte stehen als "
        "einzelne Absätze. In Rn. 8 fehlen damit die Buchstaben, auf die Rn. 8, 19 und 21 mit „Buchstabe a)“ und „b)“ verweisen. "
        "Sie werden nicht ergänzt. Die Kopie enthält keinen Briefkopf und keine Inhaltsübersicht. Die Zeilen „Anzeige“ und "
        "„Warum sehen Sie Werbung?“ sind Seitenelemente der Webseite und kein Bestandteil des Schreibens.",
        "**Amtlicher Abgleich:** Kein Wortlautvergleich; die BMF-Website war aus der Erfassungsumgebung am 03.12.2026 nicht "
        "abrufbar. Geprüft sind die lückenlose Randnummernfolge 1 bis 68, die Gliederung und die Zuordnung der Randnummern 48, 51, "
        "55 bis 59 und 62 bis 65 zu den Zitaten im archivierten UStAE (Stand 02.06.2026) und im BMF-Schreiben vom 15.10.2026.",
        f"[Originalkopie](Quellen/{NAME}) · [Prüfbericht](Pruefung/Pruefbericht.md) · [Fassungsübersicht](README.md)",
        "## Navigation",
        navigation(lines, headings),
        "---",
    ]
    section_index = 0
    for i in nonempty:
        line = lines[i - 1]
        if i == KOPF[0]:
            parts.append('<a id="dokumentkopf"></a>\n\n## Dokumentkopf der Kopie')
        elif i == min(SEITENELEMENTE):
            parts.append('<a id="seitenelemente"></a>\n\n## Seitenelemente der Webseite (kein Bestandteil des Schreibens)')
        elif i == FUSS_AB:
            parts.append('<a id="fundstellennachweis"></a>\n\n## Fundstellennachweis der Kopie (kein Bestandteil des Schreibens)')
        if i in headings:
            section_index += 1
            parts.append(f'<a id="abschnitt-{section_index}"></a>')
            parts.append(block(i, "#" * heading_level(line) + " " + line))
        elif i in margins:
            parts.append(f'<a id="rn-{line}"></a>\n\n###### Rn. {line}')
            parts.append(block(i, f'<p class="randnummer"><strong>{line}</strong></p>'))
        else:
            parts.append(block(i, f"<p>{escape(line, quote=False)}</p>"))
    return "\n\n".join(parts) + "\n"


def verify(markdown_path, lines, nonempty, headings):
    actual = markdown_path.read_text(encoding="utf-8")
    blocks = re.findall(r"<!-- quelle:z(\d+)-(\d+) -->\n(.*?)\n<!-- /quelle:z\1-\2 -->", actual, re.S)
    assert [int(start) for start, _, _ in blocks] == nonempty, "Quellzeilen nicht genau einmal in Reihenfolge"
    for start, end, body in blocks:
        assert start == end
        heading = re.fullmatch(r"(#{2,5}) (.+)", body)
        if heading:
            assert int(start) in headings
            visible = heading.group(2)
        else:
            parser = VisibleText()
            parser.feed(body)
            parser.close()
            visible = "".join(parser.parts)
        assert visible == lines[int(start) - 1], f"Textabweichung in Zeile {start}"
    anchors = re.findall(r'<a id="([^"]+)"></a>', actual)
    assert len(anchors) == len(set(anchors)), "Doppelte Sprungmarken"
    assert [a for a in anchors if a.startswith("rn-")] == [f"rn-{rn}" for rn in RANDNUMMERN]
    return len(blocks)


def check_parser(entry, lines, contexts):
    """Prüft mit dem Rechercheparser, dass jede Randnummer einzeln und vollständig abrufbar ist."""
    sys.path.insert(0, str(ROOT / "Werkzeuge/Recherche"))
    import parser as recherche_parser
    candidate = dict(entry, bearbeitungsstatus="in_markdown_umgewandelt", titel=entry["dokument"])
    document, provisions, assets = recherche_parser._parse_document(ROOT, candidate, {})
    by_reference = {p["reference"]: p for p in provisions}
    for rn in RANDNUMMERN:
        text = by_reference[f"Rn. {rn}"]["search_text"]
        for i in contexts[rn]["zeilen"]:
            assert normalize(lines[i - 1]) in text, f"Rn. {rn}: Zeile {i} fehlt in der Fundstelle"
        assert NWB not in text and "Warum sehen Sie Werbung?" not in text, f"Rn. {rn} enthält Seitenelemente"
    return {
        "parser_version": recherche_parser.PARSER_VERSION,
        "dokumentkennung": document["doc_id"],
        "fundstellen_und_dokumentteile": len(provisions),
        "randnummern_einzeln_abrufbar": len(RANDNUMMERN),
        "gliederungsreferenzen": [p["reference"] for p in provisions
                                  if p["kind"] == "provision" and not p["reference"].startswith("Rn. ")],
        "dateien_im_standordner": len(assets),
    }


def write_readme(base):
    write_text(base / "README.md", "\n\n".join([
        "# E-Rechnung: BMF-Schreiben vom 15.10.2024 (Webkopie)",
        f"[Markdown-Volltext]({MARKDOWN}) · [Originalkopie](Quellen/{NAME}) · [Prüfbericht](Pruefung/Pruefbericht.md) · "
        "[Maschinenlesbare Prüfung](Pruefung/Vollstaendigkeitspruefung.json)",
        f"Das BMF-Schreiben vom **15. Oktober 2024** (GZ **{GZ}**, {FUNDSTELLE}) ist als eigenständige Verwaltungsanweisung aus einer "
        f"gelieferten Textkopie der NWB-Datenbank ({NWB}) erfasst. Der Standordner bezeichnet die Erfassung vom **3. Dezember 2026**.",
        "## Einordnung und Verknüpfungen",
        f"Erfasst ist das Originalschreiben ohne spätere Änderungen. Das BMF-Schreiben vom 15.10.2025 ({GZ_2025}, BStBl I 2025 S. 1806) "
        "ändert bzw. ergänzt es in einzelnen Randnummern und ist im Bestand nicht als Volltext enthalten. Das "
        "[BMF-Schreiben vom 15.10.2026](../Stand_2026-11-03/2026-10-15-obligatorische-elektronische-rechnung.md) ergänzt beide "
        "Schreiben und verweist unter anderem auf Rn. 48, 51, 55 bis 59 und 62 bis 65 dieses Schreibens. Die "
        "[UStAE-Webkopie](../../UStAE/Stand_2026-09-09/UStAE.md#abschnitt-14-1) (Stand 02.06.2026) verweist in ihren Fußnoten zu "
        "A 14.1 für die Übergangsregelungen auf Rn. 62 bis 65.",
        "Eine konsolidierte Gesamtfassung wird nicht hergestellt. Der Importtag bestätigt keine Aktualität des Schreibens oder der "
        "in Bezug genommenen Quellen.",
        "## Übertragungsgrenzen",
        LIMITATION + " " + OFFICIAL_NOTE,
        "## Reproduzierbare Prüfung",
        "Voraussetzung: Python 3 ohne Zusatzpakete. Die Konvertierung arbeitet ausschließlich mit der archivierten TXT-Kopie und "
        "den bereits archivierten Vergleichsquellen.",
        "```powershell\npy Werkzeuge/E_Rechnung_Import_2026-12-03/importieren.py\n```",
    ]) + "\n")


def write_report(base, completeness, citations, parser_check, lines, nonempty):
    citation_lines = "\n".join(f"- `{c['quelle']}`: „{c['zitat']}“ ({c['befund']})" for c in citations)
    parser_section = []
    if parser_check:
        parser_section = [
            "## Rechercheparser",
            f"Mit `Werkzeuge/Recherche/parser.py` ({parser_check['parser_version']}) ergibt das Dokument "
            f"{parser_check['fundstellen_und_dokumentteile']} Fundstellen und Dokumentteile. Jede der 68 Randnummern ist als eigene "
            "Fundstelle „Rn. N“ abrufbar und enthält sämtliche Quellzeilen bis zur nächsten Randnummer oder Überschrift; "
            "Seitenelemente und Fundstellennachweis gehören zu keiner Randnummer.",
        ]
    write_text(base / "Pruefung/Pruefbericht.md", "\n\n".join([
        f"# Prüfnachweis: {KUERZEL}",
        "Prüfung am 03.12.2026. Die vollständige Übertragung der gelieferten Kopie wurde bestätigt.",
        completeness,
        "## Übertragungsprüfung",
        f"{len(lines)} Quellzeilen, davon {len(nonempty)} nichtleer. Alle nichtleeren Zeilen wurden genau einmal in Originalreihenfolge "
        "übernommen. Nach Rücklesen des erzeugten Dokuments wurde der sichtbare Text jedes markierten Blocks zeichenweise mit seiner "
        "Quellzeile verglichen; bei Überschriften ist das der Text ohne Markdown-Ebenenzeichen. Die Randnummern 1 bis 68 stehen in der "
        "Kopie lückenlos als eigene Zeilen, die 28 Gliederungsüberschriften folgen dem erwarteten Aufbau. Leerzeilen dienen lediglich "
        "der Formatierung. Originaldatei und Quellenkopie sind byteidentisch; beide SHA-256-Prüfsummen stehen im maschinenlesbaren Nachweis.",
        "## Herkunft der Kopie",
        f"Der Text wurde vom Nutzer im Chat bereitgestellt und dort als `{CHAT_NAME}` übergeben (UTF-8, CRLF-Zeilenenden, ohne "
        f"abschließenden Zeilenumbruch, SHA-256 `{SHA256_KOPIE}`). Die Datei ist unverändert unter dem Namen `{NAME}` archiviert. "
        f"Fundstellenkopf, Fundstellennachweis und Dokumentnummer ({NWB}) weisen die NWB-Datenbank als Ausgangsquelle aus; "
        "Ausgangs-URL und Abrufdatum fehlen.",
        "## Fassung und Abgrenzung",
        f"Übernommen ist das Originalschreiben vom 15.10.2024. Das BMF-Schreiben vom 15.10.2025 ({GZ_2025}, BStBl I 2025 S. 1806) "
        "ändert bzw. ergänzt es in einzelnen Randnummern und Zwischenüberschriften und ist nicht als Volltext im Bestand. Das archivierte "
        "BMF-Schreiben vom 15.10.2026 ergänzt beide Schreiben. Eine konsolidierte Gesamtfassung wird nicht hergestellt; Schreibweisen "
        "und Kopierfehler werden nicht berichtigt. Die Übernahme bestätigt weder die vollständige Wiedergabe des amtlichen Schreibens "
        "in der Datenbankkopie noch dessen heutige Anwendbarkeit.",
        "## Amtlicher Quellenabgleich und Zitatabgleich im Bestand",
        OFFICIAL_NOTE,
        "Geprüfte Zitate (Prüfsummen der zitierenden Dateien im maschinenlesbaren Nachweis):",
        citation_lines,
        *parser_section,
        "## Reproduktion",
        "Im Projektordner: `Werkzeuge/Recherche/.venv/Scripts/python.exe -B Werkzeuge/E_Rechnung_Import_2026-12-03/importieren.py`. "
        "Der Konverter verwendet beim Wiederholungslauf die archivierte TXT-Datei. Anschließend `Werkzeuge/web_archiv_index_erstellen.py` "
        "und `Werkzeuge/bestand_erstellen.py` ausführen.",
        "[Maschinenlesbare Prüfung](Vollstaendigkeitspruefung.json)",
    ]) + "\n")


def main():
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument("--eingang", help="Pfad der gelieferten TXT-Datei beim Erstimport")
    options = arguments.parse_args()

    archive = archive_source(options.eingang)
    base = ROOT / "Rechtsgebiete" / AREA / VERSION
    (base / "Quellen").mkdir(parents=True, exist_ok=True)
    (base / "Pruefung").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(archive, base / "Quellen" / NAME)
    assert digest(base / "Quellen" / NAME) == SHA256_KOPIE

    lines = archive.read_text(encoding="utf-8-sig").splitlines()
    nonempty, headings, margins = check_structure(lines)
    contexts = margin_contexts(lines, nonempty, headings, margins)
    citations = check_citations(lines, contexts)

    markdown = base / MARKDOWN
    write_text(markdown, render(lines, nonempty, headings, margins))
    transferred = verify(markdown, lines, nonempty, headings)

    completeness = (f"Alle {transferred} nichtleeren Quellzeilen vollständig und zeichengetreu übertragen; 68 Randnummern und "
                    "28 Gliederungsüberschriften mit Sprungmarken. " + LIMITATION)
    stand = [
        f"Webkopie aus der NWB-Datenbank ({NWB}): BMF-Schreiben vom 15.10.2024, {GZ}, {FUNDSTELLE}; Originalschreiben, nicht konsolidiert.",
        f"Geändert bzw. ergänzt durch BMF-Schreiben vom 15.10.2025 ({GZ_2025}, BStBl I 2025 S. 1806) und ergänzt durch "
        "BMF-Schreiben vom 15.10.2026; diese Änderungen sind nicht eingearbeitet.",
        OFFICIAL_NOTE,
    ]
    entry = {
        "dokument": TITEL, "kuerzel": KUERZEL, "bereich": BEREICH, "typ": TYP,
        "urspruenglicher_dateiname": NAME, "status": "in_markdown_umgewandelt", "archivversion": VERSION,
        "erfasst_am": DATE, "quellenabgleich": DATE, "quellenstand": stand, "quellformat": "Webkopie (TXT)",
        "original_quelle": archive.relative_to(ROOT).as_posix(), "markdown": markdown.relative_to(ROOT).as_posix(),
        "pruefbericht": (base / "Pruefung/Pruefbericht.md").relative_to(ROOT).as_posix(),
        "sha256_original_quelle": digest(archive), "sha256_markdown": digest(markdown),
        "quelle": (f"Vom Nutzer bereitgestellte Textkopie aus der NWB-Datenbank ({NWB}); im Chat als {CHAT_NAME} übergeben, "
                   "Ausgangs-URL nicht mitkopiert. Amtliche Fundstelle: " + FUNDSTELLE + "."),
        "vollstaendigkeit": completeness, "randnummern": len(RANDNUMMERN),
    }

    # Begleitdateien vor der Parserprüfung schreiben: Der Parser liest alle verlinkten Dateien des Standordners.
    write_readme(base)
    write_report(base, completeness, citations, None, lines, nonempty)
    parser_check = check_parser(entry, lines, contexts)
    write_report(base, completeness, citations, parser_check, lines, nonempty)

    write_json(base / "Pruefung/Vollstaendigkeitspruefung.json", {
        "pruefung_erfolgreich": True,
        "sha256_original_quelle": entry["sha256_original_quelle"],
        "sha256_markdown": entry["sha256_markdown"],
        "quellzeilen_gesamt": len(lines),
        "quellzeilen_nichtleer": len(nonempty),
        "uebernommene_quellzeilen": nonempty,
        "randnummern": RANDNUMMERN,
        "gliederungsueberschriften": [{"zeile": i, "ebene": heading_level(lines[i - 1]), "text": lines[i - 1]} for i in headings],
        "seitenelemente_der_kopie": sorted(SEITENELEMENTE),
        "fundstellennachweis_der_kopie": [i for i in nonempty if i >= FUSS_AB],
        "zitatabgleich": citations,
        "parserpruefung": parser_check,
        "methode": ("Jeder nichtleere Quelltext genau einmal in ursprünglicher Reihenfolge; sichtbarer Text jedes zurückgelesenen "
                    "Quellblocks zeichenidentisch zur TXT-Zeile (bei Überschriften ohne Markdown-Ebenenzeichen). Randnummern und "
                    "Gliederung gegen den erwarteten Aufbau geprüft; Zitate im Bestand gegen die Randnummernzuordnung geprüft; "
                    "Abrufbarkeit jeder Randnummer mit dem Rechercheparser geprüft."),
        "einschraenkung": LIMITATION + " " + OFFICIAL_NOTE,
    })

    register_path = ROOT / "Web_Archiv/Archivregister.json"
    register = json.loads(register_path.read_text(encoding="utf-8-sig"))
    register["eintraege"] = [e for e in register["eintraege"] if e["original_quelle"] != entry["original_quelle"]] + [entry]
    write_json(register_path, register)
    print(json.dumps({"dokument": KUERZEL, "quellzeilen": transferred, "randnummern": len(RANDNUMMERN),
                      "fundstellen": parser_check["fundstellen_und_dokumentteile"], "pruefung_erfolgreich": True},
                     ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
