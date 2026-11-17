# Versuchsprotokoll A2 – Eigenständige Kartenproduktion mit ChatGPT (mit Slocum et al.)

## Allgemeine Informationen

- **Versuchs-ID:** A2
- **Datum und Uhrzeit:** [TT.MM.JJJJ, 20:04, Zeitzone]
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

Untersuchung, ob sich die kartographische Qualität der möglichst eigenständigen Kartenproduktion durch zusätzlich bereitgestellte Fachliteratur verändert. A2 wird mit A1 verglichen; alle Ausgangsbedingungen ausser der Zusatzliteratur sollen möglichst gleich bleiben.

## Ausgangsbedingungen und Vergleichbarkeit

- Gleiche historische Leitfrage und historische Datengrundlage wie in den anderen Versuchen: [ja/nein; Abweichungen]
- Gleicher Ausgangs-Prompt wie in A1/A2 (soweit anwendbar): [ja/nein; Abweichungen]
- Zusätzliche Literatur bereitgestellt: Ja: Slocum et al., *Thematic Cartography and Geovisualization* (2022).
- Frühere Unterhaltung oder gespeicherte Erinnerung als Kontext verfügbar: [nein/ja/unklar]
- Manuelle Eingriffe vor der ersten Ausgabe: [keine / genau beschreiben]
- Besonderheiten / Abweichungen vom Plan: [Eintrag]

## Zusätzliche Fachliteratur – nur in A2

- **Vollständiger Titel / Ausgabe:** *Thematic Cartography and Geovisualization*, 4. Auflage, Slocum et al., 2022
- **Bereitgestelltes Material:** [gesamtes PDF / ausgewählte Kapitel oder Seiten – präzise dokumentieren]
- **Dateiname / Umfang:** [Datei, Seitenumfang]
- **Zeitpunkt der Bereitstellung:** [vor dem ersten fachlichen Prompt / anderer Zeitpunkt]
- **Instruktion zur Nutzung der Literatur (exakter Wortlaut):**

> Berücksichtige bei der Erstellung der Karte die zusätzlich bereitgestellte kartographische Fachliteratur. Triff deine Gestaltungsentscheidungen unter Einbezug der darin beschriebenen Prinzipien und dokumentiere, welche davon du angewendet hast.

**Hinweis zur Vergleichbarkeit:** Der folgende Extraktionsprompt sowie der Kartenerstellungsauftrag entsprechen A1. Die zusätzlichen Informationen und die Instruktion zur Literaturverwendung bilden den geplanten Unterschied zwischen A1 und A2.

## Schritt 1 – Datenextraktion

**Input:** Bildausschnitt der Tabelle «Wohnbevölkerung, 1850–1900» aus dem Jahrbuch 1901, S. 5.

**Prompt 1 – Erstextraktion (Wortlaut unverändert dokumentieren)**

> Extrahiere aus der angehängten historischen Tabelle die Wohnbevölkerung aller Schweizer Kantone für die Jahre 1850 und 1900. Gib die Daten als CSV-Tabelle mit den Spalten `Kanton`, `Bevölkerung_1850` und `Bevölkerung_1900` aus. Übernimm die Zahlen exakt aus der Quelle. Kennzeichne unleserliche oder unsichere Werte und erfinde keine fehlenden Angaben.

**Vollständige, unveränderte Antwort der KI:**

[Die Wohnbevölkerungszahlen aller 25 Kantone wurden aus der historischen Tabelle übernommen. Die Kantonsbezeichnungen entsprechen der Quelle.

CSV-Datei herunterladen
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


Hinweise zur Transkription:
- Die Tausendertrennzeichen wurden entfernt, damit die Zahlen als numerische CSV-Werte verarbeitet werden können.
- Es mussten keine Werte als unleserlich oder unsicher gekennzeichnet werden.
- Die Summen der transkribierten Kantonswerte stimmen exakt mit den Gesamtsummen der historischen Tabelle überein:
Jahr	Summe der Kantone	Originalquelle
1850	2.392.740	2.392.740
1900	3.315.443	3.315.443

Die CSV-Datei enthält ausschließlich die angeforderten drei Spalten und die 25 Kantonszeilen, ohne zusätzliche Summenzeile.]

**Datei der Erstextraktion:** [Pfad/Dateiname]

**Prompt 2 – Eigenkontrolle (Wortlaut unverändert dokumentieren)**

