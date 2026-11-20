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

> [!QUESTION] Goal: which fields declare the members of a plan, so that every task can name who recorded it and who acts on it next?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

The team file `plan/team.yml` declares the [members](../kernel/objects/member.md) of the plan under its key `members`, as the decision on [members and delegation](../adr/members-and-delegation.md) states. A member is an agent run that works only on tasks of the plan and writes its records, under the control of the user. A party does neither, so a supervisor, a co-author, a delegated student and a computing cluster stay in the [party record](party-record.md). The hours of a member are never allocated.

The team file is a record of type `horai:team@1`, as the decision on [explicit names](../adr/explicit-names.md) fixes. The team file accumulates, whereas the file of the parties is a stable setting.

## Member

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| key | always | authored | the short name of the member, by which the fields `author` and `assignee` of a task name it; `user` is reserved for the user | [members and delegation](../adr/members-and-delegation.md) |
| `name` | always | authored | the name of the member | [members and delegation](../adr/members-and-delegation.md) |
| `description` | optional | authored | a statement of the work that the member serves | [members and delegation](../adr/members-and-delegation.md) |
| `joined_at` | always | authored | the time at which the member joined the team | [members and delegation](../adr/members-and-delegation.md) |
| `left_at` | once the member has left | authored | the time at which the member left the team | [members and delegation](../adr/members-and-delegation.md) |
| status | always | computed | whether the member is active or has left, read from `joined_at` and `left_at` | [members and delegation](../adr/members-and-delegation.md) |

When a member leaves, it stays declared, so that the tasks that name it stay valid.

Whether a check reports the open tasks assigned to a member that has left is open, as the decision on [members and delegation](../adr/members-and-delegation.md) lists.
