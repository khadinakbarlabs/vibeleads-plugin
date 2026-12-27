# VibeLeads: B2B Lead Finder

<img src="plugin/assets/icon.png" alt="VibeLeads Momentum logo" width="96" height="96">

The skills-only plugin, `vibeleads-b2b`. What it does, what it runs, setup, example requests, troubleshooting and policies are in the [plugin README](plugin/README.md).

![Fictional report preview](assets/report-preview.png)

The preview uses fictional demonstration records.

## Development and testing

Python 3.10+ is needed for the maintainer tools in `tools/`, which are not part of the installed plugin. They use only the standard library, plus `curl` for the public metadata refresh.

```sh
python3 tools/lead-engine/refresh_catalog.py      # public metadata only, no runs
python3 tools/lead-engine/build_source_guides.py  # rewrites the guides in plugin/
python3 -m unittest discover -s tests -v
python3 scripts/validate_package.py
claude plugin validate ./plugin --profile directory --strict
python3 scripts/package_release.py --output /absolute/path/to/export-directory
```

## Distribution boundary

The `plugin/` folder is the installable package and contains one shared skill tree. Repository-level tests, release tools, review evidence and marketing images stay outside installations. Claude directory scans should select `plugin` as the repository folder. The internal identifier is now `vibeleads-b2b`; replace an earlier `vibeleads` installation and use `/vibeleads-b2b:lead-engine`. The display brand stays VibeLeads.
