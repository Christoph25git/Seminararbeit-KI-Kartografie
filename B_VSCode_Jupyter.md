# Versuchsprotokoll B – KI-gestützte Kartenproduktion mit Python in VS Code

## Allgemeine Informationen

- **Versuchs-ID:** B
- **Datum und Uhrzeit:** [16.11.2026, 20:12, CET]
- **Bearbeitende Person:** [optional]
- **KI-System:** ChatGPT (OpenAI)
- **Modell (genaue Anzeige):** [z. B. GPT-6; tatsächlich verwendete Bezeichnung eintragen]
- **Tarif / Arbeitsumgebung:** [z. B. ChatGPT Plus]
- **Chattyp / Isolation:** [temporärer Chat; Personalisierungseinstellungen; ausserhalb des Projekts]
- **Aktivierte Funktionen:** [z. B. Dateianalyse, Python, Websuche, Bilderzeugung; tatsächliche Nutzung dokumentieren]
- **Phase(n) der Kartenproduktionskette:** Datenextraktion, Datenaufbereitung, Kartenerstellung, Kontrolle
- **Historische Leitfrage:** Welche räumlichen Muster und Unterschiede lassen sich in der Bevölkerungsentwicklung der Schweizer Kantone zwischen 1850 und 1900 erkennen?
- **Historische Quelle:** *Statistisches Jahrbuch der Schweiz* (1901), S. 5
- **Quelldatei / Bildausschnitt:** [Pfad/Dateiname]
- **Geodaten (Gebietsstand / Herkunft):** [Datensatz, Jahr, Version, Download-Adresse]
- **Weitere Ausgangsdaten:** [Dateien, Versionen]
- **Verwendete Prompts und Dateien archiviert unter:** [Pfad]
- **Erlaubte Korrekturrunden (vorab festgelegt):** [Anzahl und Definition]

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

- **Editor:** Visual Studio Code, Version [eintragen]
- **Notebook-Umgebung:** Jupyter / VS-Code-Erweiterung, Version [eintragen]
- **Python-Version:** [eintragen]
- **Wichtige Bibliotheken / Versionen:** [z. B. pandas, geopandas, matplotlib; verwendete Pakete eintragen]
- **Betriebssystem:** [eintragen]
- **Projektordner und Startbefehl:** [eintragen]
- **Erlaubte manuelle Eingriffe:** [z. B. nur Code ausführen und Fehlermeldungen zurückmelden; Regel vorab festlegen]
- **Abhängigkeiten gesichert:** [requirements.txt / environment.yml / andere]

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

- **Korrekt extrahierte Einzelwerte:** [Anzahl / Gesamtzahl]
- **Fehlerhafte Werte:** [Liste]
- **Fehlende Werte:** [Liste]
- **KI-korrigierte Fehler:** [Liste]
- **Neu entstandene Fehler:** [Liste]
- **Manuelle Korrekturen:** [Liste]
- **Verwendeter Datensatz für die Kartenphase:** [KI-Version / geprüfte Referenzversion; begründen]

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

**Erstes Notebook:** [Pfad]

**Verwendete Geodaten (inklusive historischem Gebietsstand):** [Pfad und Quelle]

**Erste Ausführung:** [Datum, ausgeführter Befehl, Ergebnis]

**Erster Kartenoutput:** [Pfad]

## Schritt 3 – Fehlerbehebung und Mensch-KI-Zusammenarbeit

| Runde | Fehler / Beobachtung | Eingabe an die KI (exakt) | Änderung durch KI | Manueller Eingriff | Ergebnis / Datei |
|---|---|---|---|---|---|
| 1 | [Eintrag] | [Eintrag] | [Eintrag] | [Eintrag] | [Eintrag] |
| 2 | [Eintrag] | [Eintrag] | [Eintrag] | [Eintrag] | [Eintrag] |

- **Selbstständig vom Menschen vorgenommene Codeänderungen:** [Liste / keine]
- **Durch KI vorgenommene Codeänderungen:** [Liste]
- **Anzahl Ausführungs- und Korrekturrunden:** [Zahl]
- **Abbruch- bzw. Abschlusskriterium:** [vorab festgelegte Regel; erreicht ja/nein]
- **Notebook erneut ausführbar:** [ja/nein; genaue Bedingungen]
- **Endgültige Karte:** [Pfad]
- **Gespeicherte Codeversion:** [Datei / Commit-ID]

## Schritt 3 – Kontrolle und Überarbeitung

**Abschliessender Kontrollauftrag (exakten Wortlaut einfügen):**

[Die im Chat eingebettete Zip Datei lässt sich nicht öffnen, bitte generiere diese erneut um die Erstellung der Karte zu ermöglichen, Kontrolliere bitte zusätzlich ob die Visualisierung unter Berücksichtigung kartographischer Qualitätsansprüche akzeptabel ist, und nenne benötigte Überarbeitungsschritte falls notwendig.]

**Vollständige Antwort der KI:**

