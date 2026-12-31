---
tags:
  - index
index: "[horai documentation](docs/_index.md)"
aliases:
  - Specification
---
# Specification

Documents the fields of each record of a plan and the views computed from them.

> [!WARNING] Target of the implementation
> The notes below specify the formats that the software is to implement. The current software still implements the former formats, built on streams.

> [!WARNING] Status
> The records below state what the method requires of any implementation. The files that hold them, and the conventions of every file, are stated in the [file layout](file-layout.md). A field marked with an option is required only when that option is turned on.

> [!IMPORTANT] Authored and computed fields
> Each field is either **authored**, a judgment or a fact that the agent records, or **computed**, a value that the tool derives from authored fields by a rule stated in the kernel. A computed field is never edited by the user. A tool never sets an authored field by a rule. A tool writes an authored field only to transcribe a value that the agent states, to record an observed fact such as a timestamp, or to assign a new identifier. The column *Kind* of each table states which. ^authored-computed

## Files

- [File layout](file-layout.md): locates the file of each record, and states the conventions of every file

## Configuration

- [Domain profile record](domain-profile-record.md): documents the vocabulary by which a domain configures the kernel
- [Agent settings record](agent-settings-record.md): documents the situation of one agent, by which its work is evaluated and receives its time
- [Typical week record](typical-week-record.md): documents the time of the agent in a typical week and its placement in blocks

## Plan

- [Level records](level-records.md): documents the records of the work above the task
- [Task record](task-record.md): documents the fields of a task, and of the waits on which tasks depend
- [Team record](team-record.md): documents the members to which the user delegates work
- [Party record](party-record.md): documents the fields of an external party and of an exchange with it
- [Calendar record](calendar-record.md): documents the iterations of the cycles, and the departures of single dates from the typical week
- [Capture record](capture-record.md): documents the files that keep captured work outside the commitments

## Observation

- [Log record](log-record.md): documents the entries from which the estimates and the metrics are computed
- [Views](views.md): documents the views of a plan and the question that each answers
