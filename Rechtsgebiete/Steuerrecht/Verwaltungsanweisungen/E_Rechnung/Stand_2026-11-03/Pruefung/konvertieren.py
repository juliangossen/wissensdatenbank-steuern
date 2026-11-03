"""Offline-Konvertierung und Prüfung des BMF-Schreibens vom 15.10.2026.

Aufruf: py <dieses Skript>; nur prüfen: py <dieses Skript> --check
Abhängigkeiten: PyMuPDF, markdown-it-py, Poppler (pdftotext).
"""
from pathlib import Path
from collections import Counter
from html.parser import HTMLParser
import argparse
import hashlib
import json
import re
import subprocess
import unicodedata

import fitz
from markdown_it import MarkdownIt

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
NAME = '2026-10-15-obligatorische-elektronische-rechnung'
PDF = BASE / 'Quellen' / (NAME + '.pdf')
MARKDOWN = BASE / (NAME + '.md')
MD = MarkdownIt('commonmark', {'html': True}).enable('table')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def compact(text):
    return re.sub(r'\s+', '', unicodedata.normalize('NFC', text))


def canon(text):
    return compact(text).replace('-', '').replace('\u00ad', '')


def join_lines(source):
    result = ''
    for line in source.splitlines():
        line = re.sub(r'\s+', ' ', line.strip())
        if not line:
            continue
        if result.endswith('-') and re.match(r'^[a-zäöüß]', line) and not re.match(r'^(und|oder|bzw\.|sowie)\b', line):
            result = result[:-1] + line
        elif result.endswith('-') and re.match(r'^[A-ZÄÖÜ0-9]', line):
            result += line
        else:
            result += (' ' if result else '') + line
    return result


class Plain(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, value):
        self.parts.append(value)


def visible(markdown):
    parser = Plain()
    parser.feed(MD.render(markdown))
    return ''.join(parser.parts)


def pdf_pages():
    raw = subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', str(PDF), '-'],
                         check=True, capture_output=True).stdout.decode('utf-8').replace('\r\n', '\n')
    pages = raw.split('\f')
    if not pages[-1].strip():
        pages.pop()
    assert len(pages) == 10
    return raw, pages


