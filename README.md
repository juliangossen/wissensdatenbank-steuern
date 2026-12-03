# Rechts- und Steuerwissensdatenbank

**Fragen direkt in Claude oder ChatGPT stellen:** [Supabase-Verbindung einrichten](Chat_KI_starten.md). Der offizielle Supabase-MCP liest die Cloud-Wissensdatenbank; ein eigenes Recherchefenster muss dafür nicht laufen.

**Claude-Skill:** [Installation und Verwendung](Werkzeuge/Claude_Skill/README.md) · [Skill-ZIP](dist/steuerrecht-recherche.zip). Der Skill unterstützt Recherche über Supabase und direkt aus diesem GitHub-Repository.

**62 Dokumente: 53 PDF-Dokumente (3.411 Seiten) und 9 Webkopien. Erfassung/Quellenprüfung: 09.09.2026 bis 03.12.2026.**

Das Git-Repository enthält die registrierten Quellen, unveränderten Originaldateien, Prüfberichte, Werkzeuge und Anleitungen. Lokale Python-Umgebungen, heruntergeladene Modelle, erzeugte Suchindizes und Exportpakete werden nicht versioniert. Die [Recherche-Anleitung](Werkzeuge/Recherche/README.md) beschreibt die lokale Einrichtung; die [Cloud-Anleitung](Werkzeuge/Recherche/cloud/READMECloudSetup.md) beschreibt Supabase. Zugangsdaten werden separat eingerichtet. Git erhält die ursprünglichen Dateibytes einschließlich der Zeilenenden, damit die registrierten SHA-256-Prüfsummen gültig bleiben.

Die registrierten Quellen sind in Markdown umgewandelt und gegen die bereitgestellten Dateien geprüft. Die Original-PDFs liegen unverändert im [versionierten PDF-Archiv](PDF_Archiv/README.md). Dort sind Bearbeitungsstatus, PDF und zugehöriger Markdown-Volltext direkt verknüpft. Neue PDFs kommen in [01_Unbearbeitet](PDF_Archiv/01_Unbearbeitet/README.md). Zu jedem Dokument gehören Quellen und nachvollziehbare Prüfberichte. Änderungsstand, Umfang und Einschränkungen des Quellenabgleichs stehen im jeweiligen Dokument. Das Datum des Stand-Ordners bezeichnet die Erfassung beziehungsweise Quellenprüfung und bestätigt für sich allein keine aktuelle amtliche Gesamtfassung.

**Bearbeitungsstatus:** 62 in Markdown umgewandelt; unbearbeitete PDFs: 0; unbearbeitete Webquellen: 0.

Unveränderte Textkopien von Webseiten liegen im [Web-Archiv](Web_Archiv/README.md). Die dortigen Prüfberichte unterscheiden die vollständige Übertragung der gelieferten Kopie von der Vollständigkeit und Aktualität der amtlichen Gesamtfassung.

## Steuerrecht

