# VibeLeads connector plugin

Find businesses and work contacts you can sell to, from your AI assistant. This plugin connects your assistant to the VibeLeads server behind the dashboard at [vibeleads.app](https://www.vibeleads.app), which returns work contacts only.

```text
https://www.vibeleads.app/mcp
```

## What is inside

- `mcp.json` and `.mcp.json`: the one server address above.
- `skills/vibeleads/SKILL.md`: a short guide for the assistant (plan a search or pick a catalog job, show its price, wait for the yes).
- Manifests for Claude (`.claude-plugin`), Codex and ChatGPT (`plugin.json`, `.codex-plugin`) and Cursor (`.cursor-plugin`).

The tools are not listed in this plugin. The server sends them live, so new VibeLeads tools appear without a plugin update.

## Install

- **Claude Code:** `/plugin marketplace add khadinakbarlabs/vibeleads`, then `/plugin install vibeleads@vibeleads-local`, then open `/mcp`, pick `vibeleads` and sign in.
- **Codex:** clone the repo, run `codex plugin marketplace add /absolute/path/to/vibeleads`, then `codex plugin add vibeleads@vibeleads-local`.
- **ChatGPT, Claude, Cursor or any MCP client:** add the address above as a remote MCP server with OAuth.

Sign in with your own Apify account in the browser. There is no key to copy.

## Data sources, legal basis and opt-out

- **Where the data comes from:** public business pages (company websites, directories, maps listings, job posts, reviews, company registries and professional profiles) and contact look-up tools. All of it is collected by VibeLeads Actors that run on the user's own Apify account. This plugin holds no database of people.
- **What a list can hold:** a person's name, job title, work email, work phone and profile link. The server returns work contacts only: personal emails, private mobile numbers, home addresses and birth dates are not looked up and are taken out of results. Public profiles and public posts can be read when the user asks for them.
- **Legal basis:** legitimate interest in business-to-business outreach (GDPR Article 6(1)(f)). The person who runs a search holds that list. They must have their own lawful reason to use it, keep requests minimal and follow the outreach rules that apply to them.
- **Opt-out:** anyone listed can ask to be removed at [vibeleads.app/opt-out](https://www.vibeleads.app/opt-out), or by emailing hello@khadinakbar.com with the email, phone or profile link to remove. VibeLeads then leaves it out of every answer. Because lists sit in each user's own account, users must also honour removal requests: delete the person from their lists and add them to their do-not-contact list so later searches skip them.

## What is sent where

Your assistant sends your request to `www.vibeleads.app/mcp`, which runs the search in your own Apify account and returns the results. The plugin contains only text and images: no scripts, hooks or keys. Signing in gives VibeLeads access to your Apify account, and Apify's sign-in screen says so. The [privacy page](https://www.vibeleads.app/privacy) lists what is kept and for how long.

## What each tool can do

| Kind | Tools |
|---|---|
| Only read | `find_catalog_jobs`, `get_catalog_job`, `explore_vibeleads`, `get_lead_results`, `get_task_status`, `list_my_searches`, `export_leads`, `read_do_not_contact`, `check_my_account`, `small_run_limits` |
| Can use credit on your Apify account | `plan_lead_search` and `revise_lead_search` (only a plan inside your small-run limit), `start_lead_search`, `run_catalog_job`, `search_local_businesses`, `search_companies_and_people`, `run_playbook`, `check_websites`, `fill_contacts`, `check_list_sites_and_emails`, `create_automation`, `find_youtube_creators`, `switch_automation` (a resumed one runs again) |
| Change your saved data | `mark_lead`, `clean_list`, `add_to_do_not_contact`, `lower_small_run_limits` |
| Delete | `remove_from_do_not_contact`, `delete_automation` |
| Send messages | None |

## Cost and approval

Searches run on your own Apify account. VibeLeads shows the most a step can cost and asks for your yes. One exception: a step quoted at $0.05 or less can run at once and return a receipt, up to $0.50 a day. You can lower that limit or turn it off by asking your assistant. Listing your searches, reading and exporting leads, marking outcomes and cleaning lists are free. Prices: [Apify Actor page](https://apify.com/khadinakbar/vibeleads/pricing).

## No connector?

If your assistant cannot add a remote connector, use the [skills plugin](https://github.com/khadinakbarlabs/vibeleads-plugin/tree/main/plugin) with your own `apify login`.

## Links

[Privacy](https://www.vibeleads.app/privacy) · [Terms](https://www.vibeleads.app/terms) · [Support](https://github.com/khadinakbarlabs/vibeleads-plugin/issues) · hello@khadinakbar.com · MIT licence
