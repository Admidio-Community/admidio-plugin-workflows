"""EN: Check reproducible README structure, assets, links and nominal contrast.
DE: Reproduzierbare README-Struktur, Grafiken, Links und rechnerischen Kontrast prüfen.
Not a full accessibility audit / Keine vollständige Barrierefreiheitsprüfung.
"""
from pathlib import Path
import re
import struct
import unittest
from urllib.parse import parse_qs, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
READMES = ("README.md", "README.de.md")
CONTENTS = {name: (ROOT / name).read_text(encoding="utf-8") for name in READMES}
HEADINGS = (
    "Project status|Contents|Features|Limitations|Requirements|Installation and usage|Updating and versioning|Permissions|Configuration|Languages|Accessibility|Security|For developers|Contributing|License",
    "Projektstatus|Inhalt|Funktionen|Einschränkungen|Voraussetzungen|Installation und Verwendung|Versionierung und Aktualisierung|Berechtigungen|Konfiguration|Sprachen|Barrierefreiheit|Sicherheit|Für Entwickler|Mitwirken|Lizenz",
)
COLOURS = ("237887", "61659A", "20753A", "237887")
EXAMPLES = ("release", "php-check", "code-check", "security-scan")


def prose(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


def anchors(text):
    return {re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
            for heading in re.findall(r"^#{1,6} (.+)$", prose(text), re.M)}


def contrast(hex_colour):
    rgb = [int(hex_colour[i:i+2], 16)/255 for i in (0, 2, 4)]
    linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb]
    luminance = sum(v*w for v,w in zip(linear, (.2126, .7152, .0722)))
    return 1.05/(luminance+.05)


def webp_size(data):
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError("Not WebP / Kein WebP")
    pos = 12
    while pos + 8 <= len(data):
        kind, length = struct.unpack_from("<4sI", data, pos)
        body = data[pos+8:pos+8+length]
        if kind == b"VP8X":
            return (int.from_bytes(body[4:7], "little")+1,
                    int.from_bytes(body[7:10], "little")+1)
        if kind == b"VP8 " and body[3:6] == b"\x9d\x01\x2a":
            return tuple(v & 0x3fff for v in struct.unpack_from("<HH", body, 6))
        if kind == b"VP8L" and body[:1] == b"\x2f":
            bits = int.from_bytes(body[1:5], "little")
            return ((bits & 0x3fff)+1, ((bits >> 14) & 0x3fff)+1)
        pos += 8 + length + (length % 2)
    raise ValueError("Missing WebP image / WebP-Bild fehlt")


