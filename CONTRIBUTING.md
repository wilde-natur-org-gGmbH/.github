---
owner: Tech Lead
last_reviewed: 2026-11-25
---

# Mitmachen bei NALA

Diese Regeln gelten für alle Repos der wilde-natur.org gGmbH. Hat ein Repo eine eigene `CONTRIBUTING.md`, ergänzt sie diese Datei um das, was nur dort gilt.

Die ausführliche Fassung mit allen Befehlen steht im Handbuch im Leitfaden [„Arbeiten mit unseren Repos“][leitfaden]. Das Handbuch ist nur für Mitglieder des Teams sichtbar.

## Willkommen

Bei NALA arbeiten Menschen eine Zeit lang mit und ziehen dann weiter. Deshalb gehört alles, was du über NALA herausfindest, ins Repo oder ins Handbuch. Findest du eine Frage, die die Doku nicht beantwortet, ist das eine Lücke in der Doku: Leg dafür ein Issue an. Die erste Aufgabe für Neue ist meist genau so eine Stelle.

Für alle Beteiligten gilt der [Verhaltenskodex][coc].

## Wie Arbeit entsteht

Fachliches stimmt das Team auf seinem Board ab, Technisches steht auf GitHub. Eine Änderung nimmt diesen Weg:

| Schritt | Wo | Was passiert |
|---|---|---|
| 1. User Story | Board des Teams | Das Team beschreibt einen Wunsch aus Sicht der Nutzenden und gibt ihn frei, wenn er machbar ist. |
| 2. Issue | GitHub | Je technisches Arbeitspaket ein Issue mit Link auf die Story (Formular „Vorschlag“). |
| 3. Branch | lokal | Ein Branch je Issue, abgezweigt von `develop`, dem Standard-Branch. |
| 4. Pull Request | GitHub | PR nach `develop` mit ausgefüllter Vorlage und `Closes #…`. |
| 5. `develop` | GitHub, Staging | Nach grüner CI und Review wird per Squash gemergt. |
| 6. Abnahme | Showcase des Teams | Das Team sieht sich an, was in `develop` liegt, und gibt es frei. Was nicht freigegeben ist, nimmt ein Revert-PR vor dem Release wieder aus `develop` heraus. |
| 7. Release vorbereiten | GitHub | Der Workflow `release-vorbereiten` öffnet den PR `chore(release): prepare <version>` nach `develop`: zusammengefasster Changelog und neue Versionsnummer. Er wird per Squash gemergt. |
| 8. Release | GitHub | Der Squash-Commit aus Schritt 7 startet den Workflow erneut. Er legt `release/<version>` an und öffnet selbst den PR `chore(release): <version>` nach `master`, mit den Release Notes in der Beschreibung. Gemergt wird mit Merge-Commit. |
| 9. Deployment | GitHub Actions | Nach jedem Push auf `master` deployt die CI nach grünen Prüfungen und nach Freigabe im Environment `production`. Der Release-Workflow setzt danach Tag und GitHub-Release und prüft, ob die neue Version live ist. |

Von `master` zurück nach `develop` wird **nie** gemergt. Das ist möglich, weil alles, was auf `master` landet, vorher schon in `develop` war oder als Cherry-Pick dorthin kommt.

**Hotfix:** Ein Fehler auf der Live-Seite, der sofort behoben werden muss, nimmt einen kürzeren Weg. Branch `hotfix/…` von `master`, PR auf `master`, Release ohne Showcase. Der Workflow `release-vorbereiten` mit Art `hotfix` legt den Release-Commit `chore(release): <version>` (Version N+1, Changelog) auf den Hotfix-Branch. Nach dem Merge bringt ein Cherry-Pick-PR nach `develop` (Squash) den Fix **und** den Release-Commit, damit `develop` immer die zuletzt veröffentlichte Version kennt.

**Release nach einem Hotfix:** Normalerweise hat `release/<version>` keine eigenen Commits. Nur wenn `master` Änderungen enthält, die auf `develop` fehlen, legt der Workflow genau einen Merge-Commit `master` → `release/<version>` an. Das trifft nach jedem Hotfix zu, weil dann auch `master` Version und Changelog geändert hat. Konflikte im Changelog und in den Versionsdateien löst der Workflow zugunsten von `develop`; jeder andere Konflikt bricht den Lauf ab. Der Merge-Commit liegt nur auf `release/<version>`, nach `develop` wird auch dann nicht gemergt.