| Dokument | Rechtsgebiet | PDF-Seiten | Standangabe der Quelle (Details im Dokument) |
| --- | --- | ---: | --- |
| [MwStSystRL](<Rechtsgebiete/Steuerrecht/Richtlinien/Umsatzsteuer/MwStSystRL/Stand_2026-09-09/MwStSystRL.md>) | Richtlinien / Umsatzsteuer | 118 | Ursprüngliche Amtsblattfassung vom 11.12.2006, ABl. L 347, S. 1–118; Rechtsakt vom 2006-11-28. |
| [DVO (EU) 282/2011](<Rechtsgebiete/Steuerrecht/Verordnungen/Umsatzsteuer/DVO_EU_282_2011/Stand_2026-09-09/DVO_EU_282_2011.md>) | Verordnungen / Umsatzsteuer | 22 | Ursprüngliche Amtsblattfassung vom 23.03.2011, ABl. L 77, S. 1–22; Rechtsakt vom 2011-03-15. |
| [AO](<Rechtsgebiete/Steuerrecht/Gesetze/Allgemeines_Steuerrecht/AO/Stand_2026-09-09/AO.md>) | Allgemeines Steuerrecht | 209 | zuletzt geändert durch Art. 15 Abs. 6 G v. 3.7.2026 I Nr. 199 |
| [KassenSichV](<Rechtsgebiete/Steuerrecht/Gesetze/Allgemeines_Steuerrecht/KassenSichV/Stand_2026-09-09/KassenSichV.md>) | Allgemeines Steuerrecht | 6 | Zuletzt geändert durch Art. 3 V v. 14.1.2026 I Nr. 10 |
| [DVStB](<Rechtsgebiete/Steuerrecht/Berufsrecht/DVStB/Stand_2026-09-09/DVStB.md>) | Berufsrecht | 16 | Zuletzt geändert durch Art. 4 V v. 19.12.2025 I Nr. 372 |
| [StBVV](<Rechtsgebiete/Steuerrecht/Berufsrecht/StBVV/Stand_2026-09-09/StBVV.md>) | Berufsrecht | 25 | Zuletzt geändert durch Art. 5 V v. 19.12.2025 I Nr. 372 |
| [StBerG](<Rechtsgebiete/Steuerrecht/Berufsrecht/StBerG/Stand_2026-09-09/StBerG.md>) | Berufsrecht | 89 | zuletzt geändert durch Art. 1 G v. 29.6.2026 I Nr. 197 |
| [BewG](<Rechtsgebiete/Steuerrecht/Gesetze/Bewertungsrecht/BewG/Stand_2026-09-09/BewG.md>) | Bewertungsrecht | 174 | Neugefasst durch Bek. v. 1.2.1991 I 230; zuletzt geändert durch Art. 19 G v. 22.6.2026 I Nr. 192 |
| [EStDV](<Rechtsgebiete/Steuerrecht/Gesetze/Einkommensteuer/EStDV/Stand_2026-09-09/EStDV.md>) | Einkommensteuer | 28 | zuletzt geändert durch Art. 2 V v. 19.12.2025 I Nr. 372 |
| [EStG](<Rechtsgebiete/Steuerrecht/Gesetze/Einkommensteuer/EStG/Stand_2026-09-09/EStG.md>) | Einkommensteuer | 284 | zuletzt geändert durch Art. 7 G v. 29.6.2026 I Nr. 197 |
| [LStDV](<Rechtsgebiete/Steuerrecht/Gesetze/Einkommensteuer/LStDV/Stand_2026-09-09/LStDV.md>) | Einkommensteuer | 4 | Neugefasst durch Bek. v. 10.10.1989 I 1848; zuletzt geändert durch Art. 3 V v. 19.12.2025 I Nr. 372 |
| [ErbStG](<Rechtsgebiete/Steuerrecht/Gesetze/Erbschaft_und_Schenkungsteuer/ErbStG/Stand_2026-09-09/ErbStG.md>) | Erbschaft_und_Schenkungsteuer | 36 | Neugefasst durch Bek. v. 27.2.1997 I 378; zuletzt geändert durch Art. 10 G v. 22.6.2026 I Nr. 192 |
| [FGO](<Rechtsgebiete/Steuerrecht/Gesetze/Finanzgerichtsordnung/FGO/Stand_2026-09-09/FGO.md>) | Finanzgerichtsordnung | 36 | zuletzt geändert durch Art. 18 G v. 22.12.2025 I Nr. 349 |
| [GewStDV](<Rechtsgebiete/Steuerrecht/Gesetze/Gewerbesteuer/GewStDV/Stand_2026-09-09/GewStDV.md>) | Gewerbesteuer | 6 | Neugefasst durch Bek. v. 15.10.2002 I 4180; zuletzt geändert durch Art. 10 G v. 2.12.2024 I Nr. 387 |
| [GewStG](<Rechtsgebiete/Steuerrecht/Gesetze/Gewerbesteuer/GewStG/Stand_2026-09-09/GewStG.md>) | Gewerbesteuer | 23 | zuletzt geändert durch Art. 8 G v. 29.6.2026 I Nr. 197 |
| [GrEStG](<Rechtsgebiete/Steuerrecht/Gesetze/Grunderwerbsteuer/GrEStG/Stand_2026-09-09/GrEStG.md>) | Grunderwerbsteuer | 17 | Neugefasst durch Bek. v. 26.2.1997 I 418, 1804; zuletzt geändert durch Art. 9 G v. 29.6.2026 I Nr. 197 Hinweis: Mittelbare Änderung durch Art. 10 G v. 29.6.2026 I Nr. 197 textlich nachgewiesen, dokumentarisch noch nicht abschließend bearbeitet |
| [GrStG](<Rechtsgebiete/Steuerrecht/Gesetze/Grundsteuer/GrStG/Stand_2026-09-09/GrStG.md>) | Grundsteuer | 15 | Zuletzt geändert durch Art. 32 G v. 2.12.2024 I Nr. 387 |
| [AStG](<Rechtsgebiete/Steuerrecht/Gesetze/Internationales_Steuerrecht/AStG/Stand_2026-09-09/AStG.md>) | Internationales_Steuerrecht | 20 | Zuletzt geändert durch Art. 6 G v. 22.12.2025 I Nr. 353 |
| [PStTG](<Rechtsgebiete/Steuerrecht/Gesetze/Internationales_Steuerrecht/PStTG/Stand_2026-09-09/PStTG.md>) | Internationales_Steuerrecht | 18 | Zuletzt geändert durch Art. 5 G v. 22.12.2025 I Nr. 352 |
| [InvStG](<Rechtsgebiete/Steuerrecht/Gesetze/Investmentsteuer/InvStG/Stand_2026-09-09/InvStG.md>) | Investmentsteuer | 42 | Zuletzt geändert durch Art. 28 G v. 4.2.2026 I Nr. 33 Ersetzt G 610-6-15 v. 15.12.2003 I 2676, 2724 (InvStG) |
| [KStDV](<Rechtsgebiete/Steuerrecht/Gesetze/Koerperschaftsteuer/KStDV/Stand_2026-09-09/KStDV.md>) | Koerperschaftsteuer | 2 | Neugefasst durch Bek. v. 22.2.1996 I 365; zuletzt geändert durch Art. 2 Abs. 11 G v. 1.4.2015 I 434 |
| [KStG](<Rechtsgebiete/Steuerrecht/Gesetze/Koerperschaftsteuer/KStG/Stand_2026-09-09/KStG.md>) | Koerperschaftsteuer | 48 | zuletzt geändert durch Art. 30 G v. 4.2.2026 I Nr. 33 |
| [KraftStG](<Rechtsgebiete/Steuerrecht/Gesetze/Kraftfahrzeugsteuer/KraftStG/Stand_2026-09-09/KraftStG.md>) | Kraftfahrzeugsteuer | 19 | zuletzt geändert durch Art. 1 G v. 22.12.2025 I Nr. 342 |
| [SolZG](<Rechtsgebiete/Steuerrecht/Gesetze/Solidaritaetszuschlag/SolZG/Stand_2026-09-09/SolZG.md>) | Solidaritaetszuschlag | 2 | Geändert durch Art. 19 G v. 25.2.1992 I 297 |
| [FzgLiefgMeldV](<Rechtsgebiete/Steuerrecht/Gesetze/Umsatzsteuer/FzgLiefgMeldV/Stand_2026-09-09/FzgLiefgMeldV.md>) | Umsatzsteuer | 2 | Zuletzt geändert durch Art. 11 V v. 19.12.2025 I Nr. 372 |
| [UStDV](<Rechtsgebiete/Steuerrecht/Gesetze/Umsatzsteuer/UStDV/Stand_2026-09-09/UStDV.md>) | Umsatzsteuer | 27 | zuletzt geändert durch Art. 7 V v. 19.12.2025 I Nr. 372 |
| [UStG](<Rechtsgebiete/Steuerrecht/Gesetze/Umsatzsteuer/UStG/Stand_2026-09-09/UStG.md>) | Umsatzsteuer | 98 | Zuletzt geändert durch Art. 5 G v. 29.6.2026 I Nr. 197 |
| [UmwStG](<Rechtsgebiete/Steuerrecht/Gesetze/Umwandlungssteuer/UmwStG/Stand_2026-09-09/UmwStG.md>) | Umwandlungssteuer | 20 | Zuletzt geändert durch Art. 13 G v. 2.12.2024 I Nr. 387 |

