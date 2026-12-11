# BFH-Import vom 11.12.2026: V R 4/24

Aufgenommen wurde die EuGH-Vorlage des V. Senats vom 16.07.2026, V R 4/24 (ECLI:DE:BFH:2026:VE.160726.VR4.24.0), zur Steuerpflicht der Überlassung von Stellplätzen auf Automärkten. Anlass waren fünf vom Nutzer im Chat bereitgestellte Fotos der Druckfassung DStR 49/2026, S. 2837 bis 2841. Grundlage des Volltexts ist nicht die Druckfassung, sondern die amtliche Veröffentlichung in der BFH-Entscheidungsdatenbank (STRE202610220, veröffentlicht am 26.11.2026), abgerufen am 11.12.2026. Die HTML-Seite liegt unverändert im [Web-Archiv des Importtags](../../Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-12-11/README.md) (SHA-256 `bbc111976ac04909e16ae0bea899178189826eb4f2a96157dbf1f0432ff61767`), die PDF-Ausgabe derselben Seite und das Abrufmanifest liegen unter `quellen/`. Alle drei Dateien sind in den [Dokumentordner](../../Rechtsgebiete/Steuerrecht/Rechtsprechung/Umsatzsteuer/BFH/V_R_4_24/Stand_2026-12-11/README.md) kopiert.

Der Konverter übernimmt jeden Textabsatz der Entscheidungsseite (Kopfangaben, Leitsätze, Tenor, Tatbestand und Entscheidungsgründe einschließlich zitierter Normtexte) genau einmal mit Herkunftsmarker und prüft den sichtbaren Text nach dem Rücklesen zeichenweise. Die Randnummern 1 bis 43 erhalten Navigationsüberschriften „Rn.“ und sind mit dem Rechercheparser einzeln abrufbar. Die Wortfolge wird zusätzlich gegen die amtliche PDF-Ausgabe geprüft. Randnummern und Seitenumbrüche der Druckfassung wurden manuell anhand der Fotos abgeglichen und stehen als Daten im Konverter. Die Fotos selbst sind wegen der Rechte des Verlags nicht im Repository abgelegt; Größe und Prüfsummen der übergebenen Dateien stehen im Prüfbericht.

Wiederholung im Projektordner:

```powershell
& 'Werkzeuge/Recherche/.venv/Scripts/python.exe' -B Werkzeuge/BFH_Import_2026-12-11/importieren.py
& 'Werkzeuge/Recherche/.venv/Scripts/python.exe' -B Werkzeuge/web_archiv_index_erstellen.py
& 'Werkzeuge/Recherche/.venv/Scripts/python.exe' -B Werkzeuge/bestand_erstellen.py
```

Beim Erstimport wurde die abgerufene HTML-Seite mit `--eingang <Pfad>` übergeben und nach Prüfung ihrer SHA-256-Prüfsumme in das Web-Archiv kopiert. Der Wiederholungslauf arbeitet nur mit den archivierten Dateien, benötigt `pdftotext` (Poppler) und erzeugt bytegleiche Ergebnisse. Text- und JSON-Dateien schreibt der Konverter mit CRLF. Die beiden Indexwerkzeuge schreiben mit der Zeilenendung des Betriebssystems; bei dieser Erfassung liefen sie unter Linux mit erzwungener CRLF-Ausgabe, damit die Dateien bytegleich zu einem Windows-Lauf sind.

## Offen

- **Cloud:** Aktiv ist am 11.12.2026 die Fassung `r-fce6bb5a3e43430618894f60` vom 03.12.2026 mit 62 Dokumenten. V R 4/24 ist in Supabase erst nach dem nächsten vollständigen Cloud-Sync enthalten (`Cloud_Aktualisieren.cmd`, `Werkzeuge/Recherche/cloud/sync.py`).
- **Verfahrensstand:** Aktenzeichen und Entscheidung des EuGH sind nicht erfasst. Nach der Vorabentscheidung und dem Abschluss des Revisionsverfahrens als eigene Dokumente aufnehmen.
- **Weitere Entscheidung auf den Fotos:** Seite 2841 zeigt den Beginn von BFH V R 27/24 vom 02.07.2026 (ermäßigter Steuersatz bei Kuratierung einer Ausstellung durch eine gemeinnützige Körperschaft). Sie ist nicht aufgenommen.
