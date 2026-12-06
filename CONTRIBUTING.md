# Contributing to oss-checkup

Thanks for stopping by! This is a small project and contributions of all
sizes are welcome.

## Getting started

1. Fork the repository and clone your fork.
2. Make sure `python3 checkup.py .` runs against this repo itself.
3. Create a branch for your change: `git checkout -b my-change`.

## Making a change

- Keep the tool dependency-free: Python standard library only.
- Keep it a single file (`checkup.py`) unless there is a strong reason not to.
- If you add a check, add it to the table in the README as well.
- Run the checker on this repo before opening a pull request; the score for
  this repo itself should not go down because of your change.

## Opening a pull request

Describe what you changed and why, and paste the before/after score output
for a sample repository if your change affects scoring. Small, focused pull
requests are easier to review and more likely to be merged.

## Reporting bugs

Open an issue with the command you ran, what you expected, and what happened.
