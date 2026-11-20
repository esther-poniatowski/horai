---
tags:
  - index
index: "[horai documentation](docs/_index.md)"
aliases:
  - Modules
---
# Modules

States the processes that serve given activities or types of output in particular domains. Each task of these activities or types of output receives its time from the [buckets](../kernel/objects/bucket.md) that hold its target output and its direction, as the decision on [allocation by target output and direction](../adr/allocation-by-target-output-and-direction.md) states.

> [!IMPORTANT] Form of a module
> Each module names the activities or the types of output to which it attaches, as the decision on the [three-layer architecture](../adr/three-layer-architecture.md) proposes. Each module also names the profiles that use it. It holds a note of theory and the procedure of one session. It depends on the kernel alone, as the [layers](../kernel/foundations/layers.md) require.

- [Bibliography](bibliography/_index.md): serves the activities *surveying* and *watching*, where the environment is a literature
- [Mathematical mastery](mathematical-mastery/_index.md): serves the activity *training*, where the competence that it builds is mathematical

> [!NOTE] Modules not yet written
> The research profile calls for four further modules, ratified as proposals: writing, delegation (the preparation of a brief and the review of its output), meeting preparation, and experiments and simulations. The sketched profiles call for analogous modules. For example, the solo founder calls for a module on the interviews of customers, attached to the type of output that records an interview. None is written.
