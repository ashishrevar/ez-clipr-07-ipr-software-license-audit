#!/usr/bin/env python3
"""Check open-source software license compatibility for academic & commercial projects."""
import json
from pathlib import Path

COMPATIBILITY = {
    ("MIT", "Apache-2.0"): "Compatible (attribution + NOTICE preserved)",
    ("MIT", "GPL-3.0"): "One-way compatible (combined work must be GPL-3.0)",
    ("Apache-2.0", "GPL-2.0"): "Incompatible (patent termination clause conflict)",
    ("BSD-3-Clause", "MIT"): "Compatible (attribution preserved)",
}


def check_pair(dep_license: str, project_license: str) -> str:
    if dep_license == project_license:
        return "Compatible (identical license)"
    return COMPATIBILITY.get((dep_license, project_license), "Review required with legal/IPR cell")


if __name__ == "__main__":
    deps = json.loads(Path("samples/project_deps.json").read_text(encoding="utf-8"))
    proj = deps["project_license"]
    for d in deps["dependencies"]:
        print(f"{d['name']} ({d['license']}) -> project ({proj}): {check_pair(d['license'], proj)}")
