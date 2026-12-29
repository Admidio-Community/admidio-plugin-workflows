<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Admidio-Community/admidio-plugin-workflows/main/docs/images/banner-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Admidio-Community/admidio-plugin-workflows/main/docs/images/banner-light.webp">
  <img src="https://raw.githubusercontent.com/Admidio-Community/admidio-plugin-workflows/main/docs/images/banner-light.webp" alt="Admidio Plugin Workflows – automatisierte Tests, Codequalität, Sicherheit und Releases" width="100%">
</picture>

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
| Versionierte Referenz | `@v1` |
| Dokumentierter Versions-Tag | [v1.2.0](https://github.com/Admidio-Community/admidio-plugin-workflows/releases/tag/v1.2.0) |
| Geltungsbereich | Automatisierung von Admidio-6-Plugins |
| CI | [Läufe der Workflow-Prüfung](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/actionlint.yml) |

Das Lint-Badge zeigt die Prüfung des Workflow-Repositories selbst; es bescheinigt weder einzelnen Plugins noch der Sicherheit, Datenbankkompatibilität oder Produktivreife ein positives Ergebnis. Jedes aufrufende Repository hat eigene Prüfergebnisse.

## Funktionen

| Workflow | Zweck |
|---|---|
| [plugin-release.yml](.github/workflows/plugin-release.yml) | Prüft Tag, `plugin.json`, optional eine PHP-Versionskonstante, README und CHANGELOG auf übereinstimmende Versionen; prüft PHP-Syntax und Sprachdateien; baut `<plugin>-X.Y.Z.zip` mit `git archive` und erstellt ein GitHub-Release. Die SHA-256-Prüfsumme des ZIPs steht im Release-Text und in der Laufzusammenfassung. Versionen mit Bindestrich wie `4.0.0-beta.1` sind Vorabversionen. |
| [plugin-php-check.yml](.github/workflows/plugin-php-check.yml) | PHP-Syntaxprüfung bei Push mit Standardmatrix PHP 8.2–8.6. Veraltete Schreibweisen erscheinen als Warnung. |
| [plugin-code-check.yml](.github/workflows/plugin-code-check.yml) | Prüft die Vollständigkeit der Sprachdateien und mit PHPStan die aufgerufenen Klassen, Funktionen und Methoden gegen den Admidio-Kern. |
| [plugin-security-scan.yml](.github/workflows/plugin-security-scan.yml) | Gitleaks, Semgrep (ohne Account), Composer Audit (wenn `composer.lock` existiert) und Psalm Taint-Analyse (wenn die konfigurierte Psalm-Datei existiert). |
| [actionlint.yml](.github/workflows/actionlint.yml) | Prüft die Workflow-Definitionen dieses Repositories selbst. |

## Voraussetzungen

- GitHub Actions und die Berechtigung, öffentliche wiederverwendbare Workflows im aufrufenden Repository zu verwenden.
- Admidio-6-Plugin-Projekt; PHP-Syntaxprüfungen verwenden die konfigurierte PHP-Versionsmatrix. Daraus folgt keine Laufzeitkompatibilität.
- Das zentrale Workflow-Repository ist öffentlich, damit öffentliche und private aufrufende Repositories es entsprechend ihrer Actions-Richtlinien verwenden können. Private wiederverwendbare Workflows sind durch GitHub-Einstellungen beschränkt und können nicht von öffentlichen Repositories verwendet werden.
- Damit `.github/` und `docs/` nicht im Plugin-ZIP landen, `.gitattributes` mit `export-ignore` konfigurieren. Der Release-Workflow warnt, wenn die Datei fehlt.
- **Entwicklungskandidat (AC-CI-02.2, noch nicht freigegeben):** Gitleaks verwendet die eigenständige CLI ohne Organisationslizenz für die Action und prüft alle geladenen Git-Refs mit maskierter Ausgabe. Semgrep und Gitleaks verwenden unveränderliche Container-Digests. Der vorhandene Tag `@v1` nutzt bis zur geprüften Freigabe den bisherigen Workflow.

## Installation und Verwendung

Eine Installation innerhalb von Admidio ist nicht erforderlich. Die benötigten Aufrufvorlagen aus [beispiele/](beispiele/) in `.github/workflows/` des Plugin-Repositories kopieren und projektspezifische Eingaben anpassen. Die Beispiele enthalten eine fiktive Plugin-ID und Versionskonstante; durch die tatsächlichen Werte ersetzen.

### Release

```yaml
# .github/workflows/release.yml
name: Release
on:
  push:
    tags: [ 'v*.*.*' ]
permissions:
  contents: write
jobs:
  release:
    uses: Admidio-Community/admidio-plugin-workflows/.github/workflows/plugin-release.yml@v1
    with:
      plugin-name: exampleplugin
      release-title: 'Beispiel-Plugin für Admidio'
      version-constant: 'src/lib.php:EXAMPLE_VERSION'
```

### PHP-Prüfung

```yaml
# .github/workflows/php-check.yml
name: PHP-Check
on:
  push:
    branches: [ '**' ]
permissions:
  contents: read
jobs:
  php-check:
    uses: Admidio-Community/admidio-plugin-workflows/.github/workflows/plugin-php-check.yml@v1
```

### Codeprüfung

```yaml
# .github/workflows/code-check.yml
name: Code-Check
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
```

### Sicherheits-Scan

```yaml
# .github/workflows/security-scan.yml
name: Admidio Plugin Security Scan
on:
  push:
    branches: [ main, master ]
  pull_request:
    branches: [ main, master ]
  schedule:
    - cron: '0 3 * * 1'
permissions:
  contents: read
  pull-requests: read
jobs:
  security-scan:
    uses: Admidio-Community/admidio-plugin-workflows/.github/workflows/plugin-security-scan.yml@v1
```

Die Rechte (`permissions`) vergibt das aufrufende Repository; der wiederverwendbare Workflow kann seine Rechte gegenüber dem Aufrufer nicht erweitern. Nur das Release-Beispiel erfordert Schreibrechte auf Repository-Inhalte. Vor dem Anlegen eines Release-Tags die Trigger-Konfiguration prüfen.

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

**Entwicklungskandidat AC-CI-02.4:** Release-Tags müssen SemVer mit v-Präfix entsprechen, einschließlich optionaler Vorabversion und Build-Metadaten. Tag, Checkout, Plugin-Manifest und konfigurierte Versionsquellen müssen übereinstimmen. Plugin-Namen dürfen nicht mit einem Bindestrich beginnen. Eigene erweiterte README-Regulärausdrücke müssen `{version}` und geeignete Versionsgrenzen enthalten; die Voreinstellung weist längere Versionen zurück. Das ZIP wird mit `git archive` aus dem geprüften Commit gebaut, weist unsichere oder doppelte Einträge und symbolische Links zurück, verlangt das enthaltene Manifest und mindestens eine PHP-Datei außerhalb von vendor und prüft CRC, ausgelieferte PHP-Syntax und XML. Der Release-Schritt prüft Remote-Tag und SHA-256 erneut und nutzt `--verify-tag`; Tags werden nicht absichtlich erstellt und Releases nicht überschrieben. Build-Metadaten allein sind keine Vorabversion. Das bestehende `@v1` bleibt bis zur geprüften Freigabe unverändert.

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

**Entwicklungskandidat AC-CI-02.3:** Fehlende englische Referenzdatei, fehlende Pflichtsprachen, ungültiges XML, fehlende/leere oder doppelte Schlüssel sowie Abweichungen zur englischen Referenz führen zum Fehlschlag. Nur wenn `required-languages` ausdrücklich leer ist und keine XML-Sprachdateien vorhanden sind, ist ein Hinweis ohne Sprachprüfung zulässig. Die PHP-Syntaxprüfung schlägt bei fehlenden PHP-Dateien, Fehlern bei der Dateisuche oder Syntaxfehlern fehl; Hinweise auf veraltete Schreibweisen bleiben Warnungen. Die Eingaben und Voreinstellungen sind unverändert. `@v1` bleibt bis zur Freigabe auf dem bisherigen Stand.

### plugin-security-scan.yml

| Eingabe | Standard | Bedeutung |
|---|---|---|
| `php-version` | `8.2` | PHP-Version für Composer und Psalm |
| `semgrep-configs` | `p/security-audit p/owasp-top-ten p/php p/secrets` | Semgrep-Regelsätze |
| `semgrep-blocking` | `false` | `true` lässt den Lauf bei Semgrep-Funden fehlschlagen |
| `semgrep-exclude-rules` | Leer | Vollständige IDs auszuschließender Semgrep-Regeln, durch Leerzeichen getrennt |
| `gitleaks` | `true` | `false` überspringt Gitleaks |
| `psalm-config` | `psalm.xml` | Psalm wird übersprungen, wenn die Konfigurationsdatei fehlt |

## Versionierung und Aktualisierung

Plugins rufen `@v1` auf. Bei abwärtskompatiblen Änderungen können Maintainer einen **neuen, unbenutzten** Versions-Tag anlegen (Beispiel unten) und nach Review sowie erfolgreichen Prüfungen den beweglichen Hauptversions-Tag aktualisieren. Bestehende versionsspezifische Tags nicht überschreiben.

```bash
# Nur ein Beispiel: Vor Ausführung eine neue, unbenutzte Versionsnummer wählen.
git tag v1.x.y
git tag -f v1 v1.x.y
git push origin v1.x.y
git push --force origin v1
```

Inkompatible Änderungen wie entfernte oder umbenannte Eingaben erhalten eine neue Hauptversion (`v2`); Plugins stellen einzeln um. Für strengere Lieferkettensicherheit kann ein geprüfter vollständiger Commit-SHA statt eines beweglichen Tags referenziert werden.

Die referenzierten GitHub Actions sind auf Commits mit Versionskommentaren festgelegt. Dependabot schlägt wöchentlich Updates vor. Plugins mit `@v1` erhalten sie erst, wenn diese Referenz nachgezogen wird.

## Sicherheit

### Semgrep blockierend schalten

Standardmäßig meldet Semgrep Funde als Kommentare am Code und in einer Tabelle der Laufzusammenfassung, ohne den Lauf fehlschlagen zu lassen. Ein grüner Lauf bedeutet also nicht, dass keine Funde vorliegen. Im Entwicklungskandidaten führen Scanner-Abbrüche, Berichtsfehler, fehlende/ungültige Berichte und widersprüchliche Exitcodes auch im Hinweismodus immer zum Fehlschlag. Der vorhandene Tag `@v1` nutzt noch das bisherige Verhalten.

1. Alle Funde prüfen und echte Probleme beheben.
2. Begründete Fehlalarme in der betroffenen Zeile mit `// nosemgrep: <Regel-ID>` und kurzer Begründung kennzeichnen. `semgrep-exclude-rules` nur für tatsächlich unzutreffende Regeln verwenden.
3. Im aufrufenden Plugin-Workflow `semgrep-blocking: true` setzen, damit Funde den Lauf fehlschlagen lassen (Scanfehler sind im Entwicklungskandidaten unabhängig von dieser Einstellung blockierend).

Composer Audit und Psalm laufen nur, wenn die erforderliche Konfiguration bzw. Lockdatei vorhanden ist. Keine Geheimnisse in Workflow-YAML oder öffentliche Issues einfügen. Sensible Schwachstellen vertraulich an die Maintainer melden, sofern aktiviert über GitHubs private Schwachstellenmeldung.

## Sprachen und Barrierefreiheit

Die Dokumentation wird auf [Englisch](README.md) und [Deutsch](README.de.md) inhaltlich gleichwertig gepflegt. Workflow-Eingaben und Bezeichner bleiben stabile technische Namen. Bestehende Laufmeldungen können noch deutsch sein; die Übersetzung der Workflow-Ausgaben ist eine separate technische Aufgabe.

Beide Banner-Modi enthalten gleichwertige zweisprachige Texte und aussagekräftige Alternativtexte. Wichtige Informationen stehen zusätzlich als Text bereit; Status wird nicht allein durch Farbe vermittelt. Das native GitHub-Actions-Badge ist eine genehmigte Designausnahme. Die Barrierefreiheit der Workflow-Oberfläche oder Protokolle ist nicht unabhängig zertifiziert.

## Für Entwickler

[Workflow-Definitionen](.github/workflows/) · [Aufrufbeispiele](beispiele/) · [CI-Ergebnisse](https://github.com/Admidio-Community/admidio-plugin-workflows/actions)

Die bestehenden Workflows prüfen Syntax, Code, Paketbau und ausgewählte Sicherheitseigenschaften. PHPUnit-, Datenbank-Integrationstests und automatisierte UI-Barrierefreiheitstests werden derzeit von dieser Workflow-Suite nicht bereitgestellt. Sie sind als separat geprüfte Funktionen zu ergänzen; ein grüner Lint- oder Sicherheits-Check ist kein Laufzeitqualitätsnachweis.

## Mitwirken

Für Fehler und Vorschläge ein [Issue](https://github.com/Admidio-Community/admidio-plugin-workflows/issues) öffnen oder einen [Pull Request](https://github.com/Admidio-Community/admidio-plugin-workflows/pulls) einreichen. Beide Dokumentationssprachen synchron halten, Abwärtskompatibilität wahren und geeignete Prüfergebnisse beifügen. Keine sensiblen Funde in öffentlichen Issues offenlegen.

## Lizenz

GNU General Public License, Version 2. Siehe [LICENSE](LICENSE).
