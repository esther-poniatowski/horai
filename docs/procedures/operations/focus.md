---
tags:
  - procedure
index: "[Operations](docs/procedures/operations/_index.md)"
aliases:
  - Focus
  - Operation focus
  - Marks of the day
---
# Focus

> [!QUESTION] Goal: how are a main task and other marks chosen among the committed tasks, so that the work of a day is ordered without a new commitment?

The operation **focus** chooses a main task and other marks among the committed tasks. The marks order the work, and are not commitments. ^focus

## Cycles

The default declaration of the day alone lists *focus* among the operations of its planning, as the decision on [cycles, horizons and operations](../../adr/cycles-horizons-and-operations.md) states. The fields of the log entry of another cycle that declares *focus* remain open in that decision.

## Records

- **Read:**
  - the tasks committed for the week;
  - the blocks, the request windows and the appointments of the day, in the [typical week](../../specification/typical-week-record.md) and the [calendar record](../../specification/calendar-record.md);
  - the parameter `daily_marks`.
- **Written:** the fields `marked` and `main` of the entry of the day planning, in the [log record](../../specification/log-record.md). The marks belong to the day, so no store of actions is edited to record them.

## Steps

1. **Calendar.** The tool prints the calendar of the current week (`horai view week`), as the [command reference](../../guide/cli-reference.md) documents. The user reads the blocks, the request windows and the appointments of the day.
2. **Main task.** For the longest block, the tool applies the [selection rule](../../kernel/processes/task-selection.md#^selection-rule) to the tasks committed for the week, and prints the candidates in tiers (`horai next`). The option `--stream` names that block when the block does not hold the current moment. The user marks the first task as the main task, and chooses among the candidates left tied by the rule.
3. **Other marks.** The user marks further tasks, one per remaining block, up to `daily_marks`, from the candidates that the tool prints for each block.
4. **Check.** The tool checks the marks of the day (`horai check`). As the log record states, the check reports three defects:
   - a day that marks more than `daily_marks` tasks;
   - a marked task absent from the plan;
   - a main task that is not among the marked tasks.