class DocumentationTests(unittest.TestCase):
    def test_section_order(self):
        for name, headings in zip(READMES, HEADINGS):
            with self.subTest(name=name):
                self.assertEqual(re.findall(r"^## (.+)$", prose(CONTENTS[name]), re.M), headings.split("|"))

    def test_single_h1(self):
        for name, text in CONTENTS.items():
            self.assertEqual(re.findall(r"^# (.+)$", prose(text), re.M), ["Admidio Plugin Workflows"], name)

    def test_document_languages(self):
        for name, lang in zip(READMES, ('en', 'de')):
            with self.subTest(name=name):
                self.assertTrue(CONTENTS[name].startswith(f'<div lang="{lang}">\n\n'))
                self.assertTrue(CONTENTS[name].rstrip().endswith('</div>'))

    def test_language_links(self):
        self.assertIn("[Deutsch](README.de.md)", CONTENTS["README.md"])
        self.assertIn("[English](README.md)", CONTENTS["README.de.md"])

    def test_local_links_and_anchors(self):
        files = [ROOT / name for name in READMES] + [ROOT / "SECURITY.md", ROOT / "CHANGELOG.md", ROOT / "RELEASE.md", ROOT / "docs/QUALITY.md", ROOT / "docs/images/README.md"]
        for file in files:
            text = prose(file.read_text(encoding="utf-8"))
            for link in re.findall(r"\]\(([^)\n]+)\)", text):
                target = urlsplit(link)
                if target.scheme or target.netloc:
                    continue
                path = (file.parent / unquote(target.path)).resolve() if target.path else file
                with self.subTest(file=file.name, link=link):
                    self.assertTrue(path.is_relative_to(ROOT) and path.exists())
                    if target.fragment:
                        self.assertTrue(path.is_file())
                        self.assertIn(unquote(target.fragment), anchors(path.read_text(encoding="utf-8")))

    def test_banner_dimensions_format_size(self):
        for theme in ("light", "dark"):
            path = ROOT / f"docs/images/banner-{theme}.webp"
            with self.subTest(theme=theme):
                data = path.read_bytes()
                self.assertLess(len(data), 300_000)
                self.assertEqual(webp_size(data), (2400, 600))

    def test_banner_theme_sources_and_alt(self):
        for name, text in CONTENTS.items():
            with self.subTest(name=name):
                lines = [line for line in text.splitlines() if line.startswith('![')]
                self.assertEqual(len(lines), 2)
                for line, theme in zip(lines, ("dark", "light")):
                    self.assertRegex(line, rf"^!\[[^\]]{{20,}}\]\(https://[^)]+/docs/images/banner-{theme}\.webp#gh-{theme}-mode-only\)$")
                    self.assertIn("Codequalität" if ".de." in name else "code quality", line)
                self.assertEqual(lines[0].split("](", 1)[0], lines[1].split("](", 1)[0])

    def test_badge_style_palette_and_order(self):
        for name, text in CONTENTS.items():
            urls = re.findall(r"\((https://img\.shields\.io/badge/[^)]+)\)", text)
            self.assertEqual(len(urls), 4, name)
            for url, colour in zip(urls, COLOURS):
                parsed = urlsplit(url)
                self.assertTrue(parsed.path.endswith("-"+colour))
                query = parse_qs(parsed.query)
                self.assertEqual(query.get("style"), ["flat-square"])
                self.assertEqual(query.get("labelColor"), ["555555"])
                self.assertNotIn("color", query)

    def test_badge_nominal_contrast(self):
        for colour in set(COLOURS + ("555555",)):
            with self.subTest(colour=colour):
                self.assertGreaterEqual(contrast(colour), 4.5)

    def test_native_badge_exception(self):
        for text in CONTENTS.values():
            self.assertEqual(text.count("/actions/workflows/actionlint.yml/badge.svg?branch=main&event=push"), 1)
        self.assertIn("approved design exception", CONTENTS["README.md"])
        self.assertIn("genehmigte Designausnahme", CONTENTS["README.de.md"])

    def test_examples_are_identical(self):
        expected = [(ROOT / "beispiele" / (name+".yml")).read_text(encoding="utf-8").strip() for name in EXAMPLES]
        for name, text in CONTENTS.items():
            self.assertEqual([s.strip() for s in re.findall(r"```yaml\n(.*?)\n```", text, re.S)], expected, name)
        for example in expected:
            self.assertIn("@v1", example)
            self.assertIn("# EN:", example)
            self.assertIn("# DE:", example)

    def test_configuration_keys_match(self):
        for name in EXAMPLES:
            workflow = (ROOT / ".github/workflows" / f"plugin-{name}.yml").read_text(encoding="utf-8")
            inputs = workflow.split("    inputs:\n", 1)[1].split("\npermissions:", 1)[0]
            keys = re.findall(r"^      ([a-z][a-z-]+):$", inputs, re.M)
            self.assertTrue(keys)
            for key in keys:
                for readme in READMES:
                    self.assertRegex(CONTENTS[readme], rf"(?m)^\| `{key}`|^\| `install-note-de`, `{key}`", f"{readme}: {key}")

    def test_bilingual_policy(self):
        policy = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
        self.assertIn("## English", policy)
        self.assertIn("## Deutsch", policy)
        self.assertIn("/security/advisories", policy)
        for readme in CONTENTS.values():
            self.assertIn("(SECURITY.md)", readme)

    def test_license_bound_to_existing_file(self):
        self.assertIn("Version 2", (ROOT / "LICENSE").read_text(encoding="utf-8"))
        for text in CONTENTS.values():
            self.assertIn("GPL--2.0", text)
            self.assertIn("(LICENSE)", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)

