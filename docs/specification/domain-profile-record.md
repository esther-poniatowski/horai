---
tags:
  - specification
  - wip
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Domain profile record
  - Profile record
---
# Domain profile record

> [!QUESTION] Goal: which fields does a domain profile state, so that the kernel is configured for a domain without any change of its rules?

> [!WARNING] Target of the implementation
> This note specifies the formats that the software is to implement. The current software still implements the former formats, built on streams.

The domain profile declares the vocabulary of a domain, which every agent of that domain may share, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) states. A plan states its additions and its overrides in the file `settings/domain-profile.yml`, of type `horai:domain-profile@1`, formerly `settings/profile.yml`. The situation of one agent belongs to the [agent settings](agent-settings-record.md), as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states. That situation comprises the roles, the aims, the buckets, the scale of worth, the hours of high energy, the overrides of the parameters and the enabled mechanisms. All fields of the domain profile are authored.

## Default domain profile

`horai` ships a default domain profile, which declares the vocabulary of activities recorded by the decision on the [vocabulary of activities](../adr/activity-vocabulary.md). A plan may declare further activities, or override declared ones, and may add or override the groups of fields bound to them. The loader merges these additions and overrides into the default domain profile, so that projects of research and of teaching share one vocabulary.

The decision on the [vocabulary of activities](../adr/activity-vocabulary.md) states the signatures of the activities that it declares, among them the signatures of *fixing*, *refactoring*, *clearing*, *documenting*, *surveying*, *watching* and *training*. *Training* consumes material and exercises, and produces the type of asset `domain-competence`. The decision also states the default complexity of each activity, and its effect, `maintains` or `improves`.

The decision adds three activities, and states the signature and the complexity of each:

- *recalling* retains a competence, and maintains;
- *reconnecting*, declared as `variant_of: corresponding`, keeps a contact of the network active, and maintains;
- *discovering* identifies the needs of the parties served or the open problems of a field, and improves.

