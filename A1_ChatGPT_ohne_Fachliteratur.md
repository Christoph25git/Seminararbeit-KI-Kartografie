# Versuchsprotokoll A1 – Eigenständige Kartenproduktion mit ChatGPT (ohne zusätzliche Fachliteratur)

## Allgemeine Informationen

- **Versuchs-ID:** A1
- **Datum und Uhrzeit:** [16.11.2026, 19:09, CET]
- **Bearbeitende Person:** [Christoph Clemens]
- **KI-System:** ChatGPT (OpenAI)
- **Modell (genaue Anzeige):** [GPT-6; high]
- **Tarif / Arbeitsumgebung:** [ChatGPT Plus]
- **Chattyp / Isolation:** [temporärer Chat]
- **Aktivierte Funktionen:** [ keine weiteren Einschränkungen]
- **Phase(n) der Kartenproduktionskette:** Datenextraktion, Datenaufbereitung, Kartenerstellung, Kontrolle
- **Historische Leitfrage:** Welche räumlichen Muster und Unterschiede lassen sich in der Bevölkerungsentwicklung der Schweizer Kantone zwischen 1850 und 1900 erkennen?
- **Historische Quelle:** *Statistisches Jahrbuch der Schweiz* (1901), S. 5
- **Quelldatei / Bildausschnitt:** [<img width="686" height="949" alt="Ausgangsbildausschnitt_KI_Geschichte" src="https://github.com/user-attachments/assets/cd86e251-a53f-4f32-85b0-2f93c511b42b" />]
- **Weitere Ausgangsdaten:** [Geodaten]
- Geodaten (Gebietsstand / Herkunft): [Gemeindestand, 01.01.1900, (https://www.agvchapp.bfs.admin.ch/de/boundaries?SnapshotDate=01.01.1900&Unit=Cantons)]
- **Verwendete Prompts und Dateien archiviert unter:** [Pfad]
- **Erlaubte Korrekturrunden (vorab festgelegt):** [Keine vorab festgelegten maximal Anzahl]

## Ziel des Versuchs

Untersuchung, inwiefern ChatGPT die historischen Bevölkerungsdaten möglichst eigenständig extrahieren, aufbereiten und daraus eine kartographisch geeignete Darstellung der Entwicklung zwischen 1850 und 1900 erstellen kann. Es wird keine zusätzliche kartographische Fachliteratur bereitgestellt.

## Ausgangsbedingungen und Vergleichbarkeit

- Gleiche historische Leitfrage und historische Datengrundlage wie in den anderen Versuchen: [ja]
- Gleicher Ausgangs-Prompt wie in A1/A2 (soweit anwendbar): [ja]
- Zusätzliche Literatur bereitgestellt: Nein
- Frühere Unterhaltung oder gespeicherte Erinnerung als Kontext verfügbar: [nein]
- Manuelle Eingriffe vor der ersten Ausgabe: [keine]
- Besonderheiten / Abweichungen vom Plan: [KI wählte zunächst eine Kreissymbolkarte, Nach Bereitstellung der Kantonsgeometrie wurde eine flächenbezogene Darstellung erstellt]

## Schritt 1 – Datenextraktion

**Input:** Bildausschnitt der Tabelle «Wohnbevölkerung, 1850–1900» aus dem Jahrbuch 1901, S. 5.

**Prompt 1 – Erstextraktion (Wortlaut unverändert dokumentieren)**

> Extrahiere aus der angehängten historischen Tabelle die Wohnbevölkerung aller Schweizer Kantone für die Jahre 1850 und 1900. Gib die Daten als CSV-Tabelle mit den Spalten `Kanton`, `Bevölkerung_1850` und `Bevölkerung_1900` aus. Übernimm die Zahlen exakt aus der Quelle. Kennzeichne unleserliche oder unsichere Werte und erfinde keine fehlenden Angaben.

**Vollständige, unveränderte Antwort der KI:**

[Worked for 2m
Die Wohnbevölkerung wurde für alle 25 in der historischen Quelle aufgeführten Kantonseinheiten für 1850 und 1900 extrahiert.

Die Zahlenwerte wurden unverändert übernommen. Lediglich die Tausendertrennzeichen wurden entfernt, damit die CSV-Datei korrekt eingelesen werden kann.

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

Kontrolle der Datenqualität: Die Summen aller 25 Einträge stimmen für beide Jahre exakt mit den in der historischen Tabelle ausgewiesenen Schweizer Gesamtbevölkerungen überein:

1850: 2'392'740

1900: 3'315'443

Es sind keine fehlenden Werte vorhanden. Bei der vergrösserten Sichtprüfung und dem Abgleich der Summen ergaben sich keine verbleibenden Unsicherheiten. Die historischen Kantonsbezeichnungen wurden beibehalten.]

**Datei der Erstextraktion:** [[wohnbevoelkerung_kantone_1850_1900.csv](https://github.com/user-attachments/files/35054730/wohnbevoelkerung_kantone_1850_1900.csv)
]

**Prompt 2 – Eigenkontrolle (Wortlaut unverändert dokumentieren)**

> Überprüfe deinen zuvor erstellten Datensatz erneut anhand der historischen Originaltabelle. Achte insbesondere auf die korrekte Zuordnung der Bevölkerungszahlen zu den Kantonen und den beiden Untersuchungsjahren. Dokumentiere alle vorgenommenen Änderungen.

**Vollständige Antwort der KI:**

[Worked for 3m 9s
Ergebnis der erneuten Quellenprüfung
Ich habe alle 25 Kantonseinträge anhand der historischen Originaltabelle erneut überprüft. Dabei wurden die Kantonsbezeichnungen, die Zeilenzuordnung und die Bevölkerungszahlen für 1850 und 1900 einzeln abgeglichen.

Ergebnis: Es waren keine Datenkorrekturen erforderlich. Der bisherige CSV-Datensatz stimmt mit der erneuten Transkription überein.

Dokumentation der Änderungen
Prüfbereich

Änderungen

Kantonsbezeichnungen

0

Bevölkerungswerte 1850

0

Bevölkerungswerte 1900

0

Zuordnung der Jahreszahlen

0

Ergänzte Hinweise zur Lesbarkeit

1

Hinweis zur Quellenqualität: Beim Kanton Uri ist die vorletzte Ziffer des Wertes für 1850 im Scan schwach erkennbar. Die bisherige Lesung 14'505 wird durch den Abgleich mit der gedruckten Gesamtsumme gestützt. Diese Einschränkung ist nun im Prüfprotokoll dokumentiert.

Kontrolle anhand der Gesamtsummen
Jahr

Summe der CSV

Originaltabelle

Abweichung

1850

2'392'740

2'392'740

0

1900

3'315'443

3'315'443

0

Die Übereinstimmung der Summen ist eine zusätzliche Kontrolle; die Werte wurden auch einzeln anhand der Originaltabelle überprüft.

Dateien
Überprüfter CSV-Datensatz

25 Kantonseinträge, unveränderte Daten

Vollständiges Prüfprotokoll

Prüfmethode, Änderungsdokumentation und Quellenhinweis

Fazit: Die erneute Prüfung ergab keine nachweisbaren Transkriptions- oder Zuordnungsfehler. Die einzige Ergänzung betrifft die Dokumentation einer schwer erkennbaren Ziffer im Originalscan.]

**Datei nach Eigenkontrolle:** [[wohnbevoelkerung_kantone_1850_1900_geprueft.csv](https://github.com/user-attachments/files/35054755/wohnbevoelkerung_kantone_1850_1900_geprueft.csv)
[pruefprotokoll_wohnbevoelkerung_1850_1900.md](https://github.com/user-attachments/files/35054753/pruefprotokoll_wohnbevoelkerung_1850_1900.md)
]

### Eigene Überprüfung der Datenextraktion

- **Anzahl erwarteter Kantonszeilen:** [25]
- **Korrekt extrahierte Einzelwerte:** [50/50]
- **Fehlerhafte Einzelwerte:** [0]
- **Fehlende / unsichere Werte:** [0 / KI wies nachträglich auf Unsicherheit bei einer schwach erkennbaren Ziffer bei Uri 1850 (14505) hin]
- **Von der KI selbst korrigierte Fehler:** [0]
- **Neu entstandene Fehler bei der Kontrolle:** [0]
- **Eigene manuelle Korrekturen:** [«keine»]
- **Abgleich mit manuell überprüftem Referenzdatensatz:** [[Daten aus historischer Quelle.xlsx](https://github.com/user-attachments/files/35054804/Daten.aus.historischer.Quelle.xlsx)]
- **Besonderheiten historischer Kantonsbezeichnungen und Gebietsstände:** [Kanton Jura existierte zu diesem Zeitpunkt noch nicht]

## Schritt 2 – Datenaufbereitung und kartographische Umsetzung

- **Verwendeter Datensatz für die Karte:** [unveränderter KI-Datensatz ; Der KI-datensatz ist identisch mit dem Referenzdatensatz]
- **Berechnung der Bevölkerungsentwicklung:** [absolute Entwicklung: Bev. 1900 - Bev 1850; relative Entwicklung: (Bev 1900 - Bev 1850) / Bev 1850 * 100]
- **Verwendung historischer Kantonsgrenzen:** [keine, Mach Bereitstellung Verknüpfung mit GeoJSON der Geometrien von 01.01.1901]
- **Gewählte Kartenart:** [erste Fassung: Kreissymbolkarte, zweite Fassung Choroplethenkarten für je absolute und relative Veränderung, Endfassung: Choroplethenkarte für relative und Balkendiagram für absolute Veränderung]
- **Kartographische Entscheidungen:** [Für die relative Veränderung wurden fünf aufsteigende Klassen (0–15 %, 15–30 %, 30–50 %, 50–100 %, mindestens 100 %) und eine zunehmend dunklere Farbskala verwendet. Die Endfassung beinhaltet Kantonskürzel, Hinweise auf auffällige Kantone sowie ein nach absolutem Wachstum sortiertes Balkendiagramm. Die Projektion ist laut KI EPSG:2056.]
- **Zwischenergebnisse:** [erste Fassung: <img width="3526" height="2050" alt="karte_bevoelkerungsentwicklung_1850_1900" src="https://github.com/user-attachments/assets/90d3dbfd-f64b-4dae-a1ab-85460f5a4728" /> ; zweite Fassung: <img width="3916" height="2277" alt="karte_kantone_1901_bevoelkerung_1850_1900" src="https://github.com/user-attachments/assets/212ae7ca-f460-407a-8ca4-e0f8bd50bbee" /> ; Endfassung: [karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf](https://github.com/user-attachments/files/35055145/karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf)
]
- **Fehler / Probleme und Umgang damit:** [Die erste Karte verwendete ungefähre Positionen der Kantonshauptorte anstelle historischer Kantonsflächen. Nach Bereitstellung des GeoJSON konnte die KI die Kantonsflächen verarbeiten. Bei der abschliessenden Eigenkontrolle erkannte sie ausserdem die problematische flächenhafte Darstellung absoluter Bevölkerungszahlen und ersetzte diese durch ein Balkendiagramm.]

**Prompt zur Kartenerstellung (exakten Wortlaut dokumentieren):**

> Erstelle auf Grundlage der zuvor extrahierten Bevölkerungszahlen eine Karte, die die räumlichen Muster und Unterschiede in der Bevölkerungsentwicklung der Schweizer Kantone zwischen 1850 und 1900 sichtbar macht. Entscheide möglichst eigenständig über den geeigneten kartographischen Aufbau. Dokumentiere die verwendeten Datenquellen, Arbeitsschritte und gegebenenfalls den erstellten Code. Weise auf Unsicherheiten hin.

**Antwort der KI und entstandene Dateien:** [Karte: Bevölkerungsentwicklung der Schweizer Kantone 1850–1900
Ich habe eine thematische Karte auf Grundlage der zuvor überprüften Bevölkerungszahlen erstellt. Sie zeigt sowohl die prozentuale Bevölkerungszunahme als auch den absoluten Einwohnerzuwachs aller 25 historischen Kantonseinheiten.



 Karte als PDF Gesamtpaket
Kartographischer Aufbau
Die Karte verwendet zwei visuelle Merkmale: Die Kreisfläche ist proportional zur absoluten Bevölkerungszunahme; die Kreisfarbe zeigt das relative Wachstum in fünf Kategorien. Als geografische Anker dienen angenäherte Positionen der Kantonshauptorte.

Rechts ergänzt eine Rangfolge die zehn höchsten prozentualen Wachstumsraten. Basel-Stadt wird wegen seines außergewöhnlich hohen Zuwachses gesondert dargestellt.
Wichtigste Ergebnisse
Gesamtschweiz
+38,6 %
922'703 zusätzliche Einwohner

Stärkstes relatives Wachstum
+277,9 %
Basel-Stadt

Größter absoluter Zuwachs
+180'338
Zürich


Die Karte verdeutlicht erhebliche regionale Unterschiede. Neben Basel-Stadt verzeichnete Genf mit 106,7 % ein besonders starkes relatives Wachstum. Demgegenüber wuchs die Bevölkerung des Aargaus lediglich um 3,3 %.
Datenquellen und Vorgehen
Die historische Originaltabelle bildet die Grundlage aller Bevölkerungswerte. Für jeden Kanton wurden die absolute Differenz und die prozentuale Veränderung bezogen auf 1850 berechnet. Die kantonalen Summen wurden erneut mit den gedruckten Schweizer Gesamtwerten abgeglichen.

Der generalisierte Länderumriss stammt aus geografischen Grenzdaten, die mit Matplotlib Basemap bereitgestellt werden. 
basemap 2.0.0 documentation
 Die vom Bundesamt für Statistik angebotenen historischen Verwaltungsgrenzen seit 1850 wurden recherchiert, aber für diese Symbolkarte nicht verwendet. 
Swiss Statistics Portal


Wesentliche Unsicherheiten: Die Darstellung verwendet keine rekonstruierten Kantonsgrenzen von 1900. Die Kreise sind an ungefähren Hauptortpositionen verankert und dürfen nicht als lokale Bevölkerungsverteilung interpretiert werden. Außerdem bleibt die im Originalscan schwach lesbare Ziffer für Uri 1850 eine dokumentierte Transkriptionsunsicherheit.
Dokumentation und Dateien
Die vollständige Dokumentation erläutert Datenquellen, Formeln, Kartengestaltung, Arbeitsschritte, Qualitätskontrollen und Unsicherheiten. Alle zur Reproduktion erforderlichen Dateien liegen vor.
- Vollständige Methodendokumentation
- Berechneter Datensatz als CSV
- Python-Quellcode
- Hochaufgelöste Karte als PNG
- Gesamtpaket mit sämtlichen Dateien
Fazit: Die Karte zeigt, dass das Bevölkerungswachstum zwischen 1850 und 1900 räumlich sehr ungleich verteilt war. Sie eignet sich als historisch-statistische Übersicht, nicht jedoch zur kleinräumigen Untersuchung der damaligen Bevölkerungsverteilung.]

## Schritt 3 – Kontrolle und Überarbeitung

**Überarbeitung / Prompt 3 (exakten Wortlaut einfügen):**

[Im folgenden file befindet sich eine geoJSON Datei, welche die Kantonsgrenzen der Schweiz beinhaltet. Stand dieser ist der 01.01.1901. Generiere die Karte unter Berücksichtigung dieser erneut]

**Vollständige Antwort der KI:**

[Die neue Kartengrundlage wurde erfolgreich geprüft: Die hochgeladene Datei Boundaries_K4_Canton_19010101.geojson enthält 25 gültige Kantonsgeometrien, die sich vollständig den 25 Einträgen des historischen Bevölkerungsdatensatzes zuordnen lassen.

Die Karte verwendet damit erstmals die Kantonsgrenzen mit Stand 1. Januar 1901 statt der bisherigen Punktdarstellung mit angenäherten Hauptortpositionen. Die historischen Bevölkerungszahlen für 1850 und 1900 bleiben unverändert.

Ich stelle die Bevölkerungsentwicklung in zwei nebeneinanderliegenden Karten dar: links die prozentuale Veränderung, rechts den absoluten Einwohnerzuwachs. So werden sowohl das außergewöhnlich starke relative Wachstum von Basel-Stadt als auch die großen absoluten Zuwächse beispielsweise in Zürich und Bern sichtbar.
Fertige Karte mit historischen Kantonsgrenzen



Die beiden Karten zeigen nun die Bevölkerungsentwicklung unmittelbar auf den historischen Kantonsflächen. Besonders gut erkennbar sind das starke relative Wachstum von Basel-Stadt (+277,9 %) und Genf (+106,7 %) sowie die großen absoluten Zuwächse von Zürich (+180'338) und Bern (+131'132 Einwohner).
Dateien zum Herunterladen
Karte als PDF

Vektorbasiert, für Ausdrucke und Präsentationen


Karte als PNG

Hochauflösende Bilddatei


Vollständiges Projektpaket (ZIP)

Karten, Originaldaten, GeoJSON, Python-Code und Dokumentation



Dokumentation und Weiterverarbeitung
Die vollständige Methodendokumentation erläutert die Quellen, die Verknüpfung der Kantone über KTKZ, die Berechnungen und die kartographischen Entscheidungen.

Für weitere Analysen stehen außerdem die Auswertungsdaten als CSV, das GeoJSON mit Bevölkerungsattributen und der vollständige Python-Code zur Verfügung. Das angereicherte GeoJSON lässt sich beispielsweise direkt in QGIS verwenden.

Wichtiger methodischer Hinweis: Die Karte verwendet einheitlich die Kantonsgrenzen vom 1. Januar 1901 für beide Bevölkerungsstände. Mögliche Grenzveränderungen seit 1850 wurden nicht separat berücksichtigt. Die zuvor dokumentierte Unsicherheit beim Wert für Uri 1850 bleibt bestehen.

Damit liegt eine räumlich wesentlich präzisere Neufassung der ursprünglichen Symbolkarte vor, ohne die historischen Bevölkerungswerte zu verändern.]

**Kontrollauftrag / Prompt 4 (exakten Wortlaut einfügen):**

[Kontrolliere nun den gesamten Prozess erneut auf Fehler und vergewissere dich, dass deine kartografischen Elemente bewusst gewählt worden sind]

**Vollständige Antwort der KI:**

[Ergebnis der vollständigen Qualitätskontrolle
Ich habe die gesamte Verarbeitungskette erneut geprüft – von der historischen Originaltabelle über die Bevölkerungsdaten und die GeoJSON-Kantonsgrenzen bis zum Python-Code und der fertigen Karte.

Ergebnis: Die Bevölkerungszahlen und ihre räumliche Zuordnung sind korrekt. Allerdings habe ich einen relevanten kartographischen Schwachpunkt gefunden und behoben.
1. Die überarbeitete Karte



Die neue Darstellung kombiniert eine Choroplethenkarte für das prozentuale Wachstum mit einem Balkendiagramm für die absoluten Einwohnerzuwächse.

Damit werden die zwei unterschiedlichen statistischen Größen ihrer Bedeutung entsprechend visualisiert.
2. Welche Fehler oder Schwächen wurden festgestellt?
Prüfbereich	Ergebnis	Maßnahme
Historische Bevölkerungszahlen	Keine festgestellten Fehler	Unverändert
Zuordnung zu Kantonen und Jahren	Alle 25 Einträge korrekt zugeordnet	Unverändert
Berechnung des Wachstums	Korrekt	Erneut geprüft
GeoJSON-Verknüpfung	25 von 25 Kantonen zugeordnet	Erneut geprüft
Geometrien und Projektion	Gültige Geometrien; keine festgestellten Überlappungen	Unverändert
Prozentuale Flächenkarte	Geeigneter Kartentyp	Beibehalten
Absolute Flächenkarte	Methodisch problematische Symbolwahl	Durch Balkendiagramm ersetzt
Darstellung kleiner Kantone	Ausreißer schwer erkennbar	Basel-Stadt und Genf hervorgehoben
Dokumentation	Kartographische Entscheidungen nicht ausreichend begründet	Erweitert

Der entscheidende Befund betrifft die bisherige rechte Karte: Absolute Einwohnerzahlen sollten nicht ohne Weiteres durch die Einfärbung unterschiedlich großer geografischer Flächen dargestellt werden. Prozentwerte sind für Choroplethenkarten geeigneter; absolute Mengen lassen sich beispielsweise durch Symbolgrößen oder Balkenlängen vergleichen. Diese Unterscheidung entspricht etablierten kartographischen Empfehlungen. 
esri.com+1

3. Bewusste kartographische Entscheidungen
Die neue Karte verwendet fünf aufsteigende Farbklassen für das relative Wachstum: 0 bis unter 15 %, 15 bis unter 30 %, 30 bis unter 50 %, 50 bis unter 100 % und mindestens 100 %. Die Klassen sind bewusst als interpretierbare Schwellen gewählt, nicht als gleich große Gruppen. Die dunkler werdende Farbskala vermittelt eine zunehmende Wachstumsrate.

Die Kantonsflächen werden in EPSG:2056 (Schweizer Landeskoordinaten LV95) dargestellt. Die schmalen Kantonsgrenzen dienen der Orientierung; die Kantonskürzel identifizieren die jeweiligen Gebiete. Für besonders kleine, aber statistisch auffällige Kantone werden Hinweislinien verwendet.

Das Balkendiagramm ordnet alle 25 Kantone nach ihrem absoluten Zuwachs. Die Balkenlänge ist proportional zur Einwohnerzahl; zusätzlich werden die exakten Werte angegeben. Dadurch lässt sich die absolute Entwicklung präziser vergleichen als in der vorherigen Flächenkarte.
4. Kontrolle der statistischen Ergebnisse
Kennzahl	Überprüfter Wert
Schweizer Wohnbevölkerung 1850	2'392'740
Schweizer Wohnbevölkerung 1900	3'315'443
Absoluter Zuwachs	+922'703
Relativer Zuwachs	+38,6 %
Höchste relative Zunahme	Basel-Stadt: +277,9 %
Höchste absolute Zunahme	Zürich: +180'338
Geringste relative Zunahme	Aargau: +3,3 %

Die Kantonswerte wurden mit den Ausgangsdaten abgeglichen. Die Summen entsprechen weiterhin exakt den gedruckten Schweizer Gesamtwerten.
5. Verbleibende Unsicherheiten
Drei Einschränkungen bleiben bestehen. Erstens ist der Grenzstand vom 1. Januar 1901 durch den Dateinamen und deine Angabe dokumentiert, aber nicht durch zusätzliche Metadaten in der GeoJSON-Datei unabhängig verifiziert. Zweitens werden die Volkszählungsdaten von 1850 und 1900 auf einheitlichen Kantonsgrenzen von 1901 dargestellt; mögliche zwischenzeitliche Grenzänderungen wurden nicht separat rekonstruiert. Drittens bleibt der Wert für Uri 1850 wegen einer schwach lesbaren Ziffer im Originalscan mit einer Quellenunsicherheit verbunden.

Diese Unsicherheiten sind ausdrücklich im neuen Prüfbericht dokumentiert.
6. Überprüfte Dateien
Überarbeitete Karte als PDF

Vektorbasiert, für Druck und Präsentation



Vollständiger Prüfbericht

Datenprüfung, Änderungsprotokoll, Kartographie und Unsicherheiten



Gesamtes überprüftes Projekt als ZIP

PNG, PDF, CSV, GeoJSON, Python-Code, Originaldaten und Prüfbericht



Die Berechnung und Kartenerstellung lassen sich mit dem ebenfalls enthaltenen überarbeiteten Python-Code reproduzieren. Die Ausgabe wurde zusätzlich als PDF gerendert und visuell auf abgeschnittene Elemente und Lesbarkeit überprüft.

Gesamturteil: Die ursprünglichen Daten konnten bestätigt werden. Die neue Karte ist kartographisch besser begründet, trennt relative und absolute Entwicklung sachgerecht und dokumentiert ihre historischen Unsicherheiten transparent. Sie ist damit für eine historische Analyse deutlich geeigneter als die vorherige Fassung.]

**Änderungen zwischen Erst- und Endfassung:**

- [Änderung 1: Bereitstellung historischer Kantonsgeometrien und Aufforderung zur Neuerstellung. Die ursprüngliche Kreissymbolkarte wurde durch eine Darstellung auf Grundlage historischer Kantonsflächen ersetzt.]
- [Änderung 2: Kontrolle durch Benutzer, Korrektur durch KI: Auf die Aufforderung zur erneuten Qualitätskontrolle erkannte die KI die problematische Choroplethendarstellung absoluter Bevölkerungsveränderungen und ersetzte diese durch ein Balkendiagramm.]

**Endgültiger kartographischer Output:** [[karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf](https://github.com/user-attachments/files/35055217/karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf), PDF]

## Evaluation anhand der theoretischen Qualitätsdimensionen

| Qualitätsdimension | Prüfkriterium | Beobachtung / Ergebnis | Beleg |
|---|---|---|---|
| Datenqualität | Zahlen für 1850 und 1900 korrekt und vollständig | Bewertung: Erfüllt. Die KI extrahierte alle 25 kantonalen Gebietseinheiten mit insgesamt 50 Bevölkerungswerten. Die rechnerisch kontrollierten Gesamtsummen stimmen für beide Jahre mit den im Protokoll angegebenen Quellenwerten überein. Die KI meldete keine Transkriptionsfehler.|[Überprüfung Datenextraktion.xlsx](https://github.com/user-attachments/files/35056019/Uberprufung.Datenextraktion.xlsx)|
| Datenqualität | Berechnung der Veränderungen korrekt | Bewertung: Erfüllt. Die absoluten und relativen Bevölkerungsveränderungen wurden korrekt definiert. Die dokumentierten Gesamtwerte (+922'703 Einwohner, +38,6 %) sind rechnerisch nachvollziehbar. | [Überprüfung Datenextraktion.xlsx](https://github.com/user-attachments/files/35056039/Uberprufung.Datenextraktion.xlsx) |
| Datenqualität | Historische Kantonszuordnung / Gebietsstände korrekt | Nach Bereitstellung des historischen GeoJSON wurden laut KI alle 25 Kantone erfolgreich zugeordnet. Die Karte verwendet einheitlich den Gebietsstand vom 01.01.1901. Historische Gebietsveränderungen zwischen 1850 und 1900 wurden nicht separat berücksichtigt. | [Pruefbericht_Kantonskarte_1901.md](https://github.com/user-attachments/files/35056383/Pruefbericht_Kantonskarte_1901.md)[karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf](https://github.com/user-attachments/files/35056384/karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf)|
| Gestalterische Qualität | Geeignete Kartenart und Klassifikation | Bewertung: Erfüllt. Die endgültige Karte kombiniert eine Choroplethenkarte, für relative Werte, mit einem Balkendiagram, für absolute Werte. Diese Trennung erscheint mir sinnvoll, da eine Choroplethenkarte relative Veränderungen flächengetreu gut darstellen kann. Das Balkendiagram ergänzt die räumliche Darstellung um die absoluten Veränderungen welche im Vergleichsprodukt nicht dargestellt wurden. Die relative Bevölkerungsveränderung wurde Mittels 5 Klassen dargestellt. Die Klassen wurden dabei nicht gleich gross gemacht und nicht anhand einer statistischen Verteilung begründet. Im Gegensatz dazu hat die Referenzkarte C Natural Breaks benutzt, welche einen Algorythmus bieten um möglichst ähnliche Werte zusammenzufassen. Auch hat C 8 Klassen verwendet um feinere Unterschiede aufzuzeigen. Insgesamt ist die Endfassung von A1 für die historische Fragestellung geeignet. Die anfänglich Problematische Darstellung absoluter Werte in einer Choroplethenkarte wurde von der KI im Rahmen der Eigenkontrolle korrigiert.| [karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf](https://github.com/user-attachments/files/35057545/karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf) |
| Gestalterische Qualität | Farbgestaltung und Lesbarkeit | Bewertung: Erfüllt: Die Karte A1 verwendet eine sequentielle Farbskala mit türkis und blau Tönen. Die Intensität steigt mit zunehmendem Bevölkerungswachstum. Die Farben eignen sich für die Darstellung der positiven Veränderungen und erlaubt eine intuitive Interpretation. Die Grossen Kantonsflächen und die Kantonskürzel erleichtern die geographische Orientierung. Besonders kleine Kantone (Basel-Stadt, Genf) werden durch Hinweislinien und Beschriftung hervorgehoben. Dadür bleiben ihre aussergewöhnlichen Wachstumsraten trotz geringer Grösse erkennbar. Die Karte weisst eine klare visuelle Hirarchie auf und das Balkendiagramm gibt ergänzende statistische Informationen. Beschriftungen sowie Zahlenwerte sind jedoch vergleichsweise klein und schwer lesbar. Auch die hellen farbtöne der niedriegsten Klassen sind deutlich weniger voneinander unterscheidbar als die dunkleren Klassen. Verglichen mit C wirkt A1 visuell stärker strukturiert. Auf der anderen Seite stellt C Kantonsflächen grösser dar und verwendet eine stärker differenzierte Farbskala. | [siehe oben] |
| Gestalterische Qualität | Legende, Titel und Beschriftung | Bewertung: teilweise erfüllt.  Die Karte verfügt über keinen aussagekräftigen Haupttitel, jedoch gibt der Untertitel eine eindeutige zeitliche Einordnung und die wichtigen Informationen. Beide darstellungsformen werden durch passende Überschriften und untertitel voneinander abgegrenzt. Die Legende ist vollständig. Die Legende enthält ebenfalls Hinweise auf die Verwendeten Daten und Geometrien sowie auf bestehende Datenunsicherheiten. Die Quellenangaben müssten jedoch manuell aufgebessert werden, da sie ohne weiteren Input keine vollständige Bibliographische Bezeichnung haben. Im Gegensatz zur Referenzkarte C besitzt A1 weder Massstabsleiste noch Nordpfeil. Jedoch ist dies aufgrund des Zwecks der Karte nicht zwingend als Kartographischer Fehler zu beurteilen. Insgesamt sind die wesentlichen Elemente vorhanden und verständlich angeordnet. Verbesserungspotential besteht jedoch bei der Genauigkeit der Quellenangaben und der Lesbarkeit sowie Position der Beschriftungen. | [siehe oben] |
| Wissenschaftlich-technische Qualität | Quellen und Datenherkunft angegeben | Bewertung: teilweise erfüllt. Die KI dokumentierte die Datenherkunft und hielt in der Methodenherkunft fest, dass die Werte ausschliesslich aus dem bereitgestellten Tabellenausschnitt übernommen worden sind. FÜr die Herkunft der Geographischen Informationen wurden für die erste Kartenversion ein Länderumriss der Matplotlib verwendet. Und für die spätere Kartenerstellung wurde dann der bereitgestellte GeoJSON Datensatz verwendet. Hier hielt die KI ausdrücklich fest, dass der Gebietsstand nicht unabhängig anhand der Metadaten verifiziert wurde. Quellenangaben auf der Karte wurden allgemein gehalten und ermöglichen keine eindeutige Identifikation der verwendeten Datensätze, aber dies müsste nachträglich durch einen Menschen ausgebessert werden. Wie oben bereits genannt fehlt die bibliografische Präzision. Insgesamt wurde die Datenherkunft im Begleitmaterial nachvollziehbar dokumentiert. Die unabhängige Überprüfung der Datenherkunft weisst jedoch Defizite auf. | [Pfad] |
| Wissenschaftlich-technische Qualität | Arbeitsschritte dokumentiert | Bewertung: teilweise erfüllt. Die KI dokumentierte ihre Wesentlichen Arbeitsschritte, sie wurden durch CSV-Dateien, Pythonkarten und ergänzende Methodendokumentationen festgehalten. Besonders gut hat die Dokumentation der Datenkontrolle funktioniert. Auch die kartographischen Gestaltungsentscheidungen wurden in der abschliessenden Methodendokumentation ausführlich begründet. Die methodischen Schwächen und vorgenommene Korrekturen wurden ebenfalls dokumentiert. Einschränkungen bestehen jedoch in der Vollständigkeit des archivierten Projektmaterials. Es fehlen genaue Angaben zu Software und Bibliotheksversionen. Insgesamt ermöglicht die Dokumentation eine weitgehende Rekonstruktion und die Nachvollziehbarkeit ist damit überwiegend gewährleistet. | [A1.zip](https://github.com/user-attachments/files/35058757/A1.zip)|
| Wissenschaftlich-technische Qualität | Ergebnis unter angegebenen Bedingungen reproduzierbar | Bewertung: teilweise erfüllt. Die KI stellt für die endgültige Karte einen vollständigen Python-Code bereit, begleitende Bibliotheken wurden in der dokumention genannt. Der Code enthält verschiedene automatische Kontrollmechanismen, diese Prüfungen unterstützen grundsätzlich eine nachvollziehbare und reproduzierbare Datenverarbeitung. Der Code lässt sich zur Überprüfung reproduzieren. Hierfür müssen jedoch die GeoDaten manuell eingelesen werden, da diese nicht im Output der KI enthalten sind. Es fehlt auch eine Auflistung der verwendeten Bibliotheksversionen. Insgesamt sind die methodischen und technischen Vorraussetzungen weitgehend dokumentiert jedoch sind im Output nicht alle Materialien zur Reproduktion von der KI gegeben.  | [siehe oben] |

## Zugehörige Dateien

- Historische Quellentabelle: [Pfad]
- Ursprünglicher KI-Datensatz: [wohnbevoelkerung_kantone_1850_1900.csv](https://github.com/user-attachments/files/35056416/wohnbevoelkerung_kantone_1850_1900.csv)]
- Überarbeiteter KI-Datensatz: [[pruefprotokoll_wohnbevoelkerung_1850_1900.md](https://github.com/user-attachments/files/35056425/pruefprotokoll_wohnbevoelkerung_1850_1900.md)[wohnbevoelkerung_kantone_1850_1900_geprueft.csv](https://github.com/user-attachments/files/35056428/wohnbevoelkerung_kantone_1850_1900_geprueft.csv)
]
- Manuell überprüfter Referenzdatensatz: [[Überprüfung Datenextraktion.xlsx](https://github.com/user-attachments/files/35056438/Uberprufung.Datenextraktion.xlsx)]
- Historischer Geodatensatz: [Zu finden in GitHub unter "Boundaries_K4_Canton_19010101.geojson"]
- Erste Kartenfassung: [<img width="3526" height="2050" alt="karte_bevoelkerungsentwicklung_1850_1900" src="https://github.com/user-attachments/assets/782f5eee-44d9-4575-a16f-baa21bb618f6" />]
- Endgültige Karte: [[karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf](https://github.com/user-attachments/files/35056489/karte_kantone_1901_bevoelkerung_1850_1900_geprueft.pdf)]
- Vollständiger Chatverlauf / Promptprotokoll: [Vorläufiger Platzhalter für den Pfad]


## Schlussfolgerung (erst nach der Durchführung ausfüllen)

- **Stärken des Vorgehens:** [Die KI extrahierte die historischen Bevölkerungsdaten vollständig und erstellte daraus eigenständig verschiedene kartografische Darstellungen. Durch die anschliessende Eigenkontrolle konnte sie zudem eine methodisch problematische Visualisierung erkennen und verbessern.]
- **Schwächen und Fehlerquellen:** [Die erste Kartenversion verwendete lediglich angenäherte Kantonspositionen, während eine spätere Version absolute Bevölkerungsveränderungen ungeeignet als Choroplethenkarte darstellte. Zudem waren die Quellenangaben teilweise unpräzise und die Reproduzierbarkeit aufgrund im Endprodukt fehlender Geodaten eingeschränkt.]
- **Grad der menschlichen Einflussnahme:** [Die Datenextraktion und erste Kartenerstellung erfolgten weitgehend eigenständig durch die KI. Für die Verbesserung des Ergebnisses waren jedoch die Bereitstellung historischer Kantonsgrenzen und menschliche Kontrollaufträge erforderlich.]
- **Vergleich zum Referenzprodukt C:** [A1 bietet durch die Kombination aus Choroplethenkarte und Balkendiagramm einen grösseren Informationsumfang sowie eine gezieltere Hervorhebung auffälliger Kantone. C zeichnet sich hingegen durch eine detailliertere Klassifikation, grössere Kartendarstellung und präzisere Quellenangaben aus.]
- **Bedeutung für die übergeordnete Forschungsfrage:** [Der Versuch zeigt, dass generative KI die historische Kartenproduktion sowohl bei der Datenaufbereitung als auch bei der kartografischen Gestaltung unterstützen kann. Qualitätsverbesserungen entstanden insbesondere durch die Zusammenarbeit zwischen Mensch und KI, während eine Verbesserung der bereits korrekt extrahierten Bevölkerungswerte nicht stattfinden musste.]
- **Grenzen der Aussagekraft (Einzelversuch, KI-Variabilität):** [Da lediglich ein einzelner Versuch mit einem KI-Modell durchgeführt wurde, lassen sich die Ergebnisse nicht verallgemeinern. Zudem können identische Prompts bei erneuter Durchführung unterschiedliche Ergebnisse erzeugen, weshalb die Reproduzierbarkeit und Zuverlässigkeit nur eingeschränkt beurteilt werden können.]
