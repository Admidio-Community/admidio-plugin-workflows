<div lang="en">

![Admidio Plugin Workflows – automated testing, code quality, security and releases](https://raw.githubusercontent.com/Admidio-Community/admidio-plugin-workflows/main/docs/images/banner-dark.webp#gh-dark-mode-only)
![Admidio Plugin Workflows – automated testing, code quality, security and releases](https://raw.githubusercontent.com/Admidio-Community/admidio-plugin-workflows/main/docs/images/banner-light.webp#gh-light-mode-only)

# Admidio Plugin Workflows

**English** · [Deutsch](README.de.md)

[![Admidio 6](https://img.shields.io/badge/Admidio-6-237887?style=flat-square&labelColor=555555)](https://www.admidio.org/)
[![PHP syntax checks 8.2–8.6](https://img.shields.io/badge/PHP%20syntax-8.2%E2%80%938.6-61659A?style=flat-square&labelColor=555555)](#requirements)
[![License GPL-2.0](https://img.shields.io/badge/License-GPL--2.0-20753A?style=flat-square&labelColor=555555)](LICENSE)
[![Workflow API v1](https://img.shields.io/badge/Workflow%20API-v1-237887?style=flat-square&labelColor=555555)](#updating-and-versioning)
[![Workflow lint status](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/actionlint.yml/badge.svg?branch=main&event=push)](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/actionlint.yml)

Reusable GitHub Actions workflows (`workflow_call`) for Admidio 6 plugins. Maintain release packaging, PHP syntax checks, code analysis and security scans centrally. Each plugin calls the required workflows using short YAML files.

Part of the independent [Admidio Community](https://github.com/Admidio-Community). Not an official Admidio core component.

## Project status

| Item | Details |
|---|---|
| Project ID | `admidio-plugin-workflows` |
| Type | Reusable workflows; no installable Admidio plugin |
| Moving major reference | `@v1` (still points to v1.2.0) |
| Previous version tag | [v1.2.0](https://github.com/Admidio-Community/admidio-plugin-workflows/tree/v1.2.0) |
| Version-specific release | `v1.3.0` – [Changelog](CHANGELOG.md) · [release plan](RELEASE.md) |
| Scope | Admidio 6 plugin automation |
| CI | [Workflow lint runs](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/actionlint.yml) |

The lint badge reports validation of the workflow repository itself (including documentation checks); it does not certify individual plugins, security, database compatibility or production readiness. Each calling repository has its own check results.

**Release status:** `v1.3.0` is approved for version-specific publication; see [GitHub Releases](https://github.com/Admidio-Community/admidio-plugin-workflows/releases) for publication status. The moving `@v1` remains on v1.2.0 until a separate rollout decision. The [independent synthetic pilot](https://github.com/Admidio-Community/admidio-plugin-workflows-pilot) passed, including an actual test prerelease. Production plugin integration remains untested.

## Contents

[Features](#features) · [Limitations](#limitations) · [Requirements](#requirements) · [Installation and usage](#installation-and-usage) · [Updating and versioning](#updating-and-versioning) · [Permissions](#permissions) · [Configuration](#configuration) · [Languages](#languages) · [Accessibility](#accessibility) · [Security](#security) · [For developers](#for-developers) · [Contributing](#contributing) · [License](#license)

## Features

| Workflow | Purpose |
|---|---|
| [plugin-release.yml](.github/workflows/plugin-release.yml) | Checks tag, `plugin.json`, optional PHP version constant, README and CHANGELOG for matching versions; checks PHP syntax and language files; builds `<plugin>-X.Y.Z.zip` using `git archive` and creates a GitHub release. The ZIP SHA-256 checksum appears in the release notes and run summary. Prereleases such as `4.0.0-beta.1` are published as prereleases. |
| [plugin-php-check.yml](.github/workflows/plugin-php-check.yml) | PHP syntax check on push, with a PHP 8.2–8.6 default matrix. Deprecated syntax is reported as a warning. |
| [plugin-code-check.yml](.github/workflows/plugin-code-check.yml) | Checks language-file completeness and uses PHPStan to check referenced classes, functions and methods against Admidio core. |
| [plugin-security-scan.yml](.github/workflows/plugin-security-scan.yml) | Gitleaks, Semgrep (without an account), Composer Audit (if `composer.lock` exists) and Psalm taint analysis (if the configured Psalm file exists). |
| [actionlint.yml](.github/workflows/actionlint.yml) | Validates this repository's own workflow definitions. |

## Limitations

The workflow suite is not an installable Admidio plugin and stores no application data of its own. PHP versions in the syntax matrix do not establish runtime or database compatibility. PHPUnit, database integration and automated UI accessibility are not included. Synthetic integration checks exercise the production run blocks using real PHP, the public Admidio core, a local tagged ZIP and actual security tools. The independent synthetic pilot demonstrated all four reusable workflow calls and [actual test prerelease publication](https://github.com/Admidio-Community/admidio-plugin-workflows-pilot/releases/tag/v0.1.0-rc.1). Integration in production plugin repositories and installation with a database remain untested.

## Requirements

- GitHub Actions and permission to use public reusable workflows in the calling repository.
- Admidio 6 plugin project; PHP syntax checks use the configured PHP version matrix. This does not imply runtime compatibility.
- The central workflow repository is public so that public and private calling repositories can access it, subject to their Actions policy. Private reusable workflow access is restricted by GitHub settings and cannot serve public callers.
- To exclude `.github/` and `docs/` from plugin ZIP files, configure `.gitattributes` with `export-ignore`. The release workflow warns if the file is absent.
- **Version v1.3.0 (AC-CI-02.2):** Gitleaks uses the standalone CLI, without an organization Action license, and scans all fetched Git refs with redacted output. Semgrep and Gitleaks use immutable container digests. The existing `@v1` tag still uses the previous workflow until a separately approved rollout.

## Installation and usage

No installation inside Admidio is required. Copy the relevant caller templates from [beispiele/](beispiele/) to your plugin repository's `.github/workflows/`, then adapt the project-specific inputs. The examples below use an illustrative plugin ID and version constant; replace them with the actual values.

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

### PHP check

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

### Code check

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

### Security scan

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

## Updating and versioning

Plugins call `@v1`. For backward-compatible changes, maintainers can create a **new, unused** version tag (example below), then update the moving major-version tag after review and successful checks. Do not overwrite an existing version-specific tag. The version-specific `v1.3.0` and the separate approval of the moving tag are described in the [release plan](RELEASE.md).

1. Create and publish a new, unused version-specific tag on the reviewed commit.
2. Check release notes and all test results; record the previous `v1` commit as a rollback reference.
3. Advance the moving `v1` tag only after joint approval. If a regression arises, callers can temporarily reference a previously reviewed immutable tag or commit.

Breaking changes, such as removed or renamed inputs, receive a new major reference (`v2`); plugins migrate individually. For stricter supply-chain control, pin a reviewed workflow to a full commit SHA rather than a moving tag.

Referenced GitHub Actions are pinned to commits with version comments. Dependabot proposes updates weekly. Plugins following `@v1` receive these changes only when that reference is advanced.

## Permissions

The calling repository grants the workflow's `permissions`; a reusable workflow cannot elevate them above the caller's permissions. Only the release example requires repository content write permission. Confirm the trigger configuration before creating a release tag.

The `@v1` security scan also requires `pull-requests: read`; `v1.3.0` needs only `contents: read`. Scanners and analysis tools process checked-out plugin source on GitHub Actions; Gitleaks in `v1.3.0` runs offline with redacted output. Semgrep fetches configured rulesets; do not supply secrets as workflow inputs.

## Configuration

### plugin-release.yml

| Input | Required | Default | Description |
|---|---|---|---|
| `plugin-name` | Yes | — | ZIP folder and file name, only `a-z 0-9 _ -` |
| `release-title` | Yes | — | Release title; the version is appended |
| `version-constant` | No | Empty | `file:CONSTANT`, e.g. `src/lib.php:EXAMPLE_VERSION` |
| `readme-files` | No | `README.md README.de.md` | README files required to contain the version. Empty disables this check. |
| `readme-pattern` | No | `Version {version}` | Extended regular expression; `{version}` is replaced. Example: `^\*\*Version {version}\*\*` |
| `changelog-file` | No | `CHANGELOG.md` | Section `## X.Y.Z` becomes release notes. Empty uses GitHub's generated notes. |
| `install-note-de`, `install-note-en` | No | Empty | Additional installation note for each language |
| `php-version` | No | `8.2` | PHP version for `php -l` |

**Version v1.3.0 (AC-CI-02.4):** Release tags must be v-prefixed SemVer, including optional prerelease and build metadata. The tag, checkout, plugin manifest and configured version sources must agree. Plugin names must not start with a hyphen. Custom README extended regular expressions must contain `{version}` and specify appropriate version boundaries; the default rejects longer versions. The ZIP is built from the validated commit with `git archive`, rejects unsafe or duplicate entries and symlinks, requires the packaged manifest and at least one non-vendor PHP file, and checks CRC, packaged PHP syntax and XML. The release step checks the remote tag and SHA-256 again and uses `--verify-tag`; it does not intentionally create tags or overwrite releases. Build metadata alone is not a prerelease. The existing `@v1` behavior remains unchanged until a separate rollout decision.

### plugin-php-check.yml

| Input | Default | Description |
|---|---|---|
| `php-versions` | `["8.2", "8.3", "8.4", "8.5", "8.6"]` | JSON array of PHP versions. Each matrix version runs as a separate job and counts toward private-repository Actions usage. |

### plugin-code-check.yml

| Input | Default | Description |
|---|---|---|
| `admidio-ref` | `master` | Branch, tag or commit of `Admidio/admidio`. The master branch helps identify core changes early. |
| `phpstan-level` | `2` | PHPStan level. Level 2 also checks methods of Admidio objects. |
| `required-languages` | `de de-DE` | Languages required to contain all strings from `languages/en.xml` |

Admidio sets globals such as `$gDb` and constants `TABLE_PREFIX`, `ADMIDIO_URL` and `ADMIDIO_PATH` at runtime; they are not reported as missing. PHPStan excludes `vendor/` and `libs/`. Its version is fixed in the workflow and updated manually.

**Version v1.3.0 (AC-CI-02.3):** Missing English reference, missing required languages, invalid XML, empty/missing or duplicate keys and differences from the English reference fail the check. Only when `required-languages` is explicitly empty and no XML language files exist may the check be skipped with a notice. PHP syntax checking fails on missing PHP files, file discovery errors or syntax errors; deprecated syntax remains advisory. Inputs and defaults are unchanged. `@v1` retains the previous behavior until a separate rollout decision.

### plugin-security-scan.yml

| Input | Default | Description |
|---|---|---|
| `php-version` | `8.2` | PHP version for Composer and Psalm |
| `semgrep-configs` | `p/security-audit p/owasp-top-ten p/php p/secrets` | Semgrep rulesets |
| `semgrep-blocking` | `false` | `true` makes Semgrep findings fail the run |
| `semgrep-exclude-rules` | Empty | Space-separated full IDs of Semgrep rules to exclude |
| `gitleaks` | `true` | `false` skips Gitleaks |
| `psalm-config` | `psalm.xml` | Psalm is skipped when the configuration file is absent |

## Languages

Documentation is maintained in [English](README.md) and [German](README.de.md) with equivalent content. Workflow titles in `v1.3.0`, descriptions, check steps and summary messages authored here are bilingual; technical IDs, source code, license text and third-party tool output remain in their original form. `@v1` retains its existing messages until a separate rollout decision.

## Accessibility

Both banner themes contain equivalent bilingual text, with meaningful alternative text. Key information is also provided as text, and status is not conveyed by colour alone. The native GitHub Actions badge is an approved design exception. GitHub-specific theme fragments select the banner for the configured GitHub theme; other Markdown renderers may show both images. Accessibility of workflow UI or logs is not independently certified.

Badge backgrounds with white text meet a calculated minimum of 4.5:1. Automated structure and colour checks do not replace manual evaluation of GitHub rendering, zoom or assistive technology. See [quality criteria](docs/QUALITY.md).

## Security

### Make Semgrep blocking

By default, Semgrep reports findings as code annotations and a run-summary table without failing the run. A green run therefore does not mean there were no findings. In `v1.3.0`, scanner failures, report errors, missing/malformed reports and inconsistent exit codes always fail the job, even in advisory mode. The existing `@v1` tag still uses the previous behavior.

1. Review all findings and fix actual problems.
2. Mark justified false positives in the affected line with `// nosemgrep: <rule-ID>` and a brief explanation. Use `semgrep-exclude-rules` only for rules that are genuinely inapplicable.
3. Set `semgrep-blocking: true` in the calling plugin's workflow to fail on findings (`v1.3.0` already fails on scan errors regardless of this setting).

Composer Audit and Psalm run only when their required configuration or lockfile exists. Never paste secrets into workflow YAML or public issues. Report sensitive vulnerabilities privately to the maintainers, using GitHub private vulnerability reporting if enabled.

Confidential reporting: [security policy](SECURITY.md).

## For developers

[Workflow definitions](.github/workflows/) · [Caller examples](beispiele/) · [CI results](https://github.com/Admidio-Community/admidio-plugin-workflows/actions)

The existing workflows validate syntax, code, packaging and selected security properties. PHPUnit, database integration tests and automated UI accessibility tests are not currently provided by this workflow suite. Add them as separately reviewed capabilities rather than interpreting a green lint or security check as proof of runtime quality.

Regression tests: [security](tests/test_security_scan.py), [quality](tests/test_quality_checks.py), [release](tests/test_release.py), [documentation](tests/test_documentation.py), and [integration](tests/test_integration.py). Run with Python 3 locally; install PHP 8.2 for real PHP fixtures. CI runs the tests on GitHub. See [quality and integration criteria](docs/QUALITY.md) and [integration CI results](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/integration-ci.yml).

## Contributing

Open an [issue](https://github.com/Admidio-Community/admidio-plugin-workflows/issues) for a bug or proposal, or submit a [pull request](https://github.com/Admidio-Community/admidio-plugin-workflows/pulls). Keep both documentation languages aligned, preserve backward compatibility, and include appropriate validation results. Do not disclose sensitive findings in public issues.

## License

GNU General Public License, version 2. See [LICENSE](LICENSE).

</div>