> Überprüfe deinen zuvor erstellten Datensatz erneut anhand der historischen Originaltabelle. Achte insbesondere auf die korrekte Zuordnung der Bevölkerungszahlen zu den Kantonen und den beiden Untersuchungsjahren. Dokumentiere alle vorgenommenen Änderungen.

**Vollständige Antwort der KI:**

[Worked for 59s
Ich habe den bisherigen CSV-Datensatz erneut Zeile für Zeile mit der historischen Originaltabelle abgeglichen. Dabei wurden alle 25 Kantone sowie die Bevölkerungszahlen der Jahre 1850 und 1900 überprüft.

1. Ergebnis der Überprüfung
Geprüfte Kantone

25 / 25
Geprüfte Einzelwerte

50 / 50
Festgestellte Fehler

0
Ergebnis: Es waren keine Korrekturen erforderlich. Alle Bevölkerungszahlen stimmen mit den jeweiligen Kantonszeilen und Jahresspalten der Quelle überein.

2. Kontrolle der Gesamtsummen
Jahr

Summe im CSV

Originaltabelle

Ergebnis

1850

2.392.740

2.392.740


1900

3.315.443

3.315.443


Die historische Tabelle ordnet 1900 der zweiten Spalte und 1850 der letzten Spalte zu. Diese Zuordnung wurde im CSV korrekt umgesetzt.

3. Änderungsprotokoll
Prüfbereich

Befund

Änderung

Kantonszuordnung

Alle 25 Zuordnungen korrekt

Keine

Bevölkerung 1850

Alle 25 Werte korrekt

Keine

Bevölkerung 1900

Alle 25 Werte korrekt

Keine

Spaltenreihenfolge

Entspricht der CSV-Vorgabe

Keine

Kantonsbezeichnungen

Entsprechen der Quelle

Keine

Unleserliche Werte

Keine festgestellt

Keine

4. Validierter Datensatz
Überprüfte CSV-Datei herunterladen

25 Kantone · 50 Bevölkerungswerte · UTF-8

Fazit: Der ursprüngliche Datensatz kann unverändert weiterverwendet werden. Sowohl die Einzelwerte als auch deren Zuordnung zu den Kantonen und Untersuchungsjahren stimmen mit der vorliegenden historischen Originaltabelle überein.]

**Datei nach Eigenkontrolle:** [Pfad/Dateiname]

### Eigene Überprüfung der Datenextraktion

- **Anzahl erwarteter Kantonszeilen:** [nach historischer Quelle bestimmen]
- **Korrekt extrahierte Einzelwerte:** [Anzahl / Gesamtzahl]
- **Fehlerhafte Einzelwerte:** [Anzahl, genaue Stellen]
- **Fehlende / unsichere Werte:** [Anzahl, genaue Stellen]
- **Von der KI selbst korrigierte Fehler:** [Liste]
- **Neu entstandene Fehler bei der Kontrolle:** [Liste]
- **Eigene manuelle Korrekturen:** [Liste oder «keine»]
- **Abgleich mit manuell überprüftem Referenzdatensatz:** [Pfad und Ergebnis]
- **Besonderheiten historischer Kantonsbezeichnungen und Gebietsstände:** [Befund]

## Schritt 2 – Datenaufbereitung und kartographische Umsetzung

- **Verwendeter Datensatz für die Karte:** [unveränderter KI-Datensatz / selbst geprüfter Referenzdatensatz; begründen]
- **Berechnung der Bevölkerungsentwicklung:** [absolute / prozentuale Veränderung; Formel und Code/Schritte]
- **Verwendung historischer Kantonsgrenzen:** [Gebietsstand, Quelle, Umgang mit Jura etc.]
- **Gewählte Kartenart:** [z. B. Choroplethenkarte]
- **Kartographische Entscheidungen:** [Klassenbildung, Farbskala, Beschriftung, Legende, Quellenangabe]
- **Zwischenergebnisse:** [Dateipfade]
- **Fehler / Probleme und Umgang damit:** [chronologisch dokumentieren]

**Prompt zur Kartenerstellung (gleicher Wortlaut wie A1):**

