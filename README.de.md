<div lang="de">

![Admidio Plugin Workflows – automatisierte Tests, Codequalität, Sicherheit und Releases](https://raw.githubusercontent.com/Admidio-Community/admidio-plugin-workflows/main/docs/images/banner-dark.webp#gh-dark-mode-only)
![Admidio Plugin Workflows – automatisierte Tests, Codequalität, Sicherheit und Releases](https://raw.githubusercontent.com/Admidio-Community/admidio-plugin-workflows/main/docs/images/banner-light.webp#gh-light-mode-only)

# Admidio Plugin Workflows

[English](README.md) · **Deutsch**

[![Admidio 6](https://img.shields.io/badge/Admidio-6-237887?style=flat-square&labelColor=555555)](https://www.admidio.org/)
[![PHP-Syntaxprüfung 8.2–8.6](https://img.shields.io/badge/PHP--Syntax-8.2%E2%80%938.6-61659A?style=flat-square&labelColor=555555)](#voraussetzungen)
[![Lizenz GPL-2.0](https://img.shields.io/badge/Lizenz-GPL--2.0-20753A?style=flat-square&labelColor=555555)](LICENSE)
[![Workflow-API v1](https://img.shields.io/badge/Workflow%20API-v1-237887?style=flat-square&labelColor=555555)](#versionierung-und-aktualisierung)
[![Status der Workflow-Prüfung](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/actionlint.yml/badge.svg?branch=main&event=push)](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/actionlint.yml)

Wiederverwendbare GitHub-Actions-Workflows (`workflow_call`) für Admidio-6-Plugins. Release-Bau, PHP-Syntaxprüfung, Codeprüfung und Sicherheits-Scans werden zentral gepflegt. Jedes Plugin ruft die benötigten Workflows mit kurzen YAML-Dateien auf.

Teil der unabhängigen [Admidio Community](https://github.com/Admidio-Community). Kein offizieller Bestandteil des Admidio-Kerns.

## Projektstatus

| Merkmal | Angaben |
|---|---|
| Projekt-ID | `admidio-plugin-workflows` |
| Typ | Wiederverwendbare Workflows; kein installierbares Admidio-Plugin |
| Bewegliche Hauptversionsreferenz | `@v1` (zeigt weiterhin auf v1.2.0) |
| Vorheriger Versions-Tag | [v1.2.0](https://github.com/Admidio-Community/admidio-plugin-workflows/tree/v1.2.0) |
| Versionsspezifische Freigabe | `v1.3.0` – [Änderungsprotokoll](CHANGELOG.md) · [Freigabeplan](RELEASE.md) |
| Geltungsbereich | Automatisierung von Admidio-6-Plugins |
| CI | [Läufe der Workflow-Prüfung](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/actionlint.yml) |

Das Lint-Badge zeigt die Prüfung des Workflow-Repositories selbst (einschließlich Dokumentationsprüfungen); es bescheinigt weder einzelnen Plugins noch der Sicherheit, Datenbankkompatibilität oder Produktivreife ein positives Ergebnis. Jedes aufrufende Repository hat eigene Prüfergebnisse.

**Freigabestand:** `v1.3.0` ist zur versionsspezifischen Veröffentlichung freigegeben; den Veröffentlichungsstatus zeigen die [GitHub-Releases](https://github.com/Admidio-Community/admidio-plugin-workflows/releases). Der bewegliche Tag `@v1` bleibt bis zur gesonderten Rollout-Entscheidung auf v1.2.0. Der [unabhängige synthetische Pilot](https://github.com/Admidio-Community/admidio-plugin-workflows-pilot) bestand einschließlich einer tatsächlichen Test-Vorabversion. Die Integration in produktive Plugin-Repositories bleibt ungeprüft.

## Inhalt

[Funktionen](#funktionen) · [Einschränkungen](#einschränkungen) · [Voraussetzungen](#voraussetzungen) · [Installation und Verwendung](#installation-und-verwendung) · [Versionierung und Aktualisierung](#versionierung-und-aktualisierung) · [Berechtigungen](#berechtigungen) · [Konfiguration](#konfiguration) · [Sprachen](#sprachen) · [Barrierefreiheit](#barrierefreiheit) · [Sicherheit](#sicherheit) · [Für Entwickler](#für-entwickler) · [Mitwirken](#mitwirken) · [Lizenz](#lizenz)

## Funktionen

| Workflow | Zweck |
|---|---|
| [plugin-release.yml](.github/workflows/plugin-release.yml) | Prüft Tag, `plugin.json`, optional eine PHP-Versionskonstante, README und CHANGELOG auf übereinstimmende Versionen; prüft PHP-Syntax und Sprachdateien; baut `<plugin>-X.Y.Z.zip` mit `git archive` und erstellt ein GitHub-Release. Die SHA-256-Prüfsumme des ZIPs steht im Release-Text und in der Laufzusammenfassung. Vorabversionen wie `4.0.0-beta.1` werden als solche veröffentlicht. |
| [plugin-php-check.yml](.github/workflows/plugin-php-check.yml) | PHP-Syntaxprüfung bei Push mit Standardmatrix PHP 8.2–8.6. Veraltete Schreibweisen erscheinen als Warnung. |
| [plugin-code-check.yml](.github/workflows/plugin-code-check.yml) | Prüft die Vollständigkeit der Sprachdateien und mit PHPStan die aufgerufenen Klassen, Funktionen und Methoden gegen den Admidio-Kern. |
| [plugin-security-scan.yml](.github/workflows/plugin-security-scan.yml) | Gitleaks, Semgrep (ohne Account), Composer Audit (wenn `composer.lock` existiert) und Psalm Taint-Analyse (wenn die konfigurierte Psalm-Datei existiert). |
| [actionlint.yml](.github/workflows/actionlint.yml) | Prüft die Workflow-Definitionen dieses Repositories selbst. |

## Einschränkungen

Die Workflow-Suite enthält kein installierbares Admidio-Plugin und speichert keine eigenen Anwendungsdaten. PHP-Versionen in der Syntaxmatrix belegen keine Laufzeit- oder Datenbankkompatibilität. PHPUnit, Datenbank-Integration und automatisierte UI-Barrierefreiheit sind nicht enthalten. Synthetische Integrationsprüfungen führen die produktiven run-Blöcke mit echtem PHP, öffentlichem Admidio-Kern, lokal getaggtem ZIP und echten Sicherheitswerkzeugen aus. Der unabhängige synthetische Pilot wies alle vier wiederverwendbaren Workflow-Aufrufe und die [tatsächliche Test-Vorabveröffentlichung](https://github.com/Admidio-Community/admidio-plugin-workflows-pilot/releases/tag/v0.1.0-rc.1) nach. Integration in produktive Plugin-Repositories und Installation mit Datenbank bleiben ungeprüft.

## Voraussetzungen

- GitHub Actions und die Berechtigung, öffentliche wiederverwendbare Workflows im aufrufenden Repository zu verwenden.
- Admidio-6-Plugin-Projekt; PHP-Syntaxprüfungen verwenden die konfigurierte PHP-Versionsmatrix. Daraus folgt keine Laufzeitkompatibilität.
- Das zentrale Workflow-Repository ist öffentlich, damit öffentliche und private aufrufende Repositories es entsprechend ihrer Actions-Richtlinien verwenden können. Private wiederverwendbare Workflows sind durch GitHub-Einstellungen beschränkt und können nicht von öffentlichen Repositories verwendet werden.
- Damit `.github/` und `docs/` nicht im Plugin-ZIP landen, `.gitattributes` mit `export-ignore` konfigurieren. Der Release-Workflow warnt, wenn die Datei fehlt.
- **Version v1.3.0 (AC-CI-02.2):** Gitleaks verwendet die eigenständige CLI ohne Organisationslizenz für die Action und prüft alle geladenen Git-Refs mit maskierter Ausgabe. Semgrep und Gitleaks verwenden unveränderliche Container-Digests. Der vorhandene Tag `@v1` nutzt bis zum gesondert freigegebenen Rollout den bisherigen Workflow.

## Installation und Verwendung

Eine Installation innerhalb von Admidio ist nicht erforderlich. Die benötigten Aufrufvorlagen aus [beispiele/](beispiele/) in `.github/workflows/` des Plugin-Repositories kopieren und projektspezifische Eingaben anpassen. Die Beispiele enthalten eine fiktive Plugin-ID und Versionskonstante; durch die tatsächlichen Werte ersetzen.

### Release

```yaml
# EN: Build a release when a SemVer tag such as v1.0.0 is pushed.
# DE: Release bauen, sobald ein SemVer-Tag wie v1.0.0 gepusht wird.
# EN: The central workflow validates versions and packages the plugin.
# DE: Der zentrale Workflow prüft Versionen und paketiert das Plugin.
name: Plugin release / Plugin-Release

on:
  push:
    tags:
      - 'v*.*.*'

permissions:
  contents: write

jobs:
  release:
    uses: Admidio-Community/admidio-plugin-workflows/.github/workflows/plugin-release.yml@v1
    with:
      plugin-name: meinplugin
      release-title: 'Mein Plugin / My plugin for Admidio'
      # Optional / Optional:
      # version-constant: 'src/lib.php:MP_VERSION'
      # readme-files: 'README.md README.de.md'
      # readme-pattern: 'Version {version}'
      # changelog-file: 'CHANGELOG.md'
      # install-note-de: 'Vor einem Update eine Datensicherung anlegen.'
      # install-note-en: 'Create a backup before updating.'
```

### PHP-Prüfung

```yaml
# EN: PHP syntax matrix on each push.
# DE: PHP-Syntaxmatrix bei jedem Push.
name: PHP check / PHP-Prüfung

on:
  push:
    branches: [ '**' ]
  # EN: Enable if accepting pull requests. / DE: Bei Pull Requests aktivieren.
  # pull_request:

permissions:
  contents: read

jobs:
  php-check:
    uses: Admidio-Community/admidio-plugin-workflows/.github/workflows/plugin-php-check.yml@v1
    # EN: Optional, smaller matrix. / DE: Optional, kleinere Matrix.
    # with:
    #   php-versions: '["8.2", "8.6"]'
```

### Codeprüfung

```yaml
# EN: Language files and Admidio core references, on push and weekly.
# DE: Sprachdateien und Admidio-Core-Aufrufe bei Push und wöchentlich.
name: Code check / Code-Prüfung

on:
  push:
    branches: [ '**' ]
  schedule:
    - cron: '0 4 * * 1'

permissions:
  contents: read

jobs:
  code-check:
    uses: Admidio-Community/admidio-plugin-workflows/.github/workflows/plugin-code-check.yml@v1
    # EN / DE: Optional:
    # with:
    #   admidio-ref: 'master'            # or a tag/commit / oder Tag/Commit
    #   phpstan-level: '2'
    #   required-languages: 'de de-DE'
```

### Sicherheits-Scan

```yaml
# EN: Security scan on push, pull request and weekly schedule.
# DE: Sicherheits-Scan bei Push, Pull Request und wöchentlich.
name: Security scan / Sicherheits-Scan

on:
  push:
    branches: [ main, master ]
  pull_request:
    branches: [ main, master ]
  schedule:
    - cron: '0 3 * * 1'

permissions:
  contents: read
  # EN: Required by the previous Gitleaks action as long as @v1 remains on v1.2.0.
  # DE: Von der bisherigen Gitleaks-Action benötigt, solange @v1 auf v1.2.0 bleibt.
  pull-requests: read

jobs:
  security-scan:
    uses: Admidio-Community/admidio-plugin-workflows/.github/workflows/plugin-security-scan.yml@v1
    # EN / DE: Optional:
    # with:
    #   php-version: '8.2'
    #   semgrep-blocking: true  # EN: Review findings first. / DE: Erst Funde sichten.
    #   semgrep-exclude-rules: 'javascript.browser.security.raw-html-concat.raw-html-concat'
    #   psalm-config: 'psalm.xml'
```

## Versionierung und Aktualisierung

Plugins rufen `@v1` auf. Bei abwärtskompatiblen Änderungen können Maintainer einen **neuen, unbenutzten** Versions-Tag anlegen (Beispiel unten) und nach Review sowie erfolgreichen Prüfungen den beweglichen Hauptversions-Tag aktualisieren. Bestehende versionsspezifische Tags nicht überschreiben. Die versionsspezifische Freigabe `v1.3.0` und die getrennte Freigabe des beweglichen Tags sind im [Freigabeplan](RELEASE.md) beschrieben.

1. Neuen, unbenutzten versionsspezifischen Tag auf den geprüften Commit setzen und veröffentlichen.
2. Release-Notizen und alle Prüfergebnisse kontrollieren; vorherigen `v1`-Commit als Rückfallreferenz dokumentieren.
3. Erst nach gemeinsamer Freigabe den beweglichen Tag `v1` gezielt aktualisieren. Bei einer Regression können Aufrufer vorübergehend einen zuvor geprüften unveränderlichen Tag oder Commit referenzieren.

Inkompatible Änderungen wie entfernte oder umbenannte Eingaben erhalten eine neue Hauptversion (`v2`); Plugins stellen einzeln um. Für strengere Lieferkettensicherheit kann ein geprüfter vollständiger Commit-SHA statt eines beweglichen Tags referenziert werden.

Die referenzierten GitHub Actions sind auf Commits mit Versionskommentaren festgelegt. Dependabot schlägt wöchentlich Updates vor. Plugins mit `@v1` erhalten sie erst, wenn diese Referenz nachgezogen wird.

## Berechtigungen

Die Rechte (`permissions`) vergibt das aufrufende Repository; der wiederverwendbare Workflow kann seine Rechte gegenüber dem Aufrufer nicht erweitern. Nur das Release-Beispiel erfordert Schreibrechte auf Repository-Inhalte. Vor dem Anlegen eines Release-Tags die Trigger-Konfiguration prüfen.

Die Sicherheitsprüfung benötigt bei `@v1` zusätzlich `pull-requests: read`; in `v1.3.0` ist `contents: read` ausreichend. Scanner und Analysen verarbeiten den ausgecheckten Plugin-Quellcode auf GitHub Actions; Gitleaks läuft in `v1.3.0` ohne Netz und mit maskierter Ausgabe. Semgrep lädt die konfigurierten Regelsätze; keine Geheimnisse als Eingaben bereitstellen.

## Konfiguration

### plugin-release.yml

| Eingabe | Pflicht | Standard | Bedeutung |
|---|---|---|---|
| `plugin-name` | Ja | — | Ordner- und Dateiname im ZIP, nur `a-z 0-9 _ -` |
| `release-title` | Ja | — | Titel des Releases; Version wird angehängt |
| `version-constant` | Nein | Leer | `Datei:KONSTANTE`, z. B. `src/lib.php:EXAMPLE_VERSION` |
| `readme-files` | Nein | `README.md README.de.md` | README-Dateien, die die Version nennen müssen. Leer deaktiviert diese Prüfung. |
| `readme-pattern` | Nein | `Version {version}` | Erweiterter regulärer Ausdruck; `{version}` wird ersetzt. Beispiel: `^\*\*Version {version}\*\*` |
| `changelog-file` | Nein | `CHANGELOG.md` | Abschnitt `## X.Y.Z` wird Release-Text. Leer verwendet die von GitHub erzeugten Hinweise. |
| `install-note-de`, `install-note-en` | Nein | Leer | Zusatzzeile zur Installation je Sprache |
| `php-version` | Nein | `8.2` | PHP-Version für `php -l` |

**Version v1.3.0 (AC-CI-02.4):** Release-Tags müssen SemVer mit v-Präfix entsprechen, einschließlich optionaler Vorabversion und Build-Metadaten. Tag, Checkout, Plugin-Manifest und konfigurierte Versionsquellen müssen übereinstimmen. Plugin-Namen dürfen nicht mit einem Bindestrich beginnen. Eigene erweiterte README-Regulärausdrücke müssen `{version}` und geeignete Versionsgrenzen enthalten; die Voreinstellung weist längere Versionen zurück. Das ZIP wird mit `git archive` aus dem geprüften Commit gebaut, weist unsichere oder doppelte Einträge und symbolische Links zurück, verlangt das enthaltene Manifest und mindestens eine PHP-Datei außerhalb von vendor und prüft CRC, ausgelieferte PHP-Syntax und XML. Der Release-Schritt prüft Remote-Tag und SHA-256 erneut und nutzt `--verify-tag`; Tags werden nicht absichtlich erstellt und Releases nicht überschrieben. Build-Metadaten allein sind keine Vorabversion. Das bestehende `@v1` bleibt bis zum gesondert freigegebenen Rollout unverändert.

### plugin-php-check.yml

| Eingabe | Standard | Bedeutung |
|---|---|---|
| `php-versions` | `["8.2", "8.3", "8.4", "8.5", "8.6"]` | PHP-Versionen als JSON-Liste. Jede Matrix-Version läuft als separater Job und zählt in privaten Repositories zur Actions-Nutzung. |

### plugin-code-check.yml

| Eingabe | Standard | Bedeutung |
|---|---|---|
| `admidio-ref` | `master` | Branch, Tag oder Commit von `Admidio/admidio`. Mit master fallen Änderungen im Kern früh auf. |
| `phpstan-level` | `2` | PHPStan-Stufe. Ab 2 werden auch Methoden von Admidio-Objekten geprüft. |
| `required-languages` | `de de-DE` | Sprachen, die alle Texte aus `languages/en.xml` enthalten müssen |

Globale Variablen wie `$gDb` sowie die Konstanten `TABLE_PREFIX`, `ADMIDIO_URL` und `ADMIDIO_PATH` setzt Admidio zur Laufzeit; sie werden nicht als fehlend gemeldet. PHPStan prüft `vendor/` und `libs/` nicht. Die PHPStan-Version ist im Workflow festgelegt und wird manuell aktualisiert.

**Version v1.3.0 (AC-CI-02.3):** Fehlende englische Referenzdatei, fehlende Pflichtsprachen, ungültiges XML, fehlende/leere oder doppelte Schlüssel sowie Abweichungen zur englischen Referenz führen zum Fehlschlag. Nur wenn `required-languages` ausdrücklich leer ist und keine XML-Sprachdateien vorhanden sind, ist ein Hinweis ohne Sprachprüfung zulässig. Die PHP-Syntaxprüfung schlägt bei fehlenden PHP-Dateien, Fehlern bei der Dateisuche oder Syntaxfehlern fehl; Hinweise auf veraltete Schreibweisen bleiben Warnungen. Die Eingaben und Voreinstellungen sind unverändert. `@v1` bleibt bis zum gesonderten Rollout auf dem bisherigen Stand.

### plugin-security-scan.yml

| Eingabe | Standard | Bedeutung |
|---|---|---|
| `php-version` | `8.2` | PHP-Version für Composer und Psalm |
| `semgrep-configs` | `p/security-audit p/owasp-top-ten p/php p/secrets` | Semgrep-Regelsätze |
| `semgrep-blocking` | `false` | `true` lässt den Lauf bei Semgrep-Funden fehlschlagen |
| `semgrep-exclude-rules` | Leer | Vollständige IDs auszuschließender Semgrep-Regeln, durch Leerzeichen getrennt |
| `gitleaks` | `true` | `false` überspringt Gitleaks |
| `psalm-config` | `psalm.xml` | Psalm wird übersprungen, wenn die Konfigurationsdatei fehlt |

## Sprachen

Die Dokumentation wird auf [Englisch](README.md) und [Deutsch](README.de.md) inhaltlich gleichwertig gepflegt. In `v1.3.0` sind eigene Workflow-Titel, Beschreibungen, Prüfschritte und zusammenfassende Meldungen zweisprachig; technische IDs, Quellcode, Lizenztext und Ausgaben externer Werkzeuge bleiben im Original. `@v1` verwendet bis zum gesonderten Rollout die bisherigen Meldungen.

## Barrierefreiheit

Beide Banner-Modi enthalten gleichwertige zweisprachige Texte und aussagekräftige Alternativtexte. Wichtige Informationen stehen zusätzlich als Text bereit; Status wird nicht allein durch Farbe vermittelt. Das native GitHub-Actions-Badge ist eine genehmigte Designausnahme. GitHub-spezifische Theme-Fragmente wählen die passende Bannergrafik für das eingestellte GitHub-Theme; außerhalb von GitHub können beide Grafiken sichtbar sein. Die Barrierefreiheit der Workflow-Oberfläche oder Protokolle ist nicht unabhängig zertifiziert.

Die Badge-Hintergründe mit weißem Text sind rechnerisch auf mindestens 4,5:1 geprüft. Die automatisierten Struktur- und Farbprüfungen ersetzen keine manuelle Prüfung von GitHub-Rendering, Zoom oder assistiven Technologien. Siehe [Prüfkriterien](docs/QUALITY.md).

## Sicherheit

### Semgrep blockierend schalten

Standardmäßig meldet Semgrep Funde als Kommentare am Code und in einer Tabelle der Laufzusammenfassung, ohne den Lauf fehlschlagen zu lassen. Ein grüner Lauf bedeutet also nicht, dass keine Funde vorliegen. In `v1.3.0` führen Scanner-Abbrüche, Berichtsfehler, fehlende/ungültige Berichte und widersprüchliche Exitcodes auch im Hinweismodus immer zum Fehlschlag. Der vorhandene Tag `@v1` nutzt noch das bisherige Verhalten.

1. Alle Funde prüfen und echte Probleme beheben.
2. Begründete Fehlalarme in der betroffenen Zeile mit `// nosemgrep: <Regel-ID>` und kurzer Begründung kennzeichnen. `semgrep-exclude-rules` nur für tatsächlich unzutreffende Regeln verwenden.
3. Im aufrufenden Plugin-Workflow `semgrep-blocking: true` setzen, damit Funde den Lauf fehlschlagen lassen (Scanfehler sind in `v1.3.0` unabhängig von dieser Einstellung blockierend).

Composer Audit und Psalm laufen nur, wenn die erforderliche Konfiguration bzw. Lockdatei vorhanden ist. Keine Geheimnisse in Workflow-YAML oder öffentliche Issues einfügen. Sensible Schwachstellen vertraulich an die Maintainer melden, sofern aktiviert über GitHubs private Schwachstellenmeldung.

Vertraulicher Meldeweg: [Sicherheitsrichtlinie](SECURITY.md).

## Für Entwickler

[Workflow-Definitionen](.github/workflows/) · [Aufrufbeispiele](beispiele/) · [CI-Ergebnisse](https://github.com/Admidio-Community/admidio-plugin-workflows/actions)

Die bestehenden Workflows prüfen Syntax, Code, Paketbau und ausgewählte Sicherheitseigenschaften. PHPUnit-, Datenbank-Integrationstests und automatisierte UI-Barrierefreiheitstests werden derzeit von dieser Workflow-Suite nicht bereitgestellt. Sie sind als separat geprüfte Funktionen zu ergänzen; ein grüner Lint- oder Sicherheits-Check ist kein Laufzeitqualitätsnachweis.

Regressionstests: [Sicherheit](tests/test_security_scan.py), [Qualität](tests/test_quality_checks.py), [Release](tests/test_release.py), [Dokumentation](tests/test_documentation.py) und [Integration](tests/test_integration.py). Lokal mit Python 3 ausführen; für echte PHP-Testfälle zusätzlich PHP 8.2 installieren. CI führt die Tests auf GitHub aus. Siehe [Qualitäts- und Integrationskriterien](docs/QUALITY.md) und [Integrations-CI-Ergebnisse](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/integration-ci.yml).

## Mitwirken

Für Fehler und Vorschläge ein [Issue](https://github.com/Admidio-Community/admidio-plugin-workflows/issues) öffnen oder einen [Pull Request](https://github.com/Admidio-Community/admidio-plugin-workflows/pulls) einreichen. Beide Dokumentationssprachen synchron halten, Abwärtskompatibilität wahren und geeignete Prüfergebnisse beifügen. Keine sensiblen Funde in öffentlichen Issues offenlegen.

## Lizenz

GNU General Public License, Version 2. Siehe [LICENSE](LICENSE).

</div>
