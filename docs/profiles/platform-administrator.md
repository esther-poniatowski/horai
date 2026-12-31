---
tags:
  - profile
  - wip
index: "[Profiles](docs/profiles/_index.md)"
aliases:
  - Platform administrator profile
---
# Platform administrator

> [!QUESTION] Goal: which values configure the kernel for a typical administrator of the technical platform of a team, who keeps the platform at its standard and answers the requests of the team?

> [!WARNING] Sketch
> This profile tests the generality of the kernel. No use has validated its values.

## Roles and aims

The profile holds one role, `platform-administrator`, evaluated by the team and by its lead. The role lists them in `evaluated_by` as two parties, of the kinds `team` and `team-lead`, such as `evaluated_by: [team, team-lead]`. The platform holds the organization of the repositories of the team, the permissions, the automated workflows, and the framework and the tools with which the team organizes its meetings. The persons of the team are parties of the plan, and not [members](../kernel/objects/member.md) of its team.

The role delivers the types of deliverable `platform` and `tutorial`, listed in `delivers`. The types of asset `script`, `domain-competence` and `field-knowledge` serve the role, listed in `served_by`. The profile proposes the mission "serves the team with its platform" in `missions`.

The agent settings declare the role and the aims in the form stated by the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md). The agent declares an aim only to state criteria. Therefore, the profile proposes aims on the types below only, and the types `platform`, `script` and `field-knowledge` take no aim:

| Aim | Type | Proposed criteria |
| --- | --- | --- |
| `tutorials` | `tutorial` | a [threshold](../kernel/objects/role-and-aim.md#^threshold) `{count: 1, per: P3M, milestone: published}` |
| `domain-competence` | `domain-competence`, of the nature `attainment` | a threshold that counts the endeavors on the competence completed in a year |

The [standards](../kernel/objects/role-and-aim.md#^standard) proposed belong to the outputs, and not to the aims:

- the standard of the platform is declared as the default `indicators` of the type `platform`;
- the standard of each script holds indicators such as `failing-tests`, `{bound: at_most, level: 0}`;
- the standard of the knowledge of the field holds two indicators, one on the state of the art of the tools and of their practices, and one on the needs of the team.

The platform is a standing deliverable, `completes: false`, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states. Each change of the platform, such as a migration of the workflows or a new scheme of permissions, is an endeavor that names the platform in `serves`. The endeavor names its type among the types of endeavor of the platform, and its hours are charged to the platform. The scripts kept by the administrator for its own work are assets of the type `script`.

## Buckets

Each [bucket](../kernel/objects/bucket.md) attaches to one side, as the decision on [allocation by target output and effect](../adr/allocation-by-target-output-and-effect.md) states:

| Bucket | Attachment | Allocation | Distribution |
| --- | --- | --- | --- |
| `platform` | outer: `{deliverables_of: platform-administrator}` | a share, `exact`; a cap `active_max: 2` | the blocks outside the request windows |
| `automation` | outer: `{asset_types: [script]}` | a share, `at_most`, low; a cap `active_max: 1` | — |
| `competence` | outer: `{asset_types: [domain-competence]}` | a share, `at_least` | — |
| `field` | outer: `{asset_types: [field-knowledge]}` | a share, `at_least`; no amount proposed | one session of *watching* a week |
| `watch` | inner: `{effect: maintains}`, `within` the bucket `field` | a share, `at_least`, a floor; no amount proposed | the session of *watching* |
| `maintenance` | inner: `{effect: maintains}`, `within` the bucket `platform` | a share, `at_least`, a floor; no amount proposed | — |
| `requests` | `none`: the reserve that serves requests | a reserve, the largest of the plan, a prior that the logged load replaces | several request windows a day, blocks labelled with the reserve `requests` |
| `repairs` | `none`: the reserve for repairs | a reserve, larger than in the other profiles, sized from the logged load of the repairs | — |
| `overhead` | `overhead` | a reserve per week, of at most `PT1H25M` by default | the blocks of the week planning and of the day plannings |

- **Band on maintaining work.** The floor `maintenance` bounds from below the planned maintaining work on the platform, deferred fixes included. Its sources are three:
  - the recurring tasks of `trigger: schedule`, such as the review of the permissions each quarter and the updates of the actions used by the workflows;
  - the tasks created when an indicator crosses its [`alert`](../kernel/objects/role-and-aim.md#^alert), of `trigger: condition`, such as a rate of success of the workflows falling toward its level;
  - the entries of the [register of debt](../kernel/processes/tooling.md#^debt), such as a workflow copied across repositories.

  The profile proposes no ceiling.
- **Urgent repairs.** When a fault blocks the work of the team, its fix is an urgent repair, drawn from the reserve `repairs`. A failing workflow on the main branch and a person of the team locked out are two such faults. The repair enters the plan as a [lateral entry](../kernel/processes/plannings.md#^lateral-entries). When a fault can wait, its fix is deferred, and counts under the floor `maintenance`.
- **Cap.** The cap `active_max: 2` of `platform` counts the endeavors on the platform and the tutorials. The standing platform takes no place.
- **Appointments.** The meetings of the team and the meetings with its lead are appointments, removed from the plannable time.

## Activities

The profile uses the activities of the default domain profile, and proposes one activity of its own, *provisioning*. Its proposed signature is a request of access and the rules of permissions, as control → the permissions of the platform. *Configuring* is not that activity, since its signature produces the settings of the agent, an output of the overhead. The profile proposes the effect `improves` for *provisioning*. Restoring an access lost by a person of the team is *fixing*, whose effect is `maintains`.

## Types of deliverable

A milestone reached by a party names in parentheses the kind of party written in its `reached_by`, which each deliverable resolves to one of its declared parties, as the [milestone](../kernel/objects/milestone.md#^milestone) states. Every other milestone is reached by the agent. The first milestone of each template is its [early milestone on the product](../kernel/objects/milestone.md#^early-milestone). The default domain profile ships the kind `team`, the persons of the team taken together. The domain profile proposed by the platform administrator profile declares in `party_kinds` the kind `team-lead`, the lead of the team.

| Type | Description | Kind | Predictability | Proposed roadmap template |
| --- | --- | --- | --- | --- |
| `platform` | serves the team with its repositories, permissions, workflows and components, such as a component `meeting-framework` that organizes the meetings of the team | standing, `completes: false` | `routine` | none: its endeavors read their templates from the types of endeavor below |
| `tutorial` | teaches the team a tool of the platform or a practice | one-shot | `routine` | worked example running end to end · draft complete · reviewed (`team`) · published |

The type `platform` declares four [types of endeavor](../kernel/objects/milestone.md#^endeavor-type) in `endeavors`, since the changes of a platform differ. The profile proposes the predictability `routine` for each type of endeavor, and each template below is a proposal of the profile:

| Type of endeavor | Changes | Proposed roadmap template |
| --- | --- | --- |
| `access-and-permissions` | changes the rules of access and of permissions of the team | rules applied to one repository · rules approved (`team-lead`) · rules applied to every repository · guidance published |
| `workflows-and-automation` | adds or replaces an automated workflow or a component of the platform | workflow or component running end to end on one case · approved (`team-lead`) · in use by the team · guidance published |
| `migration` | moves the repositories, the workflows or the components of the team from one service to another | target service running end to end on one repository · migration approved (`team-lead`) · every repository migrated · former service disconnected |
| `onboarding` | sets up the procedure that gives each new member of the team access, tools and guidance | procedure run end to end for one new member · procedure approved (`team-lead`) · guidance published |

The platform inherits the default `indicators` of the type `platform`. Those default indicators state the standard of the platform, with levels such as:

- no person of the team without two-factor authentication, `{bound: at_most, level: 0}`;
- no account of a person who left the team, `{bound: at_most, level: 0}`;
- a rate of success of the workflows on the main branches of at least 0.95, with an alert at 0.98.

A tutorial or a guidance on best practices is a one-shot deliverable of the type `tutorial`. A tutorial revised after a change of the platform is a new tutorial, which names the former one in `derived_from`.

## Cadences

| [Cycle](../kernel/objects/cycle.md) | Platform administrator |
| --- | --- |
| Round | two to four weeks, synchronized with the cycle of the team where the team declares one |

## Settings of a typical agent

The profile proposes the values below for the [agent settings](../specification/agent-settings-record.md) of a typical agent, beside the enabled mechanisms of the next section:

- **Worth.** `scale: ordinal`.
- **Energy.** No span of `energy.high` is proposed, since the hours of high energy differ between agents.
- **Parameters.** No override is proposed: the defaults of the [parameters](../kernel/foundations/parameters.md#^parameter-table) apply.

## Enabled mechanisms

| Mechanism | Setting |
| --- | --- |
| Reactive work | on, heavy, by response mode: kinds incident blocking the team (`immediate`), request of access and question on a tool (`windowed`), request of a change of the platform (`scheduled`, converted to a candidate endeavor) |
| External parties | on: the team (`requests`, `reviews`, `consumes`); the lead of the team (`imposes`, `reviews`); the providers of the services of the platform (`supplies`, with a latency, and `imposes` for the dates at which a service is withdrawn) |
| Imposed deadlines | on, rare: the date at which a provider withdraws a service, on the last milestone of the endeavor that migrates away from it, whose party is the provider; a disclosure date of a vulnerability, on the *fixing* task, whose party is the reporter of the vulnerability |
| Delegation | on where a second administrator exists, as a party (`delegates`) |

## Notes specific to the domain

- **The requests do not decide the changes.** A request of a change of the platform has the response mode `scheduled`, and becomes a candidate endeavor. A planning commits, defers, delegates or drops that candidate, as the decision on [decisions and events](../adr/decisions-and-events.md) states.
- **A standing deliverable is measured at a date.** The standard of the platform reads its stock at a date. The count of tutorials reads a flow over a period instead, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states.
- **Handover ends the platform.** A platform handed over to another administrator is retired, by the event `retired`. A script abandoned after use is retired as well.
- **Degraded mode.** When the reserves leave less than `discretion_min` of the week, the profile runs in the [degraded mode](../kernel/foundations/problem-class.md): the floors and the reserves are kept, and the remainder is served as it arrives. The excess is a deviation for the commitment of endeavors at the season planning, which may restrict the requests accepted or seek a second administrator.
- **Types of maintenance.** The alert on the rate of success of the workflows starts preventive work before the standard is breached, as condition-based maintenance does in the note on [types of maintenance](../references/maintenance-types.md).
