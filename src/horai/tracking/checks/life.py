"""
Checks of the life of the records of `tracking`: their status, their requests and their events.

- **Status.** A recurring task whose rule the input of recurrence does not resolve, and a recurring
  task whose last completion has no day, draw a warning, since each stays open.
- **Completion due.** A work package without acceptance criteria whose tasks are all closed, and a
  task whose review has accepted its output, draw a warning while the record lacks the event
  `completed`.
- **Requests.** The dates of a request follow its exchange: sent, received, accepted. A completed
  task whose review has accepted no output, and a sent request whose wait cannot be read, draw a
  warning.
- **Assignees.** An open task whose assignee is a member who has left at the moment of the check
  draws a warning, so that the user delegates the task again or drops it.
- **Events.** The first event `started` of a task is not later than its first session, and the days
  of the events of a record follow the order of its list.
"""

from __future__ import annotations

from collections.abc import Iterator
from datetime import date

from horai.issues import Issue, Severity

from ..loader import Family
from ..performers import assignee
from ..placement import plan_tasks, task_family, task_repository
from ..readiness import CLOSED, WaitMark, waiting
from ..records.events import EventName
from ..records.work import Task, Wait
from ..recurrence import event_day
from ..resolution import Status
from ..status import MemberStatus, StatusMark, last_event, member_status, task_status
from ..time_spent import TASK_FAMILIES
from .context import CheckContext, excluded, records_with_events, written

# --- Status ---------------------------------------------------------------------------------------


def check_recurrence(context: CheckContext) -> Iterator[Issue]:
    """A recurring task whose rule the input does not resolve draws `status/unresolved-rule`, and
    one whose last event `completed` states neither `on` nor `at` draws
    `status/undated-completion`; both are warnings.

    A task whose last event is `dropped` has ended, so its rule is not reported.
    """
    plan = context.loaded.plan
    for task in plan_tasks(plan):
        if task.recurs is None:
            continue
        family = task_family(plan, task.key)
        mark = task_status(task, context.starts, context.day).mark
        if mark is StatusMark.UNDATED_COMPLETION:
            message = (
                f"the last event completed of the recurring task {task.key} states neither on nor "
                "at, so the task reads as reopened until the completion is dated"
            )
            yield context.issue(
                "status/undated-completion", message, family, task.key, Severity.WARNING
            )
        elif not context.starts.resolves(task.recurs) and (
            last_event(task.events) is not EventName.DROPPED
        ):
            message = (
                f"the rule of recurrence {task.recurs} of the task {task.key} names no series of "
                "the default, neither a period such as P2W nor day or week; the task stays open"
            )
            yield context.issue(
                "status/unresolved-rule", message, family, task.key, Severity.WARNING
            )


# --- Completion due -------------------------------------------------------------------------------


def _closed(task: Task, context: CheckContext) -> bool:
    """Whether the status of a task is `completed` or `dropped` on the day."""
    return task_status(task, context.starts, context.day).value in CLOSED


def check_completion_due(context: CheckContext) -> Iterator[Issue]:
    """A condition of completion that holds on a record that lacks a closing event draws the
    warning `status/completion-due`:

    - a work package without acceptance criteria that holds at least one task, all of them
      `completed` or `dropped`;
    - a task whose review states an `accepted_on` not later than the day.
    """
    plan = context.loaded.plan
    for package in plan.work_packages.values():
        if package.acceptance_criteria or not package.tasks:
            continue
        if last_event(package.events) in CLOSED:
            continue
        if all(_closed(task, context) for task in package.tasks.values()):
            message = (
                f"the tasks of the work package {package.key}, which states no acceptance "
                "criteria, are all closed; record its event completed"
            )
            yield context.issue(
                "status/completion-due", message, Family.WORK_PACKAGE, package.key, Severity.WARNING
            )
    for task in plan_tasks(plan):
        request = None if task.coordination is None else task.coordination.request
        review = None if request is None else request.review
        if review is None or review.accepted_on is None or review.accepted_on > context.day:
            continue
        if not _closed(task, context):
            message = (
                f"the review of the task {task.key} accepted its output on {review.accepted_on}; "
                "record its event completed"
            )
            family = task_family(plan, task.key)
            yield context.issue(
                "status/completion-due", message, family, task.key, Severity.WARNING
            )


# --- Requests -------------------------------------------------------------------------------------


def _wait_of(task: Task, context: CheckContext) -> Wait | None:
    """Return the wait that the request of a task names, or None when it names none or its target
    does not resolve to a wait."""
    request = None if task.coordination is None else task.coordination.request
    if request is None or request.wait is None:
        return None
    repository = task_repository(context.loaded, task.key)
    resolution = context.index.resolve(request.wait, repository)
    record = None if resolution.named is None else resolution.named.record
    if resolution.status is not Status.FOUND or not isinstance(record, Wait):
        return None
    return record


