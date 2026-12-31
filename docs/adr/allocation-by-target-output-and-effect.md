---
tags:
  - decision
status: accepted
created: 2026-11-19
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Allocation by target output and effect
  - Allocation by target output and direction
  - Grid of allocation
  - Band on an effect
---
# Allocation by target output and effect

> [!QUESTION] Goal: along which axes does the capacity allocation divide and bound the time of the agent, so that each side reads one recorded fact?

The decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md) attached a bucket of the outer side to a set of types of final output. That decision attached a bucket of the inner side to a filter on the task class, the activity and the type of output produced. A review of the proposals of the author found three defects:

- **Budgets on formats strand their hours.** A bucket for slides or for posters follows the opportunities and the deadlines of the period. Spare time is never moved, so the hours of a bucket of slides are stranded in a round without talks.
- **Budgets on activities miss their purpose.** A floor on reading is met by the reading done for an article, so it no longer protects the reading whose payoff is deferred.
- **Two classifications were confused.** The categories production, maintenance, capability building and overhead were read either as kinds of final product or as kinds of work within one product.

## Decision

- **Two axes.** The time of the agent is divided along the [target output](outputs-and-capital.md) of the work and bounded along the [effect](workstreams-and-effect.md) of the work. The [workstreams](workstreams-and-effect.md) are the cells of the grid, reported and not allocated:

  | Target output \ effect | improves | maintains |
  | --- | --- | --- |
  | the deliverables of a role | production | maintenance |
  | a type of asset | capability building | maintenance |
  | the management outputs | overhead | overhead |

- **Outer side.** A bucket of the outer side attaches to the deliverables of one role, or to a set of types of asset, and receives a share. The overhead receives a reserve, and so does the work of requests, as before. The shares of the outer side cover every category that holds a target output.
- **Inner side.** A bucket of the inner side attaches to an effect, `maintains` or `improves`, and receives a floor or a ceiling. A bucket of the inner side may name one bucket of the outer side in `within`. With `within`, the amount of the bucket of the inner side bounds the share of that effect among the hours logged in the bucket of the outer side. An example is at least 20 % of the hours of the deliverables of the researcher spent maintaining.
- **Form of the attachment.** The value of `attaches_to` names the object of the bucket under a key, which states whether that object is a role, a set of types of asset or an effect:
  - `{deliverables_of: researcher}` names the deliverables of one role;
  - `{asset_types: [tool, workspace]}` names a set of types of asset;
  - `{effect: maintains}` names an effect of the work, the field formerly named `direction`;
  - the keywords `overhead` and `none` name the overhead and no category.

  Consequently, a role, a type of asset and an effect may share a name.