## Weitere Rechtsgebiete

| Dokument | Rechtsgebiet | PDF-Seiten | Standangabe der Quelle (Details im Dokument) |
| --- | --- | ---: | --- |
| [DSGVO](<Rechtsgebiete/Datenschutzrecht/DSGVO/Stand_2026-09-09/DSGVO.md>) | Datenschutzrecht | 88 | Ursprüngliche Amtsblattfassung vom 04.05.2016, ABl. L 119, S. 1–88; Rechtsakt vom 2016-04-27. |
| [MiLoG](<Rechtsgebiete/Arbeitsrecht/MiLoG/Stand_2026-09-09/MiLoG.md>) | Arbeitsrecht | 11 | Zuletzt geändert durch Art. 8 Abs. 3 G v. 12.5.2026 I Nr. 137 |
| [GwG](<Rechtsgebiete/Geldwaescherecht/GwG/Stand_2026-09-09/GwG.md>) | Geldwaescherecht | 78 | Zuletzt geändert durch Art. 12 Abs. 4 G v. 29.6.2026 I Nr. 197 |
| [AktG](<Rechtsgebiete/Gesellschaftsrecht/AktG/Stand_2026-09-09/AktG.md>) | Gesellschaftsrecht | 131 | Zuletzt geändert durch Art. 23 G v. 4.2.2026 I Nr. 33 |
| [GmbHG](<Rechtsgebiete/Gesellschaftsrecht/GmbHG/Stand_2026-09-09/GmbHG.md>) | Gesellschaftsrecht | 36 | Zuletzt geändert durch Art. 21 G v. 23.10.2024 I Nr. 323 |
| [UmwG](<Rechtsgebiete/Gesellschaftsrecht/UmwG/Stand_2026-09-09/UmwG.md>) | Gesellschaftsrecht | 86 | Zuletzt geändert durch Art. 17 G v. 23.10.2024 I Nr. 323 |
| [GewO](<Rechtsgebiete/Gewerberecht/GewO/Stand_2026-09-09/GewO.md>) | Gewerberecht | 86 | Zuletzt geändert durch Art. 1 G v. 20.7.2026 I Nr. 215 |
| [HwO](<Rechtsgebiete/Gewerberecht/HwO/Stand_2026-09-09/HwO.md>) | Gewerberecht | 79 | Zuletzt geändert durch Art. 8 G v. 20.7.2026 I Nr. 215 |
| [HGB](<Rechtsgebiete/Handelsrecht/HGB/Stand_2026-09-09/HGB.md>) | Handelsrecht | 218 | Zuletzt geändert durch Art. 4 G v. 4.2.2026 I Nr. 33 |
| [PublG](<Rechtsgebiete/Handelsrecht/PublG/Stand_2026-09-09/PublG.md>) | Handelsrecht | 13 | Zuletzt geändert durch Art. 59 G v. 10.8.2021 I 3436 |
| [InsO](<Rechtsgebiete/Insolvenzrecht/InsO/Stand_2026-09-09/InsO.md>) | Insolvenzrecht | 90 | Zuletzt geändert durch Art. 6 G v. 15.7.2024 I Nr. 236 |
| [AAG](<Rechtsgebiete/Sozialrecht/AAG/Stand_2026-09-09/AAG.md>) | Sozialrecht | 5 | Zuletzt geändert durch Art. 7a G v. 24.7.2026 I Nr. 228 |
| [SGB_4](<Rechtsgebiete/Sozialrecht/SGB_4/Stand_2026-09-09/SGB_4.md>) | Sozialrecht | 105 | zuletzt geändert durch Art. 2 G v. 24.7.2026 I Nr. 228 |
| [SvEV](<Rechtsgebiete/Sozialrecht/SvEV/Stand_2026-09-09/SvEV.md>) | Sozialrecht | 4 | Zuletzt geändert durch Art. 11 G v. 16.1.2026 I Nr. 14 |
| [StGB](<Rechtsgebiete/Strafrecht/StGB/Stand_2026-09-09/StGB.md>) | Strafrecht | 173 | zuletzt geändert durch Art. 1 G v. 20.3.2026 I Nr. 95 |
| [BattDG](<Rechtsgebiete/Umweltrecht/BattDG/Stand_2026-09-09/BattDG.md>) | Umweltrecht | 36 | Geändert durch Art. 2 G v. 25.11.2025 I Nr. 286 |
| [Pkw-EnVKV](<Rechtsgebiete/Verbraucherinformation/Pkw-EnVKV/Stand_2026-09-09/Pkw-EnVKV.md>) | Verbraucherinformation | 23 | Zuletzt geändert durch Art. 1 V v. 2.3.2026 I Nr. 55 |
| [PAngV](<Rechtsgebiete/Wettbewerbsrecht/PAngV/Stand_2026-09-09/PAngV.md>) | Wettbewerbsrecht | 13 | Zuletzt geändert durch Art. 8 G v. 12.5.2026 I Nr. 139 |
| [UWG](<Rechtsgebiete/Wettbewerbsrecht/UWG/Stand_2026-09-09/UWG.md>) | Wettbewerbsrecht | 18 | Zuletzt geändert durch Art. 6 G v. 12.5.2026 I Nr. 139 |
| [BGB](<Rechtsgebiete/Zivilrecht/BGB/Stand_2026-09-09/BGB.md>) | Zivilrecht | 491 | zuletzt geändert durch Art. 2 G v. 2.7.2026 I Nr. 198 |
| [EGBGB](<Rechtsgebiete/Zivilrecht/EGBGB/Stand_2026-09-09/EGBGB.md>) | Zivilrecht | 154 | zuletzt geändert durch Art. 1 G v. 2.7.2026 I Nr. 198 |

