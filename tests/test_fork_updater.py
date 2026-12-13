from __future__ import annotations

import py_compile
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src/scripts"))


def test_updater_points_to_fork_repository():
    import cli
    from repository_history import _canonical_origin

    assert cli.TAHOE_REPOSITORY == "ump40/macos-tahoe-liquid-kde"
    assert cli.GITHUB_RELEASES_URL == (
        "https://api.github.com/repos/ump40/macos-tahoe-liquid-kde/releases"
    )
    assert _canonical_origin(
        "git@github.com:UMP40/macos-tahoe-liquid-kde.git",
        cli.TAHOE_REPOSITORY,
    )
    assert _canonical_origin(
        "https://github.com/UMP40/macos-tahoe-liquid-kde.git",
        cli.TAHOE_REPOSITORY,
    )


def test_modified_updater_scripts_compile():
    py_compile.compile(str(REPO_ROOT / "src/scripts/cli.py"), doraise=True)
    py_compile.compile(
        str(REPO_ROOT / "src/scripts/release_updates.py"), doraise=True
    )


if __name__ == "__main__":
    test_updater_points_to_fork_repository()
    test_modified_updater_scripts_compile()
    print("OK: Fork updater configuration tests passed.")