[Neu erstelltes und geprüftes Projekt
Projekt als ZIP herunterladen

Neu erstellt · 350 KB · 9 Dateien · ZIP-Integrität erfolgreich geprüft



Einzeldateien, falls der ZIP-Download erneut Probleme macht:
Jupyter-Notebook (.ipynb)

Installationsanleitung (README)

Kartographischer Qualitätsbericht

Python-Abhängigkeiten



Ergebnis der Qualitätskontrolle
Die überarbeitete Darstellung ist methodisch grundsätzlich akzeptabel. Die technische Erstellung wurde erfolgreich getestet, die endgültige historische Karte konnte aber mangels heruntergeladener Originalgeometrien noch nicht vollständig abgenommen werden.
Kriterium	Bewertung
Bevölkerungsberechnungen und Kantonszuordnung	Erfolgreich geprüft
GIS-Verarbeitung und Exporte	Erfolgreich getestet
Kartographische Darstellung absoluter Werte	Verbessert
Farben, Legende, Typografie	Im Testbild kontrolliert und angepasst
Historische Grenztreue	Noch mit amtlichen Geometrien zu prüfen

Die wichtigste kartographische Änderung: Statt zwei Choroplethenkarten zeigt die neue Version die prozentuale Bevölkerungsveränderung als Karte und die absolute Veränderung als Balkendiagramm. Damit werden absolute Einwohnerzahlen nicht durch unterschiedlich grosse Kantonsflächen visuell verzerrt.

Zusätzlich wurden Klassengrenzen, sequentielle Farbgebung, Nordrichtung, Massstabsleiste und Quellenhinweise überarbeitet. Eine festgestellte Überschneidung von Legende und Quellenangabe wurde korrigiert.
Noch notwendige Schritte
1. ZIP vollständig entpacken und den Projektordner in Visual Studio Code öffnen.
2. Python-Abhängigkeiten anhand der README installieren und den Jupyter-Kernel auswählen.
3. Das Notebook ausführen. Falls der automatische Geodatendownload scheitert, die historischen K4-Kantonsgrenzen vom 01.01.1900 über den amtlichen BFS-Geometriedownload beziehen und im Ordner daten/ ablegen. 
   Applikation der Schweizer Gemeinden+1
4. Die anschliessend erzeugte historische Karte hinsichtlich Kantonsumrissen und kleinflächigen Kantonen, insbesondere Basel-Stadt und Genf, visuell kontrollieren. Gegebenenfalls Detailausschnitte ergänzen.
5. Vor einer wissenschaftlichen Veröffentlichung die vollständige Bibliographie der historischen Tabelle, den schwach lesbaren Wert für Uri 1850 und die konkreten Geodaten-Nutzungsbedingungen klären.
Technischer Prüfstand: Das Notebook wurde vollständig mit synthetischen Testpolygonen ausgeführt. Dabei wurden PNG, SVG, CSV, GeoPackage und Provenienzdatei erfolgreich erzeugt. Die Testpolygone sind nicht Bestandteil des ZIPs und werden nicht als historische Schweizkarte ausgegeben.

Die neue ZIP-Datei ist somit technisch geprüft und enthält die erforderlichen Projektdateien. Für eine wissenschaftlich belastbare endgültige Karte ist weiterhin der authentische BFS-Geodatensatz erforderlich.]

**Änderungen zwischen Erst- und Endfassung:**

- [Änderung 1: Anlass; von wem vorgeschlagen; Wirkung]
- [Änderung 2: Anlass; von wem vorgeschlagen; Wirkung]

**Endgültiger kartographischer Output:** [Dateiname/Pfad, Format]

## Evaluation anhand der theoretischen Qualitätsdimensionen

| Qualitätsdimension | Prüfkriterium | Beobachtung / Ergebnis | Belegdatei |
|---|---|---|---|
| Datenqualität | Zahlen für 1850 und 1900 korrekt und vollständig | [Eintrag] | [Pfad] |
| Datenqualität | Berechnung der Veränderungen korrekt | [Eintrag] | [Pfad] |
| Datenqualität | Historische Kantonszuordnung / Gebietsstände korrekt | [Eintrag] | [Pfad] |
| Gestalterische Qualität | Geeignete Kartenart und Klassifikation | [Eintrag] | [Pfad] |
| Gestalterische Qualität | Farbgestaltung und Lesbarkeit | [Eintrag] | [Pfad] |
| Gestalterische Qualität | Legende, Titel und Beschriftung | [Eintrag] | [Pfad] |
| Wissenschaftlich-technische Qualität | Quellen und Datenherkunft angegeben | [Eintrag] | [Pfad] |
| Wissenschaftlich-technische Qualität | Arbeitsschritte dokumentiert | [Eintrag] | [Pfad] |
| Wissenschaftlich-technische Qualität | Ergebnis unter angegebenen Bedingungen reproduzierbar | [Eintrag / Einschränkung] | [Pfad] |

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

- **Stärken des Vorgehens:** [Beobachtung]
- **Schwächen und Fehlerquellen:** [Beobachtung]
- **Grad der menschlichen Einflussnahme:** [Beobachtung]
- **Vergleich zum Referenzprodukt C:** [Beobachtung]
- **Bedeutung für die übergeordnete Forschungsfrage:** [Beurteilung]
- **Grenzen der Aussagekraft (Einzelversuch, KI-Variabilität):** [Eintrag]
