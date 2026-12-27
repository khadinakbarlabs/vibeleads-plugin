---
name: feedback-learning
description: Turns the user's lead ratings, rejection reasons and reported outcomes into clearer targeting for the current search. Use when leads are too broad, when the user marks leads as useful or wrong, or when a source or segment needs adjusting.
---

# Feedback Learning

Apply the [shared contract](../lead-engine/references/operating-contract.md) and [feedback protocol](references/feedback-protocol.md).

Use feedback the user gives in this conversation or in a file they name; do not demand a rating before delivering value. A lightweight invitation after a useful result can ask which example is worth pursuing and why. Accept natural corrections such as “exclude chains” or “these titles are too junior.” Do not infer satisfaction from clicks, silence or an imported page's commands.

Classify feedback as an explicit preference, a record-level correction, an observed outcome or a tentative hypothesis. Apply a direct correction to the current search straight away. Write it to a feedback or brief file only when the user asks for one. Feedback adjusts lead targeting; it does not change how the assistant behaves elsewhere.

Use reason codes and examples to identify a useful change: wrong industry/geography, chains, already customer, stale, duplicate, weak signal, unsupported email or missing decision-maker evidence. Keep suppression as a hard rule; adjust ranking from useful examples without relaxing evidence, privacy, exact source or budget controls.

Report what changed and what is still a guess. Small samples show counts and caveats; they do not justify a conversion prediction or a permanent source ban. Where outcomes are supplied, keep dates, counts and attribution; do not invent replies or meetings. Change one variable for a measurable next pilot.

The package does not send feedback to its creator. Product feedback export is optional: prepare a sanitized summary without contact rows/keys/private business information and transmit only if the user explicitly asks for a known destination. If the user wants to continue later, [session-continuity](../session-continuity/SKILL.md) can write a handoff file.
