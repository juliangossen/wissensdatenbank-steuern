# E-Rechnung: Ergänzende Regelungen vom 15.10.2026

[Markdown-Volltext](2026-10-15-obligatorische-elektronische-rechnung.md) · [Original-PDF](Quellen/2026-10-15-obligatorische-elektronische-rechnung.pdf) · [Prüfbericht](Pruefung/Pruefbericht.md) · [Quellenmanifest](Quellen/Quellenmanifest.json)

Das BMF-Schreiben vom **15. Oktober 2026** ist als eigenständige Verwaltungsanweisung erfasst. GZ **III C 5 - S 7287-a/00019/021/017**, DOK **COO.7005.100.3.15923106**. Der Standordner bezeichnet den Quellenabgleich vom **3. November 2026**. Die bereitgestellte PDF stimmt bytegenau mit dem an diesem Tag von der amtlichen BMF-Begleitseite verlinkten Download (v=2) überein.

## Einordnung und Verknüpfungen

Das Schreiben enthält 29 Randnummern, ergänzende Regelungen zur E-Rechnung, Änderungen des Umsatzsteuer-Anwendungserlasses sowie Anwendungs- und Schlussbestimmungen. Die ausdrücklich in Bezug genommenen BMF-Schreiben vom 15.10.2024 und 15.10.2025 werden durch diesen Import nicht als eigene Volltexte ergänzt. Eine konsolidierte Gesamtfassung wird nicht hergestellt.

Die Änderungen unter Rn. 29 betreffen folgende Abschnitte der bereits archivierten [UStAE-Webkopie](../../UStAE/Stand_2026-09-09/UStAE.md), deren Quellenstand 02.06.2026 unverändert bleibt:

- [14.1 Zum Begriff der Rechnung](../../UStAE/Stand_2026-09-09/UStAE.md#abschnitt-14-1)
- [14.5 Pflichtangaben in der Rechnung](../../UStAE/Stand_2026-09-09/UStAE.md#abschnitt-14-5)
- [14.11 Berichtigung von Rechnungen](../../UStAE/Stand_2026-09-09/UStAE.md#abschnitt-14-11)
- [15.11 Nachweis der Voraussetzungen für den Vorsteuerabzug](../../UStAE/Stand_2026-09-09/UStAE.md#abschnitt-15-11)

Für zeitliche Anwendungsfragen ist die [Anwendungsregelung des Schreibens](2026-10-15-obligatorische-elektronische-rechnung.md#abschnitt-18) im Volltext zu beachten. Der Importtag bestätigt keine allgemeine Aktualität des UStAE oder weiterer in Bezug genommener Quellen.

## Reproduzierbare Prüfung

Voraussetzungen: Python 3, PyMuPDF, markdown-it-py und Poppler (`pdftotext`). Die Konvertierung arbeitet ausschließlich mit den archivierten lokalen Quellen.

```powershell
py Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-11-03/Pruefung/konvertieren.py --check
```

Ohne `--check` werden Markdown-Volltext, Quellblöcke und maschinenlesbarer Prüfnachweis reproduziert. Das Archivregister wird dabei nicht verändert.
