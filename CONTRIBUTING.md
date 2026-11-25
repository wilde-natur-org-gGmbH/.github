---
owner: Tech Lead
last_reviewed: 2026-11-25
---

# Mitmachen bei NALA

Diese Regeln gelten für alle Repos der wilde-natur.org gGmbH. Hat ein Repo eine eigene `CONTRIBUTING.md`, ergänzt sie diese Datei um das, was nur dort gilt.

Die ausführliche Fassung mit allen Befehlen steht im Handbuch im Leitfaden „Arbeiten mit unseren Repos“: [OFFEN: Link auf `nala-handbook`, Teil 2.0, sobald die Seite steht]. Das Handbuch ist für Mitglieder des Teams sichtbar.

## Willkommen

Bei NALA arbeiten Menschen eine Zeit lang mit und ziehen dann weiter. Deshalb gehört alles, was du über NALA herausfindest, ins Repo oder ins Handbuch. Findest du eine Frage, die die Doku nicht beantwortet, ist das eine Lücke in der Doku: Leg dafür ein Issue an. Die erste Aufgabe für Neue ist meist genau so eine Stelle.

Für alle Beteiligten gilt der [Verhaltenskodex][coc].

## Wie Arbeit entsteht

Fachliches steht auf dem Trello-Board des Teams, Technisches auf GitHub. Eine Änderung nimmt diesen Weg:

| Schritt | Wo | Was passiert |
|---|---|---|
| 1. User Story | Trello, Liste „Vorschläge“ | Das Team beschreibt einen Wunsch aus Sicht der Nutzenden. |
| 2. Freigabe | Trello, Liste „ToDos“ | Entwickler prüfen die Machbarkeit, das Team gibt die Story frei. |
| 3. Issue | GitHub | Je technisches Arbeitspaket ein Issue mit Link auf die Story (Formular „Vorschlag“). Das Issue hängt an der Trello-Karte. |
| 4. Branch | lokal | Ein Branch je Issue, abgezweigt von `develop`. |
| 5. Pull Request | GitHub | PR nach `develop` mit ausgefüllter Vorlage und `Closes #…`. Die Karte wandert nach „In Review“. |
| 6. `develop` | GitHub, Staging | Nach grüner CI und Review wird per Squash gemergt. Die Karte wandert nach „On Dev“. |
| 7. Showcase | Teamtermin am Montag | Das Team sieht sich an, was in „On Dev“ liegt, und gibt es frei. Was nicht freigegeben ist, nimmt ein Revert-PR vor dem Release wieder aus `develop` heraus. |
| 8. Release | GitHub | Ein Release-PR bringt alles Freigegebene von `develop` nach `master`. Danach folgen Tag, Release Notes und Deployment. Die Karte wandert nach „On Live/Erledigt“. |

**Hotfix:** Ein Fehler auf der Live-Seite, der sofort behoben werden muss, nimmt einen kürzeren Weg. Branch `hotfix/…` von `master`, PR auf `master`, Release ohne Showcase, danach `master` zurück in `develop`.

Weicht ein Repo von diesem Weg ab, etwa weil es keine Releases hat, steht das in seiner eigenen `CONTRIBUTING.md`.

## Branches

Ein Branch heißt `<art>/<issue>-<kurzbeschreibung>`, zum Beispiel `feat/123-geraet-umbenennen`. Kleinbuchstaben und Bindestriche, Umlaute umschreiben.

| Art | Wofür |
|---|---|
| `feat/` | neue Funktion |
| `fix/` | Fehlerbehebung |
| `docs/` | nur Dokumentation |
| `chore/` | Wartung ohne sichtbare Wirkung |
| `ci/` | Workflows und Prüfungen |
| `hotfix/` | dringende Korrektur, abgezweigt von `master` |
| `release/` | Release-PR, legt nur der Release-Workflow an |
| `inhalte` | Textänderungen aus dem Redaktionssystem, ohne Code |

Auf `master` und `develop` pusht niemand direkt. Beide Branches sind geschützt und nehmen Änderungen nur über einen PR mit grüner CI an.

## Commit-Nachrichten

