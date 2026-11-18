---
tags:
  - decision
status: accepted
created: 2026-11-13
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Explicit names
  - Naming criterion
---
# Explicit names

> [!QUESTION] Goal: which names do the fields of the records and their values take, so that an author reads a record without the glossary?

The terms "theme", "enablement", "capability", "cycle", "role" and "regime" were each questioned by the author, and the first four were corrected one at a time. The defect is one class: a name that states a category of the method instead of the question that the field answers, such as `role`, `regime`, `kind` or `options`, or an everyday word given a meaning of its own, such as `floor`, `standing`, `held` or `releases`.

> [!WARNING] Partly replaced
> The decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md) replaces the names `worth: {by}` and `permanent-area`, and the forms of allocation. The decision on [properties apart from the trigger](properties-apart-from-the-trigger.md) replaces the placement of energy by trigger, which justified the removal of `slots`. The decision on [dates, reviews and recurring tasks](dates-reviews-and-recurring-tasks.md) retires the record of the week and its field `starts_on`. The decision on [settings, profiles and records](settings-and-profiles.md) retires `yields`. The decision on [keyed records, groups of fields and requests](keyed-records-groups-and-requests.md) replaces `marked_for`, `main_objective`, `follow_up`, `awaits`, `hands_off` and `riskiest`. The decisions on [roles, outputs and activities](roles-outputs-and-activities.md) and on [buckets and capacity allocation](buckets-and-capacity-allocation.md) retire the names of the stream, `yields` and `triggered_by` included.

## Decision

