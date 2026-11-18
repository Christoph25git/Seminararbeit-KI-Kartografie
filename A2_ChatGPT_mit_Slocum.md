# Versuchsprotokoll A2 – Eigenständige Kartenproduktion mit ChatGPT (mit Slocum et al.)

## Allgemeine Informationen

- **Versuchs-ID:** A2
- **Datum und Uhrzeit:** [TT.MM.JJJJ, 20:04, Zeitzone]
- **Bearbeitende Person:** [Christoph Clemens]
- **KI-System:** ChatGPT (OpenAI)
- **Modell (genaue Anzeige):** [GPT-6]
- **Tarif / Arbeitsumgebung:** [ChatGPT Plus]
- **Chattyp / Isolation:** [temporärer Chat]
- **Aktivierte Funktionen:** [keine weiteren Einschränkungen]
- **Phase(n) der Kartenproduktionskette:** Datenextraktion, Datenaufbereitung, Kartenerstellung, Kontrolle
- **Historische Leitfrage:** Welche räumlichen Muster und Unterschiede lassen sich in der Bevölkerungsentwicklung der Schweizer Kantone zwischen 1850 und 1900 erkennen?
- **Historische Quelle:** *Statistisches Jahrbuch der Schweiz* (1901), S. 5
- **Quelldatei / Bildausschnitt:** [<img width="686" height="949" alt="Ausgangsbildausschnitt_KI_Geschichte" src="https://github.com/user-attachments/assets/2137d331-aa8e-4ab2-a99f-1b6ab2c0c1fe" />
]
- **Geodaten (Gebietsstand / Herkunft):** [Gemeindestand, 01.01.1901, (https://www.agvchapp.bfs.admin.ch/de/boundaries?SnapshotDate=01.01.1901&Unit=Cantons)]
- **Weitere Ausgangsdaten:** [Slocum et al.]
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

[
Hier sind die Bevölkerungszahlen aller 25 in der historischen Tabelle aufgeführten Kantone für 1850 und 1900. Die Kantonsbezeichnungen entsprechen der Quelle; die Tausendertrennzeichen wurden für das CSV-Format entfernt.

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
Quellenprüfung: Die Summen der extrahierten Kantonswerte stimmen exakt mit den in der historischen Tabelle angegebenen Schweizer Gesamtbevölkerungen überein:

1850: 2.392.740 Einwohner

1900: 3.315.443 Einwohner

Der Eintrag für Uri (1850) ist im Scan etwas unscharf. Die Lesung 14.505 wird durch die abgedruckte Gesamtsumme bestätigt. Weitere unsichere oder unleserliche Werte habe ich nicht festgestellt.

Die Zeile «Schweiz – Suisse» wurde weggelassen, da sie keinen einzelnen Kanton bezeichnet.

]

**Datei der Erstextraktion:** [Output 1]

**Prompt 2 – Eigenkontrolle (Wortlaut unverändert dokumentieren)**

> Überprüfe deinen zuvor erstellten Datensatz erneut anhand der historischen Originaltabelle. Achte insbesondere auf die korrekte Zuordnung der Bevölkerungszahlen zu den Kantonen und den beiden Untersuchungsjahren. Dokumentiere alle vorgenommenen Änderungen.

**Vollständige Antwort der KI:**

[Ergebnis der erneuten Quellenprüfung
Ich habe den bisherigen CSV-Datensatz Zeile für Zeile mit der historischen Originaltabelle «Die Bevölkerung der Schweiz» (Volkszählung vom 1. Dezember 1900) verglichen.

Ergebnis: Es sind keine Korrekturen an den Bevölkerungszahlen oder ihrer Zuordnung erforderlich.
Prüfkriterium	Ergebnis
Überprüfte Kantonseinträge	25 von 25
Bevölkerungswerte geprüft	50 von 50
Fehlerhafte Jahreszuordnungen	0
Fehlerhafte Kantonszuordnungen	0
Abweichende Zahlenwerte	0
Notwendige Datenkorrekturen	0

Kontrolle der Gesamtsummen
Jahr	Summe im CSV	Originaltabelle	Ergebnis
1850	2.392.740	2.392.740	Übereinstimmung
1900	3.315.443	3.315.443	Übereinstimmung

Die Zuordnung der Jahreszahlen wurde anhand der Spaltenüberschriften geprüft: 1900 steht in der ersten Zahlenspalte, 1850 in der letzten. Im CSV ist die Reihenfolge bewusst umgekehrt, entsprechend den angeforderten Spalten Bevölkerung_1850 und Bevölkerung_1900.
Dokumentation der Änderungen
Es wurden keine Datenänderungen vorgenommen. Die erneut geprüfte CSV-Datei ist bytegenau identisch mit der ursprünglichen Version.

Eine Stelle habe ich besonders kontrolliert: Uri 1850 = 14.505. Trotz leicht unscharfer Darstellung ist dieser Wert im vergrösserten Original erkennbar und mit der Gesamtsumme vereinbar. Er bleibt unverändert.

Die Gesamtzeile «Schweiz – Suisse» bleibt wie bisher ausgeschlossen, da sie keinen Kanton darstellt.
Dateien
Geprüften CSV-Datensatz herunterladen

25 Kantone, 50 Bevölkerungswerte, unverändert



Prüfprotokoll herunterladen

Prüfumfang, Gesamtsummen und Änderungsdokumentation



Fazit: Der ursprüngliche Datensatz kann nach der erneuten Sichtprüfung unverändert weiterverwendet werden.]

**Datei nach Eigenkontrolle:** [Output 2]

### Eigene Überprüfung der Datenextraktion

- **Anzahl erwarteter Kantonszeilen:** [n25]
- **Korrekt extrahierte Einzelwerte:** [50/50]
- **Fehlerhafte Einzelwerte:** [NA]
- **Fehlende / unsichere Werte:** [NA]
- **Von der KI selbst korrigierte Fehler:** [NA]
- **Neu entstandene Fehler bei der Kontrolle:** [NA]
- **Eigene manuelle Korrekturen:** [NA]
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

**Prompt zur Kartenerstellung (gleicher Wortlaut wie A1 + Promptergänzung zur Berücksichtigung der Literatur):**

> Erstelle auf Grundlage der zuvor extrahierten Bevölkerungszahlen eine Karte, die die räumlichen Muster und Unterschiede in der Bevölkerungsentwicklung der Schweizer Kantone zwischen 1850 und 1900 sichtbar macht. Entscheide möglichst eigenständig über den geeigneten kartographischen Aufbau. Dokumentiere die verwendeten Datenquellen, Arbeitsschritte und gegebenenfalls den erstellten Code. Weise auf Unsicherheiten hin. Berücksichtige bei der Erstellung der Karte die zusätzlich bereitgestellte kartographische Fachliteratur. Triff deine Gestaltungsentscheidungen unter Einbezug der darin beschriebenen Prinzipien und dokumentiere, welche davon du angewendet hast.

**Antwort der KI und entstandene Dateien:** [Bevölkerungsentwicklung der Schweizer Kantone, 1850–1900
Die Karte zeigt das relative und absolute Bevölkerungswachstum aller 25 historischen Schweizer Kantone. Sie verbindet eine geografische Kreissymbolkarte mit einer nach Wachstum sortierten Vergleichsgrafik.



 Karte als PDF
Vektorbasiert, druckgeeignet
 Karte als PNG
Hochauflösend
 Karte als SVG
Weiterbearbeitbar

Die Karte macht besonders das starke relative Wachstum von Basel-Stadt (+277,9 %), Genf (+106,7 %) und Neuenburg (+78,5 %) sichtbar. Zürich verzeichnet mit 180.338 Personen den grössten absoluten Zuwachs. Für die gesamte Schweiz ergibt sich eine Zunahme um 922.703 Personen beziehungsweise 38,6 %.

Wichtige Einschränkung: Es handelt sich um eine Kreissymbolkarte, nicht um eine flächenhafte Choroplethenkarte mit historischen Kantonsgrenzen. Die Kreise liegen näherungsweise bei den Kantonshauptorten und repräsentieren jeweils den ganzen Kanton. Dadurch bleiben die räumlichen Grundmuster erkennbar, die exakten historischen Kantonsflächen werden jedoch nicht vorgetäuscht.
Kartografische Methodik und Fachliteratur
Die Gestaltung orientiert sich an Thematic Cartography and Geovisualization von Slocum, McMaster, Kessler und Howard (4. Auflage, 2023). Insbesondere habe ich folgende Grundsätze angewendet:
Prinzip aus der Fachliteratur	Umsetzung
Standardisierung, Kap. 15, S. 267–269	Prozentuales Wachstum statt absoluter Einwohnerzahlen als Farbvariable
Sequenzielle Farbskalen, Kap. 15, S. 270–275	Fünf geordnete Farbstufen von hell bis dunkel
Proportionale Symbole, Kap. 18, S. 332–333	Kreisflächen proportional zur absoluten Bevölkerungszunahme
Visuelle Hierarchie, Kap. 13, S. 234–235	Thematische Informationen stehen vor dem zurückhaltend gestalteten geografischen Hintergrund
Unsicherheit, Kap. 27, S. 509–525	Grenzen der historischen und räumlichen Genauigkeit werden ausdrücklich dokumentiert

Die prozentuale Veränderung wurde für jeden Kanton nach derselben Formel berechnet:
\[
\frac{P_{1900}-P_{1850}}{P_{1850}}\times100
\]

Die verwendeten Klassen, ihre Häufigkeiten und die Grössenskalierung sind vollständig dokumentiert.
Dokumentation und Reproduzierbarkeit
Gesamtes Kartenprojekt herunterladen (ZIP)

9 Dateien: Karten, Daten, Quellenbeschreibung, Methodik und Python-Code



Methodik, Fachliteratur und Unsicherheiten (Markdown)
Ausführlicher Bericht mit konkreten Literaturbezügen und Arbeitsschritten

Python-Code zur Kartenerstellung
Reproduziert PDF, PNG, SVG und die berechneten Daten

Erweiterter Bevölkerungsdatensatz (CSV)
Originalwerte 1850/1900, absoluter Zuwachs, Prozentveränderung und Farbklasse


Für eine künftige historisch exakte Flächenkartierung stellt das Bundesamt für Statistik historisierte Verwaltungsgrenzen seit 1850 bereit. Diese wurden als geeignete alternative Geodatenquelle identifiziert, aber nicht für die vorliegende Karte verwendet. 
Portal Statistik Schweiz+1


Die berechneten Kantonswerte und die nationalen Gesamtsummen wurden nochmals geprüft. Das ZIP-Archiv ist vollständig und enthält auch die geografische Ausgangsdatei, sodass sich die Karte ohne erneuten Datenabruf reproduzieren lässt.]

### Beobachtungen zur Wirkung der Fachliteratur

- **Von der KI ausdrücklich genannte Prinzipien aus Slocum et al.:** [Liste, möglichst mit Seitenbezug]
- **Sichtbar umgesetzte Gestaltungsprinzipien:** [Liste]
- **Genannte, aber nicht umgesetzte Prinzipien:** [Liste]
- **Unterschiede zu A1 bei gleicher Aufgabenstellung:** [Liste]
- **Alternative Erklärung für Unterschiede (Variabilität der KI):** [Eintrag]

## Schritt 3 – Kontrolle und Überarbeitung

**Überarbeitung / Prompt 3 (exakten Wortlaut einfügen):**

[Im folgenden file befindet sich eine geoJSON Datei, welche die Kantonsgrenzen der Schweiz beinhaltet. Stand dieser ist der 01.01.1901. Generiere die Karte unter Berücksichtigung dieser erneut]

**Vollständige Antwort der KI:**

[Aktualisierte Karte: Schweizer Bevölkerungsentwicklung 1850–1900
Die Karte wurde mit den neu bereitgestellten historischen Kantonsgrenzen vom 1. Januar 1901 erstellt. Im Unterschied zur vorherigen Version werden die prozentualen Bevölkerungsveränderungen nun direkt durch die Einfärbung der tatsächlichen Kantonsflächen dargestellt.



Karte als PDF
PNG
SVG

Die Karte zeigt fünf Wachstumsstufen. Dunklere Flächen bedeuten stärkere prozentuale Zunahmen. Zwei Ranglisten ergänzen die räumliche Darstellung um relative und absolute Bevölkerungszuwächse.

Wichtig: Die GeoJSON-Datei enthält genau 25 Kantone, passend zur historischen Volkszählungstabelle. Der heutige Kanton Jura erscheint deshalb weiterhin als Bestandteil des Kantons Bern. Alle 25 Bevölkerungsdatensätze konnten eindeutig zugeordnet werden.
Projektdaten und Dokumentation
Gesamtes Kartenprojekt herunterladen (ZIP)

9 Dateien, inklusive Karten, historischer Geometrien, Bevölkerungsdaten, Python-Code und Methodik



Angereicherte Kantonsgrenzen (GeoJSON)
Alle 25 Kantonsflächen mit Bevölkerungszahlen und Wachstumswerten

Ausgewerteter Datensatz (CSV)


Methodik, Quellen und Unsicherheiten


Python-Code zur Reproduktion



Was sich geändert hat
Die neue Version verwendet eine Choroplethenkarte mit historischen Kantonsflächen, statt Kreise an den Kantonshauptorten. Die Klassierung und sämtliche 50 ursprünglichen Bevölkerungswerte bleiben unverändert. Die Gestaltung folgt weiterhin den Prinzipien von Slocum et al., insbesondere der Standardisierung von Choroplethendaten, einer sequenziellen Farbskala und einer klaren visuellen Hierarchie.

Eine verbleibende Unsicherheit betrifft die zeitliche Vergleichbarkeit: Die Kantonsgrenzen haben den Stand 1. Januar 1901, während die jüngste Volkszählung am 1. Dezember 1900 stattfand. Ausserdem wird keine Bevölkerungsverteilung innerhalb der Kantone rekonstruiert. Diese Grenzen der Aussagekraft sind in der Methodik dokumentiert.]

**Kontrolle / Prompt 4 (exakten Wortlaut einfügen):**

[Kontrolliere nun den gesamten Prozess erneut auf Fehler und vergewissere dich, dass deine kartografischen Elemente bewusst gewählt worden sind]

**Vollständige Antwort der KI:**

[Ergebnis der erneuten Qualitätskontrolle
Die historische Bevölkerungsstatistik und ihre Zuordnung zu den Kantonen sind korrekt. Ich habe keinen Fehler in den 50 Bevölkerungswerten, den Wachstumsberechnungen oder der Kantonszuordnung gefunden.

Allerdings gibt es einige kartografische Punkte, die in der bisherigen Version deutlicher erklärt beziehungsweise verbessert werden sollten. Insbesondere betrifft dies die Klassengrenzen, die Darstellung von Basel-Stadt als statistischem Ausreisser, die Bedeutung nicht eingefärbter Flächen und die Vergleichbarkeit der historischen Daten.
1. Datenprüfung
Prüfgegenstand	Ergebnis
25 historische Kantone	Vollständig
50 Bevölkerungszahlen	Mit Originaltabelle abgeglichen
Jahreszuordnung 1850/1900	Korrekt
Zuordnung zu GeoJSON-Kürzeln	25 eindeutige Übereinstimmungen
Geometrische Gültigkeit	Alle 25 Geometrien gültig
Überlappende Kantonsflächen	Keine festgestellt
Absolutes und relatives Wachstum	Unabhängig nachgerechnet
Farbklassenzuordnung	Alle 25 korrekt

Die nationalen Kontrollsummen bleiben unverändert:
1850
2’392’740


1900
3’315’443


Zuwachs
+38,6 %



Die korrekte Zuordnung der 1901er Kantonsflächen ist somit technisch bestätigt. Die historische Genauigkeit und Herkunft der Grenzdigitalisierung kann hingegen nicht allein aus den GeoJSON-Geometrien nachgewiesen werden.
2. Prüfung der kartografischen Gestaltung
Die wichtigsten Gestaltungsentscheidungen sind fachlich begründet und entsprechen den einschlägigen Grundsätzen aus Thematic Cartography and Geovisualization von Slocum et al.
Kartografisches Element	Bewertung und Begründung
Choroplethenkarte	Geeignet, da relative Veränderungen pro Kanton dargestellt werden. Kapitel 15.
Fünf Farbklassen	Verständliche gerundete Grenzen; die Einteilung ist bewusst gewählt, aber nicht statistisch optimiert. Kapitel 5.
Sequenzielle Blaugrün-Skala	Sinnvoll, da sämtliche Kantone gewachsen sind. Die Helligkeit nimmt mit dem Wachstum ab. Kapitel 10 und 15.
Kantonskürzel und Verbindungslinien	Erhalten die Lesbarkeit kleiner Kantone ohne Vergrösserung ihrer Flächen. Kapitel 12–13.
Absolute Zuwächse in Balkenform	Verhindert die unzulässige Darstellung von absoluten Einwohnerzahlen als Flächenfarben. Kapitel 15.
Massstab und Nordpfeil	Im Schweizer Koordinatensystem EPSG:2056 korrekt angelegt und visuell zurückhaltend. Kapitel 11.
Quellen- und Datumsangaben	Präzisiert, um die historischen Unterschiede der beiden Erhebungen offenzulegen. Kapitel 11 und 27.

Besonders wichtig ist die letzte Farbklasse: Basel-Stadt (+277,9 %) und Genf (+106,7 %) erscheinen in derselben Klasse, obwohl ihre Wachstumsraten erheblich voneinander abweichen. Das ist kein Zuordnungsfehler, sondern ein Informationsverlust durch die Klassierung. Die ergänzende Rangliste macht den Unterschied sichtbar.
3. Überarbeitete Karte
Ich habe die Legende, die Erläuterungen zu nicht eingefärbten Flächen und die Balkenskalen präzisiert. Ausserdem sind die Klassenhäufigkeiten ergänzt und die Schrift im SVG technisch besser bearbeitbar.



Vollständiges qualitätsgeprüftes Kartenprojekt (ZIP)

14 Dateien, einschliesslich Ausgangsdaten, Karte, Reproduktionscode und unabhängiger Prüftests



Ausführlicher Prüfbericht (Markdown)
Alle Prüfungen, Begründungen, Änderungen und Unsicherheiten

Überarbeitete Karte als PDF
Einseitige, druckfähige Vektorkarte

Prüfcode (Python)
Reproduzierbare unabhängige Daten- und Geometrieprüfungen


4. Verbleibende Unsicherheiten
Die wesentlichen Einschränkungen sind historischer und methodischer Natur. Die Erhebung von 1850 fand vom 18. bis 23. März statt, jene von 1900 am 1. Dezember. Ausserdem ist der Grenzstand 1. Januar 1901 durch die bereitgestellte Datei bezeichnet, aber nicht unabhängig historisch validiert. Eine Rückrechnung auf mögliche andere Kantonsgrenzen von 1850 wurde nicht vorgenommen.

Gesamturteil: Die Karte ist nach der erneuten Prüfung technisch konsistent, die Bevölkerungswerte sind korrekt übertragen und die kartografischen Entscheidungen sind begründet und dokumentiert. Für eine wissenschaftliche Veröffentlichung empfehle ich zusätzlich eine unabhängige Überprüfung der Provenienz und historischen Genauigkeit der GeoJSON-Grenzen.]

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