Jeder Commit in jedem Repo folgt [Conventional Commits](https://www.conventionalcommits.org/de/v1.0.0/). Das gilt für Menschen, Werkzeuge und Bots.

**Format:** `<typ>(<bereich>): <beschreibung>`. Englisch, im Imperativ, klein geschrieben, ohne Punkt am Ende, Kopfzeile höchstens 72 Zeichen.

| Teil | Erlaubt |
|---|---|
| Typ | `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert` |
| Bereich in `nala-ai-web` | `frontend`, `backend`, `ttn`, `api`, `docs`, `deps`, `ci`, `release` |
| Bereich in `nala-infrastructure` | `tofu`, `ansible`, `ttn`, `grafana`, `dns`, `ci`, `deps` |
| Inkompatible Änderung | `!` nach dem Typ, zum Beispiel `feat(api)!: …`, oder Fußzeile `BREAKING CHANGE: …` |
| Verweis auf ein Issue | Fußzeile `Refs: #123` oder `Closes: #123` |

| Gut | Schlecht | Warum schlecht |
|---|---|---|
| `feat(frontend): show firmware version in device list` | `Firmware-Version angezeigt` | kein Typ, Deutsch, kein Imperativ |
| `fix(backend): reject empty device names` | `fix: Fixed bug.` | Vergangenheit, Großbuchstabe, Punkt, sagt nichts |
| `docs: describe calibration mode` | `update` | kein Typ, keine Aussage |

**Geprüft wird an zwei Stellen.** Lokal lehnt ein `pre-commit`-Hook eine falsche Nachricht beim Commit ab; der Dev-Container richtet ihn ein. Im PR prüft die CI jeden Commit und den PR-Titel. Der PR-Titel zählt am meisten, weil er beim Squash-Merge zur Commit-Nachricht in `develop` wird. Hooks mit `--no-verify` zu umgehen ist nicht erlaubt.

Eine abgelehnte Nachricht korrigierst du mit `git commit --amend`, ältere Commits mit `git rebase -i` und `reword`.

### Signed-off-by (DCO)

Jeder neue Commit trägt die Zeile `Signed-off-by: Vorname Nachname <adresse>`. Damit bestätigst du das [Developer Certificate of Origin 1.1](https://developercertificate.org/): Du hast das Recht, den Beitrag unter der Lizenz des Projekts einzubringen.

- Git setzt die Zeile selbst: `git commit -s`. Für schon vorhandene Commits auf deinem Branch: `git rebase --signoff origin/develop`.
- Name und Adresse müssen zu Autor und Committer passen. Empfohlen ist deine GitHub-noreply-Adresse (`git config user.email`).
- Die Zeile setzt immer der Mensch, der den Commit verantwortet, nie ein Werkzeug.
- Lokal prüft der Hook `dco-signoff`, im PR eine Pflicht-Prüfung. Die Regel gilt für neue Beiträge; bestehende Commits bleiben, wie sie sind.

## Pull Requests

| Regel | Inhalt |
|---|---|
| Ein Issue, ein PR | Die Beschreibung nennt das Issue mit `Closes #…`. Der Link zur Trello-Story steht im Issue. |
| Titel | Conventional Commits auf Englisch, wie oben. Er wird beim Squash zur Commit-Nachricht. |
| Beschreibung | Deutsch, nach der Vorlage: Worum es geht (ein Satz, verständlich ohne Technikwissen), was sich für Nutzer ändert, wie getestet wurde, Auswirkungen. Bei Änderungen an der Oberfläche ein Screenshot. |
| Auswirkungen | Jedes Kästchen der Vorlage wird bewusst gesetzt oder leer gelassen. Für jedes gesetzte Kästchen steht eine Zeile Beschreibung darunter. Daraus entsteht der Abschnitt „Was sich nicht ändert“ der Release Notes. |
| Changelog | Jeder PR bringt ein Fragment mit (`changie new`), geschrieben auf Ebene der User Story: „Geräte lassen sich umbenennen“, nicht „PUT /devices ergänzt“. Ausnahme ist das Label `kein-changelog` für CI, Umbauten ohne Wirkung und Abhängigkeits-Updates ohne Sicherheitsbezug. |
| Doku | In der Vorlage ist „Doku angepasst“ oder „Doku nicht nötig“ angekreuzt. |
| Größe | Richtwert unter 400 geänderten Zeilen ohne generierte Dateien. Größere PRs begründen das in der Beschreibung. |
| Entwurf | Unfertiges ist ein Draft. Der Review beginnt erst nach „Ready for review“. |
| Reaktionszeit | Ein Review kommt innerhalb von drei Werktagen. Sonst sprich ihn im Showcase an. |

**Merge:** In `develop` nur Squash, in `master` nur Merge-Commit. Der Branch wird nach dem Merge gelöscht.

**Review:** Den Review übernimmt der Tech Lead. Solange nur eine Person reviewt, sichert die Selbstreview-Checkliste der Vorlage zusammen mit einem zusätzlichen unabhängigen Review die Qualität.

## Definition of Done

Ein Issue ist erledigt, wenn alles davon zutrifft:

- [ ] Der PR nennt das Issue (`Closes #…`), das Issue verweist auf die User Story.
- [ ] Titel und alle Commits folgen Conventional Commits und tragen `Signed-off-by`.
- [ ] Alle Pflicht-Prüfungen sind grün, auch Tests, Lint und Sicherheitsprüfungen.
- [ ] Neue oder geänderte Logik ist getestet; ein behobener Fehler hat einen Test, der ihn vorher gezeigt hat.
- [ ] Ein Changelog-Fragment liegt bei, oder der PR trägt begründet `kein-changelog`.
- [ ] Die Auswirkungen sind in der PR-Beschreibung angegeben.
- [ ] Die Doku ist angepasst, oder sie ist nachweislich nicht betroffen.
- [ ] Review oder Selbstreview ist abgeschlossen, alle Gespräche im PR sind aufgelöst.

Die User Story selbst ist fertig, wenn das Team im Showcase alle Punkte ihrer Checkliste „Fertig, wenn …“ abgehakt hat. Bei einem Hotfix geschieht das direkt auf der Live-Seite.

## Sprache

| Was | Sprache |
|---|---|
| Code, Bezeichner, Code-Kommentare, Log-Meldungen | Englisch |
| Commit-Nachrichten und PR-Titel | Englisch (Conventional Commits) |
| PR-Beschreibungen, Issues, Changelog-Fragmente | Deutsch |
| README, Handbuch, öffentliche Doku, ADRs | Deutsch |
| Texte in der Oberfläche | Deutsch, gesammelt in Sprachdateien |

Etablierte englische Fachbegriffe wie Pull Request, Deployment oder Release bleiben englisch. Das Glossar im Handbuch führt die Fachbegriffe in beiden Sprachen.

## Arbeiten mit KI-Werkzeugen

KI-Werkzeuge sind erlaubt und erwünscht. Für sie gelten dieselben Regeln wie für alle anderen Beiträge:

- Verantwortlich für jede Zeile ist die Person, die den PR öffnet. Review und Tests gelten unverändert.
- Zugangsdaten, personenbezogene Daten und interne Unterlagen der Organisation gehören in keinen Prompt an einen externen Dienst.
- Behauptungen in Doku, PR-Text und Changelog werden gegen Code, Messdaten oder Quelle geprüft und nicht ungeprüft übernommen.
- Generierter Code folgt den Architekturentscheidungen (`docs/adr/` im jeweiligen Repo). Wer davon abweichen will, schreibt eine neue Entscheidung und macht keine stille Ausnahme.
- Große generierte Änderungen werden in PRs aufgeteilt, die sich prüfen lassen.

**Keine KI-Hinweise und keine KI-Mitautoren.** Commits, PR-Titel und -Beschreibungen, Issues, Kommentare, Changelog und Release Notes enthalten keinen Hinweis auf ein KI-Werkzeug: keine Zeile „Generated with …“, kein Roboter-Emoji als Herkunftszeichen, keine `Co-authored-by`-Zeile für ein Werkzeug oder dessen Bot-Konto. Autor ist immer der Mensch, der den Commit verantwortet. Ein automatischer Review heißt in Texten „unabhängiger Review“, ohne Modell- oder Werkzeugnamen.

Geprüft wird das lokal vom Hook `ki-hinweise` und im PR von einer Pflicht-Prüfung über Commits, PR-Text und Changelog-Fragmente. Die Muster stehen an einer Stelle: [`ki-muster.txt`][muster]. Stell dein Werkzeug so ein, dass es solche Zeilen gar nicht erst schreibt. PRs öffnet immer ein Mensch; einen Coding-Agenten, der PRs unter eigenem Konto anlegt, nutzen wir dafür nicht.

## Sicherheit

Zugangsdaten, Schlüssel und `.env`-Dateien gehören nie in ein Repo. Ein Hook mit gitleaks hält sie beim Commit auf. Ist trotzdem etwas hineingeraten, melde es sofort dem Tech Lead, damit der Schlüssel ungültig gemacht wird; die Historie umzuschreiben reicht nicht.

Sicherheitslücken meldest du vertraulich, wie in der [Sicherheitsrichtlinie][security] beschrieben, nie in einem öffentlichen Issue.

## Hilfe

Wo welche Frage hingehört, steht in [SUPPORT.md][support].

[coc]: https://github.com/wilde-natur-org-gGmbH/.github/blob/main/CODE_OF_CONDUCT.md
[muster]: https://github.com/wilde-natur-org-gGmbH/.github/blob/main/ki-muster.txt
[security]: https://github.com/wilde-natur-org-gGmbH/.github/blob/main/SECURITY.md
[support]: https://github.com/wilde-natur-org-gGmbH/.github/blob/main/SUPPORT.md
