# VibeLeads: B2B Lead Finder

Find companies that fit your offer, see why they might buy, and get a lead list with a source link for every claim.

VibeLeads is a set of 26 skills for Claude. They guide Claude through B2B prospecting: choosing buyers, picking sources, finding companies, checking buying signals, finding published business contacts, checking email lists, cleaning lead lists and drafting outreach for you to review.

Made by [Khadin Akbar](https://github.com/khadinakbarlabs), who also publishes the Apify Actors it uses. Contact: hello@khadinakbar.com.

## What this plugin runs, sends and fetches

| Question | Answer |
| --- | --- |
| What is installed? | Text files only: skills, reference guides and templates. No scripts, hooks, servers or background jobs. |
| What does it run by itself? | Nothing. Claude follows a skill when your request matches it. |
| What can Claude run while using it? | The official Apify command-line tool, or an Apify connection you already have, to start the searches you approve and read their results. It may also use your app's own web search and page reading. |
| Where does data go? | Search inputs go to Apify and are processed by the Actor you approve, in your own Apify account. Some Actors pass the search words or links to other data services that fetch public pages. Web searches go to your app's search provider. The plugin itself sends nothing to its author. |
| What does it cost? | The plugin is free. Apify bills searches to your account. You see the source, the limits and the most a search can cost before it starts. Your approval also covers a replacement from the same list, for the same source and within the same budget. |
| Does the author earn from it? | Yes. The author publishes the Actors and may earn money when you run a paid one. As their publisher, the author sees the run statistics Apify gives every publisher, and any run you choose to share. |
| Whose tools does it use? | 125 public Actors by the same author, listed in the [source catalog](skills/lead-engine/references/source-catalog.md). Another publisher's Actor runs only if you say yes to it by name. |
| Does it send messages? | No. It writes drafts. It does not send email, submit forms or upload contact lists. |
| Does it remember me? | No. It does not read or change Claude's memory or past chats. It saves a file only when you ask for one, apart from a temporary file that holds the input of a search you approved. |

## Set up

1. Install the plugin from Claude's plugin directory, or from GitHub:

   ```sh
   claude plugin marketplace add khadinakbarlabs/vibeleads-plugin
   claude plugin install vibeleads-b2b@vibeleads-local
   ```

2. For live searches, install the [Apify CLI](https://docs.apify.com/cli/docs/installation) and run `apify login` once. The Apify tool keeps your login. Never paste a key into the chat.

Planning, cleaning a list, reports and drafts need no Apify account. Live searches need a place where Claude can run commands, such as Claude Code, or an existing Apify connection. Details: [connection guide](skills/lead-engine/references/connection-guide.md).

## Try these

- “I sell SEO to dentists. Find 25 independent clinics in Austin with evidence of a website or reputation problem.”
- “I'm a video editor. Who should I sell to, and where would I find them?”
- “Find SaaS companies hiring their first growth marketer. Show the job date and the company behind it.”
- “Find Product Hunt launches relevant to my onboarding service, then research the teams.”
- “I asked for Apollo data. Tell me what you can and cannot use before running anything.”
- “Clean this CSV, keep different contacts at one company, and flag unverified emails.”
- “Check these business emails for typos, dead domains and shared inboxes.”
- “These leads are mostly chains. Improve the targeting and explain what you changed.”
- “Draft three opening lines for the strongest accounts. Leave them ready for review.”
- “Write a business brief for my agency and save it in this folder.”
- “Make a visual report with evidence, uncertain emails and next actions.”

## What you get

A ranked company or contact list with source links, dates, fit reasons, buying signals, contact status, exclusions and the next useful action. Missing facts stay marked as unknown. A search that finds no matching companies is reported as empty, and a partial search is reported as partial.

## Skills

| Workflow | Skill |
| --- | --- |
| Guided prospecting from an offer to a lead list | `lead-engine` |
| Write a business brief: offer, buyers, exclusions | `business-context` |
| Choose a useful next search from evidence and feedback | `adaptive-prospecting` |
| Adjust targeting from your lead ratings | `feedback-learning` |
| Continue from a handoff file or report you provide | `session-continuity` |
| Recurring research with a set scope, budget and end date | `scheduled-prospecting` |
| Interactive reports, comparisons and feedback download | `lead-reporting` |
| ICP, territory, pains, disqualifiers, offer hypotheses | `ideal-customer-profile` |
| Select sources and disclose coverage gaps | `source-planning` |
| Local businesses and service opportunities | `local-business-prospecting` |
| B2B companies and decision makers | `b2b-prospecting` |
| Startups, launches, software and app ecosystems | `startup-prospecting` |
| Jobs, hiring and expansion | `hiring-signals` |
| Public problem and demand signals | `community-intent` |
| Reviews, competitors and replacement opportunities | `review-opportunities` |
| Ad activity and technology evidence | `competitive-signals` |
| Merchants, suppliers and public tenders | `commerce-prospecting` |
| Events, communities and channel partnerships | `partnership-prospecting` |
| Creator businesses and agencies | `creator-prospecting` |
| Account and decision-maker enrichment | `company-enrichment` |
| Check email lists for format, mail-server and shared-inbox problems | `email-validation` |
| Public business contacts and email quality | `contact-enrichment` |
| Account research and buying committee | `account-research` |
| Qualification, suppression, deduplication and exports | `lead-list-quality` |
| Evidence-based outreach drafts | `outreach-drafting` |
| Pipeline handoff and prospecting experiments | `pipeline-handoff` |

What each kind of source can and cannot prove is in the [source coverage guide](skills/lead-engine/references/source-coverage.md).

## Data sources, legal basis and opt-out

- **Where the data comes from:** public pages only. These are company websites, business directories and map listings, job posts, reviews, company registries, tenders, ad libraries, news, professional profiles, public posts and comments on social and community sites, and creator profiles and channels. Results can include names, job titles, profile links, and published emails and phone numbers. The author's Apify Actors collect it in the user's own Apify account; the plugin holds no database of people.
- **Legal basis:** the plugin is made for business-to-business research and outreach, for which the usual basis is legitimate interest (GDPR Article 6(1)(f)). The user decides what to collect, so the user must confirm that this or another basis applies in their case, keep requests small and follow local outreach rules. Being public is not consent.
- **Opt-out:** a listed person can ask the user who contacted them to delete their details, and can e-mail hello@khadinakbar.com for help. The author replies, but holds no list and cannot delete data from users' files. Users must honour a request: delete the person from their files and Apify results, and add them to their do-not-contact list so later searches skip them.

## Limits

- Results can be incomplete, old or wrong. Scores are research aids, not a promise that a company will buy.
- A listed Actor can stop working when its source changes. The catalog records public availability and input on its check date, not a test run.
- An email that passes a basic check may still bounce, and a published address is not permission to message someone.
- VibeLeads stops when a source asks for a login, shows a challenge or refuses access.
- Recurring research needs your app's own scheduler. Nothing is scheduled at installation.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| Claude only gives a plan | No Apify connection was found, or this app cannot run commands. Run `apify login` where Claude Code runs, or give Claude an export file. |
| “Not logged in” or wrong account | Run `apify login` again, then ask Claude to check the account name. |
| Search refused for cost | The Actor's minimum charge is above your limit. Raise the limit yourself or ask for fewer results. |
| Fewer leads than requested | Ask Claude to show what was filtered out and which part of the search was incomplete. |
| An Actor is unavailable | Claude tries another listed Actor for the same source, within your budget. If none fits, it asks before using anyone else's. |
| Skills do not appear | Run `claude plugin list`, check that `vibeleads-b2b` is enabled, then restart the app. |

More help: [support](SUPPORT.md) or hello@khadinakbar.com.

## Other apps

The same folder works in other apps that read Agent Skills. Codex: clone the repository, run `codex plugin marketplace add` with the folder path, then `codex plugin add vibeleads-b2b@vibeleads-local`. Cursor: copy this folder to `~/.cursor/plugins/local/vibeleads-b2b` and reload. Tested apps are listed under [platform support](https://github.com/khadinakbarlabs/vibeleads-plugin/blob/main/docs/platform-support.md).

## Policies

[Privacy](PRIVACY.md) · [Terms](TERMS.md) · [Security](SECURITY.md) · [Support](SUPPORT.md) · [License](LICENSE.md) · [Attribution](THIRD-PARTY-NOTICES.md)

Product and company names such as Google Maps, LinkedIn, Apollo, ZoomInfo, Reddit and Shopify belong to their owners and are used only to say where public data comes from or what an Actor is compared with. VibeLeads is independent and is not affiliated with, or endorsed by, them, Apify or Anthropic.
