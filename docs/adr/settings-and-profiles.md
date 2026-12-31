---
tags:
  - decision
status: accepted
created: 2026-11-14
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Settings folder
  - Domain profile
  - Agent settings
---
# Settings, profiles and records

> [!QUESTION] Goal: where are the settings of a plan stored apart from its records, and which file declares the vocabulary of a domain apart from the situation of the agent?

The tree of a plan mixed settings with records: `calendar/` held the typical week, which the rules read as a parameter, beside the cycles and the dates, which are records. The profile then mixed two kinds of content. The types of deliverable and their stages hold for any agent of a domain, whereas the allocation of time and the hours of energy belong to one agent. The yields of a stream named an effect of the work, not a property recorded on it, and no rule read them.

> [!WARNING] Partly replaced
> The decision on [aims, criteria and thresholds](aims-criteria-and-thresholds.md) places the scale of worth, the spans of high energy, the overrides of the parameters and the enabled mechanisms in the agent settings, and keeps the domain profile for the vocabulary of a domain.

## Decision

- **Rule of placement.** A setting is rewritten when the situation changes, and a record accumulates.
- **Settings folder.** The folder `settings/` holds the settings of a plan. The other folders hold records: `plan/`, `calendar/` (iterations and dates), `capture/` and `log/`.
- **Domain profile.** The domain profile, formerly the method profile, declares the vocabulary of a domain, which every agent of that domain may share, such as the types of output, the activities with their signatures, their complexities, their default directions and the groups of fields bound to them, the types of deliverable with their stages, and the kinds of request and of deadline.
- **Default domain profile.** `horai` ships a default domain profile. A plan may declare further activities or override declared ones, so that projects of research and of teaching share one vocabulary.
- **Agent settings.** The agent settings declare the roles of one agent, their [aims](aims-and-targets.md) with their targets, and the buckets.
- **Plan records.** The deliverables, the assets, the work packages and the tasks are records.
- **Yields.** The yields are retired.

## Constraints that decide the formats

- **A setting and a record have different lifetimes.** A setting is rewritten when the situation changes, whereas a record accumulates.
- **A vocabulary is shared, and a situation is not.** The vocabulary of a domain serves every agent of the domain, whereas the roles, the aims and the buckets of an agent follow its situation.
- **A field is read by a rule.** No rule read the yields.

## Options weighed

- **Settings at the root of the plan.** Rejected: the boundary would be a convention that the reader must know.
- **The cycles and the dates in `plan/`.** Rejected: `calendar/` names the records of time well enough once the typical week leaves it.
- **One domain profile written by each plan.** Rejected by the author: every project of research and of teaching would declare the whole set of activities again.
- **One profile for the domain and the agent.** Rejected for the second constraint: the vocabulary of a domain could not be shared without the situation of one agent.
- **Roles and aims as plan records.** Rejected: roles and aims are rewritten when the situation of the agent changes, and do not accumulate.
- **The yields, as a list per stream.** Rejected for the third constraint.

## Consequences

- The loader reads the settings in `settings/`; the paths of the issues follow.
- The profile schema is split into the schema of the domain profile and the schema of the agent settings, and loses `yields`.
- The kernel note on streams, the usual pairings, the dimensions and the profiles no longer state the yields.
- The complexity is declared per activity in the domain profile. The placement of the other fields of the profile remains open: the recurrences, the response times, the scale of worth, the parameters of calibration, the energy, and the lengths and caps. The [explicit names](explicit-names.md) fix the file of the agent settings, `settings/agent-settings.yml`.
- The loader merges the additions and the overrides of a plan into the default domain profile.
