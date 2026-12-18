from __future__ import annotations

import gzip
import xml.etree.ElementTree as ET
from pathlib import Path

THEME_BASE = Path(__file__).resolve().parent.parent / "src/offline/plasma-theme"
LIGHT_SVGZ = THEME_BASE / "MacTahoeLiquidKde-Light/widgets/panel-background.svgz"
DARK_SVGZ = THEME_BASE / "MacTahoeLiquidKde-Dark/widgets/panel-background.svgz"


def _rect_by_id(svgz_path: Path, element_id: str) -> ET.Element:
    root = ET.fromstring(gzip.decompress(svgz_path.read_bytes()))
    for elem in root.iter():
        if elem.attrib.get("id") == element_id:
            return elem
    raise AssertionError(f"Missing element #{element_id} in {svgz_path}")


def test_panel_background_light_and_dark_are_identical():
    assert LIGHT_SVGZ.read_bytes() == DARK_SVGZ.read_bytes()


def test_dock_floating_margins_stay_compact():
    """Keep invisible floating-panel margins compact so dodgewindows does not trigger early."""
    for svgz in (LIGHT_SVGZ, DARK_SVGZ):
        assert _rect_by_id(svgz, "floating-hint-top-margin").attrib["height"] == "12"
        assert _rect_by_id(svgz, "floating-hint-left-margin").attrib["width"] == "12"
        assert _rect_by_id(svgz, "floating-hint-right-margin").attrib["width"] == "12"
        assert _rect_by_id(svgz, "floating-hint-bottom-margin").attrib["height"] == "8"


if __name__ == "__main__":
    test_panel_background_light_and_dark_are_identical()
    test_dock_floating_margins_stay_compact()
    print("OK: Dock floating margin regression tests passed.")
