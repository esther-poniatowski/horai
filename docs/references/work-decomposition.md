---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Work decomposition
  - Work breakdown structure
  - Work package
  - Spike
---
# Work decomposition

These methods fix where the decomposition of work stops, and which unit is estimated, committed and tested.

## Methods

**Getting Things Done**: a project is any outcome that needs more than one action [gtd-horizons]; a next action is the next physical, visible act, doable without further planning.

**Scrum, Shape Up**: a story or scope is finished and demonstrable within one iteration; tasks are discovered while doing it, and a task is done within about a day. The Scrum Guide calls the backlog "an emergent, ordered list" and "the single source of work". Refinement is "the act of breaking down and further defining Product Backlog items into smaller more precise items", and items that can be done within one Sprint are "deemed ready for selection" at Sprint Planning [scrum2020].

**Work breakdown structure**: decomposition stops at a work package that one person can estimate and finish, and the 8/80 heuristic bounds it between 8 and 80 hours. As presented after the PMI, a work breakdown structure is a "hierarchical decomposition of the total scope of work". Its 100 % rule requires that the children of an element cover all of its work, with "no overlap in scope definition between different elements", and a work package is the "lowest level of the WBS for which cost and duration are estimated and managed" [wikipedia-wbs].

**PRINCE2**: a project is decomposed into products before its activities, as the note on [PRINCE2](prince2.md) states.

**Spikes** (XP, SAFe): Research that a feature needs becomes its own time-boxed item, classed as an enabler, rather than a task inside the feature. SAFe classes a spike as an enabler story [safe-spikes].

## Bearing on `horai`

- The [boundaries of the levels of work](../kernel/objects/work-hierarchy.md#^boundaries) follow the project and the next action of Getting Things Done, the scope and the task of Shape Up, and the work package of a breakdown structure.
- The decision on [explicit names](../adr/explicit-names.md) names the budgeted unit of work a work package. A work package is finished within one iteration of the cycle that commits it, the round by default. The decision on [stores of actions and the life of a task](../adr/stores-of-actions-and-task-life.md) gives it `acceptance_criteria`, and charges each task to one parent, as the 100 % rule requires.
- The decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) retires the exploration as an object: a work package states an output or a question, and a work package that states a question takes an appetite. The decision on [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md) rejects the name "spike" for it, since a spike reduces the risk of a result already named.

## Sources

- [gtd-horizons] Allen, "The 6 Horizons of Focus", <https://gettingthingsdone.com/2011/01/the-6-horizons-of-focus/>
- [scrum2020] Schwaber and Sutherland, *The Scrum Guide*, 2020, <https://scrumguides.org/scrum-guide.html>
- [wikipedia-wbs] [Wikipedia - Work breakdown structure](https://en.wikipedia.org/wiki/Work_breakdown_structure)
- [safe-spikes] [Scaled Agile Framework - Spikes](https://framework.scaledagile.com/spikes/)
