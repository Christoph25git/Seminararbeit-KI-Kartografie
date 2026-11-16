# Versuchsprotokoll B – KI-gestützte Kartenproduktion mit Python in VS Code

## Allgemeine Informationen

- **Versuchs-ID:** B
- **Datum und Uhrzeit:** [TT.MM.JJJJ, HH:MM, Zeitzone]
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

**Vollständige Antwort der KI:** [Unverändert einfügen oder verlinken]

**Prompt 2 – Eigenkontrolle:**

> Überprüfe deinen zuvor erstellten Datensatz erneut anhand der historischen Originaltabelle. Achte insbesondere auf die korrekte Zuordnung der Bevölkerungszahlen zu den Kantonen und den beiden Untersuchungsjahren. Dokumentiere alle vorgenommenen Änderungen.

**Vollständige Antwort der KI:** [Unverändert einfügen oder verlinken]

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

**Vollständige Antwort / erster Code der KI:** [Datei / Commit / unveränderte Ausgabe]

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

[Hier Prompt eintragen, z. B. zur Überprüfung der Daten, historischen Grenzen, Lesbarkeit und Quellenangaben.]

**Vollständige Antwort der KI:**

[Hier unverändert einfügen oder verlinken.]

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
