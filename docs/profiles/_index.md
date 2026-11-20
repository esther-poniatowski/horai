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

> [!IMPORTANT] Profiles as starting points
> A profile describes a typical agent of one role or domain, as a starting point that binds no user, and never encodes the choices of one user. The profiles of the roles of one agent merge, and the user removes, renames or adds any vocabulary or value. Every value of a profile is a proposal without a source, unless the profile cites a reference note beside it. The profiles marked as sketches remain proposals that no use has validated.

## Comparison

- [Comparison of instances](comparison.md): places the profiles side by side, to show what the instances of the problem share and where they differ

## Profiles

- [Research](research.md): configures the kernel for a researcher early in a career or leading a group, who carries several projects toward publications
- [Teacher](teacher.md): configures the kernel for a university lecturer or a school teacher, who teaches courses each year under dates owed to students
- [Platform administrator](platform-administrator.md): configures the kernel for the administrator of the technical platform of a team, with a heavy reactive load
- [Solo founder](solo-founder.md): configures the kernel for the founder of an early company, with a quantified cost and a runway
- [Independent developer](independent-developer.md): configures the kernel for the developer or maintainer of software, with a heavy reactive load
- [Author](author.md): configures the kernel for the author of a long work under an editor
- [Consultant](consultant.md): configures the kernel for an independent consultant, under contractual deadlines and several parties to whom it is accountable
