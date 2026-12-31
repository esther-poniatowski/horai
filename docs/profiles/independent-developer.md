---
tags:
  - profile
  - wip
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Independent developer profile
---
# Independent developer

> [!QUESTION] Goal: which values configure the kernel for the developer or maintainer of software, whose users and contributors send a continuous flow of requests?

> [!WARNING] Sketch
> This profile tests the generality of the kernel. No use has validated its values.

## Roles and aims

The agent settings declare the role and the aims in the form stated by the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md). The role lists its missions in `missions`, the types of deliverable that it delivers in `delivers`, and the types of asset that serve it in `served_by`. The agent declares an aim only to state criteria, and the profile proposes no aim.

- **Maintainer.** The users of the software evaluate this role, and the role lists them in `evaluated_by` as one party of the shipped kind `user`, such as `evaluated_by: [library-users]`. The role delivers the type `library`, the maintained library. The types of asset of the build and the infrastructure, the type `domain-competence` and, as a proposal, the type `field-knowledge` serve the role. The profile proposes the mission "serves its users with a maintained version of the software" in `missions`.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) states.

| Bucket | Attachment | Allocation |
| --- | --- | --- |
| `releases` | outer: `{deliverables_of: maintainer}` | a share, `exact` |
| `infrastructure` | outer: `{asset_types: [...]}`, the types of asset of the nature artifact that hold the build and the infrastructure | a share, `at_most` |
| `techniques` | outer: `{asset_types: [domain-competence]}` | a share, `at_least` |
| `ecosystem` | outer, proposed: `{asset_types: [field-knowledge]}`, of the nature attainment, whose standard holds one indicator on the state of the art of the ecosystem and one on the needs of the users | a share, `at_least`; no amount proposed |
| `watch` | inner, proposed: `{effect: maintains}`, `within` the bucket `ecosystem` | a share, `at_least`, a floor; no amount proposed |
| `maintenance` | inner, proposed: `{effect: maintains}`, `within` the bucket `releases` | a share, `at_least`, a floor; no amount proposed; the blocks outside the hours of high energy, and the cool-down |
| `requests` | `none`: the reserve that serves requests | a reserve, the largest of the profiles |
| `repairs` | `none`: the reserve for repairs, drawn on by the urgent repairs | a reserve, sized from the logged load of the repairs |
| `overhead` | `overhead` | a reserve per week, of at most `PT1H25M` by default |

