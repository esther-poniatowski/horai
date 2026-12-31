---
tags:
  - theory
index: "[Foundations](docs/kernel/foundations/_index.md)"
aliases:
  - Layers
  - Kernel, profile and module
---
# Layers

> [!QUESTION] Goal: by which test is a statement of the method assigned to the kernel, to a profile or to a module?

The method is stated in three layers, as the decision on the [three-layer architecture](../../adr/three-layer-architecture.md) records. ^layers

| Layer | Content | Test of membership |
| --- | --- | --- |
| Kernel | objects, rules, and the forms of the parameters | the statement remains true when each term of a domain is replaced by the role that it plays, and it contains no number |
| Profile | the vocabulary of one domain with its defaults, in a domain profile, and the values of one agent, in its agent settings | the statement names a value of a dimension or of a parameter that the kernel declares |
| Module | a process attached to the activities or the types of output of one kind of work | the process exists only for that kind of work, and only in some domains |

The decision on [settings, profiles and records](../../adr/settings-and-profiles.md) separates the domain profile from the agent settings. The domain profile declares the vocabulary of a domain, shared by every agent of that domain. The agent settings declare the roles, the aims and the buckets of one agent, in `settings/agent-settings.yml`, of type `horai:agent-settings@1`. A plan adds to or overrides the default domain profile in `settings/domain-profile.yml`, of type `horai:domain-profile@1`, as the decision on [explicit names](../../adr/explicit-names.md) states. The decision on the three-layer architecture leaves open how the process of a module applies to a task or a work package.

*Example*: "work on means is pulled by a result that consumes its output" is a statement of the kernel. "The bucket of tools receives a share of at most 15%" is a value of the agent settings. "A text is read at one of three depths" belongs to the module of [bibliography](../../modules/bibliography/_index.md).

## Numbers in the kernel

A number stated in a note of the kernel is the default of a [parameter](parameters.md#^parameter-table), named there, and overridable by a profile. A number that appears in the kernel without being listed among the parameters is a defect. ^no-hidden-number

The test of the first row therefore has two parts: no vocabulary of a domain, and no number other than a named default. Neither part establishes generality, which only the use of profiles in several domains can show.

## Rules of dependence

- **A profile depends on the kernel, and never the converse.** No note of the kernel links to a profile except as an example, marked as such.
- **A module depends on the kernel and names the kind of work that it serves.** A profile lists the modules that it uses.
- **A profile proposes options, and adds no rule.** The [options](core-and-options.md#^options) are defined in the kernel. A profile proposes which apply, and the agent settings turn them on in `enabled_mechanisms`.
- **Policies and estimates are revised differently.** A policy changes only by a decision at the planning of the cycle that commits the endeavors, the season planning by default, and an estimate is revised from the logs, as the [parameters](parameters.md#^parameter-kinds) state.

The fields of a profile are documented in the [domain profile record](../../specification/domain-profile-record.md) and in the [agent settings record](../../specification/agent-settings-record.md).
