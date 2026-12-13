from __future__ import annotations

import re
from pathlib import Path

THEME_ROOT = (
    Path(__file__).resolve().parent.parent
    / "src/offline/firefox/MacTahoeLiquidKde"
)
HEADERBAR_URLBAR_CSS = THEME_ROOT / "MacTahoe/parts/headerbar-urlbar.css"


def _strip_css_comments(text: str) -> str:
    return re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)


def test_no_unscoped_moz_button_shadow_selector():
    """Ensure no stylesheet hijacks all <moz-button> shadow roots (e.g. popup notifications)."""
    unscoped_pattern = re.compile(
        r"(?:^|[},;])\s*#main-button\s+\.button-background\.labelled\b",
        re.MULTILINE,
    )
    for css_file in sorted(THEME_ROOT.rglob("*.css")):
        content = _strip_css_comments(css_file.read_text(encoding="utf-8"))
        assert not unscoped_pattern.search(content), (
            f"Unscoped shadow-DOM selector '#main-button .button-background.labelled' "
            f"found in {css_file.relative_to(THEME_ROOT)}"
        )


def test_searchmode_switcher_rule_is_scoped_with_part():
    content = _strip_css_comments(
        HEADERBAR_URLBAR_CSS.read_text(encoding="utf-8")
    )
    assert '#urlbar .searchmode-switcher[label]:not([label=""])::part(button)' in content
    assert "#urlbar[searchmode] .searchmode-switcher::part(button)" in content


if __name__ == "__main__":
    test_no_unscoped_moz_button_shadow_selector()
    test_searchmode_switcher_rule_is_scoped_with_part()
    print("OK: Firefox popup button CSS scoping tests passed.")
