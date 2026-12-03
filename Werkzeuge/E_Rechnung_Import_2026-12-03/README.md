# E-Rechnung: Textimport vom 03.12.2026

Aufgenommen wurde die vom Nutzer im Chat bereitgestellte Textkopie des BMF-Schreibens vom 15.10.2024 zur Einführung der obligatorischen E-Rechnung (GZ III C 2 - S 7287-a/23/10001 :007, BStBl 2024 I S. 1320). Fundstellenkopf und Dokumentnummer weisen die NWB-Datenbank als Ausgangsquelle aus (NWB KAAAJ-68891). Der Chat übergab den Text als `685e2607-attachment.txt`. Die Datei liegt bytegleich unter dem Namen `2024-10-15-einfuehrung-e-rechnung-nwb-kopie.txt` im [Web-Archiv des Importtags](../../Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-12-03/README.md) und als Quellenkopie im [Dokumentordner](../../Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-12-03/README.md) (SHA-256 `9788f99909ea58f1a0f212ab8b1dea0fcf8bd147458a2ecd3414f3f859ade3cf`).

Der Konverter übernimmt jede nichtleere Quellzeile genau einmal mit Herkunftsmarker und prüft den sichtbaren Text nach Rücklesen zeichenweise. Die 28 Gliederungsüberschriften der Kopie werden Markdown-Überschriften; die 68 Randnummern erhalten zusätzlich Navigationsüberschriften „Rn.“ und sind dadurch einzeln abrufbar. Seitenelemente der Webseite und der Fundstellennachweis der Datenbank bleiben gekennzeichnet erhalten. Die Randnummernzuordnung wird gegen die Zitate im archivierten UStAE und im BMF-Schreiben vom 15.10.2026 geprüft, die Abrufbarkeit jeder Randnummer mit dem Rechercheparser. Ein amtlicher Wortlautvergleich fand nicht statt, weil die BMF-Website aus der Erfassungsumgebung nicht abrufbar war.

Wiederholung im Projektordner:

```powershell
& 'Werkzeuge/Recherche/.venv/Scripts/python.exe' -B Werkzeuge/E_Rechnung_Import_2026-12-03/importieren.py
& 'Werkzeuge/Recherche/.venv/Scripts/python.exe' -B Werkzeuge/web_archiv_index_erstellen.py
& 'Werkzeuge/Recherche/.venv/Scripts/python.exe' -B Werkzeuge/bestand_erstellen.py
```

Beim Erstimport wurde die Eingangsdatei mit `--eingang <Pfad>` übergeben und nach Prüfung ihrer SHA-256-Prüfsumme in das Web-Archiv kopiert. Der Wiederholungslauf arbeitet nur mit der archivierten Datei und erzeugt bytegleiche Ergebnisse. Text- und JSON-Dateien schreibt der Konverter unabhängig vom Betriebssystem mit CRLF.

## Offen

- **Cloud:** Supabase enthält das Schreiben erst nach dem nächsten vollständigen Cloud-Sync (`Cloud_Aktualisieren.cmd`, `Werkzeuge/Recherche/cloud/sync.py`). Der Sync veröffentlicht zugleich das bereits registrierte BMF-Schreiben vom 15.10.2026, das in der aktiven Fassung `r-d3c4b6a7e0e2bb66a0693478` (60 Dokumente) noch fehlt.
- **Amtlicher Abgleich:** Mit der amtlichen PDF lässt sich der Wortlaut später vergleichen; die Webkopie bleibt dabei unverändert archiviert.
- **BMF-Schreiben vom 15.10.2025:** nicht im Bestand.
