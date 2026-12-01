---
owner: Project Owner
last_reviewed: 2026-12-01
---

# Lizenz

Für dieses Repo ist noch **keine Lizenz festgelegt**. Deshalb liegt hier bewusst kein Lizenztext, und GitHub zeigt für das Repo „keine Lizenz“ an.

Ohne Lizenz gilt das Urheberrecht: Lesen ist möglich, Kopieren, Ändern und Weitergeben ohne Erlaubnis der wilde-natur.org gGmbH nicht.

## Stand am Mittwoch, 25.11.2026

- Die Lizenz für Code, Doku und Messdaten aller NALA-Repos entscheidet der Project Owner der wilde-natur.org gGmbH; festgehalten wird sie in einer Architekturentscheidung (ADR-0018 „Lizenzen“).
- Dieses Repo braucht die Entscheidung früher als die anderen: Es muss öffentlich sein, damit GitHub seine Standarddateien übernimmt, und es enthält Programmcode (die Hooks), den andere Repos ausführen.
- Für die Datei `CODE_OF_CONDUCT.md` gilt die Lizenz ihrer Quelle, des Contributor Covenant. Welche das für den Text ist, ist nicht bestätigt; die Namensnennung steht am Ende der Datei.

## Vorschlag für dieses Repo, nicht entschieden

> **Vorschlag des Tech Lead vom 25.11.2026. Er gilt erst, wenn der Project Owner ihn bestätigt.** Bis dahin bleibt es bei „keine Lizenz festgelegt“ oben.

| Teil | Dateien | vorgeschlagene Lizenz | Grund |
|---|---|---|---|
| Programmcode und Konfiguration | `hooks/`, `tests/`, `pyproject.toml`, `.pre-commit-hooks.yaml`, `pre-commit/`, `renovate-config.json`, `ki-muster.txt`, `.github/workflows/` | MIT | Andere Repos führen die Hooks aus und übernehmen das Preset; MIT erlaubt das ohne Auflagen außer dem Lizenzhinweis und ist in der Liste der erlaubten Lizenzen für Abhängigkeiten. |
| Texte | `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md`, `profile/README.md`, Issue-Formulare, PR-Vorlage, diese Datei | CC BY 4.0 | Andere Organisationen dürfen die Texte übernehmen und anpassen, solange sie die Quelle nennen. |
| Verhaltenskodex | `CODE_OF_CONDUCT.md` | Lizenz der Quelle | eine übernommene Übersetzung; die Organisation kann sie nicht neu lizenzieren |

Sobald der Project Owner entschieden hat:

1. Lizenztexte als `LICENSES/MIT.txt` und `LICENSES/CC-BY-4.0.txt` ablegen und die Zuordnung je Datei mit REUSE festhalten (`REUSE.toml`), wie es ADR-0018 für alle Repos vorsieht; `reuse lint` muss danach fehlerfrei laufen.
2. Eine Datei `LICENSE` mit dem MIT-Text anlegen, damit GitHub die Lizenz des Codes erkennt, und in `pyproject.toml` das Feld `license` setzen.
3. Diese Datei durch einen kurzen Verweis auf die beiden Lizenzen ersetzen.

## Beiträge bis dahin

Jeder neue Commit trägt eine Zeile `Signed-off-by` nach dem Developer Certificate of Origin (siehe [CONTRIBUTING.md](CONTRIBUTING.md)). Damit bestätigt jede Person, dass sie den Beitrag einbringen darf. Ob das für Beiträge reicht, die vor der Lizenzwahl entstehen, ist eine Rechtsfrage für die Organisation [OFFEN: Einschätzung, gegebenenfalls mit Rechtsberatung (zuständig: Project Owner)].
