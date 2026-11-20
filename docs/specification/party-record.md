---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Party record
---
# Party record

> [!QUESTION] Goal: which fields do an external party and an exchange with it state, so that the waits are visible and the latencies can be calibrated?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

A party is an entry of the file `settings/parties.yml`, which every plan that names a party holds, keyed by its identifier; its relations matter under the option of external parties. A party works outside the plan. An agent run that works on the tasks of the plan is a [member](../kernel/objects/member.md), declared in the [team record](team-record.md), and not a party. An exchange with a party is recorded on the task that opens it, in its field `coordination.request`. The awaited response is recorded on the wait that the request names, under `waits` in the store of actions, as the [task record](task-record.md) states.

## Party

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| key | always | authored | the identifier of the party, unique among the parties, by which records name it | [one parties file](../adr/parties-and-derived-deliverables.md) |
| `name` | always | authored | the name of the party | — |
| `kind` | always | authored | the kind of the party, a kind declared among the `party_kinds` of the [domain profile](domain-profile-record.md), such as `supervisor`, `co-author` or `journal`; `check` rejects a `kind` that names no declared kind; a deliverable resolves a kind named in `reached_by` of a template to one of its declared parties of that kind, and `check` reports a milestone left unresolved or resolved to a party of another kind, as the [milestone](../kernel/objects/milestone.md#^milestone) states | [milestones and roadmaps](../adr/milestones-and-roadmaps.md) |
| `relations` | option external parties | authored | one or several of `supplies` · `delegates` · `consumes` · `reviews` · `imposes` · `requests`; `delegates` names the work handed to a person outside the plan, such as a delegated student | [relations](../kernel/objects/external-party.md#^relations), [members and delegation](../adr/members-and-delegation.md) |
| `response_mode` | for the relation `requests`, optional | authored | per kind of request, the speed at which the agent answers this party, `immediate` · `windowed` · `scheduled`, in place of the response mode of the kind | [classes of service](../adr/classes-of-service.md) |
| `latency` | computed | computed | the median and the quantile of the logged latencies, with the number of samples | [latency](../kernel/objects/external-party.md#^latency) |

## Request

The request of a task records the three acts of an [external dependency](../kernel/processes/external-coordination.md#^three-acts) and, for a delegation, its review. Its authored fields are listed in the [task record](task-record.md); the fields below are computed under the option of external parties.

| Field | When it is required | Kind | Values | Source |
| --- | --- | --- | --- | --- |
| `expected` | from `latency_min_samples` logged exchanges with the party | computed | the date at which the response is expected, read from the latency of the party; until then, the authored `follow_up_on` of the wait stands in its place | [latency](../kernel/objects/external-party.md#^latency) |
| `latest` | under a deadline, or for the work package of largest successor work | computed | the latest date at which the work package can be met without the response, compared with the authored `fallback_by` | [three acts](../kernel/processes/external-coordination.md#^three-acts) |