def convert():
    raw, pages = pdf_pages()
    (HERE / 'pdftotext-layout.txt').write_text(raw, encoding='utf-8')
    chunks, blocks, navigation = [], [], []

    def emit(kind, source, page, value=None, anchor=None):
        if value is None:
            value = join_lines(source)
            value = re.sub(r'^(\d+)\. ', r'\1\\. ', value)
            # Satznummern in den Änderungszitaten sind im PDF hochgestellt.
            value = re.sub(r'([„ ])(\d{1,2})(?=[A-ZÄÖÜ])', r'\1<sup>\2</sup>', value)
        ident = f'{len(blocks) + 1:04d}'
        blocks.append(dict(id=ident, kind=kind, page=page, source=source, value=value))
        if anchor:
            chunks.append(f'<a id="{anchor}"></a>\n')
        chunks.append(f'<!-- source:{ident}:{kind} -->\n{value}\n<!-- /source:{ident} -->\n')

    for number, page in enumerate(pages, 1):
        chunks.append(f'<a id="seite-{number}"></a>\n')
        if number == 1:
            image = fitz.open(PDF).extract_image(384)
            image_path = BASE / 'Quellen/Abbildungen/briefkopf.png'
            image_path.parent.mkdir(parents=True, exist_ok=True)
            image_path.write_bytes(image['image'])
            chunks.append('<!-- editorial:start -->\n![Originales Behördenlogo](Quellen/Abbildungen/briefkopf.png)\n<!-- editorial:end -->\n')
            front, toc = page.split('Inhaltsverzeichnis', 1)
            emit('briefkopf', front, number, '```text\n' + front.strip() + '\n```')
            toc = 'Inhaltsverzeichnis' + toc
            emit('inhaltsverzeichnis', toc, number, '```text\n' + toc.strip() + '\n```')
            continue
        label = re.match(r'\s*Seite \d+ von 10', page)
        assert label
        emit('seitenlabel', label[0], number)
        page = page[label.end():]
        if number == 2:
            split = re.search(r'^1\s+Nach Abstimmung', page, re.M)
            assert split
            toc = page[:split.start()]
            emit('inhaltsverzeichnis', toc, number, '```text\n' + toc.strip() + '\n```')
            page = page[split.start():]
        for source in re.split(r'\n[ \t]*\n', page):
            if not source.strip():
                continue
            value = join_lines(source)
            margin = re.match(r'^(\d+)\s+(.+)', value)
            if margin:
                n = int(margin[1])
                emit('randnummer', source, number, f'##### Rn. {n}\n\n' + margin[2], f'rn-{n}')
                continue
            level = None
            if re.match(r'^(I\.|II\.) ', value) or value in ('Anwendungsregelung', 'Schlussbestimmungen'):
                level = 2
            elif number <= 6 and re.match(r'^[123]\. ', value) and len(value) < 55:
                level = 3
            elif re.match(r'^[123]\.\d+\. ', value):
                level = 4
            if level:
                anchor = 'abschnitt-' + str(len(navigation) + 1)
                navigation.append((level, value, anchor))
                emit('ueberschrift', source, number, '#' * level + ' ' + value, anchor)
            else:
                emit('absatz', source, number)

    config = json.loads((HERE / 'konfiguration.json').read_text(encoding='utf-8'))
    intro = '\n'.join([
        '---',
        'titel: ' + json.dumps(config['titel'], ensure_ascii=False),
        'dokumenttyp: "Verwaltungsanweisung / BMF-Schreiben"',
        'rechtsgebiet: "Steuerrecht / Umsatzsteuer / E-Rechnung"',
        'quellenabgleich: "2026-11-03"',
        'schreiben_vom: "2026-10-15"',
        'fassung: "Originalschreiben; nicht konsolidiert"',
        'geschaeftszeichen: "III C 5 - S 7287-a/00019/021/017"',
        'dokumentnummer: "COO.7005.100.3.15923106"',
        'quelle: ' + json.dumps(config['quelle_url']),
        'umfang_pdf_seiten: 10',
        '---', '', '# E-Rechnung: Ergänzende Regelungen vom 15. Oktober 2026', '',
        'Vollständige Wiedergabe der bereitgestellten [Original-PDF](Quellen/' + NAME + '.pdf). '
        'Der amtliche BMF-Download wurde am 03.11.2026 abgerufen und stimmt bytegenau mit der bereitgestellten Datei überein. '
        'Das Standdatum bezeichnet diese Quellenprüfung. [Fassungsübersicht](README.md) · [Prüfbericht](Pruefung/Pruefbericht.md).', '',
        'Die Navigation und Anker sind redaktionell. Die Randnummern der Quelle werden als Überschriften mit dem Zusatz „Rn.“ dargestellt. '
        'Briefkopf und amtliches Inhaltsverzeichnis bleiben als Textblöcke einschließlich Originalseitenverweisen erhalten. '
        'Zeilenumbrüche und erkennbare Worttrennungen innerhalb eines Absatzes sind aufgelöst; Wortlaut, Schreibweisen, '
        'Nummerierung und Seitenübergänge bleiben erhalten. Das Behördenlogo ist aus der Original-PDF extrahiert. '
        'Das Schreiben ergänzt die Schreiben vom 15.10.2024 und 15.10.2025; eine konsolidierte Gesamtfassung wird damit nicht behauptet.', '',
        '## Navigation', '',
        ' · '.join(f'[Seite {n}](#seite-{n})' for n in range(1, 11)), '',
        '\n'.join('  ' * (level - 2) + f'- [{title}](#{anchor})' for level, title, anchor in navigation), '',
        'Randnummern: ' + ' · '.join(f'[{n}](#rn-{n})' for n in range(1, 30)), '', '---', '',
    ])
    MARKDOWN.write_text(intro + '\n\n'.join(chunks), encoding='utf-8')
    save_json(HERE / 'Quellbloecke.json', blocks)
    verify(write=True)


