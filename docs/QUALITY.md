# Documentation quality / Dokumentationsqualität

## English

AC-CI-02.5 uses the Community README/design draft v0.1.1 and the agreed accessible badge palette as its reference. This repository is a workflow tool, not an Admidio plugin. Installation, data migration, backup/removal and role management are therefore documented only where applicable (caller configuration and version rollback). No independent accessibility certification is claimed; version-specific release approval is recorded in [RELEASE.md](../RELEASE.md); the separate moving-tag rollout remains pending.

- Both README versions use the same section order, caller examples and configuration keys. Each links to the other.
- Banner assets: WebP, 2400 × 600 (4:1), below 300 KB each; equivalent bilingual title and subject, with descriptive alternative text. The illustrations differ slightly between themes. Essential information is repeated as text.
- Shields badges: flat-square, white text, label background `#555555`, Admidio-inspired accent `#237887` (not an official brand colour), PHP `#61659A`, GPL `#20753A`. Native GitHub workflow status badge is an approved style exception; its colours are not controlled here.
- Local links, anchors, display dimensions, palette and nominal text contrast are checked automatically in the actionlint workflow. This does not verify translation accuracy or the external badge rendering, screen reader behavior, every GitHub theme, mobile viewport or browser zoom. Check these manually before release.
- Private vulnerability reporting was enabled on 2026-12-29 after explicit approval and verified after reload. [SECURITY.md](../SECURITY.md) documents the confidential report route and fallback.
- Technical identifiers and external tool outputs remain unchanged; translate project-authored user information, not API keys, code or the legal license text.

## Deutsch

AC-CI-02.5 verwendet den Community-README-/Designentwurf v0.1.1 und die vereinbarte kontrastoptimierte Badge-Palette als Referenz. Dieses Repository ist ein Workflow-Werkzeug, kein Admidio-Plugin. Installation, Datenmigration, Sicherung/Entfernung und Rollenverwaltung werden daher nur insoweit dokumentiert, wie sie anwendbar sind (Aufruferkonfiguration und Versionsrückfall). Eine unabhängige Barrierefreiheitszertifizierung wird nicht beansprucht; die gemeinsame Standard- und Release-Freigabe steht aus.

- Beide README-Sprachversionen verwenden dieselbe Kapitelreihenfolge, Aufrufbeispiele und Konfigurationsschlüssel. Sie verlinken sich gegenseitig.
- Banner: WebP, 2400 × 600 (4:1), jeweils unter 300 KB; gleichwertiger zweisprachiger Titel und Themenbezug, aussagekräftige Alternativtexte. Die Illustrationen unterscheiden sich zwischen den Modi geringfügig. Wesentliche Informationen werden zusätzlich als Text angeboten.
- Shields-Badges: Flat-Square, weiße Schrift, Bezeichnerhintergrund `#555555`, Admidio-inspirierter Akzent `#237887` (kein offizieller Markenfarbwert), PHP `#61659A`, GPL `#20753A`. Das native GitHub-Workflow-Statusbadge ist eine genehmigte Designausnahme; seine Farben werden hier nicht gesteuert.
- Lokale Links, Anker, Grafikabmessungen, Palette und rechnerischer Textkontrast werden im actionlint-Workflow automatisiert geprüft. Das prüft nicht die Übersetzungsqualität, die externe Badge-Darstellung, Screenreader-Verhalten, jedes GitHub-Theme, mobile Ansicht oder Browser-Zoom. Vor Freigabe manuell prüfen.
- Die private Schwachstellenmeldung wurde am 29.12.2026 nach ausdrücklicher Freigabe aktiviert und nach Neuladen geprüft. [SECURITY.md](../SECURITY.md) dokumentiert den vertraulichen Meldeweg und die Rückfallmöglichkeit.
- Technische Bezeichner und Ausgaben externer Werkzeuge bleiben unverändert; projektspezifische Benutzerinformationen werden übersetzt, nicht API-Schlüssel, Code oder der rechtliche Lizenztext.

## Contrast / Kontrast

White text / Weiße Schrift: `#FFFFFF`. Minimum / Mindestwert: 4.5:1 (WCAG AA normal-size text / normalgroßer Text). Values are calculated from sRGB background colours, not measured from rendered SVGs / Werte sind aus sRGB-Hintergrundfarben berechnet, nicht aus gerenderten SVGs gemessen.

| Usage / Verwendung | Background / Hintergrund | Ratio / Verhältnis |
|---|---|---:|
| Label / Bezeichner | `#555555` | 7.46:1 |
| Admidio + Workflow API | `#237887` | 5.11:1 |
| PHP | `#61659A` | 5.47:1 |
| License / Lizenz | `#20753A` | 5.73:1 |

