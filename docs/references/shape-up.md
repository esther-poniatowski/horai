---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Shape Up
---
# Shape Up

The framework note [Shape Up](frameworks/shape-up.md) describes the method on its own terms, question by question.

## Bearing on `horai`

- The [appetite](../kernel/objects/appetite.md#^appetite), the [cool-down](../kernel/objects/cycle.md#^cool-down) and the [drop by default](../kernel/processes/uncertainty-control.md#^drop-default) come from this method.
- The method addresses product teams. The review of 2026-11-11 found that its chapter on appetite cites anecdotes and no data, and found no controlled evidence for fixed time and variable scope in research.
- `horai` departs from it on four points:
  - the length of a round follows the dates of the party to whom the agent is accountable;
  - appetites apply to [exploratory work only](../adr/variance-classes.md);
  - the cool-down lies at the end of an iteration of a cycle, not after it, and is optional at every cycle, as the decision on [cycles, horizons and operations](../adr/cycles-horizons-and-operations.md) states;
  - every work package under a budget may draw on the cool-down when it overruns, whereas the circuit breaker extends a project only in very rare cases, by a couple of weeks, when the remaining work is all must-haves and all downhill [singer2019]. A work package that states a question never draws on the cool-down, and ends at its appetite.

## Sources

- [singer2019] ✓ (chapter 3) [Singer, *Shape Up: Stop Running in Circles and Ship Work that Matters*, Basecamp, 2019](https://basecamp.com/shapeup/1.2-chapter-03)