> Erstelle auf Grundlage der zuvor extrahierten Bevölkerungszahlen eine Karte, die die räumlichen Muster und Unterschiede in der Bevölkerungsentwicklung der Schweizer Kantone zwischen 1850 und 1900 sichtbar macht. Entscheide möglichst eigenständig über den geeigneten kartographischen Aufbau. Dokumentiere die verwendeten Datenquellen, Arbeitsschritte und gegebenenfalls den erstellten Code. Weise auf Unsicherheiten hin.

**Antwort der KI und entstandene Dateien:** [Die Karte zur Bevölkerungsentwicklung der Schweizer Kantone zwischen 1850 und 1900 ist erstellt. Sie zeigt sowohl das relative Wachstum in Prozent als auch die absoluten Bevölkerungszuwächse.



Karte als PDF herunterladen

Druckfähige Vektorgrafik

Interaktive Karte öffnen

HTML mit Detailwerten je Kanton

Gesamtes Projekt herunterladen

Karten, Daten, Code und Dokumentation


Kartographischer Aufbau
Ich habe eine kombinierte Symbolkarte gewählt: Die Farbe der Kreise zeigt die prozentuale Bevölkerungsentwicklung, während ihre Fläche proportional zum absoluten Zuwachs ist. Damit werden die beiden unterschiedlichen Aspekte des Wachstums vergleichbar.

Die Symbole liegen näherungsweise an den Kantonshauptorten. Es handelt sich nicht um eine Choroplethenkarte mit historischen Kantonsgrenzen. Diese Entscheidung vermeidet insbesondere, die heutigen Grenzen des erst 1979 entstandenen Kantons Jura fälschlich auf die Daten von 1900 zu übertragen. 
hls-dhs-dss.ch

Zentrale Ergebnisse
Gesamtschweizerisches Wachstum
+38,6 %

Zusätzliche Einwohner
922.703


Besonders auffällig sind Basel-Stadt mit dem höchsten relativen Wachstum (+277,9 %) und Zürich mit dem größten absoluten Zuwachs (+180.338 Personen). Aargau verzeichnete dagegen lediglich +3,3 %.
Dokumentation und Reproduzierbarkeit
Die Verarbeitungsschritte, Quellen, Berechnungsformeln, Klassengrenzen und Unsicherheiten sind vollständig dokumentiert:

Methodik und Quellen (Markdown) · Python-Quellcode · Erweiterte CSV-Daten · SVG-Vektorkarte

Die wesentlichen Quellen sind die historische Originaltabelle aus dem Gespräch, das beigefügte Lehrbuch Thematic Cartography and Geovisualization für die kartographische Methodik und Natural Earth für den generalisierten Landesumriss. 
naturalearthdata.com


Wichtige Einschränkung: Die Karte zeigt kantonale Gesamtwerte an geografischen Referenzpunkten, nicht die Verteilung der Bevölkerung innerhalb der Kantone. Die verwendeten Lagepunkte sind näherungsweise, und der Landesumriss entspricht keiner historischen Grenzrekonstruktion. Die Datenwerte wurden aus dem zuvor erstellten CSV unverändert übernommen; eine abweichende spätere Angabe für Schwyz ist in der Methodik dokumentiert]

### Beobachtungen zur Wirkung der Fachliteratur

- **Von der KI ausdrücklich genannte Prinzipien aus Slocum et al.:** [Liste, möglichst mit Seitenbezug]
- **Sichtbar umgesetzte Gestaltungsprinzipien:** [Liste]
- **Genannte, aber nicht umgesetzte Prinzipien:** [Liste]
- **Unterschiede zu A1 bei gleicher Aufgabenstellung:** [Liste]
- **Alternative Erklärung für Unterschiede (Variabilität der KI):** [Eintrag]

## Schritt 3 – Kontrolle und Überarbeitung

**KÜberarbeitung / Prompt 3 (exakten Wortlaut einfügen):**

[Im folgenden file befindet sich eine geoJSON Datei, welche die Kantonsgrenzen der Schweiz beinhaltet. Stand dieser ist der 01.01.1901. Generiere die Karte unter Berücksichtigung dieser erneut]

**Vollständige Antwort der KI:**

[Hier ist leider der Chat gecrashed nach Speicherung der neuen Outputs. Diese befinden sich im Ordner von A2 unter Output 4]

**Kontrolle / Prompt 4 (exakten Wortlaut einfügen):**

[Der Chat mit ChatGPT crashte vor Durchführung der Kontrolle. Da es sich um einen temporären Chat handelte ist dieser leider nicht mehr verfügbar.]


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