[WCAG 2.2: Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

## Tests / Prüfungen

Run locally / Lokal ausführen:

```bash
python3 tests/test_documentation.py
```

[CI results / CI-Ergebnisse](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/actionlint.yml)


## Integration verification / Integrationsprüfung (AC-CI-02.6)

**English:** The [integration CI](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/integration-ci.yml) exercises the actual production shell/Python run blocks in newly created local Git repositories containing only synthetic fixture data. It does not execute the full reusable-workflow invocation in an independent repository, install Admidio with a database, modify caller repositories, create remote tags or publish release assets. The PHPStan test fetches the public Admidio core using `master` and records its resolved commit in the job log. A locally tagged package is inspected for content, export exclusions, SHA-256 and bilingual notes. A single-README project must explicitly configure `readme-files` or provide both required README files. The dependency audit uses an isolated public test dependency; no private dependency list is copied.

**Deutsch:** Die [Integrations-CI](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/workflows/integration-ci.yml) führt die tatsächlichen produktiven Shell-/Python-run-Blöcke in neu erzeugten lokalen Git-Repositories mit ausschließlich synthetischen Testdaten aus. Sie führt keinen vollständigen wiederverwendbaren Workflow-Aufruf in einem unabhängigen Repository aus, installiert Admidio nicht mit Datenbank, verändert keine Aufrufer-Repositories, erzeugt keine Remote-Tags und veröffentlicht keine Release-Dateien. Der PHPStan-Test lädt den öffentlichen Admidio-Kern über `master` und protokolliert den aufgelösten Commit im Job-Log. Ein lokal getaggtes Paket wird auf Inhalt, Export-Ausschlüsse, SHA-256 und zweisprachige Hinweise geprüft. Ein Projekt mit nur einer README muss `readme-files` explizit konfigurieren oder beide geforderten README-Dateien bereitstellen. Die Abhängigkeitsprüfung nutzt eine isolierte öffentliche Testabhängigkeit; keine privaten Abhängigkeitslisten werden übernommen.

| Test scope / Prüfumfang | Expected result / Erwartetes Ergebnis |
|---|---|
| PHP 8.2, 8.3, 8.4, 8.5, 8.6 | Valid syntax and languages pass; invalid syntax and language mismatch fail / Korrekte Syntax und Sprachen bestehen; Syntaxfehler und Sprachabweichung schlagen fehl |
| PHPStan + public Admidio core / öffentlicher Admidio-Kern | Known method passes, nonexistent method fails / Bekannte Methode besteht, nicht vorhandene Methode schlägt fehl |
| Release ZIP / Release-Paket | Bilingual and explicitly configured single-README fixtures pass; missing required README fails / Zweisprachige und explizit konfigurierte Einzel-README-Testdaten bestehen; fehlende Pflicht-README schlägt fehl |
| Gitleaks and Semgrep / Gitleaks und Semgrep | Clean fixture passes; synthetic Semgrep finding blocks in blocking mode, warns in advisory mode; missing configuration fails / Saubere Testdaten bestehen; synthetischer Semgrep-Fund blockiert im blockierenden Modus, warnt im Hinweismodus; fehlende Konfiguration schlägt fehl |
| Composer Audit + Psalm | Real audit of pinned public test dependency; clean and synthetic tainted output cases / Echtes Audit der festgelegten öffentlichen Testabhängigkeit; saubere und synthetisch verunreinigte Ausgabefälle |

First verified run / Erster nachgewiesener Lauf: [52569486942](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/runs/52569486942) (8/8 jobs / Jobs; PHP 8.2.37, 8.3.38, 8.4.29, 8.5.14, 8.6.1; core commit / Kern-Commit `ac0a608ec649d50b4ab75b6f9df2426a50e6b62d`). The optional Composer/Psalm job was added afterwards / Der optionale Composer-/Psalm-Job wurde danach ergänzt.

Extended verified run / Erweiterter nachgewiesener Lauf: [52570014585](https://github.com/Admidio-Community/admidio-plugin-workflows/actions/runs/52570014585) (9/9 jobs / Jobs). The actual Composer lockfile audit and both Psalm 7.58.0 cases passed / Das tatsächliche Composer-Lockfile-Audit und beide Psalm-7.58.0-Testfälle bestanden.


## Theme selection / Theme-Auswahl (AC-CI-02.7)

During final review, the light artwork appeared in the configured dark GitHub theme despite the previous picture/media markup. GitHub's documented theme-specific Markdown fragments were therefore selected after a dark-theme preview showed only the dark artwork. Both image alternatives carry the same descriptive text. Other Markdown renderers may show both images. This is a documented repository-specific deviation from the initial picture-element recommendation. / Bei der Abschlussprüfung erschien im eingestellten dunklen GitHub-Theme trotz des bisherigen picture/media-Markups die helle Grafik. Daher wurden GitHubs dokumentierte Markdown-Theme-Fragmente gewählt, nachdem die Vorschau im dunklen Theme ausschließlich die dunkle Grafik anzeigte. Beide Bildvarianten besitzen denselben aussagekräftigen Alternativtext. Andere Markdown-Renderer können beide Grafiken anzeigen. Dies ist eine dokumentierte Repository-spezifische Abweichung von der ursprünglichen picture-Empfehlung.

Manual GitHub rendering check (2026-12-29): both `README.md` and `README.de.md` rendered exactly one appropriate banner in GitHub's Single theme / Dark default and Single theme / Light default, verified visually and via the exposed descriptive image link. The original theme was restored after the check. Narrow viewport, zoom and assistive-technology testing remain open; this check is not a full accessibility certification. / Manuelle GitHub-Darstellungsprüfung (29.12.2026): Sowohl `README.md` als auch `README.de.md` zeigten in GitHubs Single theme / Dark default und Single theme / Light default jeweils genau eine passende Grafik. Die Kontrolle erfolgte visuell und anhand des zugänglichen beschreibenden Bildlinks. Die ursprüngliche Theme-Einstellung wurde anschließend wiederhergestellt. Prüfungen bei schmaler Ansicht, Zoom und mit assistiven Technologien bleiben offen; diese Prüfung ist kein vollständiger Barrierefreiheitsnachweis.


## Independent pilot / Unabhängiger Pilot (AC-CI-02.8)

The [pilot repository](https://github.com/Admidio-Community/admidio-plugin-workflows-pilot) successfully invoked all four reusable workflows at the reviewed SHA `c827d85a32b51806347d0ddd3626f5cf5d547cd9`. Two independent CI runs passed 7/7 jobs each; the [actual test release](https://github.com/Admidio-Community/admidio-plugin-workflows-pilot/releases/tag/v0.1.0-rc.1) passed packaging and publication. Downloaded ZIP: 10,317 bytes, CRC, exact contents and SHA-256 verified. Composer Audit and Psalm were skipped in this fixture; their separate integration evidence above remains valid. No production installation or database testing. The generic installation instructions remain even with explicit do-not-install notes for the synthetic package. / Das Pilot-Repository rief alle vier wiederverwendbaren Workflows am geprüften SHA erfolgreich auf. Zwei unabhängige CI-Läufe bestanden jeweils 7/7 Jobs; die tatsächliche Test-Vorabversion bestand Paketierung und Veröffentlichung. Heruntergeladenes ZIP: 10.317 Bytes, CRC, exakter Inhalt und SHA-256 verifiziert. Composer Audit und Psalm wurden mangels Konfiguration übersprungen; die separaten Integrationsnachweise bleiben gültig. Keine produktive Installation oder Datenbankprüfung. Die generische Installationsanleitung bleibt trotz ausdrücklicher Nicht-installieren-Hinweise für das synthetische Paket erhalten.

## README language and accessibility / README-Sprache und Barrierefreiheit (AC-CI-02.9)

GitHub's rendered German README inherited the English page language. A private, unpublished Markdown preview demonstrated that an enclosing HTML div with a language attribute preserves the language and Markdown heading/list semantics. Both README sources therefore explicitly declare their primary language. Prior live desktop inspection found 25 structured headings (H1–H3), six visible named images and no empty link names per README; all six tables had header cells. Theme rendering was verified in AC-CI-02.7. Actual 200%/400% browser zoom, a 320 CSS-pixel viewport and a full screen-reader test remain unverified; browser zoom shortcuts did not change the measured viewport. No WCAG conformance claim. / Die gerenderte deutsche README erbte die englische Seitensprache. Eine unveröffentlichte Markdown-Vorschau zeigte, dass ein umschließendes HTML-div mit Sprachattribut Sprache und Markdown-Überschriften-/Listensemantik erhält. Beide README-Quellen deklarieren deshalb ausdrücklich ihre Hauptsprache. Die vorherige Live-Desktopprüfung ergab je README 25 strukturierte Überschriften (H1–H3), sechs sichtbare benannte Bilder und keine leeren Linknamen; alle sechs Tabellen hatten Kopfzellen. Die Theme-Darstellung wurde in AC-CI-02.7 geprüft. Tatsächlicher Browser-Zoom 200%/400%, ein Viewport mit 320 CSS-Pixeln und eine vollständige Screenreader-Prüfung bleiben ungeprüft; die Zoom-Tastenkürzel änderten die gemessene Ansichtsgröße nicht. Kein WCAG-Konformitätsnachweis.

## Post-merge review / Nachprüfung nach Merge (AC-CI-03)

Both READMEs on `947c67d092811d173157bc0eb75331dcfc5a2d0e`: 25 headings, six tables with 17 header cells, six named visible images, four code blocks, 76 visible links with no unnamed links. Six successive links were reachable via Tab with visible focus indicators in both languages (sample). Actual 200/400% zoom, 320 CSS px reflow and screen-reader speech remain unverified. The version-specific release approval explicitly accepts these documented limitations; no accessibility certification. / Beide READMEs auf diesem Commit: 25 Überschriften, sechs Tabellen mit 17 Kopfzellen, sechs sichtbare benannte Bilder, vier Codeblöcke, 76 sichtbare Links ohne unbenannte Links. Sechs aufeinanderfolgende Links waren per Tab mit sichtbarem Fokus erreichbar (Stichprobe). Tatsächlicher Zoom 200/400 %, Reflow bei 320 CSS-Pixeln und Screenreader-Ausgabe bleiben ungeprüft. Die versionsspezifische Freigabe akzeptiert diese dokumentierten Einschränkungen ausdrücklich; kein Barrierefreiheitszertifikat. See / Siehe [PR #3](https://github.com/Admidio-Community/admidio-plugin-workflows/pull/3).
