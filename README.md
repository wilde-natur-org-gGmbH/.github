---
owner: Tech Lead
last_reviewed: 2026-12-01
---

# .github

<!-- Workflow-Badges eines privaten Repos zeigt GitHub nur Personen mit Zugriff auf dieses Repo; nach der Veröffentlichung sieht ihn jeder. -->
[![ci](https://github.com/wilde-natur-org-gGmbH/.github/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/wilde-natur-org-gGmbH/.github/actions/workflows/ci.yml)

Gemeinsame Regeln, Vorlagen und Werkzeuge für alle Repos der wilde-natur.org gGmbH an einer Stelle statt als Kopie je Repo.

Dieses Repo wird **öffentlich**, weil GitHub Standarddateien der Organisation nur aus einem öffentlichen `.github`-Repo übernimmt. Hier steht deshalb nur Allgemeines: keine Namen von Servern, Konten oder Schlüsseln, keine internen Abläufe über das hinaus, was jemand für einen Beitrag wissen muss. Internes gehört ins Handbuch (`nala-handbook`).

**Keine Issues mit personenbezogenen Daten in diesem Repo.** Aufnahme und Abschied von Teammitgliedern, Zugänge und Kontaktdaten gehören in das private Repo `nala-handbook`; die Formulare „Onboarding“ und „Offboarding“ liegen deshalb dort und nicht hier.

## Stand

Geprüft am Dienstag, 01.12.2026, über die GitHub-API:

- Das Repo ist noch **privat**. Solange das so ist, übernimmt GitHub die Standarddateien nicht in andere Repos, und das Profil erscheint nicht auf der Startseite der Organisation. Verlinkte Dateien sehen nur Mitglieder der Organisation mit Zugriff auf dieses Repo.
- Der Badge oben ist rot, solange Platzhalter offen sind: Die Prüfung `placeholders` schlägt mit Absicht fehl, bis die Liste unter „Vor der Veröffentlichung ausfüllen“ abgearbeitet ist. Pflicht für den Merge sind nur `pre-commit`, `tests (Python 3.9)` und `tests (Python 3.13)`; die waren auf `main` grün.

## Inhalt

| Datei | Wofür | Wo sie wirkt |
|---|---|---|
| `profile/README.md` | öffentliches Profil der Organisation | Startseite der Organisation auf GitHub |
| `CONTRIBUTING.md` | wie Arbeit entsteht, Branches, Commits, PRs, Definition of Done, Sprache, KI-Werkzeuge | jedes Repo ohne eigene Datei |
| `CODE_OF_CONDUCT.md` | Verhaltenskodex (Contributor Covenant 2.1, deutsch) | jedes Repo ohne eigene Datei |
| `SECURITY.md` | vertraulicher Meldeweg für Sicherheitslücken | jedes Repo ohne eigene Datei |
| `SUPPORT.md` | wohin welche Frage gehört | jedes Repo ohne eigene Datei |
| `.github/ISSUE_TEMPLATE/` | Formulare „Fehler“ und „Vorschlag“ und `config.yml` | jedes Repo ohne eigenen Ordner `.github/ISSUE_TEMPLATE` |
| `.github/PULL_REQUEST_TEMPLATE.md` | PR-Vorlage mit Abschnitt „Auswirkungen“ | jedes Repo ohne eigene Vorlage |
| `ki-muster.txt` | verbotene KI-Hinweise in Commits und Texten, ein regulärer Ausdruck je Zeile | Hook `ki-hinweise` und Prüfungen in der CI |
| `.pre-commit-hooks.yaml`, `hooks/`, `pyproject.toml` | gemeinsame `pre-commit`-Hooks | Repos, die sie in ihrer `.pre-commit-config.yaml` einbinden |
| `pre-commit/beispiel-config.yaml` | Beispiel, wie ein Repo die Hooks kombiniert | Vorlage zum Kopieren |
| `renovate-config.json` | gemeinsames Renovate-Preset | Repos, die es in ihrer Renovate-Konfiguration erweitern |
| `LICENSE.md` | Stand der Lizenzfrage und Vorschlag für dieses Repo | dieses Repo |
| `.pre-commit-config.yaml`, `.markdownlint.jsonc`, `.github/workflows/ci.yml` | Prüfungen dieses Repos: Tests der Hooks, gitleaks, markdownlint, offene Platzhalter | dieses Repo |

**Wann GitHub die Standarddateien nimmt:** Nur wenn das jeweilige Repo selbst keine Datei dieser Art hat. Die Issue-Formulare gelten als Ganzes: Hat ein Repo einen eigenen Ordner `.github/ISSUE_TEMPLATE`, sieht es keines der Formulare von hier. `CONTRIBUTING.md` in `nala-ai-web` und `nala-infrastructure` ergänzt diese Datei und verweist am Anfang hierher.

## Gemeinsame Hooks

Drei Hooks für die Stufe `commit-msg`. Alle nutzen nur die Python-Standardbibliothek.

| Hook-ID | Programm | Prüft |
|---|---|---|
| `ki-hinweise` | `hooks/ki_hinweise.py` | Die Commit-Nachricht enthält keinen Treffer aus `ki-muster.txt`: keine KI-Mitautoren, keine Zeilen „Generated with …“. |
| `dco-signoff` | `hooks/dco_signoff.py` | Die Nachricht trägt `Signed-off-by: Name <adresse>`, und eine dieser Zeilen passt zur Autor-Adresse. |
| `revert-nachricht` | `hooks/revert_nachricht.py` | Die Kopfzeile ist nicht die Standardnachricht `Revert "…"` von `git revert`. Steht sie noch da, erklärt der Hook, wie `git commit --amend -s` sie in `revert(<bereich>): <titel>` ändert, und schlägt die neue Zeile vor. `git revert` selbst ruft keine `commit-msg`-Hooks auf; der Hook greift beim Nachbessern. |

Einbinden in der `.pre-commit-config.yaml` eines Repos:

```yaml
default_install_hook_types: [pre-commit, commit-msg]
repos:
  - repo: https://github.com/wilde-natur-org-gGmbH/.github
    rev: <tag oder vollständiger Commit-SHA dieses Repos>
    hooks:
      - id: ki-hinweise
      - id: dco-signoff
      - id: revert-nachricht
```

Ein vollständiges Beispiel mit Conventional Commits, gitleaks und Lintern je Sprache steht in [`pre-commit/beispiel-config.yaml`](pre-commit/beispiel-config.yaml).

**Für Texte außerhalb von Commits**, etwa PR-Titel, PR-Beschreibung oder Changelog-Fragmente in der CI, lässt sich dasselbe Programm ohne `--commit-msg` aufrufen. Dann bleiben Zeilen mit `#` erhalten, weil sie in Markdown Überschriften sind:

```sh
python hooks/ki_hinweise.py pr-body.md .changes/unreleased/*.yaml
echo "$PR_TITLE" | python hooks/ki_hinweise.py -
```

Rückgabewert 0 heißt ohne Befund, 1 heißt Treffer; die Treffer stehen mit Zeile und Grund auf stderr.

**Was der Hook `dco-signoff` selbst ausnimmt und was die CI übernimmt.** Ein `commit-msg`-Hook sieht nur die Nachricht und den Autor, nicht den PR. Deshalb sind die Ausnahmen aufgeteilt:

| Fall | Wer entscheidet | Regel |
|---|---|---|
| Commits der Bots Renovate und `github-actions[bot]` | Hook (über die Autor-Adresse) und CI | keine Zeile `Signed-off-by` nötig |
| Merge-Commits, `fixup!`, `squash!`, `amend!` | Hook | ausgenommen; sie landen nicht in dieser Form auf einem geschützten Branch |
| Release-PRs (`release/*` oder `develop` nach `master`) und Hotfix-PRs, auch ein Rollback von `hotfix/revert-<thema>` | CI-Prüfung des jeweiligen Repos | nur der PR-Titel wird geprüft; die Commits kommen im Release oder im Cherry-Pick-PR nach `develop` durch die volle Prüfung |
| PRs, die vor der Einführung der Regel geöffnet wurden | CI-Prüfung des jeweiligen Repos | nur der PR-Titel |
| Reverts | niemand | keine Ausnahme; lokal mit `git revert -s --no-edit <sha>` erzeugen, danach `git commit --amend -s` mit der Kopfzeile `revert(<bereich>): <titel>`. `dco-signoff` erklärt das bei einem `Revert "…"` ohne Zeile, `revert-nachricht` bei einer stehen gebliebenen Standardzeile |

**Muster ändern:** `ki-muster.txt` ist die einzige Liste. Wer ein Muster ergänzt, ergänzt in `tests/test_ki_hinweise.py` je ein Beispiel, das anschlagen muss, und eines, das durchgehen muss. Die Muster zielen nur auf Identitäten von Werkzeugen: E-Mail-Domains der Anbieter, Bot-Konten, Aufgaben-Links und Zeilen „Generated with …“ am Zeilenanfang. Vornamen von Menschen zählen nie, auch wenn ein Werkzeug so heißt, und ein Produktname allein ist kein Hinweis: `Signed-off-by: Jules Verne <jules@example.org>` geht durch, ebenso `docs: add CLAUDE.md import`; `Co-Authored-By: Claude Opus 4.5 <noreply@anthropic.com>` nicht. Diese Datei ist die Vorlage für alle Repos. Ein Repo, das die Liste in seiner CI braucht, hält eine eigene, dort geprüfte Kopie, damit eine Änderung hier keine laufende Prüfung verschiebt. Eine Änderung an den Musterzeilen geht deshalb in jedes dieser Repos mit eigenem PR, und die Musterzeilen bleiben überall gleich; die Kopie nennt in ihrem Kopf, wie man sie mit dieser Datei vergleicht.

**Tests:**

```sh
py -m unittest        # Windows
python -m unittest    # Linux, macOS, Dev-Container
```

**Wie `pre-commit` die Hooks installiert:** Mit `pip install .` aus diesem Repo. `pyproject.toml` baut daraus das Paket `nala_hooks` mit den Befehlen `ki-hinweise`, `dco-signoff` und `revert-nachricht` und legt `ki-muster.txt` in das Paket, damit der installierte Hook dieselbe Liste liest.

## Renovate-Preset

Ein Repo übernimmt das Preset in seiner `renovate.json`:

```json
{
  "$schema": "https://docs.renovatebot.com/renovate-schema.json",
  "extends": ["local>wilde-natur-org-gGmbH/.github:renovate-config"]
}
```

`local>` heißt: von derselben Plattform wie das Repo, auf github.com also gleichbedeutend mit `github>`. Renovate schlägt genau diese Zeile beim Onboarding eines neuen Repos von selbst vor, weil es in der Organisation nach `.github/renovate-config.json` sucht (Renovate-Doku „Config Presets“, geprüft am 25.11.2026).

| Regel | Einstellung im Preset |
|---|---|
| Ziel-Branch | `baseBranchPatterns: ["develop"]` (früher `baseBranches`) |
| Zeitplan | Sonntag 20 Uhr bis Montag 6 Uhr, Zeitzone Europe/Berlin; landet vor dem Showcase am Montag |
| Gruppen | Minor und Patch je Ökosystem in einem PR: npm, pip, GitHub Actions, Docker, OpenTofu-Provider, Ansible Galaxy, pre-commit-Hooks. Entwicklungsabhängigkeiten bilden eine eigene Gruppe, damit ein roter Laufzeit-PR die Werkzeuge nicht aufhält. Die Gruppennamen sind schlichte englische Wörter ohne Klammern und Umlaute (zum Beispiel `npm dev minor and patch`), damit Branch-Namen und PR-Titel sauber bleiben. |
| Wartezeit | Eine neue Version wird erst vorgeschlagen, wenn sie mindestens drei Tage alt ist (`minimumReleaseAge` mit `internalChecksFilter: strict`). Jüngere Versionen bekommen gar keinen PR, deshalb kann auch der automatische Merge die Wartezeit nicht überspringen. Sicherheitsupdates warten nicht. Bei der Lock-Datei-Pflege hängt die Wartezeit davon ab, ob der Paketmanager sie selbst durchsetzt (Renovate-Doku „Minimum Release Age“, geprüft am 01.12.2026). |
| Automatischer Merge | Siehe die Tabelle darunter. Gemergt wird über die Auto-Merge-Funktion von GitHub (`platformAutomerge`) mit Squash, sobald die Pflicht-Prüfungen des Rulesets grün sind. |
| Festnageln | GitHub Actions und Docker-Images auf Digest (`helpers:pinGitHubActionDigests`, `docker:pinDigests`) |
| Lock-Dateien | Pflege einmal im Monat (`:maintainLockFilesMonthly`, am Monatsersten vor 4 Uhr) |
| Sicherheitslücken | sofort, außerhalb des Zeitplans und ohne Wartezeit, Typ `fix(deps)`, Labels `dependencies` und `security`. Quellen: die Dependabot-Alerts des Repos (`vulnerabilityAlerts`) und zusätzlich die Datenbank osv.dev (`osvVulnerabilityAlerts`; in Renovate 44 als experimentell markiert). Höchstens fünf Sicherheits-PRs gleichzeitig offen (`vulnerabilityAlerts.prConcurrentLimit`), zusätzlich zu den übrigen PRs |
| Übersicht | Dependency Dashboard als Issue |
| Labels | `dependencies`, `no-changelog` |
| Commits | `chore(deps): …` (`:semanticCommits`) |

Welche Updates automatisch gemergt werden:

| Update | Automatischer Merge | Grund |
|---|---|---|
| Minor, Patch, Digest, Pin (alle Ökosysteme, Laufzeit wie Entwicklung) | ja; Minor und Patch nur, wenn Renovate sie nicht als inkompatibel einstuft (Zeile `0.x`) | geringes Risiko; die Pflicht-Prüfungen und die drei Tage Wartezeit fangen den Rest ab |
| Lock-Datei-Pflege (monatlich) | ja | ändert nur transitive Versionen innerhalb der erlaubten Bereiche |
| Sicherheitsupdate, kein Major | ja, ohne Wartezeit und außerhalb des Zeitplans | eine bekannte Lücke soll nicht bis zum nächsten Review offen bleiben |
| Major, auch als Sicherheitsupdate | nein, Label `major` | Breaking Changes; ein neues Major eines Frameworks oder einer Laufzeit braucht vorher eine ADR (`docs/adr/README.md` in `nala-ai-web`) |
| Minor und Patch einer `0.x`-Version bei npm-Paketen und Paketen mit Versionierung `semver` | nein | Renovate wertet sie als möglicherweise inkompatibel (`matchIsBreaking`), weil Semantic Versioning unter 1.0 jede Änderung erlaubt. Für Python-Pakete und Ansible (PEP 440), Docker-Images, OpenTofu-Provider und GitHub Actions gilt das nicht; dort entscheidet allein die Update-Art. |

Die Einstellungen von `vulnerabilityAlerts` setzt Renovate mit Vorrang vor allen `packageRules` durch. `automerge` steht deshalb bewusst nicht dort, sonst würden auch Major-Sicherheitsupdates automatisch gemergt. Ob ein Sicherheitsupdate gemergt wird, entscheidet seine Update-Art in den `packageRules` (Renovate-Quellcode `lib/workers/repository/init/vulnerability.ts`, `force`, geprüft am 01.12.2026).

**Voraussetzungen im Repo, sonst greift das Preset nicht wie beschrieben:**

- Der Branch `develop` existiert. Ein Repo ohne `develop` setzt in seiner `renovate.json` zusätzlich `"baseBranchPatterns": ["$default"]`.
- Die Labels `dependencies`, `no-changelog`, `security` und `major` existieren.
- Das Ruleset verlangt grüne Pflicht-Prüfungen, und „Allow auto-merge“ ist in den Repo-Einstellungen an. Ohne Pflicht-Prüfungen könnte GitHub einen Renovate-PR auch bei roter CI automatisch mergen (Renovate-Doku zu `automerge` und `platformAutomerge`, geprüft am 01.12.2026). Ein Repo ohne Pflicht-Prüfungen schaltet den automatischen Merge in seiner `renovate.json` ab, bis das Ruleset steht: `"lockFileMaintenance": {"automerge": false}` und als letzte Regel `"packageRules": [{"matchPackageNames": ["*"], "automerge": false}]`. Ein einfaches `"automerge": false` auf oberster Ebene reicht nicht, weil die `packageRules` des Presets es überschreiben.
- Squash ist als Merge-Art erlaubt (`automergeStrategy: squash`).
- Für Sicherheits-PRs sind Dependency Graph und Dependabot Alerts im Repo eingeschaltet, und die Renovate-App darf Dependabot Alerts lesen (Berechtigung `vulnerability_alerts: read`, geprüft am 01.12.2026). `vulnerabilityAlerts` wirkt nur mit eingeschalteten Dependabot Alerts. Die Version-Updates und die Sicherheits-PRs von Dependabot bleiben aus, sonst entstehen doppelte PRs.
- Pull Requests von Renovate brauchen kein Changelog-Fragment, auch Sicherheitsupdates nicht. In `nala-ai-web` listen die Release Notes Sicherheitsupdates von Renovate in einem eigenen Abschnitt (CONTRIBUTING.md dort, „Changelog-Fragmente“).

## Vor der Veröffentlichung ausfüllen

Dieses Repo wird öffentlich. Vorher muss alles in dieser Liste erledigt sein; die Prüfung `placeholders` in der CI schlägt fehl, solange irgendwo im Repo ein offener Platzhalter oder eine To-do-Markierung steht (Suchmuster in `.github/workflows/ci.yml`, Job `placeholders`). Diese Liste ist vollständig: Jeder Platzhalter im Repo steht hier mit Datei und Zuständigkeit, und jeder Platzhalter im Text nennt selbst, wer ihn füllt (Stand Dienstag, 01.12.2026).

| Platzhalter | Datei | Was gebraucht wird | Zuständig |
|---|---|---|---|
| Funktionsadresse für Meldungen zum Verhaltenskodex | `CODE_OF_CONDUCT.md`, Abschnitt „Durchsetzung“ | eine Adresse der Organisation, die nicht an einer Person hängt und die der Project Owner liest | Project Owner |
| Lizenz des übernommenen Textes des Verhaltenskodex | `CODE_OF_CONDUCT.md`, Kommentar am Anfang | schriftliche Auskunft der Maintainer des Contributor Covenant, oder ein anderer Kodex mit ausdrücklicher Lizenz. Weder das Repo der Quelle noch die Seite der Version 2.1 noch die FAQ nennen eine Lizenz für den Text (geprüft 25.11. und 01.12.2026) | Tech Lead |
| Funktionsadresse für Sicherheitsmeldungen | `SECURITY.md`, „So meldest du“ | eine Adresse, die mindestens Tech Lead und Project Owner lesen | Project Owner |
| Fristen für Eingangsbestätigung und erste Einschätzung | `SECURITY.md`, „Was danach passiert“ | Bestätigung oder Änderung der Vorschläge 5 und 10 Werktage | Project Owner |
| Öffentlicher Kontaktweg der Organisation | `SUPPORT.md`, `profile/README.md` | Adresse oder Formular, über das Ideen, Fragen zu Messwerten und Anfragen zum Mitmachen ankommen; beide Dateien bekommen denselben Wert | Project Owner |
| Reicht das DCO für Beiträge, die vor der Lizenzwahl entstehen? | `LICENSE.md`, „Beiträge bis dahin“ | Einschätzung, gegebenenfalls mit Rechtsberatung | Project Owner |
| Commit-SHA des Tags `v0.1.0` als `rev` | `pre-commit/beispiel-config.yaml` | keine Eingabe von außen: den Tag nach dem Merge dieses Pull Requests auf `main` anlegen, dann den SHA eintragen | Tech Lead |

Dazu kommen Schritte ohne Platzhalter im Text:

- [ ] Project Owner — Lizenz für dieses Repo entscheiden; der Vorschlag steht in [`LICENSE.md`](LICENSE.md) (MIT für Code, CC BY 4.0 für Texte), danach die dort genannten Schritte.
- [ ] Tech Lead — „Private vulnerability reporting“ in diesem Repo und in jedem weiteren öffentlichen Repo einschalten (Settings → Code security). Ohne diese Einstellung fehlt die Schaltfläche „Report a vulnerability“, auf die `SECURITY.md` verweist.
- [ ] Tech Lead — CI dieses Repos grün, auch `placeholders`.
- [ ] Tech Lead — diesen Abschnitt entfernen.

## Mitmachen

Änderungen kommen per Pull Request nach `main` und werden mit Squash gemergt; die Regeln stehen in [`CONTRIBUTING.md`](CONTRIBUTING.md). Vor dem Push lokal prüfen:

```sh
pre-commit install                  # einmal: Hooks für Commit und Commit-Nachricht
pre-commit run --all-files          # gitleaks, markdownlint, YAML, JSON, Leerzeichen
py -m unittest                      # Tests der Hooks; unter Linux und macOS python -m unittest
```

Eine Änderung an `ki-muster.txt` oder an einem Hook betrifft alle Repos, die ihn einbinden; der Abschnitt „Gemeinsame Hooks“ beschreibt, was dann zusätzlich zu tun ist. Entscheidungen, die die ganze Organisation betreffen, stehen als ADRs in [`nala-ai-web/docs/adr/`](https://github.com/wilde-natur-org-gGmbH/nala-ai-web/tree/develop/docs/adr); dieses Repo hat keine eigenen.

## Lizenz

Lizenz: noch nicht festgelegt, Entscheidung offen. Der Vorschlag für dieses Repo steht in [`LICENSE.md`](LICENSE.md); er gilt erst, wenn der Project Owner ihn bestätigt.

## Kontakt

| Anliegen | Rolle | Weg |
|---|---|---|
| Hooks, Renovate-Preset, Vorlagen, CI dieses Repos | Tech Lead | Issue oder Pull Request in diesem Repo |
| Meldeadressen, Lizenz, Veröffentlichung des Repos | Project Owner | über den Tech Lead |
| Sicherheitslücke | Tech Lead | vertraulich nach [`SECURITY.md`](SECURITY.md), nie in einem Issue |
