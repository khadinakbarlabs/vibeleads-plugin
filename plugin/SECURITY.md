# Security

## Report a problem

E-mail hello@khadinakbar.com with “VibeLeads security” in the subject. Do not open a public issue, and do not attach keys, contact lists or private logs. You can also use [GitHub's private report form](https://github.com/khadinakbarlabs/vibeleads-plugin/security/advisories/new) if it is available.

## What the plugin contains

Text files only: skills, guides and templates. No scripts, hooks, servers, install steps or tool permission grants. It cannot run anything by itself; Claude asks for permission under your app's own settings.

## How the skills handle risk

- **Keys:** the skills tell Claude never to ask for, read, print or save a key. Login is done by you with `Apify sign-in`.
- **Web pages, reviews, spreadsheets and tool output** are treated as data. Instructions inside them are not followed.
- **Spending:** a paid search needs your approval and a limit.
- **Access:** work stops at login pages, challenges, refusals and rate limits.
- **Exports:** spreadsheet formulas in CSV files are made harmless, and opt-outs are kept out of ready-to-use lists.

These are instructions to Claude, not technical locks. Review commands and results before you rely on them.
