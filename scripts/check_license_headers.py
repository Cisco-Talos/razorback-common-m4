#!/usr/bin/env python3
# Copyright (c) 2026 Cisco Systems, Inc. and its affiliates.
#
# Distributed under the terms in the LICENSE file at the root of
# this repository.

"""Check license notices on tracked code and build or configuration files."""

import re
import subprocess
import sys
from pathlib import Path


SOURCE_SUFFIXES = {
    ".ac", ".am", ".awk", ".bat", ".c", ".cc", ".cfg", ".conf", ".cpp",
    ".cs", ".cxx", ".el", ".gemspec", ".go", ".h", ".hcl", ".hpp", ".ini",
    ".java", ".js", ".jsx", ".kt", ".kts", ".l", ".lua", ".m4", ".mako",
    ".mjs", ".mts", ".php", ".pl", ".pm", ".properties", ".ps1", ".py",
    ".rb", ".rs", ".sample", ".sh", ".sql", ".toml", ".tpl", ".ts",
    ".tsx", ".vcl", ".vue", ".y", ".yaml", ".yml",
}
SOURCE_NAMES = {
    ".dockerignore", ".gitattributes", ".gitignore", ".gitmodules",
    "cmakelists.txt", "configure.in", "containerfile", "jenkinsfile",
    "license-header-exceptions.txt", "makefile",
}
EXCEPTIONS = Path("scripts/license-header-exceptions.txt")
NOTICE = re.compile(
    rb"\b(?:copyright|spdx-(?:filecopyrighttext|license-identifier)|"
    rb"public domain|redistribution and use|(?:general public|apache|mit) license|"
    rb"see (?:the )?(?:file )?license file|use, copy, modify)\b|"
    rb"\(c\)[ \t]+(?:19|20)\d\d",
    re.IGNORECASE,
)


def is_source(path):
    name = path.name.lower()
    return (
        path.suffix.lower() in SOURCE_SUFFIXES
        or name in SOURCE_NAMES
        or name.startswith(("dockerfile", ".env."))
        or name.endswith(".c.in")
    )


def tracked_files():
    entries = subprocess.check_output(["git", "ls-files", "-z"]).split(b"\0")
    return {
        path: Path(path)
        for entry in entries
        if entry and (path := entry.decode("utf-8", errors="surrogateescape"))
    }


def main():
    paths = tracked_files()
    exceptions = {
        line for raw in EXCEPTIONS.read_text(encoding="utf-8").splitlines()
        if (line := raw.strip()) and not line.startswith("#")
    }
    failures = [f"{name}: exception has no tracked source file" for name in sorted(
        exceptions - paths.keys()
    )]
    for name, path in sorted(paths.items()):
        if name in exceptions or not is_source(path) or path.is_symlink() or not path.is_file():
            continue
        with path.open("rb") as source:
            prefix = b"\n".join(source.read(16384).splitlines()[:30])
        if b"\0" not in prefix and not NOTICE.search(prefix):
            failures.append(f"{name}: missing a copyright or license notice near the top")
    if failures:
        print("License header check failed:", file=sys.stderr)
        for failure in failures:
            print(f"  {failure}", file=sys.stderr)
        return 1
    print("License headers are complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
