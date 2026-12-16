---
name: Bug Report
about: Report a bug in Source Navigator
title: "[BUG] "
labels: bug
assignees: ''
---

## Environment

- **Source Navigator version**: (run `source-navigator --version`)
- **Python version**: (run `python --version`)
- **OS**: (e.g., Ubuntu 22.04, macOS 14, Windows 11)

## Description

A clear and concise description of what the bug is.

## Steps to Reproduce

1. Create a file `Test.kt` with:
   ```kotlin
   // minimal code that triggers the bug
   ```
2. Run: `source-navigator . --dry-run`
3. Observe the error

## Expected Behavior

What you expected to happen.

## Actual Behavior

What actually happened. Include full command output (use `--verbose` if relevant).

## Additional Context

- Does this happen with `--no-cache`?
- Is it specific to certain Kotlin constructs (inline functions, extension functions, generics, etc.)?
- Any related issues or PRs?

## Checklist

- [ ] I have searched existing issues
- [ ] I have provided a minimal reproduction case
- [ ] I have included verbose output
- [ ] This is not a known limitation (see docs/ANALYSIS_LIMITATIONS.md)