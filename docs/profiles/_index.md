---
tags:
  - index
index: "[horai documentation](docs/_index.md)"
aliases:
  - Profiles
---
# Profiles

Configures the [kernel](../kernel/_index.md) for a typical agent of each domain

> [!IMPORTANT] Form of a profile
> Each profile states the vocabulary of its domain and the situation of a typical agent of that domain. A plan declares that vocabulary in `settings/domain-profile.yml`, with the fields of the [domain profile record](../specification/domain-profile-record.md). That file adds to or overrides the default domain profile. A plan declares that situation in `settings/agent-settings.yml`, with the fields of the [agent settings record](../specification/agent-settings-record.md). A profile states values and adds no rule, as the [layers](../kernel/foundations/layers.md) require.

> [!WARNING] Status of the profiles
> Only the research profile has been elaborated for use and submitted to a review. The four others are sketches, written to test that the kernel holds outside research, and their values are illustrative.

## Comparison

- [Comparison of instances](comparison.md): places the profiles side by side, to show what the instances of the problem share and where they differ

## Profiles

- [Research](research.md): configures the kernel for a doctoral researcher who conducts several projects toward publications
- [Solo founder](solo-founder.md): configures the kernel for the founder of an early company, with a quantified cost and a runway
- [Independent developer](independent-developer.md): configures the kernel for the developer or maintainer of software, with a heavy reactive load
- [Author](author.md): configures the kernel for the author of a long work under an editor
- [Consultant](consultant.md): configures the kernel for an independent consultant, under contractual deadlines and several parties to whom it is accountable
