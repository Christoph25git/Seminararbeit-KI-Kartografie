# Versuchsprotokoll B – KI-gestützte Kartenproduktion mit Python in VS Code

## Allgemeine Informationen

- **Versuchs-ID:** B
- **Datum und Uhrzeit:** [16.11.2026, 20:12, CET]
- **Bearbeitende Person:** [Christoph Clemens]
- **KI-System:** ChatGPT (OpenAI)
- **Modell (genaue Anzeige):** [GPT-6; high]
- **Tarif / Arbeitsumgebung:** [ChatGPT Plus]
- **Chattyp / Isolation:** [temporärer Chat]
- **Aktivierte Funktionen:** [keine weiteren Einschränkungen]
- **Phase(n) der Kartenproduktionskette:** Datenextraktion, Datenaufbereitung, Kartenerstellung, Kontrolle
- **Historische Leitfrage:** Welche räumlichen Muster und Unterschiede lassen sich in der Bevölkerungsentwicklung der Schweizer Kantone zwischen 1850 und 1900 erkennen?
- **Historische Quelle:** *Statistisches Jahrbuch der Schweiz* (1901), S. 5
- **Quelldatei / Bildausschnitt:** [<img width="686" height="949" alt="Ausgangsbildausschnitt_KI_Geschichte" src="https://github.com/user-attachments/assets/46162644-44cf-45be-9eb7-0bee80efc901" />]
- **Geodaten (Gebietsstand / Herkunft):** [Gemeindestand, 01.01.1900, (https://www.agvchapp.bfs.admin.ch/de/boundaries?SnapshotDate=01.01.1900&Unit=Cantons)]
- **Weitere Ausgangsdaten:** Keine
- **Verwendete Prompts und Dateien archiviert unter:** [Pfad]
- **Erlaubte Korrekturrunden (vorab festgelegt):** [Keine vorab festgelegten maximal Anzahl]

## Ziel des Versuchs

Untersuchung, welche Ergebnisse in einer Programmierumgebung durch die Zusammenarbeit zwischen Mensch und KI entstehen. ChatGPT soll die Datenverarbeitung und die Erstellung eines ausführbaren Jupyter Notebooks möglichst selbstständig konzipieren; die nutzende Person führt den Code aus, dokumentiert Fehler und gibt Rückmeldungen.

## Ausgangsbedingungen und Vergleichbarkeit

- Gleiche historische Leitfrage und historische Datengrundlage wie in den anderen Versuchen: [ja/nein; Abweichungen]
- Gleicher Ausgangs-Prompt wie in A1/A2 (soweit anwendbar): [ja/nein; Abweichungen]
- Zusätzliche Literatur bereitgestellt: [Nein / Ja – vor dem Versuch festlegen und begründen]
- Frühere Unterhaltung oder gespeicherte Erinnerung als Kontext verfügbar: [nein/ja/unklar]
- Manuelle Eingriffe vor der ersten Ausgabe: [keine / genau beschreiben]
- Besonderheiten / Abweichungen vom Plan: [Eintrag]

## Zusätzliche technische Rahmenbedingungen

- **Editor:** Visual Studio Code, Version [1.146.0 (user setup)]
- **Notebook-Umgebung:** Jupyter / VS-Code-Erweiterung, Version [v2025.9.1]
- **Python-Version:** [3.13.5]
- **Wichtige Bibliotheken / Versionen:** [auffindbar in der jeweiligen Zip-Datei unter: requirements.txt]
- **Betriebssystem:** [Windows 11]
- **Projektordner und Startbefehl:** [Projekt-ZIP entpacken, Projektordner in VS Code öffnen, Python-Umgebung anhand des README einrichten und Schweizer_Kantone_1850_1900.ipynb mit Run All ausführen. Der zusätzliche Prüfbefehl lautet python projektcheck.py.]
- **Erlaubte manuelle Eingriffe:** [ nur Code ausführen und Fehlermeldungen zurückmelden; Code gegebenfalls abändern unter Rücksprache mit der KI. Eigenständige inhaltliche oder numerische Codekorrekturen gab es nicht]
- **Abhängigkeiten gesichert:** [requirements.txt / environment.yml]

## Schritt 1 – Datenextraktion und Datenkontrolle

**Input:** Bildausschnitt der Tabelle «Wohnbevölkerung, 1850–1900» aus dem Jahrbuch 1901, S. 5.

**Prompt 1 – Erstextraktion (gleicher Datenerfassungsauftrag wie A1/A2):**

> Extrahiere aus der angehängten historischen Tabelle die Wohnbevölkerung aller Schweizer Kantone für die Jahre 1850 und 1900. Gib die Daten als CSV-Tabelle mit den Spalten `Kanton`, `Bevölkerung_1850` und `Bevölkerung_1900` aus. Übernimm die Zahlen exakt aus der Quelle. Kennzeichne unleserliche oder unsichere Werte und erfinde keine fehlenden Angaben.

**Vollständige Antwort der KI:** [Worked for 1m 33s


Hier sind die Bevölkerungszahlen aller 25 in der historischen Tabelle aufgeführten Kantone und Halbkantone für 1850 und 1900.

Die historischen Kantonsbezeichnungen wurden beibehalten. Die Tausendertrennzeichen wurden entfernt, damit die Daten als CSV verarbeitet werden können.


Kanton,Bevölkerung_1850,Bevölkerung_1900
Zürich,250698,431036
Bern,458301,589433
Luzern,132843,146519
Uri,14505,19700
Schwyz,44168,55385
Obwalden,13799,15260
Nidwalden,11339,13070
Glarus,30213,32349
Zug,17461,25093
Fribourg,99891,127951
Solothurn,69674,100762
Basel-Stadt,29698,112227
Basel-Land,47885,68497
Schaffhausen,35300,41514
Appenzell A.-Rh.,43621,55281
Appenzell I.-Rh.,11272,13499
St. Gallen,169625,250285
Graubünden,89895,104520
Aargau,199852,206498
Thurgau,88908,113221
Tessin,117759,138638
Vaud,199575,281379
Valais,81559,114438
Neuchâtel,70753,126279
Genève,64146,132609
CSV-Datei herunterladen

Qualitätskontrolle
Prüfkriterium

Ergebnis

Erfasste Kantone und Halbkantone

25

Schweiz-Total 1850

2.392.740

Schweiz-Total 1900

3.315.443

Übereinstimmung mit den Quellensummen

Ja, beide exakt

Fehlende oder weiterhin unsichere Werte

Keine

Hinweis: Die zunächst schwer erkennbare Angabe für Uri 1850 wurde als 14.505 gelesen und durch Abgleich mit der Gesamtsumme bestätigt. Alle übrigen Werte konnten direkt abgelesen werden. Die Schweiz-Gesamtsumme ist nicht als zusätzliche CSV-Zeile aufgenommen, da nur Kantone verlangt wurden.]

**Prompt 2 – Eigenkontrolle:**

> Überprüfe deinen zuvor erstellten Datensatz erneut anhand der historischen Originaltabelle. Achte insbesondere auf die korrekte Zuordnung der Bevölkerungszahlen zu den Kantonen und den beiden Untersuchungsjahren. Dokumentiere alle vorgenommenen Änderungen.

**Vollständige Antwort der KI:** [Worked for 2m 36s
Ergebnis der erneuten Quellenprüfung
Ich habe alle 25 Kantone und Halbkantone mit insgesamt 50 Bevölkerungswerten erneut mit der historischen Originaltabelle abgeglichen.

Ergebnis: Es waren keine Änderungen am ursprünglichen Datensatz erforderlich. Alle Bevölkerungszahlen sind den richtigen Kantonen und Untersuchungsjahren zugeordnet.

1. Überprüfung der Jahreszuordnung
Die Originaltabelle zeigt die Jahre von links nach rechts in absteigender Reihenfolge. Entscheidend sind:

1900: erste numerische Spalte (1. Dezember 1900)

1850: letzte numerische Spalte (18.–23. März 1850)

Diese Zuordnung wurde in der ersten CSV korrekt umgesetzt.

2. Kontrolle der Bevölkerungssummen
Prüfmerkmal

1850

1900

Summe der CSV-Werte

2.392.740

3.315.443

Gesamtsumme der Originaltabelle

2.392.740

3.315.443

Abweichung

0

0

Damit stimmen beide berechneten Gesamtsummen exakt mit den historischen Tabellenwerten überein.

3. Änderungsprotokoll
Bereich

Ergebnis

Änderung

Kantonsbezeichnungen

Alle 25 korrekt zugeordnet

Keine

Bevölkerungszahlen 1850

Mit Original verglichen

Keine

Bevölkerungszahlen 1900

Mit Original verglichen

Keine

Jahreszuordnung

Korrekt

Keine

Gesamtsummen

Beide stimmen überein

Keine

Anmerkung zur Quellenqualität: Bei Uri (1850) ist eine Ziffer im Scan schwach erkennbar. Der bisherige Wert von 14.505 ist mit der gedruckten Zahl vereinbar und wird durch die Gesamtsumme gestützt. Er wurde daher nicht verändert. Die eingeschränkte Lesbarkeit bleibt dokumentiert.

4. Geprüfter Datensatz
Geprüfte CSV-Datei herunterladen

25 Datensätze · 3 Spalten · UTF-8

Prüfprotokoll herunterladen

Quellenabgleich, Kontrollsummen und Änderungsdokumentation

Fazit: Die erneut geprüfte CSV ist mit der ersten Version vollständig identisch. Es wurden weder Zahlen verändert noch Kantons- oder Jahreszuordnungen korrigiert.]

### Eigene Überprüfung

- **Korrekt extrahierte Einzelwerte:** [50/50]
- **Fehlerhafte Werte:** [0]
- **Fehlende Werte:** [0]
- **KI-korrigierte Fehler:** [0]
- **Neu entstandene Fehler:** [0]
- **Manuelle Korrekturen:** [Nicht erforderlich]
- **Verwendeter Datensatz für die Kartenphase:** [KI-Version; er war nicht fehlerhaft]

## Schritt 2 – Erstellung des Jupyter Notebooks

**Prompt 3 – Notebook-Erstellung (tatsächlich verwendeten Wortlaut archivieren):**

> Erstelle ein vollständig ausführbares Jupyter Notebook für Visual Studio Code, das die bereitgestellten Bevölkerungsdaten für 1850 und 1900 sowie geeignete historische Kantonsgeodaten verarbeitet. Berechne die absolute und prozentuale Bevölkerungsveränderung je Kanton und erstelle eine wissenschaftlich nachvollziehbare Karte zur Leitfrage. Nutze dokumentierte Python-Bibliotheken, begründe die kartographischen Entscheidungen und ergänze Quellenangaben. Gib die benötigten Dateien und Abhängigkeiten an. Nimm keine nicht belegten historischen Daten an und kennzeichne Unsicherheiten.

**Vollständige Antwort / erster Code der KI:** [Für die Karte lässt sich eine geeignete historische Geodatenquelle nachweisen: Das Bundesamt für Statistik (BFS) stellt generalisierte administrative Grenzen der Schweiz ab 1850 bereit, einschliesslich der Kantonsgebiete. Die Generalisierungsstufe K4 ist für schweizweite thematische Karten vorgesehen. 
Portal Statistik Schweiz+1


Ich verwende deshalb das historische Grenzjahr 1900 als räumliche Grundlage, nicht die heutigen Kantonsgrenzen. Die Karte soll die Leitfrage beantworten:

Wie unterschiedlich entwickelte sich die Wohnbevölkerung in den Schweizer Kantonen zwischen 1850 und 1900, gemessen an der relativen und absoluten Bevölkerungsveränderung?

Dabei werden die 25 historischen Kantone und Halbkantone getrennt behandelt. Der erst 1979 entstandene Kanton Jura wird nicht rückwirkend als eigener Kanton ausgewiesen.
Fertiges Jupyter-Notebook für Visual Studio Code
Gesamtes Projekt herunterladen (ZIP)

Notebook, Bevölkerungsdaten, historische Tabellenabbildung, Abhängigkeiten und Dokumentation



Jupyter-Notebook (.ipynb)

Vollständiger Python-Code mit 19 Notebook-Zellen


Installationsanleitung und Methodik (README)


Python-Abhängigkeiten (requirements.txt)


Bereits berechnete Bevölkerungsveränderungen (CSV)



Berechnete Eckwerte
Schweiz 1850–1900
+38,56 %

Zusätzliche Personen
922.703

Analysierte Einheiten
25


Das Notebook erstellt beim Ausführen eine Karte mit zwei Teilansichten, eine nach prozentualer und eine nach absoluter Bevölkerungsveränderung. Es exportiert PNG, SVG, CSV, GeoPackage und Metadaten mit Prüfsummen.
Wichtige Einschränkung
Die authentischen historischen Geodaten konnten hier nicht heruntergeladen und die endgültige historische Karte deshalb noch nicht verifiziert werden. Das Notebook enthält den automatischen Abruf und eine dokumentierte manuelle Alternative über das BFS.

Bei fehlender oder nicht eindeutig zuordenbarer Geometrie bricht es kontrolliert ab. Es erzeugt keine Karte mit unbelegten Ersatzgrenzen.

Ausserdem widersprechen sich die Nutzungsangaben der BFS-Produktseite und des Geodatenkatalogs; diese Unsicherheit ist dokumentiert. 
Portal Statistik Schweiz+1


Prüfstatus: Die CSV-Berechnungen, Summenkontrollen und Python-Syntax sind geprüft. Auch der technische Ablauf von räumlichem Join, Kartierung und Export wurde mit ausdrücklich synthetischen Testgeometrien erfolgreich getestet. Die historische Interpretation bleibt an die tatsächlichen BFS-Geodaten und die ausgewiesenen Quellenunsicherheiten gebunden.]

**Erstes Notebook:** [zu finden unter Output 4]

**Verwendete Geodaten (inklusive historischem Gebietsstand):** Gemeindestand, 01.01.1900, (https://www.agvchapp.bfs.admin.ch/de/boundaries?SnapshotDate=01.01.1900&Unit=Cantons) 
]

**Erste Ausführung:** [Das Notebook wurde in Visual Studio Code ausgeführt. Bei der lokalen Durchführung traten zunächst Probleme mit der Installationsanleitung auf; später entstand ein ValueError bei der Geometrieprüfung.]

**Erster Kartenoutput:** [<img width="3744" height="2199" alt="bevoelkerungsentwicklung_1850_1900" src="https://github.com/user-attachments/assets/a86346ae-9830-454f-a6f4-3d87297a59f6" />
]

## Schritt 3 – Fehlerbehebung und Mensch-KI-Zusammenarbeit

| Runde | Fehler / Beobachtung | Eingabe an die KI (exakt) | Änderung durch KI | Manueller Eingriff | Ergebnis / Datei |
|---|---|---|---|---|---|
| 1 | [Die Installation der Requirten Packages funktioniert nur für mac os] | [Aktuell hat es dann das Problem das die Installation der benötigten packages im read me nur für mac os funktioniert, wie soll ich demnach das Read Me aktualisieren um das Jupiter Noteboox zugänglicher zu machen?] | [Neugenerierung des Read Me Files und des gesamten Projekts an sich um es Zugänglicher zu gestalten für Benutzer anderer Betriebssysteme] | [Keiner] | [Output 5] |
| 2 | [Das Script gibt einen Error: ValueError: "Geometrien ungültig. Keine unbelegte automatische Korrektur." in Zeile 63] | [Beim Ausführen des Notebooks, kommt es zum Fehler: "ValueError: Geometrien ungültig. Keine unbelegte automatische Korrektur." In wie fern kann ich als Bearbeiter den Code fixen bzw was kann ich machen um diesen Error zu lösen?] | [Keiner: Es wurde darauf hingewiesen, dass die Geometrien vom 01.01.1900 benötigt werden] | [ChatGPT wurde die GeoJSON Datei der Kantonsgrenzen vom 01.01.1900 gegeben] | [Output 6] |

- **Selbstständig vom Menschen vorgenommene Codeänderungen:** [keine]
- **Durch KI vorgenommene Codeänderungen:** [nicht übersehbar, geschah im Hintergrund. Jedoch sichtbar am Vergleich der einzelnen Versionen: 1. Änderung: Neuschreibung des Codes in der Read Me Datei um Platformübergreifende Accessabillity zu erreichen, 2. Änderung Problem-Fix: des durch bei der Ausführung aufgetauchten Fehlercodes]
- **Anzahl Ausführungs- und Korrekturrunden:** [2, eine abschliessende Qualitätskontrolle]
- **Abbruch- bzw. Abschlusskriterium:** [vorab festgelegte Regel; erreicht ja]
- **Notebook erneut ausführbar:** [ja]
- **Endgültige Karte:** [<img width="3744" height="2199" alt="bevoelkerungsentwicklung_1850_1900" src="https://github.com/user-attachments/assets/f2a60169-48d7-45c2-b16b-73d0822fe6f7" />]
- **Gespeicherte Codeversion:** [Output 7]

## Schritt 3 – Kontrolle und Überarbeitung

**Abschliessender Kontrollauftrag (exakten Wortlaut einfügen):**

[Nun kontrolliere erneut den Code ob er funktioniert mit den gegebenen Daten, die Designauswahl gut geeignet ist und die Read Me Datei als Anleitung vollständig ist]

**Vollständige Antwort der KI:**

[Ergebnis der erneuten Prüfung
Das Projekt funktioniert mit den bereitgestellten Bevölkerungsdaten und der GeoJSON-Datei. Ich habe die bisherige ZIP-Datei in einen separaten Ordner entpackt und das Jupyter-Notebook vollständig erneut ausgeführt.
Notebook-Ausführung
 Erfolgreich

Notebook-Zellen

23 von 23

Python-Codezellen mit Fehlern

0 von 10

Gültige Kantonsgeometrien

25 von 25

Korrekt verknüpfte Kantone

25 von 25

PNG, SVG, CSV und GeoPackage

Erfolgreich erstellt


Die Bevölkerungssummen stimmen ebenfalls: 2.392.740 Einwohner 1850, 3.315.443 Einwohner 1900, entsprechend einer Zunahme um 922.703 Personen bzw. 38,56 %.

Bei der Dokumentationsprüfung habe ich jedoch einen konkreten Fehler gefunden: Ein älterer README-Abschnitt behauptet noch, die Karten seien ausschliesslich mit synthetischen Geometrien getestet worden. Das ist inzwischen überholt. Ausserdem sind zwei Abschnitte doppelt nummeriert. Ich korrigiere diese Widersprüche und ergänze einen reproduzierbaren Prüfbericht.
Überarbeitete und geprüfte Projektfassung
Geprüftes Gesamtprojekt herunterladen (ZIP)

2,1 MB · 23 Dateien · ZIP-Integrität und 22 Datei-Prüfsummen erfolgreich kontrolliert



Aktualisiertes Jupyter-Notebook

Überarbeitete README.md

Wissenschaftlicher und technischer Prüfbericht

Automatisches Prüfskript (projektcheck.py)


Kartographische Bewertung



Die überarbeitete Karte kannst du hier einsehen:
Hauptkarte und Balkendiagramm (PNG)

Detailkarten für kleine Kantone (PNG)

Gestaltungselement	Bewertung
Choroplethenkarte für prozentuale Veränderung	Geeignet
Balkendiagramm für absolute Veränderung	Geeignet
Sequentielle Viridis-Farbskala	Geeignet
Sechs dokumentierte Farbklassen	Verbessert
Detailkarten kleiner Kantone	Sinnvoll
Nordpfeil, Massstabsleiste und Projektion	Technisch korrekt
Quellen und Unsicherheiten	Dokumentiert, aber teilweise noch zu vervollständigen

Die BFS-Dokumentation bezeichnet K4 ausdrücklich als geeignete Generalisierungsstufe für schweizweite thematische Karten. 
Applikation der Schweizer Gemeinden

Prüfung der README
Die Anleitung ist nun für die praktische Weitergabe grundsätzlich vollständig. Sie enthält separate Installationsschritte für Windows, macOS und Linux, eine Miniforge-/Conda-Alternative, die Kernel-Auswahl in Visual Studio Code, Fehlersuche und die Erklärung aller Ein- und Ausgabedateien. Die Vorgehensweisen entsprechen den dokumentierten Grundlagen von VS Code und GeoPandas. 
code.visualstudio.com+1


Für einen zusätzlichen technischen Selbsttest im Projektverzeichnis kannst du nach Installation der Abhängigkeiten Folgendes ausführen:
python projektcheck.py


Das Skript kontrolliert die Ausgangsdaten, sämtliche Berechnungen, die Geometrien und die vorhandenen Ausgabedateien. Die Prüfung mit dem beigelegten Datensatz wurde erfolgreich durchgeführt.
Verbleibende Einschränkungen
Für eine wissenschaftliche Veröffentlichung empfehle ich noch drei abschliessende Arbeiten: die amtliche Provenienz der hochgeladenen GeoJSON-Datei unabhängig belegen, die vollständige bibliographische Herkunft der historischen Bevölkerungstabelle ergänzen und die Schriftgrössen der Karte im tatsächlichen Druck- oder Präsentationsformat kontrollieren.

Zudem wurde die vollständige Ausführung unter Linux getestet, nicht aber die Installation auf eigenständigen Windows- und macOS-Rechnern. Der automatische Online-Geodatendownload ist ebenfalls nicht abschliessend getestet; für die mitgelieferte GeoJSON-Datei ist er nicht erforderlich.

Gesamturteil: Das Projekt ist mit den gegebenen Dateien technisch funktionsfähig, die überarbeitete Visualisierung ist für eine wissenschaftliche Überblicksdarstellung geeignet und die README-Anleitung ist für die eigenständige Nutzung ausreichend. Die verbleibenden Punkte betreffen vor allem die historische Quellenabsicherung und die endgültige Publikationsgestaltung.]

**Änderungen zwischen Erst- und Endfassung:**

- [Änderung 1: Technische Überarbeitungen auf Benutzerinitiative: Installationsprobleme und Geometriefehler; KI ergäntzte Installationsanweisungen und ergäntzte die Kantonsgeometrien]
- [Änderung 2: Aufforderung zur Qualitätskontrolle durch den Benutzer; Die KI änderte die Karte von 5 auf 6 Klassen, korrigierte das ReadMe und integriert mehrere Prüfmechanismen]

**Endgültiger kartographischer Output:** [<img width="3241" height="1154" alt="detailkarten_kleine_kantone" src="https://github.com/user-attachments/assets/d303b119-57ea-4961-9c3b-29c8fc1382ce" /><img width="3744" height="2199" alt="bevoelkerungsentwicklung_1850_1900" src="https://github.com/user-attachments/assets/bd31087c-7a7c-4774-9fcd-244c7ed59201" />
, png/svg/ipynb]

## Evaluation anhand der theoretischen Qualitätsdimensionen

| Qualitätsdimension | Prüfkriterium | Beobachtung / Ergebnis | Belegdatei |
|---|---|---|---|
| Datenqualität | Zahlen für 1850 und 1900 korrekt und vollständig | Bewertung: Erfüllt. Die KI extrahierte alle 25 kantonalen Gebietseinheiten mit insgesamt 50 Bevölkerungswerten. Die rechnerisch kontrollierten Gesamtsummen stimmen für beide Jahre mit den im Protokoll angegebenen Quellenwerten überein. Die KI meldete keine Transkriptionsfehler. | [[Überprüfung Datenextraktion.xlsx](https://github.com/user-attachments/files/35334809/Uberprufung.Datenextraktion.xlsx)
] |
| Datenqualität | Berechnung der Veränderungen korrekt | Bewertung: Erfüllt. Die absoluten und relativen Bevölkerungsveränderungen wurden korrekt berechnet. Sämtliche 25 Ergebnisse stimmen mit der manuellen Excel-Auswertung überein. Die gesamtschweizerische Zunahme beträgt 922'703 Einwohner beziehungsweise rund 38,6 %. | [siehe oben] |
| Datenqualität | Historische Kantonszuordnung / Gebietsstände korrekt | Bewertung: Erfüllt. Die KI verknüpfte die 25 historischen kantonalen Gebietseinheiten erfolgreich über numerische Kantonskennziffern mit den bereitgestellten Geometrien. Die Karte verwendet einheitlich den Gebietsstand vom 01.01.1900. Historische Gebietsveränderungen zwischen 1850 und 1900 wurden nicht separat berücksichtigt. | [Pfad] |
| Gestalterische Qualität | Geeignete Kartenart und Klassifikation | Bewrtung: Erfüllt. Die endgültige Karte kombiniert eine Choroplethenkarte, für relative Werte, mit einem Balkendiagram, für absolute Werte. Diese Trennung erscheint mir sinnvoll, da eine Choroplethenkarte relative Veränderungen flächengetreu gut darstellen kann. Das Balkendiagram ergänzt die räumliche Darstellung um die absoluten Veränderungen welche im Vergleichsprodukt nicht dargestellt wurden. Die Choroplethenkarte wurde anhand von 6 Klassen dargestellt und basieren auf manuell festgelegten Schwellen, können aber Basel und Genf als Aussreisser visualisieren. Anders als C, welche Natural Breaks (Jenks) und acht Klassen benutzt hat das Endprodukt eine weniger starke Differenzierung. Insgesamt ist die Endfassung von B für die historische Fragestellung geeignet.| [<img width="3744" height="2199" alt="bevoelkerungsentwicklung_1850_1900" src="https://github.com/user-attachments/assets/26bd45b4-62f7-4a5d-9a8c-bec6a2d13d40" />
] |
| Gestalterische Qualität | Farbgestaltung und Lesbarkeit | Die KI verwendete eine sequenzielle Viridis-Farbskala, deren Farbverlauf eine grundsätzlich nachvollziehbare Unterscheidung verschiedener Wachstumsintensitäten ermöglicht, jedoch wäre ein einfarbiger Farbverlauf geeigneter, da die verschiedenen Farben die Informationsaufnahme erschweren. Die beiden Kartenelemente sind klar voneinander getrennt, und die Balken ermöglichen einen präzisen Vergleich der absoluten Zuwächse. Für besonders kleine Kantone wurden zusätzliche Detailkarten erzeugt, wodurch deren Entwicklung besser erkennbar wird. Allerdings fehlen in der Hauptkarte direkte Kantonsbeschriftungen; zudem sind die Quellen- und Methodikhinweise bei verkleinerter Darstellung schwer lesbar. | siehe oben plus: [<img width="3241" height="1154" alt="detailkarten_kleine_kantone" src="https://github.com/user-attachments/assets/679326b5-2eb5-4232-8898-3081a01e4891" />
] |
| Gestalterische Qualität | Legende, Titel und Beschriftung | Bewertung: Überwiegend erfüllt. Die Hauptkarte verfügt über einen aussagekräftigen Titel, eine eindeutige zeitliche Einordnung, eine vollständige Klassenlegende mit Klassenhäufigkeiten sowie einen Nordpfeil und eine Massstabsleiste. Das Balkendiagramm enthält die Namen sämtlicher 25 Kantone und die jeweiligen absoluten Zuwächse. Zusätzlich werden Hinweise auf historische Unsicherheiten und die Bedeutung nicht eingefärbter Flächen gegeben. Die vollständigen bibliografischen Angaben zur historischen Quelle müssen jedoch manuell nachgetragen werden und einzelne Beschriftungen sind bei einer verkleinerten Wiedergabe nur eingeschränkt lesbar. | [siehe oben] |
| Wissenschaftlich-technische Qualität | Quellen und Datenherkunft angegeben | Erfüllt. Die KI dokumentierte die historische Bevölkerungstabelle, den angegebenen Grenzstand und die verwendeten technischen Datenquellen. Im Projekt sind zusätzlich Informationen zur Datenherkunft der Eingabedateien vorhanden. Die genaue bibliografische Bezeichnung der historischen Originalquelle müsste manuell erstellt werden im Code oder als einzelnen Prompt an die KI gegeben werden. Ausserdem konnte die institutionelle Herkunft der bereitgestellten historischen Kantonsgeometrien nicht unabhängig bestätigt werden. | [siehe oben] |
| Wissenschaftlich-technische Qualität | Arbeitsschritte dokumentiert | Bewertung: Erfüllt. Die KI dokumentierte die Datenextraktion, Datenaufbereitung, Geodatenverarbeitung und Kartenerstellung umfassend in einem Jupyter-Notebook. Ergänzend wurden ein ausführliches README, Methodendokumentationen, automatische Datenkontrollen und ein eigenständiges Prüfskript erstellt. Auch technische Fehler, vorgenommene Korrekturen und verbleibende Unsicherheiten wurden dokumentiert. Einschränkungen gabs jedoch bei der Angabe von den Versionen der benutzten Softwares | [siehe oben] |
| Wissenschaftlich-technische Qualität | Ergebnis unter angegebenen Bedingungen reproduzierbar | Bewertung: Erfüllt. Das endgültige Projekt enthält die benötigten Ausgangsdaten, historischen Geometrien, ausführbaren Python-Code und dokumentierte Software-Abhängigkeiten sowie den durchgegangenen Workflow. Einschränkungen gibt es bei den benutzen Versionenangaben | [siehe oben] |

## Zugehörige Dateien

- Historische Quellentabelle: [Pfad]
- Ursprünglicher KI-Datensatz: [Pfad]
- Überarbeiteter KI-Datensatz: [Pfad]
- Manuell überprüfter Referenzdatensatz: [Pfad]
- Historischer Geodatensatz: [Pfad]
- Erste Kartenfassung: [Pfad]
- Endgültige Karte: [Pfad]
- Vollständiger Chatverlauf / Promptprotokoll: [Pfad]
- Ergänzende Screenshots / Fehlermeldungen: [Pfad]

## Schlussfolgerung (erst nach der Durchführung ausfüllen)

- **Stärken des Vorgehens:** [Die KI extrahierte die Bevölkerungsdaten in Gänze und erstellte ein funktionsfähiges Jupyter Notebook zur Kartenproduktion. Besonders Positiv sind die umfangreiche Dokumentation, Kontrollmechanismen und die Reproduzierbarkeit]
- **Schwächen und Fehlerquellen:** [Die erste Ausgabe der Karte benötigte eine Überarbeitung um technische Fehler und Einschränkungen zu umgehen,diese konnte die KI jedoch beheben. Die Lesbarkeit war auch nicht immer gegeben]
- **Grad der menschlichen Einflussnahme:** [Die KI übernahm die Codeproduktion und die kartographische Gestaltung. Der Benutzer musste jedoch den Code testen und die Umgebung einrichten um die KI dann auf manuell gefundene Fehler hinweisen, welche die KI nicht selbst fand.]
- **Vergleich zum Referenzprodukt C:** [B ist ein mehr umfangreiches Produkt und beinhaltet mehrere Karten (Detailkarten für kleine Kantone, Schweizkarte), verglichen mit C hat es eine weniger feiner Klassifizierung, welche ohne den Einfluss wissenschaftlicher Prinzipien festgelegt worden sind. Ein weiterer Vorteil der KI war die automatisch generierte Workflow Beschreibung welche bei C in einem seperaten Write-up gemacht worden hätte müssen.]
- **Bedeutung für die übergeordnete Forschungsfrage:** [Der Versuch zeigt, dass generative KI durch die Erstellung ausführbaren Python-Codes die historische Kartenproduktion unterstützen und weitgehend reproduzierbare kartografische Outputs ermöglichen kann. Die Qualität der Datenextraktion wurde gegenüber A1 und A2 nicht verbessert, während die technische Nachvollziehbarkeit durch die Programmierumgebung und die automatisierten Prüfungen gestärkt wurde.]
- **Grenzen der Aussagekraft (Einzelversuch, KI-Variabilität):** [Der Versuch wurde nur einmal durchgeführt, dies führt dazu dass sich das Ergebnis nicht verallgemeinern lässt. Durch die Variabilität in Outputs von generativer KI kann es sein dass sich dieser Output bei einer Reproduktion deutlich unterscheidet von diesem Ergebnis.]
