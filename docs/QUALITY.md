# Documentation quality / Dokumentationsqualität

## English

AC-CI-02.5 uses the Community README/design draft v0.1.1 and the agreed accessible badge palette as its reference. This repository is a workflow tool, not an Admidio plugin. Installation, data migration, backup/removal and role management are therefore documented only where applicable (caller configuration and version rollback). No independent accessibility certification is claimed; joint standard and release approval remain pending.

- Both README versions use the same section order, caller examples and configuration keys. Each links to the other.
- Banner assets: WebP, 2400 × 600 (4:1), below 300 KB each; equivalent bilingual title and subject, with descriptive alternative text. The illustrations differ slightly between themes. Essential information is repeated as text.
- Shields badges: flat-square, white text, label background `#555555`, Admidio-inspired accent `#237887` (not an official brand colour), PHP `#61659A`, GPL `#20753A`. Native GitHub workflow status badge is an approved style exception; its colours are not controlled here.
- Local links, anchors, display dimensions, palette and nominal text contrast are checked automatically in the actionlint workflow. This does not verify translation accuracy or the external badge rendering, screen reader behavior, every GitHub theme, mobile viewport or browser zoom. Check these manually before release.
- Private vulnerability reporting was disabled when audited on 2026-12-29. A confidential fallback request is documented in [SECURITY.md](../SECURITY.md); enabling the GitHub feature requires a separate repository-settings decision before final release.
- Technical identifiers and external tool outputs remain unchanged; translate project-authored user information, not API keys, code or the legal license text.

## Deutsch

AC-CI-02.5 verwendet den Community-README-/Designentwurf v0.1.1 und die vereinbarte kontrastoptimierte Badge-Palette als Referenz. Dieses Repository ist ein Workflow-Werkzeug, kein Admidio-Plugin. Installation, Datenmigration, Sicherung/Entfernung und Rollenverwaltung werden daher nur insoweit dokumentiert, wie sie anwendbar sind (Aufruferkonfiguration und Versionsrückfall). Eine unabhängige Barrierefreiheitszertifizierung wird nicht beansprucht; die gemeinsame Standard- und Release-Freigabe steht aus.

- Beide README-Sprachversionen verwenden dieselbe Kapitelreihenfolge, Aufrufbeispiele und Konfigurationsschlüssel. Sie verlinken sich gegenseitig.
- Banner: WebP, 2400 × 600 (4:1), jeweils unter 300 KB; gleichwertiger zweisprachiger Titel und Themenbezug, aussagekräftige Alternativtexte. Die Illustrationen unterscheiden sich zwischen den Modi geringfügig. Wesentliche Informationen werden zusätzlich als Text angeboten.
- Shields-Badges: Flat-Square, weiße Schrift, Bezeichnerhintergrund `#555555`, Admidio-inspirierter Akzent `#237887` (kein offizieller Markenfarbwert), PHP `#61659A`, GPL `#20753A`. Das native GitHub-Workflow-Statusbadge ist eine genehmigte Designausnahme; seine Farben werden hier nicht gesteuert.
- Lokale Links, Anker, Grafikabmessungen, Palette und rechnerischer Textkontrast werden im actionlint-Workflow automatisiert geprüft. Das prüft nicht die Übersetzungsqualität, die externe Badge-Darstellung, Screenreader-Verhalten, jedes GitHub-Theme, mobile Ansicht oder Browser-Zoom. Vor Freigabe manuell prüfen.
- Die private Schwachstellenmeldung war bei der Prüfung am 29.12.2026 deaktiviert. Eine vertrauliche Kontaktanfrage ist als Rückfallweg in [SECURITY.md](../SECURITY.md) beschrieben; die Aktivierung in GitHub erfordert eine gesonderte Entscheidung vor der abschließenden Freigabe.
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