- **Criterion.** A field name, read with its value in a record, states what the value means without the glossary. The criterion binds the keys and the values alike. It complements the rule of terms of the [alignment with the time-management course](time-management-alignment.md), which takes a term of the references where one exists.
- **Renames.** The names of the tables below replace the current ones. A name absent from the tables is kept, such as `title`, `deadline`, `budget`, `importance`, `steps`, `scheduled`, `depends_on`, `prepares`, `non_negotiable` and `overhead`.
- **Instances, types and classes.** The names of outputs and of acts follow one scheme, an instance, its type and its class on each side, as the [table of outputs and activities](#outputs-and-activities) states.
- **Two classes of a task.** The task class and the class of service are always written in full, and "class" alone names neither.
- **Names kept after weighing.** The author kept `rank`, `appointed` and `predictable`. The author first kept the name "weekly review", the term of Getting Things Done, then named each planning by its planning horizon, as the decision on [plannings across horizons](plannings-across-horizons.md) states.

### Stream

| Current | New | Question answered |
| --- | --- | --- |
| `role: production` · `tooling` · `survey` · `training` · `exchange` · `upkeep` · `duty` | `yields: results` · `means` · `knowledge` · `competence` · `coordination` · `continuity` · `obligation` | what does the work give the agent? |
| `regime: planned` · `pulled` · `floor` · `batched` · `reactive` · `appointed` | `triggered_by: selection` · `demand` · `calendar` · `accumulation` · `arrival` · `appointment` | what prompts the work? |
| `capacity` | `allocation` | which part of the plannable time does the stream receive? |
| `ceiling: 0.15` · `floor: 0.2` | `at_most: 0.15` · `at_least: 0.2` | which bound holds on its share of time? |
| `slots: true` | removed: a stream triggered by accumulation always takes the low-energy slots | — |
| `share: 0.04, cap: PT3H` of a stream triggered by appointment | `preparation: {share: 0.04, cap_per_appointment: PT3H}` | how much time prepares the appointments? |

### Profile

| Current | New | Question answered |
| --- | --- | --- |
| `options` | `enabled_mechanisms` | which optional mechanisms run? |
| `valuation: {scale: ordinal}`, or `{scale: quantified, unit, cost_of_capacity}` | `worth: {by: rank}`, or `{by: amount, unit, worth_per_hour}` | how is the worth of a milestone stated, and what is one hour of the agent worth in that unit? |

### Items

| Current | New | Question answered |
| --- | --- | --- |
| record type `standing` | `permanent-area` | which permanent parent holds recurring and loose work? |
| `kind: milestone` · `question` | removed: the type of the record already states it | — |
| `done` | `done_when` | which test judges completion? |
| `variance: routine` · `exploratory` | `predictability: routine` · `exploratory` | how predictable is the duration of the work? |
| `consumers` | `consumed_by` | which milestones consume the output of a tooling item? |
| `principal` | `accountable_to` | to which party does the agent answer for the deliverable? |
| `status: waiting-admission` | `status: awaiting-admission` | is the deliverable waiting for the strategic review to admit it? |
| deadline `kind: hard` · `soft` | deadline `strictness: hard` · `soft` | does missing the date lose the result, or only decay its value? |

### Work and aims

The decisions on [aims and targets](aims-and-targets.md), on [answers, decisions and outputs](answers-decisions-and-outputs.md), on [stores of actions and the life of a task](stores-of-actions-and-task-life.md), on [classes of service](classes-of-service.md) and on the [alignment with the time-management course](time-management-alignment.md) adopt the conventional terms below.

| Current | New | Question answered |
| --- | --- | --- |
| record type `purpose` | role and aim, in the agent settings | for which party, and toward which class of deliverables, is the work done? |
| milestone | work package | which group of tasks, with one budget, is finished within one cycle? |
| `objective` of a milestone | `output` of a work package | which result does the work package deliver? |
| `success_criteria` | `acceptance_criteria` | which observable states judge the result done? |
| `consumed_by` | retired: the parent of a task and `depends_on` | under which result are the hours of the task charged, and which outputs does it use? |
| `class_of_service` of a kind of request | `response_mode` | how fast does the agent answer a request of that kind? |
| horizon | planning horizon | at which time scale is a plan stated and reviewed? |

### Outputs and activities

The decisions on [roles, outputs and activities](roles-outputs-and-activities.md), on [task classes and direction](task-classes-and-direction.md), on the [vocabulary of activities](activity-vocabulary.md) and on [answers, decisions and outputs](answers-decisions-and-outputs.md) adopt the names below.

| Level | Output side | Side of acts |
| --- | --- | --- |
| instance | output | task |
| type | output type | activity, a verb applied to an output type |
| class | output class | task class |

The use of an output belongs to an edge of the graph of production, the signature to the activity, and the direction to the task.

| Current | New | Question answered |
| --- | --- | --- |
| activity class | task class | how does the work of the task relate to the capacity of the agent? |
| `produces: result` · `answer` · `decision` | retired: the activity, and `question` in place of `action` | which fields does the task admit? |
| `record` | `output` of a task | which output does the task produce? |
| assessment sheets | grade sheets | which output does grading produce? |
| *planning*, applied to one deliverable | *decomposing* | which work packages build the final output? |

### Members

The decision on [members and delegation](members-and-delegation.md) adopts the names below.

| Current | New | Question answered |
| --- | --- | --- |
| automated agent, as a party of the relation `delegates` | member, declared in `plan/team.yml` under `members` | which agent run works on the tasks of the plan under the control of the user? |
| — | `name`, `description`, `joined`, `left` of a member | how is the member called, what is it for, and when did it join and leave the team? |
| — | `author` · `assignee` of a task, with `user` reserved for the user | who recorded the task, and who acts on it next? |
| — | `acknowledged` of a task and of the entry of a day | when did the user last see the events recorded on the task? |
| key "Hand-off to a party" | key "Hand-off" | which act starts the work of a party or of a member? |

### Plannings, profiles, waits and logs

The decisions on [plannings across horizons](plannings-across-horizons.md), on [settings, profiles and records](settings-and-profiles.md), on [wait records](wait-records.md) and on the [fit of work to capacity](fit-of-work-to-capacity.md) adopt the names below. The renames of the request field `class` and of the clock field `milestone` are decided in this record.

| Current | New | Question answered |
| --- | --- | --- |
| daily planning · weekly review · strategic review | day planning · week planning · strategic planning | at which planning horizon is the work planned? |
| `planning.committed_week` of a task, `cycle` of a work package | the entry of the log of plannings, named by the committed record | which planning committed the record? |
| a proposed `scheduled` date | `proposed_for`: a date, or `day` · `week` · `cycle` · `strategic` | for which planning does an author propose the task? |
| method profile | domain profile | which file declares the vocabulary of a domain? |
| `expects`, `follow_up` and `received` of a request | the same fields on a wait, under `waits` | which response is awaited, when is the party reminded, and when did the response arrive? |
| request entry `class` | `response_mode` | which response mode applied to the request? |
| clock entry `milestone` | `work_package` | to which work package is the session charged? |
| `milestones_open` | retired | — |

### Tasks

| Current | New | Question answered |
| --- | --- | --- |
| `today: 2026-11-16 main` | `marked_for: 2026-11-16`, and `main_objective: true` | for which day is the task marked, and is it the main objective? |
| `held` | `held_since` | since when has the task waited in the holding file? |
| `waiting` | `follow_up` for a date, and `awaits` for the identifier of a wait | when is the party reminded, or which wait blocks the task? |
| `releases: true` | `hands_off: true` | does completing the task start the delay of a party? |
| `risk: true` | `riskiest: true` | is it the riskiest task of its parent? |

### Calendar and logs

| Current | New | Question answered |
| --- | --- | --- |
| week `opened` | `starts_on` | on which day does the week start, the day of its weekly review? |
| `windows` | `request_windows` | which spans receive the requests of others? |
| clock entry `assigned: true` | `recalled: true` | was the span stated from memory instead of marked live? |
| decision entry `decision` | `checkpoint_decision` | what was decided when the budget was consumed? |

## Consequences

- The kernel notes, the specification and the procedures adopt the new names in the same change as the schemas. The terms of the method in prose follow the field values: a stream "triggered by the calendar" replaces a "floor stream".
- The format change of the [typical week and the types of deliverable](typical-week-and-deliverable-types.md) applies these renames in the same migration, so that every record is migrated once.
