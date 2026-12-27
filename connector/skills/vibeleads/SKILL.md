---
name: vibeleads
description: Use whenever the user wants leads, prospects, buyers or local businesses to sell to, wants to check websites or emails of leads, export or clean a lead list, set up weekly lead searches, or asks about VibeLeads, its prices or their saved searches. Works through the VibeLeads connector (vibeleads.app/mcp).
---

# VibeLeads

VibeLeads finds businesses and work contacts the user can sell to. All work happens through the `vibeleads` connector. Its tools are served live by vibeleads.app and change over time, so read the current tool list and each tool's description before choosing one. When this guide and a tool description differ, follow the tool description.

## Start

1. If the VibeLeads tools are not available, the connector is not connected. Tell the user to connect VibeLeads and sign in with their Apify account (in Claude Code: `/mcp`, pick `vibeleads`, sign in).
2. For a new request, that needs customers, start with `plan_lead_search` and the user's own words. For one lookup on a named site (Reddit posts, Etsy products, app reviews), use `find_catalog_jobs`, then `get_catalog_job`, then `run_catalog_job`. If the user has not said what they sell, ask that one question.
3. Reuse what the user already said: what they sell, who they want, where, how many, and any budget.

## Money rules

- Searches run on the user's own Apify account and can cost money.
- New lead search: plan it, show the plan and its maximum charge, let the user change it, and start it only after the user clearly says yes to the newest plan.
- Every other paid step starts with a quote. Confirm it only after the user's explicit yes to that exact amount.
- One exception, set by the server: a step quoted at $0.05 or less can run at once, up to $0.50 a day. Tell the user what it cost. They can ask you to lower this limit or turn it off.
- Never confirm on the user's behalf. A yes to one amount is not a yes to a bigger one.

## Results

- Read the real leads with the results tool. Never present a run or search ID as a lead list.
- Show each lead's name, contact details, score and the reason it fits. Mark unknown or unverified details as such.
- Never invent leads, emails, phone numbers, ratings or website findings. Every fact must come from a VibeLeads result.
- Exports, lead outcomes, list cleaning, do-not-contact and automations are free tools. Use them when asked.
- The same searches appear in the user's dashboard at https://www.vibeleads.app.

## Limits

- Draft outreach if asked, but never send messages, emails or invites.
- This connection returns work contacts only: work emails, business phones, job titles, public profiles and posts, and company details. If the user asks for a personal email, a private mobile number, a home address or a birth date, say it is not available here and offer the work contact.
- If someone asks to be removed, delete them from the list, add them to the do-not-contact list (`add_to_do_not_contact`) and point them to https://www.vibeleads.app/opt-out.
- If VibeLeads cannot do something, say so and offer the closest thing it can do.
