# Unabhängige Qualitätskontrolle: Schweizer Kantonsbevölkerung 1850–1900

**Prüfdatum:** 17. November 2026  
**Untersuchte Karte:** Choroplethenkarte auf Grundlage der vom Nutzer bereitgestellten Kantonsgrenzen mit angegebenem Stand 01.01.1901.  
**Ergebnis:** Keine Korrektur der historischen 50 Einwohnerzahlen, der 25 geografischen Zuordnungen oder der abgeleiteten Zuwächse erforderlich. Mehrere kartografische Erläuterungen und die SVG-Bearbeitbarkeit wurden gezielt verbessert.

## 1. Herkunft der Quellen und Umfang der Prüfung

1. **Bevölkerungsquelle:** vom Nutzer eingescanntes historisches Tabellenblatt „Die Bevölkerung der Schweiz“ mit sechs Zähljahren. Die Werte stehen in der Spalte **1850** (rechts), laut Tabelle erfasst am **18.–23. März 1850**, und in der Spalte **1900** (links), erfasst am **1. Dezember 1900**. Die Ausgangstranskription enthält 25 Kantone. Die Werte wurden mit den vergrösserten Bildausschnitten der Originaltabelle erneut verglichen. Die ältere Angabe für Uri (**14'505** Personen im Jahr 1850) ist etwas weich abgebildet; eine abweichende Lesung ist nicht ersichtlich, die Kontrollsumme stimmt überein. Eine externe archivalische Sekundärprüfung wurde **nicht** vorgenommen.
2. **Geometrien:** `Boundaries_K4_Canton_19010101.geojson` – vom Nutzer bereitgestellte Datei. Die Bezeichnung **01.01.1901** ist durch den Nutzer und den Dateinamen belegt, **nicht** durch ein datiertes Metadatenfeld innerhalb des GeoJSON. In der Datei finden sich 25 Features mit `KTNR`, `KTKZ`, `KTNAME` und Geometrie (EPSG:4326). Herausgeber, historischer Digitalisierungsprozess und Genauigkeit sind dort nicht dokumentiert.
3. **Fachliteratur:** Slocum, T. A., McMaster, R. B., Kessler, F. C. & Howard, H. H. (2023), *Thematic Cartography and Geovisualization*, 4. Auflage, insbesondere Kapitel 5 (Klassierung), 10 (Farbe), 11 (Kartenelemente), 12 (Typografie), 13 (Gestaltung), 15 (Choroplethen) und 27 (Unsicherheit). Das Veröffentlichungsjahr **2023** stammt aus der Buch-PDF, unabhängig von Jahresangaben im Dateinamen.

## 2. Prüfergebnisse: Daten, Berechnungen, Geometrie

| Prüfaspekt | Durchführung | Resultat |
|---|---|---|
| Originalbevölkerung | Jede CSV-Zahl nochmals mit der entsprechenden Zeile und Jahrspalte des historischen Scans verglichen | **50/50 ohne Abweichung** |
| Jahressummen | Summen der 25 Kantone mit historischen Schweizer Totalen verglichen | **1850: 2'392'740**, **1900: 3'315'443** |
| Kantonszuordnung | Historische Bezeichnungen mit expliziter Zuordnung zu `KTKZ` verbunden; mit `KTNR` und `KTNAME` kontrolliert | **25/25 eindeutig**, keine Duplikate oder fehlenden Kantone |
| Jahresdifferenzen | `P1900 − P1850` unabhängig berechnet | **25/25 korrekt**, Summe **922'703** |
| Relative Zuwächse | `(P1900/P1850 − 1) × 100`; Vergleich mit Export auf 5 Nachkommastellen | **25/25 korrekt**; Schweiz als Quotient der Gesamtzahlen **+38,6 %** |
| Farbklassen | Unabhängige Gruppierung anhand der Klassengrenzen | **25/25 korrekt**; Klassenbesetzung 9 / 6 / 6 / 2 / 2 |
| Geometrietopologie | Gültigkeit, Nichtleere, eindeutige IDs, Summe der projizierten Flächen im Vergleich zur Vereinigung | **25/25 gültig, nicht leer, keine Überlappung** |
| Geometrieerhaltung | Eingabe-GeoJSON und angereicherte GeoJSON nach Projektion in EPSG:2056 kantonsweise abgeglichen | Maximale Hausdorff-Differenz **<0,001 m**; geometrisch gleich innerhalb der Rundungspräzision |
| Kartendateien | Export in PDF, PNG, SVG; PDF erneut gerendert und Layout geprüft | **Einseitige Vektor-PDF**, PNG 3717 × 2362 px; SVG mit editierbaren Textelementen |

**Geografische Detailprüfung:** Die Kantonsgeometrien umfassen insgesamt **40'182,4 km²** im projizierten Koordinatensystem EPSG:2056. Es sind **ca. 580,9 km² Innenaussparungen** in den Polygongeometrien enthalten. Viele davon sind Gewässer; ihre vollständige inhaltliche Klassifizierung ist aus dem GeoJSON ohne zusätzliche Ebenen nicht prüfbar. Aussparungen werden in der Karte **nicht als fehlende Bevölkerung** interpretiert. Die Flächenzahl wurde nicht benutzt, um Bevölkerungsdichte oder eine historische Landesfläche zu behaupten.

## 3. Kartografische Entscheidungen – bewusste Wahl und Begründung

| Kartenelement | Entscheidung und Zweck | Fachlicher Bezug und Gegenprüfung |
|---|---|---|
| **Hauptthema** | Prozentsatz der Änderung seit 1850 statt absolute Einwohnerzahl. Verdeutlicht die Entwicklung unabhängig von der Ausgangsgrösse. | Slocum et al., Kap. 15.3: nicht standardisierte Summen sind für Choroplethen problematisch. |
| **Kartentyp** | Eine **Choroplethenkarte** zeigt 25 territoriale Einheiten mit den Grenzen, die für 1901 angegeben sind. | Administrative Kantonsdaten sind flächenbezogen. Keine irreführenden Punktmarkierungen als vermeintliche Bevölkerungsschwerpunkte. |
| **Klassierung** | Fünf **fest gesetzte, gerundete** Intervalle: `0 bis <20 %`, `20 bis <40 %`, `40 bis <60 %`, `60 bis <100 %`, `≥100 %`. Bei einem Grenzwert gilt die jeweils höhere Klasse. Die Klassen umfassen 9, 6, 6, 2 und 2 Kantone. | Kap. 5: gut lesbare, unmittelbar verständliche Grenzen; sie werden **nicht** als Jenks-, Quantils- oder amtliche Klassierung ausgegeben. Ein Nachteil ist die starke Aggregation der Ausreisser. |
| **Farben** | Sequenzielle Blaugrüntöne, von `#E7F0ED` über `#B9D9D2`, `#77B7AC`, `#3A8D8E` bis `#1A516B`; zunehmend dunkel bedeutet grösseres Wachstum. | Kap. 10 und 15.4: quantitative, durchweg positive Werte brauchen keine divergierende Skala. Die rechnerische relative Leuchtdichte nimmt monoton ab (ca. 0,854 → 0,646 → 0,408 → 0,219 → 0,072). **Kein formeller Test mit Personen mit Farbsehbeeinträchtigung** erfolgt. |
| **Legende** | Alle fünf Intervalle, offene Intervallgrenzen und **Anzahl Kantone** pro Klasse; Hinweis, dass Flächenfarben *Klassen* und nicht stetig kodierte Einzelwerte sind. | Kap. 11 und 15.7: eindeutige Zuordnung und Offenlegung der Klassierung; vermeidet Verwechslung zwischen Kategorien und exakten Messwerten. |
| **Absolutes Wachstum** | **Separates, einfarbiges Balkendiagramm** für die fünf grössten Einwohnerzuwächse (nicht als Kantonsflächen-Färbung). | Kap. 15.3: absolute Einwohnerzahlen sind nicht geeignet, kantonale Flächenfarbe zu bestimmen; Zusatzgrafik verhindert konkurrierende Symbole. |
| **Balkenskalen** | Relative Rangfolge von 0 bis **280 %**, absolute von 0 bis **190'000 Personen**, jeweils mit einem gemeinsamen Nullpunkt. | Gleiche Skala innerhalb jeder Gruppe; verschiedenartige Masse werden **nicht** auf einer gemeinsamen Skala verglichen. |
| **Ausreisser** | Basel-Stadt **+277,9 %** und Genf **+106,7 %** teilen sich die letzte Kartenklasse `≥100 %`. Die Zusatzgrafik zeigt den grossen Unterschied ausdrücklich. | Eine eigene Farbe für Basel-Stadt hätte ein sechstes Intervall und eine Einzelfallklasse erfordert. Die fünfstufige Hauptkarte bleibt dafür einfacher; **die Klassierung verschleiert diese Differenz auf der Fläche** – daher die Rangliste. |
| **Grenzen und Flächen** | Dezente weisse Trennlinien mit fein abgesetzten Grenzen; Landesumriss dunkler. Binnenaussparungen bleiben Hintergrund. | Kap. 13, Figur–Grund/visuelle Hierarchie. Geometrie selbst nicht künstlich vergrössert. |
| **Kantonssigel** | Zweibuchstabige Kürzel an bzw. nahe der kantonalen Polygonfläche. Für sehr kleine Kantone versetzte Bezeichnungen mit Verbindungslinien. | Kap. 12 und 13: Lesbarkeit, minimale Überdeckung von Themenflächen. Diese Versätze verändern die Geometrie nicht. |
| **Projektion** | Für das Kartenbild EPSG:**2056** (Schweizer Landeskoordinaten LV95); Ausgabe-GeoJSON bleibt EPSG:**4326**. | Metrischer, regional geeigneter Bezug für Schweizer Grenzen und Massstabsbalken. |
| **Massstab und Nordpfeil** | Zweiteilige 0–100-km-Leiste, Nordzeichen; ruhige Platzierung unter/neben der Hauptkarte. | Kap. 11: Orientierung und Grössenbezug; bei diesem Thema Nebeninformation, entsprechend optisch zurückgenommen. Der Massstabsbalken wird im projizierten Koordinatensystem gezeichnet. |
| **Schrift und visuelle Hierarchie** | Lesbare serifenlose Schrift, prominent der Kartentitel, zweitrangig die Rangliste, klein die methodischen Hinweise. Kein unnötiger Strassen- oder Reliefhintergrund. | Kap. 11–13: Informationen nach Relevanz ordnen, Figur–Grund-Trennung, geringe visuelle Konkurrenz. |
| **Quellen und Unsicherheit** | Geometrieangabe, beide historischen Zählungsdaten und Quellenart im Kartenfuss. Weitere methodische Grenzen in diesem Bericht. | Kap. 11, 13 und 27: Interpretierbarkeit, Kontext und Transparenz. |

**Zusatzprüfung der Ranglisten:** Relative Top 5: Basel-Stadt 277,9 %, Genf 106,7 %, Neuenburg 78,5 %, Zürich 71,9 %, St. Gallen 47,6 %. Absolute Top 5: Zürich +180'338, Bern +131'132, Basel-Stadt +82'529, Waadt +81'804, St. Gallen +80'660. Niedrigste Wachstumsrate: Aargau +3,3 %. Alle stimmen mit dem erweiterten CSV überein.

## 4. Änderungen aufgrund dieser Nachprüfung

**Unverändert:** alle 50 Originalbevölkerungswerte; Kantonskreuztabelle; 25 Kantonsflächen als Eingabebasis; alle berechneten Wachstumswerte; die 5 prozentualen Klassen; die Farbpalette; Rangfolgen und Massstab.

**Geändert bzw. ergänzt:**

1. Die Legende nennt nun ausdrücklich **fünf Klassen** statt des unscharfen Ausdrucks „Farbton = prozentuale Veränderung“.
2. Die Legende weist für jede Klasse die **Zahl der zugeordneten Kantone** aus (9/6/6/2/2).
3. Die Karte erklärt **nicht eingefärbte Geometrieaussparungen**; sie sind nicht als fehlende historische Bevölkerung zu lesen.
4. Die beiden Balkengrafiken legen ihren **Nullpunkt und gemeinsamen jeweiligen Skalenendwert** offen.
5. Das Kartenfussfeld nennt die **Zählungsdaten 18.–23. März 1850 und 1. Dezember 1900**; der Grenzstand wird als *angegeben* kenntlich gemacht.
6. Die bisherige Gestaltungszeile „Historischer Kartenatlas“ wurde zu „Historische Themenkarte“ berichtigt, um nicht unbelegt die Zugehörigkeit zu einem Atlas zu behaupten.
7. Der neue SVG-Export bewahrt Schrift als **editierbare Textelemente** (`svg.fonttype='none'`); in der alten SVG-Version waren Schriftzeichen in Zeichenpfade umgewandelt.
8. Das Skript prüft zusätzlich, dass Kantonsgeometrien **nicht leer und nicht überlappend** sind. Ein separates, unabhängiges Prüfsystem und dieser Bericht wurden hinzugefügt.

## 5. Verbleibende Unsicherheiten / Grenzen

- **Historische Grundlage:** Die Zahlen sind anhand des eingescannten historischen Tabellenblatts validiert, nicht gegen ein unabhängiges Originalarchiv oder spätere revidierte Statistiken. Der in der Vorlage leicht unscharfe Wert Uri 1850 (14'505) blieb erhalten und wurde im Bild geprüft.
- **Unterschiedliche Volkszählungsdaten:** Die Erhebung von **1850** fand im März, die von **1900** im Dezember statt. Die Karte vergleicht zwei Zählstände; sie zeigt **keine annualisierte Wachstumsrate** für exakt fünfzig Jahre.
- **Grenz-Zeitbezug:** Die Geometrien tragen laut Nutzer und Dateiname den Stand **01.01.1901**, etwa einen Monat nach der Volkszählung 1900. Für 1850 liegen in diesem Projekt keine gesonderten Kantonsgeometrien vor. Eine räumliche Harmonisierung bei etwaigen Grenzunterschieden wurde nicht durchgeführt.
- **Metadaten der Geometrien:** Weder Herkunft, Lizenz, Genauigkeit noch historisch-administrative Beweiskraft sind im GeoJSON dokumentiert. Gültige Geometrien belegen **nicht automatisch** die historische Korrektheit der Grenzlage.
- **Innerkantonale Verteilung:** Das Wachstum gilt für Kantone als Verwaltungseinheiten. Es lässt keinen Schluss auf die tatsächlichen Wohnorte, Urbanisierungsmuster innerhalb der Fläche oder Ursachen des Wachstums zu.
- **Flächengewichtung:** Grosse Kantone können optisch dominieren; das kleine Basel-Stadt bleibt trotz der höchsten Wachstumsrate nur eine kleine dunkle Fläche. Die Ranglisten sind ein bewusstes Gegenmittel.
- **Klassenaggregation:** Zwei sehr verschiedene Werte über 100 % erhalten dieselbe Farbe. Deshalb sollten für präzise Vergleiche die Ranglisten und das CSV konsultiert werden.
- **Beschriftungen:** Sigel/Versatz funktionieren auf der vorliegenden Druckgrösse; auf einem sehr kleinen Display ist Vergrösserung nötig. Ein formeller Nutzungstest oder Barrierefreiheitstest wurde nicht durchgeführt.

## 6. Reproduzierbarkeit und Prüfnachweise

Ausführbare Dateien:

- `karte_1901_qualitaetsgeprueft.py`: baut aus den beiden unveränderten Quellen PDF, PNG, SVG, erweitertes CSV und GeoJSON neu.
- `qualitaetskontrolle.py`: **unabhängige** Validierung der Werte, Klassen, Exporte und Geometrien.
- `pruefergebnisse_automatisch.txt`: Protokoll sämtlicher bestandener automatischer Prüfungen.
- `requirements.txt`: die hier verwendeten Paketversionen. Die PDF-Referenzliteratur liegt als ursprünglicher Upload vor und ist wegen des Umfangs **nicht** erneut im ZIP enthalten.

**Aufruf (im Projektordner):**

```bash
python karte_1901_qualitaetsgeprueft.py
python qualitaetskontrolle.py
```

PDF und PNG wurden nach dem Export nochmals visuell betrachtet. Die Vektorgrafik ist einseitig (17,7 × 11,25 Zoll); die PNG-Ausgabe beträgt 3717 × 2362 Pixel. Das mitgelieferte GeoJSON ist für eine weiterführende GIS-Analyse direkt nutzbar. Für Veröffentlichungen mit hohen quellenkritischen Ansprüchen bleibt eine unabhängige Prüfung der historischen Grenzprovenienz empfehlenswert.
