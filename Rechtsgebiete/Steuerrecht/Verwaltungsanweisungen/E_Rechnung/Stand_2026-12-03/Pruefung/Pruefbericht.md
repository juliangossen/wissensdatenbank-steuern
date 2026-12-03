# Prüfnachweis: E-Rechnung BMF 15.10.2024

Prüfung am 03.12.2026. Die vollständige Übertragung der gelieferten Kopie wurde bestätigt.

Alle 197 nichtleeren Quellzeilen vollständig und zeichengetreu übertragen; 68 Randnummern und 28 Gliederungsüberschriften mit Sprungmarken. Die Kopie enthält Rn. 1 bis 68 mit 28 Gliederungsüberschriften, einen Fundstellenkopf der Datenbank, zwei Seitenelemente der Webseite („Anzeige“, „Warum sehen Sie Werbung?“) und den Fundstellennachweis; Seitenelemente und Nachweis sind gekennzeichnet und nicht Teil des Schreibens. Aufzählungszeichen und Gliederungsbuchstaben fehlen in der Kopie; in Rn. 8 fehlen die Buchstaben, auf die Rn. 8, 19 und 21 verweisen. Sie werden nicht ergänzt. Briefkopf und Inhaltsübersicht sind in der Kopie nicht enthalten.

## Übertragungsprüfung

288 Quellzeilen, davon 197 nichtleer. Alle nichtleeren Zeilen wurden genau einmal in Originalreihenfolge übernommen. Nach Rücklesen des erzeugten Dokuments wurde der sichtbare Text jedes markierten Blocks zeichenweise mit seiner Quellzeile verglichen; bei Überschriften ist das der Text ohne Markdown-Ebenenzeichen. Die Randnummern 1 bis 68 stehen in der Kopie lückenlos als eigene Zeilen, die 28 Gliederungsüberschriften folgen dem erwarteten Aufbau. Leerzeilen dienen lediglich der Formatierung. Originaldatei und Quellenkopie sind byteidentisch; beide SHA-256-Prüfsummen stehen im maschinenlesbaren Nachweis.

## Herkunft der Kopie

Der Text wurde vom Nutzer im Chat bereitgestellt und dort als `685e2607-attachment.txt` übergeben (UTF-8, CRLF-Zeilenenden, ohne abschließenden Zeilenumbruch, SHA-256 `9788f99909ea58f1a0f212ab8b1dea0fcf8bd147458a2ecd3414f3f859ade3cf`). Die Datei ist unverändert unter dem Namen `2024-10-15-einfuehrung-e-rechnung-nwb-kopie.txt` archiviert. Fundstellenkopf, Fundstellennachweis und Dokumentnummer (NWB KAAAJ-68891) weisen die NWB-Datenbank als Ausgangsquelle aus; Ausgangs-URL und Abrufdatum fehlen.

## Fassung und Abgrenzung

Übernommen ist das Originalschreiben vom 15.10.2024. Das BMF-Schreiben vom 15.10.2025 (III C 2 - S 7287-a/00019/007/243, BStBl I 2025 S. 1806) ändert bzw. ergänzt es in einzelnen Randnummern und Zwischenüberschriften und ist nicht als Volltext im Bestand. Das archivierte BMF-Schreiben vom 15.10.2026 ergänzt beide Schreiben. Eine konsolidierte Gesamtfassung wird nicht hergestellt; Schreibweisen und Kopierfehler werden nicht berichtigt. Die Übernahme bestätigt weder die vollständige Wiedergabe des amtlichen Schreibens in der Datenbankkopie noch dessen heutige Anwendbarkeit.

## Amtlicher Quellenabgleich und Zitatabgleich im Bestand

Kein amtlicher Wortlautvergleich: Die BMF-Website war aus der Erfassungsumgebung am 03.12.2026 nicht abrufbar. Randnummernfolge 1 bis 68 und Gliederung innerhalb der Kopie geprüft; die Zuordnung der Rn. 48, 51, 55 bis 59 und 62 bis 65 stimmt mit den Zitaten im archivierten UStAE (Stand 02.06.2026) und im BMF-Schreiben vom 15.10.2026 überein.

Geprüfte Zitate (Prüfsummen der zitierenden Dateien im maschinenlesbaren Nachweis):

- `Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-11-03/2026-10-15-obligatorische-elektronische-rechnung.md`: „Rn. 48 des BMF-Schreibens vom 15. Oktober 2024“ (In der Kopie unter „3.4. End- oder Restrechnung bei zuvor erteilten Voraus- und Anzahlungsrechnungen“; Textmerkmal „31. Dezember 2027“ vorhanden.)
- `Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-11-03/2026-10-15-obligatorische-elektronische-rechnung.md`: „Rn. 51 des BMF-Schreibens vom 15. Oktober 2024“ (In der Kopie unter „3.5. Rechnungsberichtigung“; Textmerkmal „Änderung der Bemessungsgrundlage“ vorhanden.)
- `Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-11-03/2026-10-15-obligatorische-elektronische-rechnung.md`: „Rn. 55 bis 59 des BMF-Schreibens vom 15. Oktober 2024“ (In der Kopie unter „4. E-Rechnung und Vorsteuerabzug“.)
- `Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-11-03/2026-10-15-obligatorische-elektronische-rechnung.md`: „BMF-Schreiben vom 15. Oktober 2024, BStBl I S. 1320, Rn. 62 bis 65“ (In der Kopie unter „III. Übergangsregelungen“.)
- `Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/UStAE/Stand_2026-09-09/UStAE.md`: „BMF v. 15.10.2024, BStBl. I, 1320, Rn. 62–65“ (In der Kopie unter „III. Übergangsregelungen“.)

## Rechercheparser

Mit `Werkzeuge/Recherche/parser.py` (registered-provisions-v5) ergibt das Dokument 102 Fundstellen und Dokumentteile. Jede der 68 Randnummern ist als eigene Fundstelle „Rn. N“ abrufbar und enthält sämtliche Quellzeilen bis zur nächsten Randnummer oder Überschrift; Seitenelemente und Fundstellennachweis gehören zu keiner Randnummer.

## Reproduktion

Im Projektordner: `Werkzeuge/Recherche/.venv/Scripts/python.exe -B Werkzeuge/E_Rechnung_Import_2026-12-03/importieren.py`. Der Konverter verwendet beim Wiederholungslauf die archivierte TXT-Datei. Anschließend `Werkzeuge/web_archiv_index_erstellen.py` und `Werkzeuge/bestand_erstellen.py` ausführen.

[Maschinenlesbare Prüfung](Vollstaendigkeitspruefung.json)