## GoBD: Verwaltungsanweisungen

Die drei BMF-Schreiben bleiben als vollständige Einzeldokumente erhalten. Das Grundschreiben und seine beiden Änderungen werden nicht zu einer eigenständig konsolidierten Fassung vermischt. Die jüngste im Quellenabgleich gefundene Änderung datiert vom 14.07.2025. Der eingeschränkte Onlineabgleich des Grundschreibens von 2019 ist in der [GoBD-Dokumentation](Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/GoBD/Stand_2026-09-09/README.md) erläutert.

| Dokument | PDF-Seiten |
| --- | ---: |
| [GoBD-Grundschreiben vom 28.11.2019](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/GoBD/Stand_2026-09-09/2019-11-28-GoBD.md>) | 44 |
| [GoBD-Änderung vom 11.03.2024](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/GoBD/Stand_2026-09-09/2024-03-11-aenderung-gobd.md>) | 9 |
| [Zweite GoBD-Änderung vom 14.07.2025](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/GoBD/Stand_2026-09-09/2025-07-14-GoBD-2-aenderung.md>) | 4 |

## Weitere BMF-Schreiben

Die Schreiben werden als eigenständige Originaldokumente archiviert. Ihr Quellenstand und der Umfang des amtlichen Abgleichs stehen im jeweiligen Prüfnachweis; Änderungen werden nicht stillschweigend in andere Fassungen eingearbeitet.

