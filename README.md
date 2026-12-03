# Steht dir zu – Leistungs-Check 2026

Ein einfacher Rechner für Deutschland: In 7 kurzen Fragen sehen, welches Geld dir wahrscheinlich zusteht.

- Kindergeld
- Kinderzuschlag
- Wohngeld (nach der Formel des Wohngeldgesetzes, Anlage 1–3 und § 12)
- Grundsicherung (Bürgergeld)
- Spar-Tipps für Strom und Heizung

Eine Frage pro Bildschirm, große Knöpfe, einfache Sprache. Gebaut für alle – auch für Menschen mit ADHS.

## Benutzen

`index.html` im Browser öffnen. Keine Installation, kein Server, keine Anmeldung. Die Antworten bleiben nur im Browser des Geräts.

## Stand der Werte (Dezember 2026)

| Leistung | Wert |
|---|---|
| Kindergeld | 259 € je Kind |
| Kinderzuschlag | bis 297 € je Kind |
| Regelbedarf Grundsicherung | 563 € (Paar je 506 €) |
| Wohngeld | WoGG Anlage 1–3, § 12 Abs. 6 und 7 |

## Postleitzahl → Mietenstufe

`plz.json` ordnet jeder Postleitzahl die Mietenstufe nach der Anlage zur Wohngeldverordnung zu (bei Postleitzahlen mit mehreren Gemeinden: Liste je Ort). Erzeugt mit `tools/build_plz.py` aus:

- WoGV-Anlage (gesetze-im-internet.de), Mietenstufen ab 1. Januar 2023
- Gemeindeverzeichnis von Destatis (Datenlizenz Deutschland – Namensnennung 2.0)
- OpenPLZ API Daten (© OpenStreetMap-Mitwirkende, ODbL) – `plz.json` steht daher unter der ODbL

```bash
python3 tools/build_plz.py wogv.html gv.xlsx streets.csv plz.json
```

## 2027-Check (`/2027/`)

Was ändert sich 2027 für dich? Ein paar Klicks, dann ein Ergebnis in Euro pro Monat – nur mit den Änderungen, die zur eigenen Situation passen. Nichts wird gespeichert.

Pflege: Der Status jeder Änderung steht genau einmal im Überblick in `2027/index.html` (`<li data-c="…" data-st="b|g|p">`, b = beschlossen, g = geplant, p = Prognose). Der Rechner liest ihn von dort. Wird ein Gesetz beschlossen, `data-st` und die Markierung im selben `<li>` ändern, dazu `2027.md`.

## Hinweis

Nur eine Schätzung, keine Rechts- oder Steuerberatung. Wie viel jemand wirklich bekommt, entscheidet die zuständige Stelle (Familienkasse, Wohngeldstelle, Jobcenter).

Domain (geplant): stehtdirzu.de
