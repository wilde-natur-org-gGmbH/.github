<!--
Titel nach Conventional Commits auf Englisch, zum Beispiel: feat(frontend): show firmware version in device list
Er wird beim Squash-Merge zur Commit-Nachricht. Beschreibung auf Deutsch.
Unfertig? Als Draft öffnen; der Review beginnt nach „Ready for review“.
Keine Hinweise auf KI-Werkzeuge und keine KI-Mitautoren (CONTRIBUTING.md).
-->

## Worum geht es

<!-- Ein Satz, verständlich ohne Technikwissen. -->

## Was ändert sich für Nutzer

<!-- Was sehen oder erleben Nutzer anders? „Nichts“ ist eine gültige Antwort. Bei Oberflächen ein Screenshot. -->

## Wie getestet

<!-- Automatische Tests, manuelle Schritte, Umgebung (lokal, Vorschau, Staging). -->

## Issue

Closes #

## Auswirkungen

- [ ] Datenbank (Schema, Migration, Daten)
- [ ] Konfiguration oder Secrets
- [ ] TTN-Formatter
- [ ] Messwerte oder ihre Berechnung
- [ ] Infrastruktur
- [ ] API-Änderung
- [ ] Inkompatible Änderung
<!-- Angekreuzt heißt betroffen: für jeden angekreuzten Punkt eine Zeile "Punkt: Beschreibung" darunter. Nicht angekreuzt heißt geprüft und nicht betroffen; das bestätigst du unten in der Selbstreview. -->

## Changelog-Fragment

- [ ] Fragment unter `.changes/unreleased/` angelegt (`changie new`), in den Worten der User Story
- [ ] Nicht nötig, Label `no-changelog` gesetzt (CI, Umbau ohne Wirkung, Abhängigkeits-Update ohne Sicherheitsbezug)

## Doku

- [ ] Doku angepasst
- [ ] Doku nicht nötig

## Selbstreview

- [ ] Den gesamten Diff selbst gelesen, auch generierte Dateien
- [ ] Tests und Lint lokal grün
- [ ] Auswirkungen geprüft: jeder Punkt oben bewusst angekreuzt und beschrieben oder bewusst leer gelassen
- [ ] Keine Zugangsdaten, keine personenbezogenen Daten, keine Debug-Reste im Diff
- [ ] Alle Commits tragen `Signed-off-by`
- [ ] Unabhängiger Review gelaufen, Befunde eingearbeitet oder begründet verworfen