- **Overlap on the inner side.** The buckets of the inner side without `within` are disjoint. When a bucket of the inner side names a bucket of the outer side in `within`, it may overlap another bucket of the inner side on the same effect.
- **Cap of a bucket.** A bucket of the outer side may state `active_max`, the number of its [endeavors](outputs-and-capital.md) that may be active at once; the standing outputs take no place. The field is optional and has no default. A derived deliverable shares the place of its source while its source is active, and takes its own place otherwise. The planning of the cycle that commits endeavors, the season by default, may change the cap. The planning of the cycle that allocates on the outer side, the round by default, may also change the cap. The global cap `active_deliverables_max` is retired. The order of commitment that put first the candidates of a bucket without active work is retired as well. When the candidates of a bucket outnumber its free places, the earliest deadline comes first, then the choice of the agent. The choice is recorded under `selections` in the log entry of the planning, one record per bucket: `{bucket, selected, over, reason}`, the endeavors selected, the candidates passed over, and the reason.
- **Service of maintaining work.** Maintaining work is **planned** when a planning commits it before its iteration, and **unplanned** when it enters laterally because it cannot wait. The nature and the arrival of an issue are stated by the decision on [workstreams and effect](workstreams-and-effect.md); the allocation reads only the service:
  - maintaining work is bounded by a band, a floor and a ceiling on *maintains*, optionally `within` a bucket of the outer side, and the band bounds the planned maintaining work, deferred fixes included;
  - the unplanned maintaining work, the urgent repairs, draws on the **reserve for repairs**, a reserve of its own beside the reserve that serves requests. An urgent repair enters the plan as the ninth [lateral entry](../kernel/processes/plannings.md#^lateral-entries). The reserve for repairs attaches to no category, written `attaches_to: none` as for the reserve that serves requests, since the asset of a repair is unknown when its time is set aside, and belongs to the core of the method, since every plan holds outputs that can fail. Its amount is a prior, which the logged load of the repairs replaces;
  - a block of the typical week may be labelled with a reserve: a request window is a block of the reserve `requests`, and a block of repairs a block of the reserve `repairs`. A block of a reserve serves the work of that reserve; when none of that work is waiting, it serves the bucket of the outer side with the lowest cover. A block of repairs is sized as a request window. It lasts the quantile `window_quantile` of the logged load of the repairs per block. Before any load is logged, it lasts $a / n$, the prior amount $a$ of the reserve over the number $n$ of its blocks in the period;
  - the check of the settings warns when a floor on maintaining work covers no source of planned work: recurring tasks, the register of debt, the tasks created when an alert is crossed, or deferred fixes.

  No rule of allocation reads the labels preventive and corrective.
- **Check of the floors at the round.** The check of the floors runs at the planning of the cycle that allocates on the outer side, the round by default. The check reports a warning when the work available cannot meet the floors of the inner side. For each floor, the check sums the budgets of the tasks of the effect and the scope of that floor. These tasks are those of the committed work packages, the recurring tasks and the open entries of the register of debt. The check counts only the tasks that state a budget, and reports how many tasks it could not count. A ceiling needs no such check. The planning of the cycle that allocates on the inner side, the week by default, still enforces the floors.
- **Retired.** Two kinds of bucket are retired:
  - the buckets of the outer side on sets of deliverable types, such as articles or slides;
  - the filters of the inner side on an activity or on the type of output produced.
- **Mode of a bucket.** The mode `share` is kept: it states a fraction of the plannable time, and is distinct from the mode `reserve`, a duration.

## Constraints that decide the design

- **A rule reads a classification at the level where it is recorded.** The fit of a round and the test of deadlines read the budgets of the work packages. A work package names its target output. The cover, the floors and the selection inside a block read the tasks. The activity of a task fixes its effect.
- **A work package mixes effects.** One release of a library may mix fixes and features, as the decision on [workstreams and effect](workstreams-and-effect.md) states. Consequently, a share on a workstream could not be fitted to the budgets of the work packages.
- **The references divide by the end served.** Strategic buckets divide resources among classes of projects, as the note on [capacity allocation by class](../references/capacity-allocation-by-class.md) states. The Flow Framework divides the work of each product among its kinds, as the note on the [Flow Framework](../references/flow-framework.md) states.

## Options weighed

- **The workstreams on the outer side.** Rejected: every work package would have to carry one effect, and the balance between the roles, such as research and teaching, would leave the outer side.
- **Budgets on formats, as optional ceilings.** Rejected by the author with the budgets on formats.
- **Budgets on activities.** Rejected by the author: a floor on an activity is met by work that serves another end.
- **A band on exploration.** Rejected with the distinction between exploration and exploitation. The decision on [milestones and roadmaps](milestones-and-roadmaps.md) retires that distinction.
- **The mode `fraction` in place of `share`.** Rejected by the author: a share does state a fraction of time.
- **One global cap shared by the endeavors on deliverables and on assets.** Rejected by the author: one global cap sets deliverables and assets in competition. A cap per bucket instead limits the open work of each bucket, like the limits on work in progress per lane of Kanban in the note on [capacity allocation by class](../references/capacity-allocation-by-class.md).
- **A mandatory cap, or a default value.** Rejected by the author.
- **Preventive against corrective as the axis of the allocation.** Rejected by the author: a known fault that can wait would not be protected by the floor, whereas urgent repairs would meet it.
- **One reserve for requests and repairs.** Rejected by the author in favour of a reserve for repairs.
- **The keys `role` and `types`.** Replaced by the author: `role` named the owner rather than the deliverables, and `types` did not name the category of its values.
- **The key `assets` for the types of asset.** Rejected: by the rule of references of the decision on [explicit names](explicit-names.md), an entry of the settings is written under a key that names its map, so `assets: [workspace]` would not state that `workspace` is a type of asset. At the time of this decision, a bare value named a record of the plan, so the value would also have named an asset; the rule on [references](tracking-and-planning.md#^references) now writes such a record as a logical target.
- **A bare value of `attaches_to`, resolved among the declared roles, types and effects.** Rejected by the author: the value would not state whether its object is a role, a type or an effect, and a name declared twice would need a report of `check`.
- **Preventive work identified by recurrence only.** Rejected: preventive work need not be a task defined in advance, as debt shows.

## Consequences

- In the decision on [buckets and capacity allocation](buckets-and-capacity-allocation.md), this decision replaces the attachments of the two sides. That decision keeps:
  - the form of a bucket;
  - the two policies;
  - the cover;
  - the selection inside a block;
  - the fallback;
  - the tolerance.
- The six profiles restate their buckets on roles, types of asset and effects.
- The decision on [decisions and events](decisions-and-events.md) amends this decision in place: the cycle that commits endeavors, and the order of commitment.
- The floor on maintaining work has no default amount. A floor suits only planned demand that exists, and each profile proposes its own value; the band of the decision on buckets is an example.
- The decision on [standing outputs and endeavors](standing-outputs-and-endeavors.md) amends this decision in place: the cap counts the endeavors only, and a derived deliverable takes its own place once its source is no longer active.
- This decision is amended in place on 2026-11-20: the value of `attaches_to` names its object under a key, and a block of repairs is sized as a request window. It is amended in place on 2026-11-21: the keys become `deliverables_of`, `asset_types` and `effect`.
