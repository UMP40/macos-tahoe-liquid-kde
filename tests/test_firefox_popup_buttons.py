from __future__ import annotations

import re
from pathlib import Path

THEME_ROOT = (
    Path(__file__).resolve().parent.parent
    / "src/offline/firefox/MacTahoeLiquidKde"
)
HEADERBAR_URLBAR_CSS = THEME_ROOT / "MacTahoe/parts/headerbar-urlbar.css"
BUTTONS_CSS = THEME_ROOT / "MacTahoe/parts/buttons.css"
POPUPS_CONTENTS_CSS = THEME_ROOT / "MacTahoe/parts/popups-contents.css"
CUSTOM_CHROME_CSS = THEME_ROOT / "customChrome.css"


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


def test_searchmode_switcher_height_override_in_custom_chrome():
    """Ensure #urlbar and .searchmode-switcher match the 30px inner height on Firefox 161+ Nova UI."""
    content = _strip_css_comments(
        CUSTOM_CHROME_CSS.read_text(encoding="utf-8")
    )
    assert re.search(
        r"#urlbar\s*\{[^}]*--urlbar-basic-component-size\s*:\s*30px\s*!important\s*;",
        content,
        flags=re.DOTALL,
    )
    assert re.search(
        r"#urlbar\s+\.searchmode-switcher\s*\{[^}]*height\s*:\s*30px\s*!important\s*;",
        content,
        flags=re.DOTALL,
    )


def test_bookmark_moz_button_hosts_not_painted_by_legacy_rules():
    """#editBookmarkPanelDoneButton and #editBookmarkPanelRemoveButton are <moz-button> hosts."""
    content = _strip_css_comments(BUTTONS_CSS.read_text(encoding="utf-8"))
    assert "#editBookmarkPanelDoneButton" not in content
    assert "#editBookmarkPanelRemoveButton" not in content


def test_confirmation_hint_uses_modern_panel_vars_and_part():
    """Avoid white-on-white invisible confirmation-hint caused by obsolete .panel-arrowcontent."""
    content = _strip_css_comments(
        POPUPS_CONTENTS_CSS.read_text(encoding="utf-8")
    )
    assert "#confirmation-hint .panel-arrowcontent" not in content
    assert "#confirmation-hint::part(content)" in content
    assert "--panel-background-color:" in content


if __name__ == "__main__":
    test_no_unscoped_moz_button_shadow_selector()
    test_searchmode_switcher_rule_is_scoped_with_part()
    test_searchmode_switcher_height_override_in_custom_chrome()
    test_bookmark_moz_button_hosts_not_painted_by_legacy_rules()
    test_confirmation_hint_uses_modern_panel_vars_and_part()
    print("OK: Firefox popup & bookmark CSS regression tests passed.")
