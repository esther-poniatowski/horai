---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Getting Things Done
  - GTD
  - Weekly review
  - Someday/Maybe
  - Horizons of focus
  - PARA
---
# Getting Things Done and PARA

Getting Things Done, by Allen, organizes the commitments of one person from the capture of an input to its next action. PARA, by Forte, organizes the information kept by a person.

## Getting Things Done

- **Clarify.** Each captured input is asked "Is it actionable?" [gtd-workflow]. A non-actionable item goes to the bin, to reference, or to incubation: "Someday Maybe lists/folders" or "date-specific triggers". An actionable item receives a next action, and the outcome of several actions becomes a project, as the note on [work decomposition](work-decomposition.md) states.
- **Weekly review.** The checklist of the weekly review holds three steps that bear on capture [gtd-weekly]:
  - "Get 'IN' to Zero";
  - review the project lists, "ensuring at least one current action item on each";
  - review the Someday Maybe list, "transfer to 'Projects'" the items that have become active, and "Delete items no longer of interest".
- **Horizons of focus.** Six levels of review range from the actions to the purpose [gtd-horizons]. Above the actions lie the projects. The areas of focus and accountability are "the four to seven major areas of responsibility". The levels above them are the goals of one to two years, the vision of three to five years, and the purpose and principles.

## PARA

PARA sorts information into projects, areas, resources and archives [forte-para]. A project is a "short-term effort… with a certain goal in mind". An area covers the parts of life "that require ongoing attention", and it "continues indefinitely". The archive holds what is no longer active. The article says nothing of an inbox, a Someday list or the place of an action.

## Bearing on `horai`

- The [capture](../adr/ratified-ontology.md) of `horai` follows the weekly review of Getting Things Done. The week planning empties the inbox, and the ideas file plays the part of the Someday Maybe list. Where Getting Things Done deletes the items no longer of interest, `horai` moves an uncommitted one-off loose task to the archive. The task goes there after `orphan_periods` periods of the cycle that commits the work packages, the round by default.
- A [role](../adr/roles-outputs-and-activities.md) of `horai` is a line of accountability to a party, as the areas of focus and accountability of Getting Things Done are. Unlike them, a role of `horai` holds the work charged to it.
- The cycles of `horai`, declared as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states, are recurring periods at which a plan is redone. The horizon of a planning is the span ahead that the planning examines. Both are kept apart from the horizons of focus of Getting Things Done, the levels of ends.

## Sources

- [gtd-workflow] Getting Things Done, "GTD Workflow Map", <https://gettingthingsdone.com/wp-content/uploads/2024/05/GTD_workflow_map.pdf>
- [gtd-weekly] Getting Things Done, "Weekly Review Checklist", <https://gettingthingsdone.com/wp-content/uploads/2014/10/Weekly_Review_Checklist.pdf>
- [gtd-horizons] Allen, "The 6 Horizons of Focus", <https://gettingthingsdone.com/2011/01/the-6-horizons-of-focus/>
- [forte-para] Forte, "The PARA Method", <https://fortelabs.com/blog/para/>
