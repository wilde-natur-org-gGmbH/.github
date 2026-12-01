---
owner: Tech Lead
last_reviewed: 2026-12-01
---

# Sicherheitslücken melden

Diese Richtlinie gilt für alle Repos der wilde-natur.org gGmbH und für die Dienste rund um NALA, etwa die Website [nala-ai.org](https://nala-ai.org) und ihre API. Danke, dass du eine Lücke vertraulich meldest, statt sie öffentlich zu machen.

## So meldest du

**Bitte kein öffentliches Issue, keinen Pull Request und keinen Kommentar.** Eine öffentliche Meldung macht die Lücke bekannt, bevor sie geschlossen ist.

1. **Über GitHub (bevorzugt):** Im betroffenen Repo unter **Security → Advisories → Report a vulnerability**. Die Meldung sehen nur die Verantwortlichen des Repos. GitHub bietet diesen Weg nur für öffentliche Repos an.
2. **Per E-Mail:** Betrifft die Lücke ein Repo ohne diese Schaltfläche, die Website oder einen anderen Dienst, schreib an [OFFEN: Funktionsadresse für Sicherheitsmeldungen, zum Beispiel security@… (zuständig: Project Owner)].

Hilfreich sind:

- was betroffen ist (Repo und Commit, Adresse oder Komponente)
- wie sich die Lücke zeigen oder nachstellen lässt
- was ein Angreifer damit erreichen könnte
- ob und wie du erreichbar bist, falls wir nachfragen

Schick keine echten Zugangsdaten oder personenbezogenen Daten mit, auch keine, die du gefunden hast. Eine Beschreibung, wo sie zu finden sind, reicht.

## Was wir als Sicherheitslücke behandeln

- Zugangsdaten, Schlüssel oder Tokens, die im Code, in der Git-Historie, in Build-Artefakten oder auf der Website stehen
- Zugriff auf Daten oder Funktionen ohne die nötige Berechtigung, zum Beispiel auf geschützte Bereiche der Website oder der API
- Wege, Messwerte zu verfälschen oder fremde Daten einzuschleusen
- Einschleusen von Code oder Befehlen (zum Beispiel XSS, Injection)
- Schwachstellen in Abhängigkeiten, die in NALA tatsächlich ausnutzbar sind
- personenbezogene Daten, die öffentlich einsehbar sind

**Nicht** über diesen Weg, sondern als normales Issue:

- Fehler ohne Sicherheitsbezug, zum Beispiel falsch angezeigte Werte
- Hinweise aus automatischen Scannern ohne Beleg, dass die Lücke in NALA ausnutzbar ist
- fehlende Best Practices ohne konkreten Angriffsweg

## Was danach passiert

| Schritt | Ziel |
|---|---|
| Eingangsbestätigung | innerhalb von [OFFEN: Frist, Vorschlag 5 Werktage (zuständig: Project Owner)] |
| Erste Einschätzung (bestätigt oder nicht, Schweregrad) | innerhalb von [OFFEN: Frist, Vorschlag 10 Werktage (zuständig: Project Owner)] |
| Behebung | je nach Schweregrad; wir halten dich über den Stand auf dem Laufenden |
| Veröffentlichung | erst nach der Behebung und in Absprache mit dir; auf Wunsch nennen wir dich als Finder |

NALA wird überwiegend von Ehrenamtlichen betreut. Die Fristen sind Ziele, keine Zusagen.

## Bitte beachte

- Teste nur mit eigenen Konten und eigenen Daten. Lies, ändere oder lösche keine fremden Daten.
- Keine Last- oder Denial-of-Service-Tests und keine Angriffe auf die Messstationen oder das Funknetz.
- Gib uns Zeit, die Lücke zu schließen, bevor du darüber sprichst.

## Für das Team

Wer im Team eine Lücke findet oder einen geleakten Schlüssel bemerkt, meldet sie sofort dem Tech Lead. Der Schlüssel wird ungültig gemacht und erneuert; die Git-Historie umzuschreiben reicht nicht. Das Vorgehen steht im Runbook „Secret rotieren“ im internen Handbuch (`07-runbooks/08-secret-rotieren.md` im Repo `nala-handbook`, nur für Mitglieder sichtbar).