| Dokument | PDF-Seiten | Quellenstand | Quelle | Prüfnachweis |
| --- | ---: | --- | --- | --- |
| [Einführung der obligatorischen elektronischen Rechnung bei Umsätzen zwischen inländischen Unternehmern ab dem 1. Januar 2025 – Ergänzende Regelungen vom 15.10.2026](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-11-03/2026-10-15-obligatorische-elektronische-rechnung.md>) | 10 | BMF-Schreiben vom 15.10.2026; Ergänzende Regelungen zur obligatorischen E-Rechnung; eigenständiges, nicht konsolidiertes Schreiben.; Amtlicher BMF-Download am 03.11.2026 byteidentisch zur bereitgestellten PDF. | [Quelle](<https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Umsatzsteuer/Umsatzsteuer-Anwendungserlass/2026-10-15-obligatorische-elektronische-rechnung.html>) | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-11-03/Pruefung/Pruefbericht.md>) |

## Verwaltungsanweisungen und Verordnungen aus Webkopien

Die Textkopien werden mit ihrer ursprünglichen Standangabe archiviert. Erfassungsdatum und ein später datierter Standordner ändern diese Standangabe nicht. Fehlende Inhalte oder Abbildungen der Ausgangskopie und der Abgleich mit amtlichen Quellen sind im jeweiligen Prüfnachweis dokumentiert.

