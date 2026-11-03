# Prüfnachweis: E-Rechnung, BMF-Schreiben vom 15.10.2026

## Quelle und Abgleich

Die bereitgestellte PDF umfasst 10 Seiten. Die [amtliche BMF-Begleitseite](../Quellen/Quellenmanifest.json) und der dort verlinkte PDF-Download (v=2) wurden am 03.11.2026 um 23:36 Uhr (Europe/Berlin) erfolgreich mit HTTP 200 abgerufen. Die PDF ist byteidentisch mit der gelieferten Datei: 205.130 Bytes, SHA-256 `af65d13f4d06bec52c425a0a021b2526f5acaa70a8c8b8fc628d9785547b12e6`. Vollständige URLs, Abrufzeiten und Prüfsummen stehen im [Quellenmanifest](../Quellen/Quellenmanifest.json); die Begleitseite ist lokal archiviert.

Bestätigt ist die Herkunft dieses Einzelschreibens. Eine Prüfung sämtlicher späterer Änderungen oder einer aktuellen UStAE-Gesamtfassung ist nicht Bestandteil dieses Imports.

## Übertragung und automatisierte Prüfung

Der Volltext umfasst Briefkopf, Inhaltsverzeichnis mit Seitenangaben, sämtliche Randnummern 1 bis 29, die vier Änderungsgruppen zum UStAE, die Anwendungsregelung und die vollständigen Schlusszeilen. Das Behördenlogo ist als Originalbild eingebunden. Das Schreiben enthält keine Sachtabellen oder zusätzlichen Anlagen.

1. Poppler extrahiert alle zehn Seiten mit erhaltener Spaltenanordnung. Jeder Textabschnitt wird in `Quellbloecke.json` mit Originaltext, Seitenzahl und Markdown-Zieltext dokumentiert. Die aneinandergereihten Quellblöcke müssen je Seite dem vollständigen Extrakt entsprechen (nur Leerraum normalisiert).
2. PyMuPDF liest die PDF unabhängig ein. Die Zeichenmengen je Seite werden mit dem Poppler-Extrakt verglichen; Leerraum, Bindestriche und weiche Trennzeichen werden dabei ignoriert. Dieser Vergleich ist kein Beweis der Lesereihenfolge; diese wird zusätzlich blockweise und visuell geprüft.
3. Jeder Markdown-Quellblock wird mit markdown-it-py gerendert und als sichtbarer Text zurückgelesen. Der Text muss nach NFC-Normalisierung, Entfernung von Leerraum und Trennstrichen sowie des redaktionellen Randnummernzusatzes „Rn.“ mit dem Quellblock übereinstimmen. Die Prüfung gleicht keinen juristischen Sinn ab.
4. Geprüft werden außerdem sämtliche 29 Randnummern in Reihenfolge, alle zehn Seitenanker, eindeutige Anker, lokale Verweise, Schlussformel sowie SHA-256 von PDF und Markdown.

Die Normalisierung löst erkennbare Worttrennungen innerhalb von Absätzen auf. Bindestriche an Seitenübergängen bleiben bei Bedarf sichtbar, weil die ursprünglichen Seiten erhalten bleiben. Mehrspaltiger Briefkopf und Inhaltsverzeichnis bleiben in Textblöcken. Satznummern in Änderungszitaten werden als Hochstellung dargestellt. Hervorhebungen des PDF-Satzes werden nicht vollständig reproduziert; Wortlaut und Nummerierung bleiben erhalten.

Schreibweisen der Quelle werden nicht redaktionell korrigiert, beispielsweise „aufgenommen werde sollte“ und „einer E-Rechnungen“ in Rn. 8 sowie „muss aus einer … Anlage … enthalten sein“ in Rn. 14 und 19.

Das verbindliche maschinenlesbare Ergebnis einschließlich seitenweiser Prüfung und Markdown-Prüfsumme steht in [Vollstaendigkeitspruefung.json](Vollstaendigkeitspruefung.json). Der [Offline-Konverter](konvertieren.py) kann mit `--check` ohne Änderung der Dateien ausgeführt werden.

## Sichtprüfung

Alle zehn Originalseiten wurden zusätzlich auf Lesereihenfolge, Seitenfortsetzungen, Gliederung und Nummerierung geprüft. Eine unabhängige vollständige Textkontrolle bestätigte die Übertragung. Der Sichtprüfnachweis steht in [Sichtpruefung.json](Sichtpruefung.json).
