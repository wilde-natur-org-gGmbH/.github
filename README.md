---
owner: Tech Lead
last_reviewed: 2026-11-25
---

# .github

Gemeinsame Regeln, Vorlagen und Werkzeuge für alle Repos der wilde-natur.org gGmbH an einer Stelle statt als Kopie je Repo.

Dieses Repo ist **öffentlich**, weil GitHub Standarddateien der Organisation nur aus einem öffentlichen `.github`-Repo übernimmt. Hier steht deshalb nur Allgemeines: keine Namen von Servern, Konten oder Schlüsseln, keine internen Abläufe über das hinaus, was jemand für einen Beitrag wissen muss. Internes gehört ins Handbuch (`nala-handbook`).

**Keine Issues mit personenbezogenen Daten in diesem Repo.** Aufnahme und Abschied von Teammitgliedern, Zugänge und Kontaktdaten gehören in das private Repo `nala-handbook`; die Formulare „Onboarding“ und „Offboarding“ liegen deshalb dort und nicht hier.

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
| `LICENSE.md` | Stand der Lizenzfrage | dieses Repo |

**Wann GitHub die Standarddateien nimmt:** Nur wenn das jeweilige Repo selbst keine Datei dieser Art hat. Die Issue-Formulare gelten als Ganzes: Hat ein Repo einen eigenen Ordner `.github/ISSUE_TEMPLATE`, sieht es keines der Formulare von hier. `CONTRIBUTING.md` in `nala-ai-web` und `nala-infrastructure` ergänzt diese Datei und verweist am Anfang hierher.

## Gemeinsame Hooks

Zwei Hooks für die Stufe `commit-msg`. Beide nutzen nur die Python-Standardbibliothek.

| Hook-ID | Programm | Prüft |
|---|---|---|
| `ki-hinweise` | `hooks/ki_hinweise.py` | Die Commit-Nachricht enthält keinen Treffer aus `ki-muster.txt`: keine KI-Mitautoren, keine Zeilen „Generated with …“. |
| `dco-signoff` | `hooks/dco_signoff.py` | Die Nachricht trägt `Signed-off-by: Name <adresse>`, und eine dieser Zeilen passt zur Autor-Adresse. |

Einbinden in der `.pre-commit-config.yaml` eines Repos:

```yaml
default_install_hook_types: [pre-commit, commit-msg]
repos:
  - repo: https://github.com/wilde-natur-org-gGmbH/.github
    rev: <tag oder vollständiger Commit-SHA dieses Repos>
    hooks:
      - id: ki-hinweise
      - id: dco-signoff
```

Ein vollständiges Beispiel mit Conventional Commits, gitleaks und Lintern je Sprache steht in [`pre-commit/beispiel-config.yaml`](pre-commit/beispiel-config.yaml).

**Für Texte außerhalb von Commits**, etwa PR-Titel, PR-Beschreibung oder Changelog-Fragmente in der CI, lässt sich dasselbe Programm ohne `--commit-msg` aufrufen. Dann bleiben Zeilen mit `#` erhalten, weil sie in Markdown Überschriften sind:

```sh
python hooks/ki_hinweise.py pr-body.md .changes/unreleased/*.yaml
echo "$PR_TITLE" | python hooks/ki_hinweise.py -
```

Rückgabewert 0 heißt ohne Befund, 1 heißt Treffer; die Treffer stehen mit Zeile und Grund auf stderr.

**Muster ändern:** `ki-muster.txt` ist die einzige Liste. Wer ein Muster ergänzt, ergänzt in `tests/test_ki_hinweise.py` je ein Beispiel, das anschlagen muss, und eines, das durchgehen muss. Die Muster zielen auf Herkunftsangaben, nicht auf Erwähnungen: `docs: add CLAUDE.md import` geht durch, `Co-authored-by: Claude <…>` nicht.

**Tests:**

```sh
py -m unittest        # Windows
python -m unittest    # Linux, macOS, Dev-Container
```

**Wie `pre-commit` die Hooks installiert:** Mit `pip install .` aus diesem Repo. `pyproject.toml` baut daraus das Paket `nala_hooks` mit den Befehlen `ki-hinweise` und `dco-signoff` und legt `ki-muster.txt` in das Paket, damit der installierte Hook dieselbe Liste liest.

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
| Gruppen | Minor und Patch je Ökosystem in einem PR: npm, pip, GitHub Actions, Docker, OpenTofu-Provider, Ansible Galaxy, pre-commit-Hooks. Entwicklungsabhängigkeiten bilden eine eigene Gruppe, damit sie automatisch gemergt werden können. |
| Automatischer Merge | Minor und Patch bei Entwicklungsabhängigkeiten (npm `devDependencies`, `requirements-dev*.txt`), GitHub Actions, pre-commit-Hooks und Lock-Datei-Pflege, sobald die Pflicht-Prüfungen grün sind. Major nie. |
| Festnageln | GitHub Actions und Docker-Images auf Digest (`helpers:pinGitHubActionDigests`, `docker:pinDigests`) |
| Lock-Dateien | Pflege einmal im Monat (`:maintainLockFilesMonthly`, am Monatsersten vor 4 Uhr) |
| Sicherheitslücken | sofort, außerhalb des Zeitplans, Typ `fix(deps)`, Labels `dependencies` und `security` |
| Übersicht | Dependency Dashboard als Issue |
| Labels | `dependencies`, `no-changelog` |
| Commits | `chore(deps): …` (`:semanticCommits`) |

**Voraussetzungen im Repo, sonst greift das Preset nicht wie beschrieben:**

- Der Branch `develop` existiert. Ein Repo ohne `develop` setzt in seiner `renovate.json` zusätzlich `"baseBranchPatterns": ["$default"]`.
- Die Labels `dependencies`, `no-changelog` und `security` existieren.
- Das Ruleset verlangt grüne Pflicht-Prüfungen. Ohne sie könnte GitHub einen Renovate-PR auch bei roter CI automatisch mergen (Renovate-Doku zu `automerge`, geprüft am 25.11.2026).
- Für Sicherheits-PRs sind Dependency Graph und Dependabot Alerts eingeschaltet, und die Renovate-App darf Dependabot Alerts lesen. Die Version-Updates von Dependabot bleiben aus.
- Ein Sicherheits-PR trägt bewusst nicht `no-changelog`. Die Changelog-Prüfung verlangt also ein Fragment, das ein Mensch vor dem Merge ergänzt.

## Offene Platzhalter

Vor der Veröffentlichung zu füllen; alle sind im Text mit `[OFFEN: …]` markiert.

- [ ] Project Owner — Kontaktadresse für den Verhaltenskodex (`CODE_OF_CONDUCT.md`)
- [ ] Project Owner — Adresse für Sicherheitsmeldungen und Antwortfristen bestätigen (`SECURITY.md`)
- [ ] Project Owner — öffentlicher Kontaktweg der Organisation (`SUPPORT.md`, `profile/README.md`)
- [ ] Tech Lead — Link auf den Leitfaden „Arbeiten mit unseren Repos“ im Handbuch (`CONTRIBUTING.md`)
- [ ] Tech Lead — Tag oder Commit-SHA dieses Repos als `rev` in `pre-commit/beispiel-config.yaml`
- [ ] Project Owner — Lizenz festlegen (`LICENSE.md`)

## Lizenz

Noch nicht festgelegt, siehe [`LICENSE.md`](LICENSE.md).
