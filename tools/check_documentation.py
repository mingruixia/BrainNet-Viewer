# SPDX-License-Identifier: GPL-3.0-or-later
"""Check the canonical documents copied into Python/Web installations."""
from pathlib import Path

DOCUMENTS = (
    "README.md", "README.zh-CN.md", "CHANGELOG.md", "CHANGELOG.zh-CN.md",
    "LICENSE", "THIRD_PARTY_NOTICES.md", "CITATION.cff",
)


def verify_documentation(repo):
    repo = Path(repo)
    bundled = repo / "src/python/brainnet_viewer/resources/documentation"
    errors = []
    for name in DOCUMENTS:
        source, copy = repo / name, bundled / name
        if not source.is_file() or not copy.is_file():
            errors.append(f"Missing canonical or bundled document: {name}")
        elif source.read_bytes() != copy.read_bytes():
            errors.append(f"Canonical and bundled documents differ: {name}")
    if errors:
        raise ValueError("; ".join(errors))
    return len(DOCUMENTS)


if __name__ == "__main__":
    count = verify_documentation(Path(__file__).resolve().parents[1])
    print(f"Canonical/bundled documents verified: {count}")