def check_request_dates(context: CheckContext) -> Iterator[Issue]:
    """The dates of a request follow its exchange: `sent_on` is not later than the `received_on` of
    its wait, and `received_on` is not later than the `accepted_on` of its review; a review that
    accepts an output while the wait records no `received_on` breaks the order too. Each break is an
    error `request/dates`. A completed task whose review states a `test` and no `accepted_on` draws
    the warning `request/review`.

    A comparison with `received_on` is made only when the target `wait` of the request resolves to
    a wait.
    """
    plan = context.loaded.plan
    for task in plan_tasks(plan):
        request = None if task.coordination is None else task.coordination.request
        if request is None:
            continue
        family = task_family(plan, task.key)
        wait = _wait_of(task, context)
        received = None if wait is None else wait.received_on
        accepted = None if request.review is None else request.review.accepted_on
        breaks: list[str] = []
        if request.sent_on is not None and received is not None and received < request.sent_on:
            breaks.append(
                f"its wait received the response on {received}, before the request was sent on "
                f"{request.sent_on}"
            )
        if received is not None and accepted is not None and accepted < received:
            breaks.append(
                f"its review accepted the output on {accepted}, before the wait received it on "
                f"{received}"
            )
        if wait is not None and received is None and accepted is not None:
            breaks.append(
                f"its review accepted the output on {accepted}, but the wait {wait.key} records no "
                "received_on"
            )
        for statement in breaks:
            message = f"the request of the task {task.key} breaks the order of its exchange: "
            yield context.issue("request/dates", message + statement, family, task.key)
        completed = task_status(task, context.starts, context.day).value is EventName.COMPLETED
        if completed and request.review is not None and accepted is None:
            message = (
                f"the task {task.key} is completed, but its review has accepted no output; record "
                "accepted_on, or the completion once the review accepts the output"
            )
            yield context.issue("request/review", message, family, task.key, Severity.WARNING)


_WAIT_REASONS = {
    WaitMark.NO_WAIT: "names no wait",
    WaitMark.UNRESOLVED_WAIT: "names a wait that resolves to no record",
    WaitMark.NOT_A_WAIT: "names a record that is not a wait",
}
"""Why the wait of a sent request cannot be read, for each mark of the waiting."""


def check_request_wait(context: CheckContext) -> Iterator[Issue]:
    """A sent request whose wait cannot be read draws the warning `request/wait`, since the task is
    held waiting until a wait records the response; a wait that names an excluded identifier draws
    `reference/excluded`, as in every other position."""
    plan = context.loaded.plan
    for task in plan_tasks(plan):
        state = waiting(task, context.loaded, context.index, context.day)
        mark = state.mark
        if mark is None:
            continue
        family = task_family(plan, task.key)
        resolution = state.wait
        if resolution is not None and resolution.status is Status.EXCLUDED:
            field = f"wait of the request {written(resolution.target)}"
            consequence = "the task is held waiting"
            yield excluded(
                context, (family, task.key), field, str(resolution.target.id), consequence
            )
            continue
        message = (
            f"the request of the task {task.key}, sent, {_WAIT_REASONS[mark]}; the task is held "
            "waiting"
        )
        yield context.issue("request/wait", message, family, task.key, Severity.WARNING)


# --- Assignees ------------------------------------------------------------------------------------


def check_assignees(context: CheckContext) -> Iterator[Issue]:
    """An open task, whose status is neither `completed` nor `dropped` on the day, whose assignee is
    a declared member who has left at the moment of the check draws the warning `member/left`,
    located at the task.

    The assignee is read by the rule on performers: the performer of the last event `delegated`,
    else the author. A member that the team does not declare is reported by `check_members`.
    """
    plan = context.loaded.plan
    for task in plan_tasks(plan):
        key = assignee(task).member
        member = None if key is None else plan.members.get(key)
        if member is None or member.left_at is None or _closed(task, context):
            continue
        if member_status(member, context.moment) is not MemberStatus.LEFT:
            continue
        message = (
            f"the task {task.key} is open, but its assignee, the member {member.key}, left the "
            f"team at {member.left_at.isoformat()}; delegate the task again or drop it"
        )
        family = task_family(plan, task.key)
        yield context.issue("member/left", message, family, task.key, Severity.WARNING)


# --- Events ---------------------------------------------------------------------------------------


def _first_sessions(context: CheckContext) -> dict[str, date]:
    """Return the day of the first session on each task, the day of its start in its own offset."""
    first: dict[str, date] = {}
    for charge in context.time.charges:
        record = charge.record
        if record is None or record.family not in TASK_FAMILIES:
            continue
        day = charge.span.start.date()
        first[record.key] = min(first.get(record.key, day), day)
    return first


def check_task_start(context: CheckContext) -> Iterator[Issue]:
    """The first event `started` of a task whose day is later than the day of its first session
    draws the warning `task/started`."""
    plan = context.loaded.plan
    sessions = _first_sessions(context)
    for task in plan_tasks(plan):
        started = next((event for event in task.events if event.event is EventName.STARTED), None)
        stated = None if started is None else event_day(started)
        session = sessions.get(task.key)
        if stated is None or session is None or stated <= session:
            continue
        message = (
            f"the task {task.key} records its event started on {stated}, but its first session "
            f"began on {session}"
        )
        family = task_family(plan, task.key)
        yield context.issue("task/started", message, family, task.key, Severity.WARNING)


def check_event_order(context: CheckContext) -> Iterator[Issue]:
    """An event whose day is earlier than the day of the last dated event before it in the list
    draws the warning `events/order`; the status reads the order of the list alone."""
    for family, key, events in records_with_events(context):
        previous: date | None = None
        for position, event in enumerate(events):
            day = event_day(event)
            if day is None:
                continue
            if previous is not None and day < previous:
                message = (
                    f"the event {event.event} at position {position + 1} of the list events "
                    f"of the {family} {key} falls on {day}, before the event listed earlier on "
                    f"{previous}; the status reads the order of the list"
                )
                yield context.issue("events/order", message, family, key, Severity.WARNING)
            previous = day
