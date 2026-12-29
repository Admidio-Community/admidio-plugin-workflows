# Release plan / Freigabeplan

AC-CI-04 · `v1.3.0` · **Approved for version-specific publication / Zur versionsspezifischen Veröffentlichung freigegeben**. See / Siehe [GitHub Releases](https://github.com/Admidio-Community/admidio-plugin-workflows/releases).

## Review baseline / Prüfgrundlage

| Item / Merkmal | Evidence / Nachweis |
|---|---|
| Development PR / Entwicklungs-PR | [#3](https://github.com/Admidio-Community/admidio-plugin-workflows/pull/3) (merged / gemergt) |
| Verified implementation commit / Geprüfter Implementierungs-Commit | [cc9fe7a](https://github.com/Admidio-Community/admidio-plugin-workflows/commit/cc9fe7a3b22796983988703d5725fc147b52932c) |
| Merged implementation / Gemergte Implementierung | `947c67d092811d173157bc0eb75331dcfc5a2d0e` (15/15 main CI jobs / CI-Jobs) |
| Existing v1 and v1.2.0 / Bestehende Tags | `491ca3da0aaf5bc901e07455f96498b4227ce39c` |
| Input contract / Eingabeschnittstelle | 19/19 names, types, required flags and defaults unchanged / Namen, Typen, Pflichtfelder und Standardwerte unverändert |
| Regression / Regression | 87 tests / Tests; 17/17 PR checks, including 9 synthetic integration jobs / PR-Prüfungen einschließlich 9 synthetischer Integrationsjobs |
| Version tag availability / Verfügbarkeit Versions-Tag | `v1.3.0` unused before publication / vor Veröffentlichung unbenutzt |
| Private vulnerability reporting / Private Schwachstellenmeldung | Enabled and verified after approval / nach Freigabe aktiviert und geprüft |
| Integration evidence / Integrationsnachweis | [QUALITY.md](docs/QUALITY.md) · [CI](https://github.com/Admidio-Community/admidio-plugin-workflows/actions) |

## Compatibility / Kompatibilität

**English:** All four reusable workflow file paths and their 19 input definitions are preserved. There are deliberately stricter acceptance criteria. This is input-interface compatibility, not a guarantee of matching historical outcomes. In particular:

- Language checking: provide `languages/en.xml` and the configured required languages with identical reference keys. Explicitly empty required languages are appropriate only for a project with no language files.
- PHP syntax: ensure at least one meaningful non-vendor PHP file.
- Release: use a valid v-prefixed SemVer tag; check the manifest, README sources, optional PHP version constant and changelog. Custom README patterns need `{version}` and suitable boundaries. A single-README project must explicitly configure `readme-files`; don't disable necessary checks without a reason. Ensure the ZIP includes the manifest and non-vendor PHP, excludes development files with `.gitattributes`, and contains no symlinks or unsafe entries.
- Security: correct incomplete scanner configurations and findings. An advisory Semgrep mode never suppresses a technical failure. Gitleaks operates on all fetched refs; remediate real exposed secrets rather than ignoring them.
- Use only the required permissions. Remove the prior Gitleaks-specific `pull-requests: read` permission only after switching to the verified standalone CLI candidate.

**Deutsch:** Alle vier Pfade der wiederverwendbaren Workflows und ihre 19 Eingabedefinitionen bleiben erhalten. Es gelten bewusst strengere Annahmekriterien. Das ist Schnittstellenkompatibilität, keine Garantie für identische bisherige Prüfergebnisse. Insbesondere:

- Sprachprüfung: `languages/en.xml` und die konfigurierten Pflichtsprachen mit identischen Referenzschlüsseln bereitstellen. Explizit leere Pflichtsprachen sind nur für Projekte ohne Sprachdateien sinnvoll.
- PHP-Syntax: mindestens eine sinnvolle PHP-Datei außerhalb von vendor bereitstellen.
- Release: gültigen SemVer-Tag mit v-Präfix verwenden; Manifest, README-Quellen, optionale PHP-Versionskonstante und Changelog prüfen. Eigene README-Muster benötigen `{version}` und geeignete Versionsgrenzen. Projekte mit nur einer README müssen `readme-files` explizit konfigurieren; notwendige Prüfungen nicht grundlos deaktivieren. ZIP muss Manifest und PHP außerhalb von vendor enthalten, Entwicklungsdateien per `.gitattributes` ausschließen sowie frei von symbolischen Links und unsicheren Einträgen sein.
- Sicherheit: unvollständige Scanner-Konfigurationen und Funde beheben. Der Semgrep-Hinweismodus unterdrückt niemals technische Fehler. Gitleaks prüft alle geladenen Refs; tatsächlich offengelegte Geheimnisse beheben statt ignorieren.
- Nur erforderliche Berechtigungen vergeben. Die bisherige Gitleaks-spezifische Berechtigung `pull-requests: read` erst nach Umstellung auf den geprüften CLI-Kandidaten entfernen.

## Approval gates / Freigabestufen

1. **Review / Review:** Confirm latest CI is green; inspect final diff, accessibility and this [changelog](CHANGELOG.md). Record maintainer approval before version-specific publication. / Letzte grüne CI, Diff, Barrierefreiheit und Changelog prüfen. Freigabe der Maintainer vor versionsspezifischer Veröffentlichung dokumentieren.
2. **Pilot / Pilot:** Prefer an explicit test reference (reviewed SHA or separately approved `v1.3.0-rc.1` tag) in a non-production caller on a separately approved branch. Exercise all applicable reusable workflows, including a real release in a dedicated disposable test repository, not a production plugin. / Explizite Testreferenz (geprüfter SHA oder separat freigegebener Tag `v1.3.0-rc.1`) in einem nicht produktiven Aufrufer auf gesondert freigegebenem Branch bevorzugen. Alle zutreffenden Workflows einschließlich echter Release-Veröffentlichung in einem entbehrlichen Test-Repository prüfen, nicht in einem produktiven Plugin.
3. **Versioned release / Versionsspezifische Freigabe:** After review and pilot approval, merge reviewed changes, verify the new main commit and CI, update the documented release status and create the new version-specific tag and GitHub release with bilingual notes. No plugin ZIP is shipped by this workflow repository. Do not reuse existing version tags. / Nach Review- und Pilotfreigabe geprüfte Änderungen mergen, neuen main-Commit und CI prüfen, dokumentierten Versionsstand aktualisieren und neuen versionsspezifischen Tag sowie GitHub-Release mit zweisprachigen Hinweisen anlegen. Dieses Workflow-Repository liefert kein Plugin-ZIP aus. Keine vorhandenen Versions-Tags erneut verwenden.
4. **Moving major reference / Bewegliche Hauptversionsreferenz:** Advance `v1` only after a separate rollout decision and confirmed pilot results. Until then, `v1` continues to resolve to the previous implementation. If stricter validation proves incompatible for supported existing callers, evaluate a major version instead. / `v1` erst nach gesonderter Rollout-Entscheidung und nachgewiesenen Pilotprüfungen aktualisieren. Bis dahin zeigt `v1` weiterhin auf die bisherige Implementierung. Falls die strengere Validierung für unterstützte Aufrufer inkompatibel ist, stattdessen eine neue Hauptversion prüfen.

## Rollback / Rückfall

**English:** Record the previous reviewed reference before any rollout. In case of regression, callers can explicitly pin `v1.2.0` or its reviewed SHA; if the moving `v1` tag was advanced, restore it only after authorized review. Never alter, delete or reuse version-specific published tags/releases. Fix issues using a new release version.

**Deutsch:** Vor jedem Rollout die vorherige geprüfte Referenz dokumentieren. Bei einer Regression können Aufrufer gezielt `v1.2.0` oder dessen geprüften SHA verwenden; wurde der bewegliche Tag `v1` aktualisiert, diesen nur nach autorisierter Prüfung zurücksetzen. Versionsspezifische veröffentlichte Tags/Releases niemals ändern, löschen oder erneut verwenden. Fehler über eine neue Release-Version beheben.

## Open items / Offene Punkte

- Independent synthetic caller and actual test prerelease passed: [AC-CI-02.8 pilot](https://github.com/Admidio-Community/admidio-plugin-workflows-pilot/releases/tag/v0.1.0-rc.1), [final CI (7/7)](https://github.com/Admidio-Community/admidio-plugin-workflows-pilot/actions/runs/52575747250), [release (1/1)](https://github.com/Admidio-Community/admidio-plugin-workflows-pilot/actions/runs/52576090252). Production plugin installation remains untested. / Unabhängiger synthetischer Aufrufer und tatsächliche Test-Vorabversion bestanden; produktive Plugin-Installation bleibt ungeprüft.
- Manual narrow-screen, zoom and assistive-technology accessibility testing remains open; no accessibility certification / Manuelle Prüfung auf schmalen Bildschirmen, bei Zoom und mit assistiven Technologien offen; keine Barrierefreiheitszertifizierung.
- Joint maintainer approval for `v1.3.0` confirmed by Fritze1974, including documented accessibility limitations. The separate `v1` rollout decision remains pending / Gemeinsame Freigabe für `v1.3.0` einschließlich dokumentierter Barrierefreiheitseinschränkungen durch Fritze1974 bestätigt. Gesonderte `v1`-Rolloutentscheidung offen.
- Publication status is recorded in GitHub Releases. / Der Veröffentlichungsstatus wird in GitHub Releases dokumentiert.
