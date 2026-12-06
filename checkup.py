#!/usr/bin/env python3
"""oss-checkup: check whether a repository is ready for outside contributors.

Scans a local repository (or a GitHub repo downloaded as a folder) for the
community files and basics that make an open-source project approachable:
README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, issue templates, .gitignore,
and a few README quality signals. Prints a score out of 100 and a short
report, and can write the report as Markdown.

Usage:
    python3 checkup.py [path] [--report report.md]

No dependencies beyond the Python 3 standard library.
"""

import argparse
import os
import sys

# (key, label, weight, candidate filenames)
FILE_CHECKS = [
    ("readme", "README with project description", 20,
     ["README.md", "README.rst", "README.txt", "README"]),
    ("license", "LICENSE file (open-source license)", 20,
     ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md"]),
    ("contributing", "CONTRIBUTING guide", 15,
     ["CONTRIBUTING.md", "CONTRIBUTING", "docs/CONTRIBUTING.md",
      ".github/CONTRIBUTING.md"]),
    ("coc", "Code of conduct", 10,
     ["CODE_OF_CONDUCT.md", "CODE_OF_CONDUCT", "docs/CODE_OF_CONDUCT.md",
      ".github/CODE_OF_CONDUCT.md"]),
    ("gitignore", ".gitignore", 10, [".gitignore"]),
]

KNOWN_LICENSE_HINTS = [
    "MIT License", "Apache License", "GNU GENERAL PUBLIC LICENSE",
    "GNU LESSER GENERAL PUBLIC LICENSE", "BSD 2-Clause", "BSD 3-Clause",
    "Mozilla Public License", "ISC License", "The Unlicense",
]


def find_file(root, candidates):
    for name in candidates:
        path = os.path.join(root, name)
        if os.path.isfile(path):
            return path
    return None


def readme_quality(root, readme_path):
    """Return (points, notes) for README content signals, max 15 points."""
    if not readme_path:
        return 0, ["no README to evaluate"]
    try:
        text = open(readme_path, encoding="utf-8", errors="replace").read()
    except OSError:
        return 0, ["README exists but could not be read"]
    points, notes = 0, []
    if len(text) >= 400:
        points += 5
        notes.append("README has real substance (>= 400 chars)")
    else:
        notes.append("README is very short; add a description and usage")
    lowered = text.lower()
    if "install" in lowered or "getting started" in lowered or "setup" in lowered:
        points += 5
        notes.append("README explains how to install / get started")
    else:
        notes.append("README could use an install / getting-started section")
    if "usage" in lowered or "example" in lowered or "```" in text:
        points += 5
        notes.append("README shows usage or examples")
    else:
        notes.append("README could use a usage example or code block")
    return points, notes


def license_kind(root, license_path):
    if not license_path:
        return None
    try:
        text = open(license_path, encoding="utf-8", errors="replace").read(4000)
    except OSError:
        return None
    for hint in KNOWN_LICENSE_HINTS:
        if hint.lower() in text.lower():
            return hint
    return "unrecognized license text"


def issue_templates(root):
    base = os.path.join(root, ".github", "ISSUE_TEMPLATE")
    if os.path.isdir(base) and any(os.scandir(base)):
        return True
    return os.path.isfile(os.path.join(root, ".github", "ISSUE_TEMPLATE.md"))


def run_checks(root):
    results = []
    total = 0
    for key, label, weight, candidates in FILE_CHECKS:
        found = find_file(root, candidates)
        earned = weight if found else 0
        total += earned
        results.append((label, bool(found), earned, weight,
                        os.path.relpath(found, root) if found else ""))
    points, notes = readme_quality(
        root, find_file(root, FILE_CHECKS[0][3]))
    total += points
    results.append(("README quality signals", points > 0, points, 15,
                    "; ".join(notes)))
    has_templates = issue_templates(root)
    total += 10 if has_templates else 0
    results.append(("Issue templates (.github/ISSUE_TEMPLATE)", has_templates,
                    10 if has_templates else 0, 10, ""))
    lic = license_kind(root, find_file(root, FILE_CHECKS[1][3]))
    return results, total, lic


def render_report(root, results, total, lic, as_markdown=False):
    lines = []
    title = f"oss-checkup report for {os.path.abspath(root)}"
    lines.append(f"# {title}" if as_markdown else title)
    lines.append("")
    lines.append(f"Score: {total}/100")
    if lic:
        lines.append(f"License detected: {lic}")
    lines.append("")
    for label, ok, earned, weight, extra in results:
        mark = "x" if ok else " "
        line = f"- [{mark}] {label} ({earned}/{weight})"
        if extra:
            line += f" — {extra}"
        lines.append(line)
    lines.append("")
    if total >= 80:
        verdict = "Contributor-ready: the basics are in place."
    elif total >= 50:
        verdict = "Getting there: a few community files would help a lot."
    else:
        verdict = "Early days: start with a README and a LICENSE."
    lines.append(f"Verdict: {verdict}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Check whether a repository is ready for contributors.")
    parser.add_argument("path", nargs="?", default=".",
                        help="repository folder to check (default: .)")
    parser.add_argument("--report", metavar="FILE",
                        help="also write the report as Markdown to FILE")
    args = parser.parse_args(argv)

    root = args.path
    if not os.path.isdir(root):
        print(f"error: {root} is not a directory", file=sys.stderr)
        return 2
    results, total, lic = run_checks(root)
    print(render_report(root, results, total, lic), end="")
    if args.report:
        with open(args.report, "w", encoding="utf-8") as fh:
            fh.write(render_report(root, results, total, lic,
                                   as_markdown=True))
        print(f"(report written to {args.report})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