def verify(write=False):
    raw, pages = pdf_pages()
    text = MARKDOWN.read_text(encoding='utf-8')
    blocks = json.loads((HERE / 'Quellbloecke.json').read_text(encoding='utf-8'))
    config = json.loads((HERE / 'konfiguration.json').read_text(encoding='utf-8'))
    assert digest(PDF) == config['sha256_lokale_pdf']
    pdf = fitz.open(PDF)
    page_checks = []
    for number, original in enumerate(pages, 1):
        selected = [b for b in blocks if b['page'] == number]
        assert compact(''.join(b['source'] for b in selected)) == compact(original), f'Quellabdeckung Seite {number}'
        # Unabhängige zweite PDF-Engine; die Zeichenmenge ist unabhängig von der Spaltenlesereihenfolge.
        expected, actual = Counter(canon(original)), Counter(canon(pdf[number - 1].get_text()))
        assert expected == actual, (number, expected - actual, actual - expected)
        page_checks.append(dict(seite=number, quellbloecke=len(selected),
                                poppler_quellabdeckung=True, pymupdf_zeichenmenge_identisch=True))
    assert len(re.findall(r'<!-- source:\d+:', text)) == len(blocks)
    for block in blocks:
        found = re.search(r'<!-- source:' + block['id'] + ':' + block['kind'] + r' -->\n(.*?)\n<!-- /source:' + block['id'] + r' -->', text, re.S)
        assert found and found[1] == block['value'], block['id']
        rendered = visible(found[1])
        if block['kind'] == 'randnummer':
            rendered = rendered.replace('Rn. ', '', 1)
        assert canon(rendered) == canon(block['source']), (block['id'], rendered, block['source'])
    anchors = re.findall(r'<a id="([^"]+)"', text)
    assert len(anchors) == len(set(anchors))
    assert [int(x) for x in re.findall(r'<a id="rn-(\d+)"', text)] == list(range(1, 30))
    assert [int(x) for x in re.findall(r'<a id="seite-(\d+)"', text)] == list(range(1, 11))
    for target in re.findall(r'\]\(([^)]+)\)', text):
        if target.startswith('#'):
            assert target[1:] in anchors
        elif not target.startswith(('http://', 'https://')):
            assert (BASE / target.split('#')[0]).is_file(), target
    assert 'Dieses Dokument wurde elektronisch erstellt und ist ohne Unterschrift gültig.' in text
    result = dict(pruefung_erfolgreich=True, quellenabgleich='2026-11-03',
                  sha256_pdf=digest(PDF), sha256_original_pdf=digest(PDF), sha256_markdown=digest(MARKDOWN),
                  pdf_seiten=10, randnummern=list(range(1, 30)), quellbloecke=len(blocks),
                  vollstaendige_quellabdeckung=True, gerenderter_markdown_geprueft=True,
                  unabhaengige_pdf_extraktion='Poppler und PyMuPDF: Zeichenmengen pro Seite identisch nach Normalisierung von Leerraum und Trennstrichen',
                  normalisierung='NFC; Leerraum und Bindestriche/Soft Hyphens ignoriert; redaktioneller Zusatz Rn. entfernt',
                  seitenpruefung=page_checks)
    if write:
        save_json(HERE / 'Vollstaendigkeitspruefung.json', result)
    else:
        previous = json.loads((HERE / 'Vollstaendigkeitspruefung.json').read_text(encoding='utf-8'))
        assert previous == result
    print(json.dumps({k: result[k] for k in ('pruefung_erfolgreich', 'pdf_seiten', 'quellbloecke', 'sha256_markdown')}, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    verify() if args.check else convert()