| Dokument | Originalquelle | Standangabe der Kopie | Prüfnachweis |
| --- | --- | --- | --- |
| [ErbStDV](<Rechtsgebiete/Steuerrecht/Gesetze/Erbschaft_und_Schenkungsteuer/ErbStDV/Stand_2026-09-09/ErbStDV.md>) | [Webkopie (TXT)](<Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-09-09/Steuerrecht/Gesetze/Erbschaft_und_Schenkungsteuer/ErbStDV/ErbStDV.txt>) | Webkopie: Text gilt vom 30.12.2025 bis unbestimmt; zuletzt geändert durch Art. 11 G v. 22.6.2026 (BGBl. 2026 I Nr. 192).; Gesetze im Internet am 09.09.2026: XML-Gesamtausgabe vom 30.06.2026, Stand „Zuletzt geändert durch Art. 11 G v. 22.6.2026 I Nr. 192“; Stand identisch. Vollständiger Wortlautvergleich der §§ 1 bis 13: 8 Paragraphen zeichenidentisch, § 2 und § 3 nur typografisch abweichend, Wortabweichungen in § 10, § 11 und § 13 (Satz 2 nur in der Kopie); Muster 1 bis 6 als Wortmengen verglichen (Abweichungen in Muster 2, 3 und 5). Eingangs- und Schlußformel fehlen in der Kopie. | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Gesetze/Erbschaft_und_Schenkungsteuer/ErbStDV/Stand_2026-09-09/Pruefung/Pruefbericht.md>) |
| [AEAO](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/AEAO/Stand_2026-09-09/AEAO.md>) | [Webkopie (TXT)](<Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-09-09/Steuerrecht/Verwaltungsanweisungen/AEAO/AEAO.txt>) | Webkopie: Text gilt seit 02.07.2026; zuletzt geändert durch BMF-Schreiben vom 2.7.2026 (BStBl. I 2026, 950).; BMF-Übersichtsseite am 09.09.2026: jüngstes Änderungsschreiben vom 2.7.2026; die zehn darin geänderten Abschnitte tragen in der Kopie entsprechende Änderungsnachweise. Keine amtliche Gesamtfassung mit diesem Stand verfügbar, kein Wortlautvergleich. | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/AEAO/Stand_2026-09-09/Pruefung/Pruefbericht.md>) |
| [E-Rechnung BMF 15.10.2024](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-12-03/2024-10-15-obligatorische-elektronische-rechnung.md>) | [Webkopie (TXT)](<Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-12-03/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/2024-10-15-einfuehrung-e-rechnung-nwb-kopie.txt>) | Webkopie aus der NWB-Datenbank (NWB KAAAJ-68891): BMF-Schreiben vom 15.10.2024, III C 2 - S 7287-a/23/10001 :007, BStBl 2024 I S. 1320; Originalschreiben, nicht konsolidiert.; Geändert bzw. ergänzt durch BMF-Schreiben vom 15.10.2025 (III C 2 - S 7287-a/00019/007/243, BStBl I 2025 S. 1806) und ergänzt durch BMF-Schreiben vom 15.10.2026; diese Änderungen sind nicht eingearbeitet.; Kein amtlicher Wortlautvergleich: Die BMF-Website war aus der Erfassungsumgebung am 03.12.2026 nicht abrufbar. Randnummernfolge 1 bis 68 und Gliederung innerhalb der Kopie geprüft; die Zuordnung der Rn. 48, 51, 55 bis 59 und 62 bis 65 stimmt mit den Zitaten im archivierten UStAE (Stand 02.06.2026) und im BMF-Schreiben vom 15.10.2026 überein. | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/E_Rechnung/Stand_2026-12-03/Pruefung/Pruefbericht.md>) |
| [EStR 2012 / EStH 2025](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/EStR/Stand_2026-09-09/EStR_2012.md>) | [Webkopie (TXT)](<Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-09-09/Steuerrecht/Verwaltungsanweisungen/EStR/EStR 2012.txt>) | EStR 2012 in der Fassung der EStÄR 2012 vom 25.03.2013.; Mit EStH 2025; Redaktionsschluss 20.01.2026 laut kopiertem Vorwort.; Formularmuster: 2013/2014. Amtliche Vergleichsübersichten 2025 zu Anlagen 2 und 6 gesondert abgelegt. | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/EStR/Stand_2026-09-09/Pruefung/Pruefbericht.md>) |
| [ErbStR 2019 / ErbStH 2019](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/ErbStR/Stand_2026-09-09/ErbStR_2019.md>) | [Webkopie (TXT)](<Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-09-09/Steuerrecht/Verwaltungsanweisungen/ErbStR/ErbStR 2019.txt>) | Richtlinien: Allgemeine Verwaltungsvorschrift vom 16.12.2019 (ErbStR 2019, BStBl. I 2019 Sondernummer 1 S. 2); Hinweise: gleich lautende Ländererlasse vom 16.12.2019 (ErbStH 2019, BStBl. I 2019 Sondernummer 1 S. 151).; Webkopie ohne Abrufdatum; 214 Anbieterfußnoten mit datierten Nachweisen bis 2025 und eine redaktionelle Fortführung der Anwendungsliste in H E 37 (JStG 2020, Grundsteuerreform-Umsetzungsgesetz); die gleich lautenden Ländererlasse vom 13.9.2021 (BStBl. I 2021 S. 1837) und 13.12.2021 (BStBl. I 2022 S. 38) sind nur in Fußnoten zitiert.; Amtlicher Abgleich am 09.09.2026 mit den amtlichen PDF-Fassungen ErbStR 2019 und ErbStH 2019 (BMF-Dokumente aus einer Sekundärablage; BMF-Server nur über Bot-Prüfung erreichbar): Gliederung vollständig in Reihenfolge bestätigt, normalisierter Wortlautvergleich je Block; Anlage 2 amtlich nur als Bild. | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/ErbStR/Stand_2026-09-09/Pruefung/Pruefbericht.md>) |
| [UStAE](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/UStAE/Stand_2026-09-09/UStAE.md>) | [Webkopie (TXT)](<Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-09-09/Steuerrecht/Verwaltungsanweisungen/UStAE/UStAE.txt>) | Webkopie: Text gilt seit 02.06.2026; zuletzt geändert durch BMF-Schreiben vom 2.6.2026 (BStBl. I 2026, 881).; Amtliche BMF-PDF mit identischem Stand 2. Juni 2026; Stand- und Strukturabgleich, kein vollständiger Wortlautvergleich. | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/UStAE/Stand_2026-09-09/Pruefung/Pruefbericht.md>) |
| [UmwStE 2025](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/UmwStE/Stand_2026-09-09/UmwStE_2025.md>) | [Webkopie (TXT)](<Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-09-09/Steuerrecht/Verwaltungsanweisungen/UmwStE/UmwStE.txt>) | Webkopie: BMF-Schreiben vom 2.1.2025 (BStBl. I S. 92), geändert durch BMF v. 1.8.2025 (BStBl. I S. 1591); Fassung des Bundessteuerblatts mit 94 Anbieterfußnoten.; Amtlicher Abgleich am 09.09.2026 mit der BMF-PDF vom 2.1.2025 (Ursprungsfassung, 89 Seiten) und dem Änderungsschreiben vom 1.8.2025: alle 572 Randnummern in gleicher Reihenfolge; Wortlaut nach Normalisierung bei 549 von 572 Randnummern übereinstimmend, die übrigen Abweichungen (abgeflachte Tabellen, geänderte Rn. 15.35a und Org.03, BStBl-Redaktion) in Abgleich.json einzeln ausgewiesen. BMF-Themenseite wegen Bot-Prüfung nicht abrufbar; spätere Änderungen nach dem 1.8.2025 nicht amtlich ausgeschlossen. | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Verwaltungsanweisungen/UmwStE/Stand_2026-09-09/Pruefung/Pruefbericht.md>) |

**ErbStDV – Übertragungsumfang:** Alle 576 bereitgestellten Sachtextzeilen vollständig übernommen; 40 Anbieterfußnoten eindeutig verlinkt. Muster 1 bis 6 in der Kopie zellenweise abgeflacht und als Formularblöcke erhalten. Wortlautvergleich mit der amtlichen XML-Gesamtausgabe durchgeführt; Abweichungen dokumentiert, nicht berichtigt.

