---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Team record
  - Team file
---
# Team record

> [!QUESTION] Goal: which fields declare the members of a plan, so that the events of every task can name who recorded it and who acts on it next?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

The team file `settings/team.yml` declares the [members](../kernel/objects/member.md) of the plan under its key `members`, as the decision on [members and delegation](../adr/members-and-delegation.md) states. A member is an agent run that works only on tasks of the plan and writes its records, under the control of the user. A party does neither, so a supervisor, a co-author, a delegated student and a computing cluster are declared in the [party record](party-record.md). The hours of a member are never allocated.

The team file is a record of type `horai:team@1`, as the decision on [explicit names](../adr/explicit-names.md) fixes. The team file accumulates, whereas the file of the parties is a stable setting.

## Member

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| key | always | authored | the short name of the member, written alone in the field `by` of an event and as `{member: <key>}` in the field `to`; the author and the assignee of a task follow from these fields; `user` is reserved for the user | [members and delegation](../adr/members-and-delegation.md), [performers from the events](../adr/tracking-and-planning.md#^performers) |
| `name` | always | authored | the name of the member | [members and delegation](../adr/members-and-delegation.md) |
| `description` | optional | authored | a statement of the work that the member serves | [members and delegation](../adr/members-and-delegation.md) |
| `joined_at` | always | authored | the time at which the member joined the team | [members and delegation](../adr/members-and-delegation.md) |
| `left_at` | once the member has left | authored | the time at which the member left the team | [members and delegation](../adr/members-and-delegation.md) |
| status | always | computed | whether the member is active or has left, read from `left_at` alone: the member has left once `left_at` is reached, and is active otherwise; `joined_at` records the time at which the member joined | [members and delegation](../adr/members-and-delegation.md) |

When a member leaves, it remains declared, so that the tasks that name it remain valid.

`horai check` warns on each open task assigned to a member that has left, by the rule on the [tasks of a member who has left](../adr/tracking-and-planning.md#^member-left). The user then delegates the task again or drops it.
