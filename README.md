<p align="center"><img src="assets/banner.svg" alt="ICS Focus Audit" width="100%"></p>

# ICS Focus Audit

> Analyze calendar exports for focus time, meeting load, fragmentation, and recovery gaps.

[![CI](https://github.com/zchstime/ics-focus-audit/actions/workflows/ci.yml/badge.svg)](https://github.com/zchstime/ics-focus-audit/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.11%2B-3776AB)](pyproject.toml) [![Dependencies](https://img.shields.io/badge/runtime_dependencies-0-16a34a)](pyproject.toml) [![MIT](https://img.shields.io/badge/license-MIT-f59e0b)](LICENSE)

ICS Focus Audit is a compact, privacy-friendly command-line utility built around one recurring workflow. It runs without an account or API key, keeps its decisions inspectable, and produces portable output you can use immediately.

## Why it is useful

Analyze calendar exports for focus time, meeting load, fragmentation, and recovery gaps. Instead of hiding simple analysis behind a hosted service, it keeps data local and shows the evidence behind every recommendation.

## Highlights

- Standard ICS event parsing
- Meeting-load summaries
- Focus-block and gap analysis
- Back-to-back streaks count runs of two or more same-day meetings with gaps of zero to under ten minutes. Overlaps and longer breaks end a run.
- No calendar account access
- Zero third-party runtime dependencies

## Quick start

```bash
git clone https://github.com/zchstime/ics-focus-audit.git
cd ics-focus-audit
python -m pip install -e .

ics-focus examples/calendar.ics
```

Use the synthetic [`examples/`](examples/) data for a safe first run. Run `ics-focus --help` for the complete command reference.

## Design

```text
local input → deterministic analysis → cited findings → portable report
```

The default workflow performs no network requests and does not silently modify source data. The implementation is deliberately small enough to audit, teach from, and extend.

## Test

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

GitHub Actions tests Python 3.11, 3.12, and 3.13.

## Roadmap

- Additional import and export formats
- More community-provided edge-case fixtures
- Stable machine-readable report schemas
- Optional plugin hooks while keeping the core dependency-free

If this tool saves you time, **star the repository** and share the workflow you want next. Contributions are welcome—start with the open `good first issue`.

## Community and security

See [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). Never put private data or real credentials in an issue.

## License

[MIT](LICENSE) © 2026 zchstime