**AEAO – Übertragungsumfang:** Alle bereitgestellten Sachtextzeilen vollständig übernommen; 983 Fußnoten eindeutig verlinkt. Formularseiten der Anlage 1 nur als Platzhalterzeilen in der Kopie; abgeflachte Tabellen bleiben Textzeilen. Standabgleich mit dem BMF-Änderungsschreiben vom 2.7.2026, kein Wortlautvergleich mit einer amtlichen Gesamtfassung.

**E-Rechnung BMF 15.10.2024 – Übertragungsumfang:** Alle 197 nichtleeren Quellzeilen vollständig und zeichengetreu übertragen; 68 Randnummern und 28 Gliederungsüberschriften mit Sprungmarken. Die Kopie enthält Rn. 1 bis 68 mit 28 Gliederungsüberschriften, einen Fundstellenkopf der Datenbank, zwei Seitenelemente der Webseite („Anzeige“, „Warum sehen Sie Werbung?“) und den Fundstellennachweis; Seitenelemente und Nachweis sind gekennzeichnet und nicht Teil des Schreibens. Aufzählungszeichen und Gliederungsbuchstaben fehlen in der Kopie; in Rn. 8 fehlen die Buchstaben, auf die Rn. 8, 19 und 21 verweisen. Sie werden nicht ergänzt. Briefkopf und Inhaltsübersicht sind in der Kopie nicht enthalten.

**EStR 2012 / EStH 2025 – Übertragungsumfang:** Alle bereitgestellten Sachtextzeilen vollständig übernommen; R 2012 und H 2025 unterscheidbar. 18 Formularmuster mit 24 amtlichen Abbildungsseiten ergänzt. Abweichende amtliche Anlagen 2 und 6 aus EStH 2025 separat. Kein vollständiger Wortvergleich der gesamten Webkopie mit dem amtlichen Handbuch.

**ErbStR 2019 / ErbStH 2019 – Übertragungsumfang:** Alle bereitgestellten Sachtextzeilen vollständig übernommen; 224 Fußnoten eindeutig verlinkt (10 amtlich gekennzeichnet). Die Kopie enthält keine Inhaltsübersicht, keinen Artikel 1/2, keine Schlussformel/Unterschriften der ErbStR 2019 und keinen Länderministerienblock der ErbStH 2019; sie endet mit der letzten Zelle der amtlichen Anlage 2. Abgeflachte Tabellen bleiben Textzeilen; Anlagen 1 und 2 nach amtlich geprüftem Spaltenaufbau als Tabellen. Wortlautvergleich normalisiert je Block, kein zeichengenauer Abgleich.

**UStAE – Übertragungsumfang:** Alle bereitgestellten Sachtextzeilen vollständig übernommen; redaktionelle Synopse separat. Fehlende Schaubilder, Formulare und Streichungsvermerk 25d.1 amtlich ergänzt. Kein vollständiger Wortlautvergleich Webkopie gegen BMF-PDF.

**UmwStE 2025 – Übertragungsumfang:** Alle 4360 bereitgestellten Sachtextzeilen vollständig übernommen; 572 Randnummern mit Sprungmarken, Inhaltsverzeichnis der Kopie verlinkt. 94 Fußnotendefinitionen ohne Verweiszeichen im Text: Zuordnung redaktionell erschlossen (91 auf Zeile, 2 nur auf Randnummer, 1 offen). Abgeflachte Tabellen bleiben Textzeilen. Keine Satznummern, keine Anlagen.

## Rechtsprechung aus Webkopien

Die Entscheidungen sind als einzelne Dokumente mit Gericht, Entscheidungsdatum und Aktenzeichen erfasst. Das Datum des Standordners bezeichnet die Erfassung beziehungsweise Quellenprüfung; es ändert das Entscheidungsdatum nicht. Der Übertragungsumfang der bereitgestellten Kopie und ein etwaiger amtlicher Abgleich stehen im jeweiligen Prüfnachweis.

