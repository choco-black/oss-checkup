# oss-checkup

A tiny, dependency-free checker that answers one question: **is this
repository ready for outside contributors?**

New contributors decide in about a minute whether a project is approachable.
They look for a README that explains what the project does and how to run it,
a LICENSE that makes reuse legal, a CONTRIBUTING guide, a code of conduct,
issue templates, and a `.gitignore`. `oss-checkup` scans a repository folder
for exactly those things and prints a score out of 100 with a short report.

Built during **MLH Global Hack Week: Open Source Week** (December 2026).

## Install

No installation and no dependencies — just Python 3.8+ from the standard
library:

```bash
git clone https://github.com/choco-black/oss-checkup.git
cd oss-checkup
```

## Usage

Check the current folder, or pass any repository path:

```bash
python3 checkup.py            # check .
python3 checkup.py ~/code/some-project
python3 checkup.py . --report report.md   # also write a Markdown report
```

Example output:

```text
Score: 90/100
License detected: MIT License

- [x] README with project description (20/20)
- [x] LICENSE file (open-source license) (20/20)
- [x] CONTRIBUTING guide (15/15)
- [x] Code of conduct (10/10)
- [x] .gitignore (10/10)
- [x] README quality signals (15/15)
- [ ] Issue templates (.github/ISSUE_TEMPLATE) (0/10)

Verdict: Contributor-ready: the basics are in place.
```

## What it checks

| Check | Points |
| --- | --- |
| README present | 20 |
| LICENSE present (and which license it looks like) | 20 |
| CONTRIBUTING guide | 15 |
| README quality (length, install section, usage/examples) | 15 |
| Code of conduct | 10 |
| `.gitignore` | 10 |
| Issue templates | 10 |

## Contributing

Issues and pull requests are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
Good first contributions: support another community file, recognise another
license, or add a `--json` output mode.

## License

MIT — see [LICENSE](LICENSE).
