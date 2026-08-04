#!/usr/bin/env python3
"""Enforce the public-interface test rule.

Tests may only import `from <package> import <name>` where <name> appears in
the package __init__.py's __all__. Underscore names and non-exported submodule
paths are review-blocking violations.

Exit 0 = clean, 1 = violations (printed one per line), 2 = config error.
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

SRC = Path("src")
TESTS = Path("tests")


def exported_names(package_init: Path) -> set[str] | None:
    """Return the __all__ list of a package, or None if it has no __all__."""
    tree = ast.parse(package_init.read_text())
    for node in ast.walk(tree):
        targets = []
        if isinstance(node, ast.Assign):
            targets = [t.id for t in node.targets if isinstance(t, ast.Name)]
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            targets = [node.target.id]
        if "__all__" in targets and isinstance(node.value, (ast.List, ast.Tuple)):
            return {
                elt.value
                for elt in node.value.elts
                if isinstance(elt, ast.Constant) and isinstance(elt.value, str)
            }
    return None


def local_packages() -> dict[str, set[str] | None]:
    if not SRC.is_dir():
        print(f"config error: {SRC}/ not found", file=sys.stderr)
        sys.exit(2)
    return {
        init.parent.name: exported_names(init)
        for init in SRC.glob("*/__init__.py")
    }


def check_test_file(path: Path, packages: dict[str, set[str] | None]) -> list[str]:
    violations = []
    tree = ast.parse(path.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            parts = node.module.split(".")
            if parts[0] not in packages:
                continue
            if len(parts) > 1:
                violations.append(
                    f"{path}:{node.lineno}: imports submodule "
                    f"'{node.module}' — tests import only from the package root"
                )
                continue
            allowed = packages[parts[0]]
            if allowed is None:
                violations.append(
                    f"{path}:{node.lineno}: package '{parts[0]}' has no "
                    f"__all__ — no public surface, not directly testable"
                )
                continue
            for alias in node.names:
                if alias.name.startswith("_") or alias.name not in allowed:
                    violations.append(
                        f"{path}:{node.lineno}: '{alias.name}' is not in "
                        f"{parts[0]}.__all__ — private/unexported, untestable"
                    )
        elif isinstance(node, ast.Import):
            for alias in node.names:
                parts = alias.name.split(".")
                if parts[0] in packages and len(parts) > 1:
                    violations.append(
                        f"{path}:{node.lineno}: imports submodule "
                        f"'{alias.name}' — tests import only from the package root"
                    )
    return violations


def main() -> int:
    packages = local_packages()
    violations = []
    for test_file in sorted(TESTS.rglob("test_*.py")):
        violations += check_test_file(test_file, packages)
    for v in violations:
        print(v)
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
