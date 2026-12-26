# VibeLeads connector plugin

Find businesses and work contacts you can sell to, from your AI assistant. This plugin connects your assistant to the VibeLeads server behind the dashboard at [vibeleads.app](https://www.vibeleads.app), at an address that returns work contacts only.

```text
https://www.vibeleads.app/mcp/work
```

## What is inside

- `mcp.json` and `.mcp.json`: the one server address above.
- `skills/vibeleads/SKILL.md`: a short guide for the assistant (start with the "start here" tool, show the plan and its price).
- Manifests for Claude (`.claude-plugin`), Codex and ChatGPT (`plugin.json`, `.codex-plugin`) and Cursor (`.cursor-plugin`).

The tools are not listed in this plugin. The server sends them live, so new VibeLeads tools appear without a plugin update.

## Install

- **Claude Code:** `/plugin marketplace add khadinakbarlabs/vibeleads`, then `/plugin install vibeleads@vibeleads-local`, then open `/mcp`, pick `vibeleads` and sign in.
- **Codex:** clone the repo, run `codex plugin marketplace add /absolute/path/to/vibeleads`, then `codex plugin add vibeleads@vibeleads-local`.
- **ChatGPT, Claude, Cursor or any MCP client:** add the address above as a remote MCP server with OAuth.

Sign in with your own Apify account in the browser. There is no key to copy.

## Data sources, legal basis and opt-out

- **Where the data comes from:** public business pages (company websites, directories, maps listings, job posts, reviews, company registries and professional profiles) and contact look-up tools. All of it is collected by VibeLeads Actors that run on the user's own Apify account. This plugin holds no database of people.
- **What a list can hold:** a person's name, job title, work email, work phone and profile link. This plugin connects to an address that returns work contacts only: personal emails, private mobile numbers, home addresses and birth dates are not looked up and are taken out of results.
- **Legal basis:** legitimate interest in business-to-business outreach (GDPR Article 6(1)(f)). The person who runs a search holds that list. They must have their own lawful reason to use it, keep requests minimal and follow the outreach rules that apply to them.
- **Opt-out:** anyone listed can ask to be removed by emailing hello@khadinakbar.com with the name, business or address to remove. Because lists sit in each user's own account, users must also honour removal requests: delete the person from their lists and add them to their do-not-contact list so later searches skip them.

## What is sent where

Your assistant sends your request to `www.vibeleads.app/mcp/work`, which runs the search in your own Apify account and returns the results. The plugin contains only text and images: no scripts, hooks or keys. Signing in gives VibeLeads access to your Apify account, and Apify's sign-in screen says so. The [privacy page](https://www.vibeleads.app/privacy) lists what is kept and for how long.

## Cost and approval

Searches run on your own Apify account. VibeLeads shows the most a step can cost and asks for your yes. One exception: a step quoted at $0.05 or less can run at once and return a receipt, up to $0.50 a day. You can lower that limit or turn it off by asking your assistant. Listing your searches, reading and exporting leads, marking outcomes and cleaning lists are free. Prices: [Apify Actor page](https://apify.com/khadinakbar/vibeleads/pricing).

## No connector?

If your assistant cannot add a remote connector, use the [skills plugin](https://github.com/khadinakbarlabs/vibeleads-plugin/tree/main/plugin) with your own `apify login`.

## Links

[Privacy](https://www.vibeleads.app/privacy) · [Terms](https://www.vibeleads.app/terms) · [Support](https://github.com/khadinakbarlabs/vibeleads-plugin/issues) · hello@khadinakbar.com · MIT licence