| Entscheidung | Originalquelle | Quellenstand | Prüfnachweis |
| --- | --- | --- | --- |
| [BFH V R 6/12](<Rechtsgebiete/Steuerrecht/Rechtsprechung/Umsatzsteuer/BFH/V_R_6_12/Stand_2026-09-14/V_R_6_12.md>) | [Webkopie (TXT)](<Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-09-14/Steuerrecht/Rechtsprechung/Umsatzsteuer/BFH/V_R_6_12/v_r_6_12.txt>) | BFH-Urteil vom 19.12.2013, V R 6/12; Verlagskopie aus DStR 2014, 1109.; Amtliche BFH-Seite am 14.09.2026: Aktenzeichen, Entscheidungsdatum und Randnummernfolge 1–46 geprüft. Die Vorinstanz ist dort mit 25.10.2011, in der gelieferten Kopie mit 26.10.2011 angegeben. Kein vollständiger Wortlautvergleich; keine Prüfung späterer Rechtsprechung. | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Rechtsprechung/Umsatzsteuer/BFH/V_R_6_12/Stand_2026-09-14/Pruefung/Pruefbericht.md>) |
| [BFH V R 7/12](<Rechtsgebiete/Steuerrecht/Rechtsprechung/Umsatzsteuer/BFH/V_R_7_12/Stand_2026-09-14/V_R_7_12.md>) | [Webkopie (TXT)](<Web_Archiv/02_In_Markdown_umgewandelt/Stand_2026-09-14/Steuerrecht/Rechtsprechung/Umsatzsteuer/BFH/V_R_7_12/v_r_7_12.txt>) | BFH-Urteil vom 19.12.2013, V R 7/12; Verlagskopie aus MwStR 2014, 480.; Amtliche BFH-Seite am 14.09.2026: Aktenzeichen, Entscheidungsdatum und Randnummernfolge 1–58 geprüft. Die Vorinstanz ist dort mit 25.10.2011, in der gelieferten Kopie mit 26.10.2011 angegeben. Kein vollständiger Wortlautvergleich; keine Prüfung späterer Rechtsprechung. | [Prüfbericht](<Rechtsgebiete/Steuerrecht/Rechtsprechung/Umsatzsteuer/BFH/V_R_7_12/Stand_2026-09-14/Pruefung/Pruefbericht.md>) |

**BFH V R 6/12 – Übertragungsumfang:** Alle 48 nichtleeren Quellzeilen vollständig und zeichengetreu übertragen; 29 Randnummern mit Sprungmarken. Die gelieferte Kopie enthält Rn. 1–15 und 33–46. Statt Rn. 16–32 steht dort wörtlich „6-32 (inhaltsgleich zu BFH v. 19. 12. 2013, V R 7/12, DStR 2014, 1104 – in diesem Heft –, Rz. 16-31)“. Dieser Auslassungsvermerk bleibt unverändert; fehlende Randnummern werden nicht aus dem Parallelurteil ergänzt.

**BFH V R 7/12 – Übertragungsumfang:** Alle 116 nichtleeren Quellzeilen vollständig und zeichengetreu übertragen; 58 Randnummern mit Sprungmarken. Die gelieferte Kopie enthält Rn. 1–58 sowie die gesonderte „Erste Einordnung“ von Ursula Slapio. Die Anmerkung und die redaktionellen Zwischenüberschriften sind keine gerichtlichen Entscheidungsgründe. Die Zwischenüberschrift vor Rn. 58 nennt „§ 173 Abs. 3 AO“, der folgende Absatz dagegen § 174 Abs. 3 AO; die abweichende Überschrift wird unverändert erhalten.

## Ablage und Prüfung

Alle Rechtsgebiete liegen einheitlich unter `Rechtsgebiete/`, einschließlich `Rechtsgebiete/Steuerrecht/`. Gesetze und Verordnungen sind dort nach Thema und Abkürzung gegliedert. Jeder Ordner `Stand_JJJJ-MM-TT` enthält den Markdown-Volltext der jeweiligen Quelle sowie `Quellen/` und `Pruefung/`. Bei den PDF/XML-Konvertierungen sind Anlagen, weggefallene Vorschriften, Fußnoten, Tabellen und Originalabbildungen einbezogen. Einfache Tabellen verwenden Markdown; komplexe Tabellen behalten verbundene Zellen und relevante Trennlinien als HTML innerhalb des Markdown-Dokuments. Die Übertragungsgrenzen einer Webkopie werden beim betroffenen Dokument ausgewiesen.

Bei Quellen von Gesetze im Internet erfolgt der Abgleich zwischen PDF und XML sowie zwischen XML und gerendertem Markdown. Für EU-Dokumente und BMF-Schreiben sind die jeweilige PDF-Übernahme und der amtliche Quellenabgleich im Prüfbericht dokumentiert. Erkannte Besonderheiten der Textextraktion, ältere Fassungen und Ergänzungen sind beim betroffenen Dokument ausgewiesen. Die gelieferte Fassung wird bei der Konvertierung nicht stillschweigend durch einen anderen Rechtsstand ersetzt.

Maschinenlesbarer Gesamtbestand mit Dateipfaden und Prüfsummen: [Bestand.json](Bestand.json). Wiederholbare Werkzeuge: [Werkzeuge/README.md](Werkzeuge/README.md).

Cloud-Übergabe: [Tool starten](Cloud_Sync_starten.cmd) · [Google Drive und Claude einrichten](Werkzeuge/Cloud_Sync/README.md). Das Tool stellt geprüfte Fassungen im gewählten Zielordner bereit; den Upload übernimmt Google Drive für Desktop.
