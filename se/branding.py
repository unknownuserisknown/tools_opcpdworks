"""
Branding for this fork of the Standard Ebooks toolset.

Every publisher-specific name and URL the tools write or check lives here,
so the imprint can be changed in one place.
"""

PUBLISHER_NAME = "The Orthodox Presbyterian Church"
# The publisher name as it sorts and as it is used after "the" in running text.
PUBLISHER_FILE_AS = "Orthodox Presbyterian Church, The"
PUBLISHER_SHORT_NAME = "Orthodox Presbyterian Church"
PUBLISHER_DOMAIN = "opc.org"
PUBLISHER_URL = "https://opc.org/"
# Ebook identifiers and canonical URLs look like `{EBOOKS_URL}<author>/<title>`.
EBOOKS_URL = "https://opc.org/ebooks/"
EBOOKS_DISPLAY_URL = "opc.org/ebooks/"
# Where each ebook's source repository lives, as `{GITHUB_URL}<repo-name>`.
GITHUB_URL = "https://github.com/unknownuserisknown/"
TOOLS_URL = "https://github.com/unknownuserisknown/tools_opcpdworks"

# Regex-escaped forms, for code that matches identifiers and URLs.
EBOOKS_URL_REGEX = EBOOKS_URL.replace(".", "\\.")
PUBLISHER_URL_REGEX = r"https?://(www\.)?opc\.org/"

# SVG titles that carry this marker are the publisher's own logo and title art.
SVG_TITLE_MARKERS = (PUBLISHER_SHORT_NAME, "Standard Ebooks")

# Lint (m-054) checks links to the publisher's ebook pages and home page against these.
CANONICAL_URL_SEARCH_REGEX = r"https?://(www\.)?opc\.org/(ebooks\b|$)"
CANONICAL_URL_EXPECTED_REGEX = r"https://opc\.org(/|/ebooks(/[a-z0-9\-_]+)+)($|[#\"<])"
