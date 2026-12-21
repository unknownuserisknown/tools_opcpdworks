#!/usr/bin/env python3
"""
Move an ebook made with the upstream Standard Ebooks tools onto this fork's branding.

Usage: rebrand-ebook.py DIRECTORY [DIRECTORY ...]

Replaces the logo, imprint, uncopyright, and `se.css` with this fork's templates,
and rewrites the publisher, identifier, and Standard Ebooks links in
`content.opf`, the colophon, and the cover and titlepage SVGs.
Run `se build-images`, `se lint`, and `se build` afterwards.
"""

import importlib.resources
import shutil
import sys
from pathlib import Path

import regex

import se.branding as b


def template(name: str) -> Path:
	with importlib.resources.as_file(importlib.resources.files("se.data.templates").joinpath(name)) as path:
		return Path(path)


def rebrand(root: Path) -> None:
	epub = root / "src" / "epub"
	if not epub.is_dir():
		raise SystemExit(f"Not an ebook source directory: {root}")

	shutil.copyfile(template("logo.svg"), epub / "images" / "logo.svg")
	for name in ("uncopyright.xhtml",):
		shutil.copyfile(template(name), epub / "text" / name)
	shutil.copyfile(template("se.css"), epub / "css" / "se.css")

	# Imprint: keep this book's transcription paragraph, take everything else from the template.
	imprint_path = epub / "text" / "imprint.xhtml"
	if imprint_path.exists():
		old = imprint_path.read_text(encoding="utf-8")
		new = template("imprint.xhtml").read_text(encoding="utf-8")
		match = regex.search(r"\t\t\t<p>This particular ebook is based on.*?</p>\n", old, flags=regex.DOTALL)
		if match:
			new = regex.sub(r"\t\t\t<p>This particular ebook is based on.*?</p>\n", lambda _: match.group(0), new, flags=regex.DOTALL)
		imprint_path.write_text(new, encoding="utf-8")

	opf_path = epub / "content.opf"
	opf = opf_path.read_text(encoding="utf-8")
	opf = opf.replace("https://standardebooks.org/ebooks/", b.EBOOKS_URL)
	opf = opf.replace('<dc:publisher id="publisher">Standard Ebooks</dc:publisher>', f'<dc:publisher id="publisher">{b.PUBLISHER_NAME}</dc:publisher>')
	opf = opf.replace('<meta property="file-as" refines="#publisher">Standard Ebooks</meta>', f'<meta property="file-as" refines="#publisher">{b.PUBLISHER_FILE_AS}</meta>')
	opf = opf.replace('<link href="https://standardebooks.org/" refines="#publisher" rel="schema:url"/>', f'<link href="{b.PUBLISHER_URL}" refines="#publisher" rel="schema:url"/>')
	opf = opf.replace('refines="#conformance-statement">Standard Ebooks</meta>', f'refines="#conformance-statement">{b.PUBLISHER_NAME}</meta>')
	opf = opf.replace("https://github.com/standardebooks/", b.GITHUB_URL)
	opf_path.write_text(opf, encoding="utf-8")

	colophon_path = epub / "text" / "colophon.xhtml"
	if colophon_path.exists():
		col = colophon_path.read_text(encoding="utf-8")
		col = col.replace('alt="The Standard Ebooks logo."', f'alt="{b.PUBLISHER_NAME} logo."')
		col = regex.sub(r'(<img[^>]*src="\.\./images/logo\.svg"[^>]*?) epub:type="[^"]*publisher-logo[^"]*"', r'\1 epub:type="z3998:publisher-logo"', col)
		col = col.replace('<a href="https://standardebooks.org/">Standard Ebooks</a>', f'<a href="{b.PUBLISHER_URL}">{b.PUBLISHER_NAME}</a>')
		col = regex.sub(r'<a href="https://standardebooks\.org/ebooks/([^"]+)">standardebooks\.org/ebooks/[^<]+</a>', lambda m: f'<a href="{b.EBOOKS_URL}{m.group(1)}">{b.EBOOKS_URL.replace("https://", "")}{m.group(1)}</a>', col)
		closing = regex.search(r"\t\t\t<p>[^<]*welcomes reports.*?</p>\n", template("colophon.xhtml").read_text(encoding="utf-8"), flags=regex.DOTALL)
		if closing:
			col = regex.sub(r"\t\t\t<p>The volunteer-driven Standard Ebooks project.*?</p>\n", lambda _: closing.group(0), col, flags=regex.DOTALL)
		colophon_path.write_text(col, encoding="utf-8")

	for svg_name in ("cover.svg", "titlepage.svg"):
		for svg_path in (root / "images" / svg_name, epub / "images" / svg_name):
			if svg_path.exists():
				svg = svg_path.read_text(encoding="utf-8")
				svg = svg.replace("the Standard Ebooks edition of", f"the {b.PUBLISHER_SHORT_NAME} edition of")
				svg_path.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
	if len(sys.argv) < 2:
		raise SystemExit(__doc__)
	for arg in sys.argv[1:]:
		rebrand(Path(arg))