The bucket `maintenance` sets a lower bound on the share of planned maintaining work, deferred fixes included, among the hours of `releases`. That work maintains a deliverable, so its [workstream](../kernel/objects/activity.md#^workstream) is maintenance, as the decision on [workstreams and effect](../adr/workstreams-and-effect.md) states. The floor `maintenance` is the lower side of the [band on maintaining work](../adr/allocation-by-target-output-and-effect.md) within `releases`. Its sources include the recurring tasks of `trigger: schedule`, such as the updates of dependencies. They also include the entries of the [register of debt](../kernel/processes/tooling.md#^debt), whose tasks state `trigger: debt`, such as the refactoring of a fragile module up to its declared standard. The floor on maintaining work has no default amount, as the decision on allocation states, and the sketch proposes no amount yet.

A defect is a fault when it breaks a use, and is entered as a *fixing* task of `trigger: fault`. The defects reach the agent as requests. A fix is an urgent repair when it cannot wait, and draws on the reserve `repairs`. Another fix is deferred and charged to the library, through the release that includes it. Its hours count under the floor `maintenance`, as planned maintaining work. The sketch proposes no ceiling on maintaining work.

The default round declares a [cool-down](../kernel/objects/cycle.md#^cool-down), as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. The cool-down serves the work on debt and absorbs overrun. The register of debt holds entries for every deliverable. Therefore, the cool-down also serves the entries on the released software.

*Watching* the ecosystem maintains the knowledge of its state of the art, and the floor `watch` protects it. The tasks of *watching* recur, with `trigger: schedule`. *Discovering* the needs of the users improves the indicator of that asset on those needs, and the share of `ecosystem` protects it. The other types of asset, such as templates, have no bucket in this sketch, although the shares of the outer side must cover all of its categories.

The preparation of a release is a work package of the endeavor of that release, under `releases`, and the meetings of the community are appointments, removed from the plannable time.

## Types of deliverable

The maintained library is a standing deliverable, `completes: false`, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. The type `library` declares in `endeavors` one [type of endeavor](../kernel/objects/milestone.md#^endeavor-type), `release`. A release names the library in `serves`, and its hours are charged to the library. The template below is a proposal of the profile for the [roadmap](../kernel/objects/milestone.md#^roadmap) of a release. Its first milestone, the prototype running end to end, is its [early milestone on the product](../kernel/objects/milestone.md#^early-milestone) and a [gate](../kernel/objects/milestone.md#^gate), at which the planning continues the release or drops it.

| Type | Description | Predictability | Proposed roadmap template of its endeavors |
| --- | --- | --- | --- |
| `library` | serves its users with a maintained version of the software; standing, `completes: false` | `routine` | of a release: prototype running end to end, a gate with `decides: [continue, drop]` · feature freeze · release candidate passing the checks · released |

A prototype built only toward a release is the gate of that release, and no endeavor of its own. A spike that decides whether to release passes the [test of the endeavor](../kernel/objects/milestone.md#^boundary-test), so the spike is an endeavor of its own. That spike names no type of endeavor and states its own milestones.

The standard of the library holds indicators, such as `overdue-security-reports`, `{bound: at_most, level: 0}`, and `failing-checks` on the main branch, `{bound: at_most, level: 0}`.

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Independent developer |
| --- | --- |
| Round | the release cycle |

## Settings of a typical agent

The profile proposes the values below for the [agent settings](../specification/agent-settings-record.md) of a typical agent, beside the enabled mechanisms of the next section:

- **Worth.** `scale: ordinal`, unless a sponsor or a client pays for a result.
- **Energy.** No span of `energy.high` is proposed, since the hours of high energy differ between agents.
- **Parameters.** No override is proposed: the defaults of the [parameters](../kernel/foundations/parameters.md#^parameter-table) apply.

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, heavy, by response mode: kinds security report (`immediate`), defect and review of a contribution (`windowed`), feature request (`scheduled`, converted to a task of a release) |
| External parties | on: users (`requests`), contributors (`supplies`, and await a review), upstream projects (`supplies`, with a latency) |
| Imposed deadlines | rare: the disclosure date of a vulnerability, on the *fixing* task, whose party is the person who reported the vulnerability |

## Notes specific to the domain

- **The queue does not decide the releases.** A feature request has the response mode `scheduled`: it enters the backlog, and the [commitment states](../kernel/objects/commitment-state.md) keep it out of sight until a planning commits it.
- **A release date set by the maintainer is not a deadline,** by the [guard on self-set dates](../kernel/objects/deadline.md#^no-self-deadline). The date is an `intended_by` on the milestone `released`, read by the planning and never by the adjustments of the test of feasibility, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. Once the date is announced and users rely on it, it becomes a deadline whose party is the users.
- **A contribution inverts the wait.** The contributor awaits a review by the agent, so the review is a request under a response mode, and its delay is a latency that the agent imposes on a party.
- **End of the library.** A library whose maintenance stops, or which passes to other maintainers, is retired, by the event `retired`. A release abandoned before its milestone `released` is dropped.
- **Recurrent issues pull tooling:** documentation, a template of issue, an automated check.
- **Degraded mode.** When the reserve leaves less than `discretion_min` of the week, the profile runs in the [degraded mode](../kernel/foundations/problem-class.md): floors and request windows are kept, the features are suspended, and the deviation is submitted to the season planning, which may restrict what is accepted or seek co-maintainers.
