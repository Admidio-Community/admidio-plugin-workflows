# Changelog / Änderungsprotokoll

## 1.3.0

Version-specific release / Versionsspezifische Freigabe: `v1.3.0`. See / Siehe [release plan / Freigabeplan](RELEASE.md) and / und [GitHub Releases](https://github.com/Admidio-Community/admidio-plugin-workflows/releases).

### English

- **Security:** Standalone Gitleaks CLI instead of the organization-licensed Action; redacted scans of fetched Git refs, immutable scanner image digests, no persisted checkout credentials. Semgrep technical failures and missing, invalid or inconsistent reports now fail even in advisory mode. Composer Audit does not execute plugins or scripts.
- **Quality:** Required language files, reference keys, XML validity, missing and duplicate keys are checked. PHP syntax checking now fails when file discovery fails or no PHP files are found; deprecation notices remain advisory.
- **Release:** Strict v-prefixed SemVer and tag/commit checks; manifest, configured version sources and ZIP consistency; packaged PHP/XML validation, ZIP CRC and SHA-256 verification; verify the remote tag before publishing. Unsafe ZIP entries and symlinks are rejected. Build metadata alone is not a prerelease.
- **Documentation:** Aligned English/German README structure, bilingual caller examples, security policy, checked badge palette and GitHub theme-specific banners.
- **Validation:** 15 security-policy, 26 quality, 32 release and 14 documentation regression checks; real-tool integration includes PHP 8.2–8.6, PHPStan against Admidio core, a local tagged ZIP, Gitleaks, Semgrep, Composer Audit and Psalm.

### Deutsch

- **Sicherheit:** Eigenständige Gitleaks-CLI statt der organisationslizenzpflichtigen Action; maskierte Prüfungen geladener Git-Refs, unveränderliche Scanner-Image-Digests und keine persistierten Checkout-Zugangsdaten. Technische Semgrep-Fehler sowie fehlende, ungültige oder widersprüchliche Berichte führen auch im Hinweismodus zum Fehlschlag. Composer Audit führt keine Plugins oder Skripte aus.
- **Qualität:** Pflichtsprachdateien, Referenzschlüssel, XML-Gültigkeit sowie fehlende und doppelte Schlüssel werden geprüft. Die PHP-Syntaxprüfung schlägt bei Fehlern der Dateisuche oder fehlenden PHP-Dateien fehl; Hinweise auf veraltete Schreibweisen bleiben nicht blockierend.
- **Release:** Strikte SemVer mit v-Präfix und Tag-/Commit-Prüfung; Manifest, konfigurierte Versionsquellen und ZIP-Konsistenz; Validierung des ausgelieferten PHP/XML, ZIP-CRC und SHA-256; erneute Remote-Tag-Prüfung vor Veröffentlichung. Unsichere ZIP-Einträge und symbolische Links werden zurückgewiesen. Build-Metadaten allein sind keine Vorabversion.
- **Dokumentation:** Einheitliche englische/deutsche README-Struktur, zweisprachige Aufrufbeispiele, Sicherheitsrichtlinie, geprüfte Badge-Palette und GitHub-Theme-spezifische Banner.
- **Validierung:** 15 Sicherheitsregel-, 26 Qualitäts-, 32 Release- und 14 Dokumentations-Regressionstests; echte Werkzeugkette mit PHP 8.2–8.6, PHPStan gegen den Admidio-Kern, lokal getaggtem ZIP, Gitleaks, Semgrep, Composer Audit und Psalm.

### Migration / Umstellung

The 19 input names, types, required flags and defaults are unchanged. Validation is intentionally stricter; check the [migration checklist](RELEASE.md#compatibility--kompatibilität) before changing any caller reference. The moving `@v1` remains on v1.2.0 until a separate rollout decision. Production plugin integration is untested; manual zoom/reflow and screen-reader testing remain open.

Die 19 Eingabenamen, Typen, Pflichtfelder und Standardwerte sind unverändert. Die Validierung ist bewusst strenger; vor Umstellung einer Aufruferreferenz die [Umstellungsprüfliste](RELEASE.md#compatibility--kompatibilität) beachten. Der bewegliche Tag `@v1` bleibt bis zur gesonderten Rollout-Entscheidung auf v1.2.0. Die produktive Plugin-Integration ist ungeprüft; manuelle Zoom-/Reflow- und Screenreader-Prüfungen bleiben offen.

## Previous tags / Bisherige Tags

The existing tags are preserved. No historical release notes are invented. / Die vorhandenen Tags bleiben erhalten. Historische Release-Notizen werden nicht nachträglich erfunden.

- [v1.2.0](https://github.com/Admidio-Community/admidio-plugin-workflows/tree/v1.2.0)
- [v1.1.0](https://github.com/Admidio-Community/admidio-plugin-workflows/tree/v1.1.0)
- [v1.0.0](https://github.com/Admidio-Community/admidio-plugin-workflows/tree/v1.0.0)
