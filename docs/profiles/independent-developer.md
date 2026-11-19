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

- **Maintainer.** The users of the software evaluate this role. The role holds one aim for each type of deliverable below: prototypes and releases.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [buckets and capacity allocation](../adr/buckets-and-capacity-allocation.md) states.

| Bucket | Attachment | Allocation |
| --- | --- | --- |
| `releases` | outer: the types of deliverable of the role of maintainer | a share, `exact` |
| `infrastructure` | outer: the types of capability other than the competence of the agent, such as the build and the infrastructure | a share, `at_most` |
| `techniques` | outer: the competence of the agent, a capability | a share, `at_least` |
| `watch` | inner: the tasks of the activity *watching* | a share, `at_least` |
| `debt` | inner: the tasks of the activities *fixing*, *refactoring* and *clearing* | no amount proposed; the blocks outside the hours of high energy, and the cool-down, under the question stated below |
| `requests` | the reserve that serves requests, without category | a reserve, the largest of the profiles |
| `overhead` | the overhead | a reserve per week, of at most `PT1H25M` by default |

The bucket `debt` filters by activity rather than by task class, since a filter on the task class maintenance would miss the work on the released software. That work on the dependencies and the debt of the released software has a deliverable as its final output, so its task class is production. The cool-down is the span at the end of the round served by the reserves placed there. The default round declares one, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states. Under that decision and the decision on the [fit of work to capacity](../adr/fit-of-work-to-capacity.md), the cool-down serves the work on debt and absorbs overrun. The records do not state whether the work on debt served by the cool-down includes the work of `debt` on the released software. The process assets have no bucket in this sketch, although the shares of the outer side must cover all of its categories. The preparation of a release is a work package of that release, under `releases`, and the meetings of the community are appointments, removed from the plannable time.

## Types of deliverable

| Type | Description | Predictability | Starting phase | Stages |
| --- | --- | --- | --- | --- |
| `prototype` | tests a design before it enters a release | `exploratory` | exploration | spike · decision |
| `release` | delivers a version of the software to its users | `routine` | validation | feature freeze · release candidate · release |

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Independent developer |
| --- | --- |
| Round | the release cycle |

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, heavy, by response mode: kinds security report (`immediate`), defect and review of a contribution (`windowed`), feature request (`scheduled`, converted to a task of a release) |
| External parties | on: users (`requests`), contributors (`supplies`, and await a review), upstream projects (`supplies`, with a latency) |
| Imposed deadlines | rare: the disclosure date of a vulnerability |
| Worth | ordinal, unless a sponsor or a client pays for a result |

## Notes specific to the domain

- **The queue is not the roadmap.** A feature request has the response mode `scheduled`: it enters the backlog, and the [commitment states](../kernel/objects/commitment-state.md) keep it out of sight until a planning selects it.
- **A release date set by the maintainer is not a deadline,** by the [guard on self-set dates](../kernel/objects/deadline.md#^no-self-deadline), unless users rely on it once announced.
- **A contribution inverts the wait.** The contributor awaits a review by the agent, so the review is a request under a response mode, and its delay is a latency that the agent imposes on a party.
- **Recurrent issues pull tooling:** documentation, a template of issue, an automated check.
- **Degraded mode.** When the reserve leaves less than `discretion_min` of the week, the profile runs in the [degraded mode](../kernel/foundations/problem-class.md): floors and request windows are kept, the features are suspended, and the deviation goes to the season planning, which may restrict what is accepted or seek co-maintainers.