The default domain profile also declares kinds of party in `party_kinds`, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. The default list holds exactly the kinds common to every domain: `supervisor`, `team`, `client`, `editor`, `reviewer` and `user`. Each profile adds the kinds of its domain in its own domain profile, such as `student` for a teacher. A kind is named in the singular, as that decision states. A party may omit its `kind`, and `tracking` stores a stated kind as written. The check of `planning` rejects a `kind` that names no declared kind. That check also requires a kind on each party to which a deliverable resolves a kind of its template, as the decision on [tracking and planning](../adr/tracking-and-planning.md#^party-kind) states. ^party-kinds

## Fields

The decision on [explicit names](../adr/explicit-names.md) fixes the names of the types of output, of the activities and of the fields of an activity.

| Field | When it is required | Values | Source |
| --- | --- | --- | --- |
| `name` | always | the name of the domain | [layers](../kernel/foundations/layers.md) |
| `output_types` | always | one entry per [type of output](../kernel/objects/output.md), keyed by its identifier, `{description, output_classes, nature}`, with `endeavors` for a type of asset, as the next two rows state, declared at the grain that a signature reads; a type carries no output class, and may list in `output_classes` the output classes that its instances admit, among the five [output classes](../kernel/objects/output.md#^output-class) | [roles, outputs and activities](../adr/roles-outputs-and-activities.md), [outputs and capital](../adr/outputs-and-capital.md) |
| `nature` | per type of output | `artifact` · `attainment`, independent of `completes`: the acceptance criteria and the standard of an attainment are indicators at a level, and `check` rejects an attainment whose acceptance criteria are stated conditions only; an artifact may also be checked by a stated condition, by inspection or by the acceptance of a party | [outputs and capital](../adr/outputs-and-capital.md), [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md), [explicit names](../adr/explicit-names.md) |
| `endeavors` | optional, per type of asset and per type of deliverable; on a type of deliverable, read only for its deliverables marked `completes: false` | the [types of the endeavors](../kernel/objects/milestone.md#^endeavor-type) on the outputs of the type, each keyed by its identifier, `{milestones, predictability, ...}`: in `milestones`, the template of the [roadmap](../kernel/objects/milestone.md#^roadmap) of its endeavors, in the form of the [milestones](level-records.md#^roadmap) of a roadmap, then its `predictability`, its `prior_margin` and its typical acceptance criteria, the defaults that a type of deliverable states; a type declares several types of endeavor where its endeavors differ, such as the migrations and the permission schemes of a platform, and one type of endeavor otherwise, such as the release of a library; an endeavor record names its type of endeavor in `type` | [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) |
| `activities` | always | one entry per [activity](../kernel/objects/activity.md), keyed by its verb, a verb applied to a type of output, each with the fields of the next five rows | [roles, outputs and activities](../adr/roles-outputs-and-activities.md) |
| `signature` | per activity | `{consumed: [{type, use}], produced: <type>}`: the types of output consumed, each with its `use` on the edge, as an input, a control or a mechanism, and the single type produced; an activity whose signature does not fix the type produced is split until it does | [roles, outputs and activities](../adr/roles-outputs-and-activities.md) |
| `complexity` | per activity | `low` · `medium` · `high`: the default `complexity` of its tasks | [stores of actions and life of a task](../adr/stores-of-actions-and-task-life.md), [vocabulary of activities](../adr/activity-vocabulary.md) |
| `effect` | per activity | `maintains` · `improves`: the effect of every task of the activity on the standard of its target output, formerly `direction` and before it `default_direction`; no task states an effect of its own | [workstreams and effect](../adr/workstreams-and-effect.md), [vocabulary of activities](../adr/activity-vocabulary.md), [explicit names](../adr/explicit-names.md) |
| `field_groups` | optional | per activity, the groups of fields that the kernel defines and that its tasks state beside the generic fields, such as `[decision]`, the group of `options`, `chosen` and `rationale`, bound to *deciding*; the schema of a task admits every group on a task of any activity, and the check of `planning` reads this field to test that each group of a task matches the activity of that task | [answers, decisions and outputs](../adr/answers-decisions-and-outputs.md), [groups of fields of an activity](../adr/tracking-and-planning.md#^activity-groups) |
| `variant_of` | for an activity named for one use of another | the activity of which it is the declared name, such as `variant_of: evaluating` for *grading*, which takes the complexity of *evaluating*, or `variant_of: corresponding` for *reconnecting* | [vocabulary of activities](../adr/activity-vocabulary.md) |
| `deliverable_types` | always | one entry per type of deliverable, keyed by its identifier: a description, `completes`, the `predictability` of its work, optionally its `prior_margin`, and, for a one-shot type, in `milestones`, the template of its [roadmap](../kernel/objects/milestone.md#^roadmap), the ordered milestones with which a deliverable of the type starts; the type of a one-shot deliverable is also the type of its endeavor, and a standing type declares the types of its endeavors in `endeavors` | [typical week and types of deliverable](../adr/typical-week-and-deliverable-types.md), [milestones and roadmaps](../adr/milestones-and-roadmaps.md) |
| `completes` | optional, per type of deliverable | `true` · `false`: a type with `completes: false` is standing, and its deliverables never complete, state a standard of indicators and receive maintaining work, such as the platform of a team; `true` by default, so that a type is one-shot unless it declares `completes: false`; `tracking` reads the `completes` of a deliverable alone, never this value, and the check of `planning` reports a deliverable whose value departs from the value of its type without stating it | [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md), [completion of a deliverable](../adr/tracking-and-planning.md#^completes) |
| `indicators` | optional, per standing type, of deliverable or of asset | the default indicators of the outputs of the type, in the form of the `indicators` of a [standing output](level-records.md#^standing-output), such as the standard of a platform; each output of the type merges its own `indicators` with them key by key, by the [default of a type](../kernel/objects/role-and-aim.md#^standard) | [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md), [explicit names](../adr/explicit-names.md) |
| `reactive` | option reactive work | the kinds of request, each with its default response mode, `immediate` · `windowed` · `scheduled`, which a party may override; the check rejects a kind without a response mode | [classes of service](../adr/classes-of-service.md), [reactive work](../kernel/processes/reactive-work.md) |
| `deadlines` | option imposed deadlines | the kinds of deadline met in the domain | [deadline](../kernel/objects/deadline.md) |
| `party_kinds` | optional | the kinds of party of the domain, such as `supervisor`, `co-author` or `journal`, which `reached_by` may name in a template and which a [party](party-record.md) may name in its `kind`; like every term of the vocabulary, the kinds of the default domain profile and of the merged profiles are starting points, which the domain profile of the plan adds to, renames or removes, by the merge of the [default domain profile](#default-domain-profile) | [milestones and roadmaps](../adr/milestones-and-roadmaps.md), [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) |

The template of a roadmap replaces the starting phase and the stages of a type of deliverable, as the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) states. Therefore, the fields `starting_phase` and `stages` are retired, with the phase, the `predictability` and the `prior_margin` of each stage. Near its start, each template places an [early milestone](../kernel/objects/milestone.md#^early-milestone) whose acceptance criteria name a state of the product itself or a test of its final performance, such as the argument plan of an article. Each milestone of a template states the fields of a [milestone](level-records.md#^roadmap) of an instance, and leaves `reached_on` empty. In a template, `reached_by` may also name a kind of party, such as `co-author` or `journal`, which each deliverable resolves to one of its declared parties, as the [milestone](../kernel/objects/milestone.md#^milestone) states.

The output classes capability and process asset, by which the types of asset were grouped, are retired, as the decision on [outputs and capital](../adr/outputs-and-capital.md) states. The predefined types of asset are grouped by their `nature` in place of those classes: types of artifact, such as tools and templates, and types of attainment, such as `domain-competence`, networks of contacts and `field-knowledge`. The nature is independent of completion: every asset stands, and an endeavor on an asset of either nature completes, as the decision on [standing outputs and endeavors](../adr/standing-outputs-and-endeavors.md) states.

## Fields whose placement is open

The decision on [settings, profiles and records](../adr/settings-and-profiles.md) leaves open whether the fields below belong to the domain profile or to the agent settings. Each keeps the form that its own record states.

| Field | Values | Source |
| --- | --- | --- |
| `recurrences` | the named rules of recurrence that tasks cite in `recurs`, each a period such as `P3M`, or a count of the iterations of a named cycle, such as two iterations of the round, whose notation is open; a name may not be a default rule, `day`, `week` or `round`, each the key of a declared cycle | [recurrence rules](../adr/strategic-review-and-recurrence-rules.md) |
| the response times | the time of response of each response mode | [reactive work](../kernel/processes/reactive-work.md) |

No record places the field `modules`, the [modules](../modules/_index.md) in use. The fields `worth`, `energy`, `parameters` and `enabled_mechanisms` belong to the [agent settings](agent-settings-record.md).
