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

The agent settings declare the role apart and its aims in one list. Each aim on a type of deliverable lists its one role in `roles`, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states.

- **Maintainer.** The users of the software evaluate this role. The role holds one aim for each type of deliverable below: prototypes and releases.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md) states.

| Bucket | Attachment | Allocation |
| --- | --- | --- |
| `releases` | outer: the deliverables of the role of maintainer | a share, `exact` |
| `infrastructure` | outer: the types of asset of the nature artifact that hold the build and the infrastructure | a share, `at_most` |
| `techniques` | outer: the competence of the agent, an asset of the nature attainment | a share, `at_least` |
| `ecosystem` | outer, proposed: the knowledge of the field, two assets of the nature attainment, the knowledge of the state of the art of the ecosystem and the knowledge of the needs of the users | a share, `at_least`; no amount proposed |
| `watch` | inner, proposed: the direction `maintains`, `within` the bucket `ecosystem` | a share, `at_least`, a floor; no amount proposed |
| `maintenance` | inner, proposed: the direction `maintains`, `within` the bucket `releases` | a share, `at_least`, a floor; no amount proposed; the blocks outside the hours of high energy, and the cool-down |
| `requests` | the reserve that serves requests, without category | a reserve, the largest of the profiles |
| `repairs` | the reserve for repairs, drawn on by the urgent repairs | a reserve, sized from the logged load of the repairs |
| `overhead` | the overhead | a reserve per week, of at most `PT1H25M` by default |

The bucket `maintenance` sets a lower bound on the share of planned maintaining work, deferred fixes included, among the hours of `releases`. That work maintains a deliverable, so its [workstream](../kernel/objects/activity.md#^workstream) is maintenance, as the decision on [workstreams and direction](../adr/workstreams-and-direction.md) states. The floor `maintenance` is the lower side of the [band on maintaining work](../adr/allocation-by-target-output-and-direction.md) within `releases`. Its sources include the recurring tasks of `trigger: schedule`, such as the updates of dependencies. They also include the entries of the [register of debt](../kernel/processes/tooling.md#^debt), whose tasks state `trigger: debt`, such as the refactoring of a fragile module up to its declared standard. The floor on maintaining work has no default amount, as the decision on allocation states, and the sketch proposes no amount yet.

A defect is a fault when it breaks a use, and is entered as a *fixing* task of `trigger: fault`. The defects reach the agent as requests. A fix is an urgent repair when it cannot wait, and draws on the reserve `repairs`. Another fix is deferred and charged to its release. Its hours count under the floor `maintenance`, as planned maintaining work. The sketch proposes no ceiling on maintaining work.

The default round declares a [cool-down](../kernel/objects/cycle.md#^cool-down), as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. The cool-down serves the work on debt and absorbs overrun. The register of debt holds entries for every deliverable. Therefore, the cool-down also serves the entries on the released software.

*Watching* the ecosystem maintains the knowledge of its state of the art, and the floor `watch` protects it. The tasks of *watching* recur, with `trigger: schedule`. *Discovering* the needs of the users improves the second asset, and the share of `ecosystem` protects it. The other types of asset, such as templates, have no bucket in this sketch, although the shares of the outer side must cover all of its categories.

The preparation of a release is a work package of that release, under `releases`, and the meetings of the community are appointments, removed from the plannable time.

## Types of deliverable

Each type states a [roadmap](../kernel/objects/milestone.md#^roadmap) template, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The templates below are proposals of the profile. The first milestone of each template is its [early milestone on the product](../kernel/objects/milestone.md#^early-milestone).

| Type | Description | Predictability | Proposed roadmap template |
| --- | --- | --- | --- |
| `prototype` | tests a design before it enters a release | `exploratory` | minimal prototype running the critical path end to end · design decision recorded |
| `release` | delivers a version of the software to its users | `routine` | main change running end to end in a build · feature freeze · release candidate passing the checks · released |

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Independent developer |
| --- | --- |
| Round | the release cycle |

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, heavy, by response mode: kinds security report (`immediate`), defect and review of a contribution (`windowed`), feature request (`scheduled`, converted to a task of a release) |
| External parties | on: users (`requests`), contributors (`supplies`, and await a review), upstream projects (`supplies`, with a latency) |
| Imposed deadlines | rare: the disclosure date of a vulnerability, on the *fixing* task |
| Worth | ordinal, unless a sponsor or a client pays for a result |

## Notes specific to the domain

- **The queue does not decide the releases.** A feature request has the response mode `scheduled`: it enters the backlog, and the [commitment states](../kernel/objects/commitment-state.md) keep it out of sight until a planning commits it.
- **A release date set by the maintainer is not a deadline,** by the [guard on self-set dates](../kernel/objects/deadline.md#^no-self-deadline). The date is an `intended_by` on the milestone `released`, read by the planning and never by the adjustments of the test of feasibility, as the decision on [dates and urgency](../adr/dates-and-urgency.md) states. Once the date is announced and users rely on it, it becomes a deadline whose party is the users.
- **A contribution inverts the wait.** The contributor awaits a review by the agent, so the review is a request under a response mode, and its delay is a latency that the agent imposes on a party.
- **Recurrent issues pull tooling:** documentation, a template of issue, an automated check.
- **Degraded mode.** When the reserve leaves less than `discretion_min` of the week, the profile runs in the [degraded mode](../kernel/foundations/problem-class.md): floors and request windows are kept, the features are suspended, and the deviation goes to the season planning, which may restrict what is accepted or seek co-maintainers.
