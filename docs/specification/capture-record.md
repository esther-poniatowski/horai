---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Capture record
  - Inbox
  - Ideas file
  - Archive
---
# Capture record

> [!QUESTION] Goal: which records keep captured work outside the commitments, so that it waits for a planning session without competing for attention, and leaves the plan when no session selects it?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

Capture holds the work not yet placed in the hierarchy, in three files: the inbox, the ideas file and the archive, as the decision on the [ratified ontology](../adr/ratified-ontology.md) states.

## Inbox

The inbox receives the work that arises during a block. Each entry is one line of authored text: an interruption, a task, an idea, a defect, or a request of the response mode `scheduled`. An entry bears no other field.

The inbox is emptied at each [week planning](../procedures/week-planning.md). Each entry becomes a task, becomes an entry of the ideas file, or is discarded.

## Ideas file

The [ideas file](../kernel/objects/work-hierarchy.md#^ideas-file) keeps the deliverables and the work packages not yet admitted, and the readings not yet committed. The planning of the cycle that admits the deliverables, the season planning by default, reads it. Each entry is one line of authored text, and is never archived.

## Archive

The archive keeps, unchanged, the task records that the [orphan rule](../kernel/objects/work-hierarchy.md#^orphan-rule) removes from a store of actions, keyed by their identifiers. The orphan rule counts iterations of the cycle that commits the work packages, the round by default, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. At each planning of that cycle, a one-off loose task goes to the archive once no planning has committed it for `orphan_iterations` iterations. Two kinds of task are spared: a task that waits on a party, and a task on which another open task depends.

Whether the orphan rule also spares a task assigned to a member, or a task that waits on one, is open, as the decision on [members and delegation](../adr/members-and-delegation.md) lists.