**Rollback und Revert:** Ein Rollback auf der Live-Seite ist ein Hotfix auf einem Branch `hotfix/revert-<thema>` von `master`. Ein Revert auf `develop`, etwa nach dem Showcase, ist ein normaler PR nach `develop`. Beide entstehen lokal mit `git revert -s --no-edit <sha>`; danach ändert `git commit --amend -s` die erste Zeile in `revert(<bereich>): <titel>`. Einen Weg von `revert/…` nach `master` gibt es nicht.

Versionen sind Kalenderversionen `JJJJ.M.N`, der Monat ohne führende Null, zum Beispiel `2026.12.1`.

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
| `release/` | Release-PR, legt nur der Release-Workflow an; eigene Commits nur nach einem Hotfix (ein Merge-Commit von `master`) |
| `revert/` | Rücknahme eines gemergten PRs auf `develop`, zum Beispiel nach dem Showcase; ein Rollback auf `master` heißt `hotfix/revert-<thema>` |
| `inhalte` | Textänderungen aus dem Redaktionssystem, ohne Code |

Auf `master` und `develop` pusht niemand direkt. Beide Branches sind geschützt und nehmen Änderungen nur über einen PR mit grüner CI an.

## Commit-Nachrichten

Jeder Commit in jedem Repo folgt [Conventional Commits](https://www.conventionalcommits.org/de/v1.0.0/). Das gilt für Menschen, Werkzeuge und Bots.

**Format:** `<typ>(<bereich>): <beschreibung>`. Englisch, im Imperativ, klein geschrieben, ohne Punkt am Ende, Kopfzeile höchstens 72 Zeichen.

| Teil | Erlaubt |
|---|---|
| Typ | `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert` |
| Bereich in `nala-ai-web` | `frontend`, `backend`, `ttn`, `api`, `docs`, `deps`, `ci`, `release` (nur Release-Workflow); Lizenzprüfung und SBOM laufen unter `ci` |
| Bereich in `nala-infrastructure` | `tofu`, `ansible`, `ttn`, `grafana`, `dns`, `ci`, `deps` |
| Inkompatible Änderung | `!` nach dem Typ, zum Beispiel `feat(api)!: …`, oder Fußzeile `BREAKING CHANGE: …` |
| Verweis auf ein Issue | Fußzeile `Refs: #123` oder `Closes: #123` |

| Gut | Schlecht | Warum schlecht |
|---|---|---|
| `feat(frontend): show firmware version in device list` | `Firmware-Version angezeigt` | kein Typ, Deutsch, kein Imperativ |
| `fix(backend): reject empty device names` | `fix: Fixed bug.` | Vergangenheit, Großbuchstabe, Punkt, sagt nichts |
| `docs: describe calibration mode` | `update` | kein Typ, keine Aussage |

**Geprüft wird an zwei Stellen.** Lokal lehnt ein `pre-commit`-Hook eine falsche Nachricht beim Commit ab; der Dev-Container richtet ihn ein. Im PR prüft die CI jeden Commit und den PR-Titel. Der PR-Titel zählt am meisten, weil er beim Squash-Merge zur Commit-Nachricht in `develop` wird. Hooks mit `--no-verify` zu umgehen ist nicht erlaubt.

Eine abgelehnte Nachricht korrigierst du mit `git commit --amend -s`, ältere Commits mit `git rebase -i` und `reword`.

### Signed-off-by (DCO)

Jeder neue Commit trägt die Zeile `Signed-off-by: Vorname Nachname <adresse>`. Damit bestätigst du das [Developer Certificate of Origin 1.1](https://developercertificate.org/): Du hast das Recht, den Beitrag unter der Lizenz des Projekts einzubringen.

- Git setzt die Zeile selbst: `git commit -s`. Für schon vorhandene Commits auf deinem Branch: `git rebase --signoff origin/develop`.
- Name und Adresse müssen zu Autor und Committer passen. Empfohlen ist deine GitHub-noreply-Adresse (`git config user.email`).
- Die Zeile setzt immer der Mensch, der den Commit verantwortet, nie ein Werkzeug.
- Lokal prüft der Hook `dco-signoff`, im PR eine Pflicht-Prüfung. Die Regel gilt für neue Beiträge; bestehende Commits bleiben, wie sie sind.
- Einen Commit nimmst du lokal mit `git revert -s --no-edit <sha>` zurück und änderst danach mit `git commit --amend -s` die erste Zeile in `revert(<bereich>): <titel>`. Die Schaltfläche „Revert“ auf GitHub setzt keine Zeile `Signed-off-by` und wird nicht benutzt. Der Hook `revert-nachricht` erklärt die Schritte, wenn die Standardzeile `Revert "…"` stehen geblieben ist.

**Ausnahmen:**

| Fall | Was geprüft wird |
|---|---|
| Commits der Bots Renovate und `github-actions[bot]` | keine Zeile `Signed-off-by` nötig |
| Release-PRs (`release/*` oder `develop` nach `master`) und Hotfix-PRs, auch ein Rollback von `hotfix/revert-<thema>` | nur der PR-Titel; die Commits eines Release-PRs wurden schon geprüft, als sie nach `develop` kamen, die eines Hotfix-PRs werden im Cherry-Pick-PR nach `develop` geprüft |
| PRs, die vor der Einführung der Regel geöffnet wurden | nur der PR-Titel |

## Pull Requests

| Regel | Inhalt |
|---|---|
| Ein Issue, ein PR | Die Beschreibung nennt das Issue mit `Closes #…`. Der Link zur User Story steht im Issue. |
| Titel | Conventional Commits auf Englisch, wie oben. Er wird beim Squash zur Commit-Nachricht. |
| Beschreibung | Deutsch, nach der Vorlage: Worum es geht (ein Satz, verständlich ohne Technikwissen), was sich für Nutzer ändert, wie getestet wurde, Auswirkungen. Bei Änderungen an der Oberfläche ein Screenshot. |
| Auswirkungen | Angekreuzt heißt betroffen, mit einer Zeile Beschreibung darunter. Nicht angekreuzt heißt geprüft und nicht betroffen; das bestätigt der Haken „Auswirkungen geprüft“ in der Selbstreview, ohne ihn ist die Vorlage nicht fertig. Aus den nicht angekreuzten Punkten entsteht der Abschnitt „Was sich nicht ändert“ der Release Notes. |
| Changelog | Jeder PR bringt ein Fragment mit (`changie new`), geschrieben auf Ebene der User Story: „Geräte lassen sich umbenennen“, nicht „PUT /devices ergänzt“. Ausnahme ist das Label `no-changelog` für CI, Umbauten ohne Wirkung und Abhängigkeits-Updates ohne Sicherheitsbezug. |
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
- [ ] Ein Changelog-Fragment liegt bei, oder der PR trägt begründet `no-changelog`.
- [ ] Die Auswirkungen sind in der PR-Beschreibung angegeben.
- [ ] Die Doku ist angepasst, oder sie ist nachweislich nicht betroffen.
- [ ] Was im Betrieb läuft, ist übergabefähig beschrieben (Abschnitt „Übergabefähigkeit“).
- [ ] Review oder Selbstreview ist abgeschlossen, alle Gespräche im PR sind aufgelöst.

Die User Story selbst ist fertig, wenn das Team im Showcase alle Punkte ihrer Checkliste „Fertig, wenn …“ abgehakt hat. Bei einem Hotfix geschieht das direkt auf der Live-Seite.

## Übergabefähigkeit

Technische Leitung und Entwicklungsteam von NALA wechseln, und das wird wieder geschehen. Wer eine Rolle übernimmt, findet alles, was der Betrieb braucht, im Repo und im Handbuch, ohne jemanden fragen zu müssen. Was nur in einem Kopf, einem Chat, einer Mail oder auf einer Trello-Karte steht, gilt als nicht vorhanden.

Wer etwas einrichtet oder ändert, das im Betrieb läuft (geplanter Workflow, Sicherung, Alarm, Token, Dienstkonto, Zugang zu einem externen Dienst), schreibt es im selben Zug auf: im README des betroffenen Ordners im selben Pull Request, im Handbuch in einem zugehörigen Pull Request in `nala-handbook`, beide gegenseitig verlinkt. Festzuhalten ist:

- was es tut und wo es läuft;
- welche Zugänge es braucht, wo sie liegen und wann sie ablaufen: Name und Ablageort, nie der Wert;
- woran man merkt, dass es nicht mehr läuft, und wer dann benachrichtigt wird; fehlt so eine Meldung, steht das als offener Punkt dabei;
- wie man es erneuert, repariert oder wiederherstellt, in Schritten, die jemand ohne Vorwissen ausführen kann;
- wer zuständig ist, als Rolle. Steht irgendwo ein Personenname oder Login (etwa als Empfänger eines Alarms), nennt das Runbook „Person verlässt das Team“ die Stelle.

Den Überblick gibt das Handbuch (`nala-handbook`, privat, nur für das Team), die Einzelheiten das README im jeweiligen Ordner. Beispiel: die Grafana-Sicherung, beschrieben in Handbuch 6.5 (Abschnitt Grafana) und in `grafana/README.md` in `nala-infrastructure`.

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
[leitfaden]: https://github.com/wilde-natur-org-gGmbH/nala-handbook/blob/main/02-arbeitsweise/00-arbeiten-mit-unseren-repos.md
