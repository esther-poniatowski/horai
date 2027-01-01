"""
Checks of the references between the records of `tracking`.

- **Dependencies.** An entry of `depends_on` of a task or of a work package whose target resolves
  to no record draws a warning, since the dependency counts as not completed; the entries that
  resolve must form no cycle.
- **Parents.** A `serves` of a task, of a work package or of an endeavor record that resolves to no
  record draws a warning, since the record has no target output, and neither have the tasks and the
  work packages that serve an endeavor record without one; a `serves` that names a record of
  another family, and the `serves` of an endeavor record that names no standing output, draw a
  warning too.
- **Derived deliverables.** A `derived_from` names a deliverable, and the sources form no cycle;
  chains are admitted.
- **Parties and members.** A party named by its key is declared in the file of the parties, and a
  member named by an event is declared in the team file, or is `user`.
- **Milestones.** The `milestone` of a work package names a milestone of the roadmap of the record
  that its `serves` names.

Each target resolves from the repository of the file that states it. In every position, a field
that names an excluded identifier draws the warning `reference/excluded`, located at the record
that holds the field.
"""

from __future__ import annotations

from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass

from horai.issues import Issue, Severity

from ..loader import Family
from ..performers import USER
from ..placement import plan_tasks, task_family, work_package_of
from ..records.actors import PartyRef
from ..records.outputs import AGENT, Asset, Deliverable, EndeavorRecord
from ..records.work import Dependency, Overhead, Task, WorkPackage
from ..resolution import Named, Status
from ..target_output import OutputMark, TargetOutput, task_output, work_package_output
from .context import CheckContext, excluded, records_with_events, unresolved, written

Node = tuple[str, str]
"""A record of the graph of dependencies: its family and its key."""


@dataclass(frozen=True)
class _Dependent:
    """A record that states `depends_on`, with the repository from which its entries resolve."""

    family: Family
    key: str
    entries: tuple[Dependency, ...]
    repository: str | None


def _dependents(context: CheckContext) -> Iterator[_Dependent]:
    """Yield every task, of a store, of a work package or of the archive, then every work
    package."""
    loaded = context.loaded
    for task in plan_tasks(loaded.plan):
        family = task_family(loaded.plan, task.key)
        yield _Dependent(family, task.key, task.depends_on, loaded.repository(family, task.key))
    for package in loaded.plan.work_packages.values():
        repository = loaded.repository(Family.WORK_PACKAGE, package.key)
        yield _Dependent(Family.WORK_PACKAGE, package.key, package.depends_on, repository)


# --- Dependencies ---------------------------------------------------------------------------------


def check_unresolved_dependencies(context: CheckContext) -> Iterator[Issue]:
    """An entry of `depends_on` whose target is missing draws `reference/unresolved`, and one whose
    key is excluded draws `reference/excluded`, both warnings."""
    for dependent in _dependents(context):
        resolutions = context.index.resolve_dependencies(dependent.entries, dependent.repository)
        for resolution in resolutions:
            issue = unresolved(
                context,
                resolution,
                (dependent.family, dependent.key),
                "entry of depends_on",
                "the dependency counts as not completed",
            )
            if issue is not None:
                yield issue


def _graph(context: CheckContext) -> dict[Node, list[Node]]:
    """Return the graph of the dependencies: an edge from each record that states an entry to the
    record that the entry names, and from each intermediate output to its producing task.

    The records that state `depends_on` come first, in the order of `_dependents`, so that the
    first record of a cycle in that order is a task or a work package.
    """
    plan = context.loaded.plan
    graph: dict[Node, list[Node]] = {}
    for dependent in _dependents(context):
        targets = graph.setdefault((dependent.family, dependent.key), [])
        resolutions = context.index.resolve_dependencies(dependent.entries, dependent.repository)
        for resolution in resolutions:
            if resolution.status is Status.FOUND and resolution.named is not None:
                targets.append((resolution.named.family, resolution.named.key))
    for named in context.index.records.values():
        if named.family == Family.INTERMEDIATE_OUTPUT and isinstance(named.record, Task):
            producer = named.record.key
            graph[(named.family, named.key)] = [(task_family(plan, producer), producer)]
    return graph


class _Components:  # pylint: disable=too-few-public-methods  # one search, one result
    """The strongly connected components of a graph, by the algorithm of Tarjan, iterated without
    recursion so that a long chain of dependencies cannot exhaust the stack."""

    def __init__(self, graph: Mapping[Node, Sequence[Node]]) -> None:
        self._graph = graph
        self._number: dict[Node, int] = {}
        self._low: dict[Node, int] = {}
        self._stack: list[Node] = []
        self._on_stack: set[Node] = set()
        self.found: list[list[Node]] = []
        """The components, each with its nodes in the order of the graph, sorted by the position
        of their first node."""
        for root in graph:
            if root not in self._number:
                self._search(root)
        order = {node: position for position, node in enumerate(graph)}
        for component in self.found:
            component.sort(key=lambda node: order.get(node, len(order)))
        self.found.sort(key=lambda component: order.get(component[0], len(order)))

    def _search(self, root: Node) -> None:
        """Number the nodes reachable from `root`, and collect each component that closes."""
        work: list[tuple[Node, int]] = [(root, 0)]
        while work:
            node, position = work.pop()
            if not position:
                self._number[node] = self._low[node] = len(self._number)
                self._stack.append(node)
                self._on_stack.add(node)
            successors = self._graph.get(node, ())
            if position < len(successors):
                work.append((node, position + 1))
                successor = successors[position]
                if successor not in self._number:
                    work.append((successor, 0))
                elif successor in self._on_stack:
                    self._low[node] = min(self._low[node], self._number[successor])
                continue
            if self._low[node] == self._number[node]:
                self._close(node)
            if work:
                parent = work[-1][0]
                self._low[parent] = min(self._low[parent], self._low[node])

    def _close(self, node: Node) -> None:
        """Pop the component whose first numbered node is `node`."""
        component: list[Node] = []
        while True:
            member = self._stack.pop()
            self._on_stack.discard(member)
            component.append(member)
            if member == node:
                break
        self.found.append(component)


def _cycle(graph: Mapping[Node, Sequence[Node]], members: Sequence[Node]) -> list[Node] | None:
    """Return a cycle through the first node of a strongly connected component, as the list of its
    nodes from that node back to it, or None when the component holds no cycle."""
    start = members[0]
    inside = set(members)
    path = [start]
    visited = {start}
    successors = [iter(graph.get(start, ()))]
    while successors:
        successor = next(successors[-1], None)
        if successor is None:
            successors.pop()
            path.pop()
            continue
        if successor == start:
            return [*path, start]
        if successor in inside and successor not in visited:
            visited.add(successor)
            path.append(successor)
            successors.append(iter(graph.get(successor, ())))
    return None


def check_dependency_cycles(context: CheckContext) -> Iterator[Issue]:
    """The resolved entries of `depends_on` form no cycle; each cycle is an error
    `reference/cycle` that names its records in order, located at its first record."""
    graph = _graph(context)
    for members in _Components(graph).found:
        cycle = _cycle(graph, members)
        if cycle is None:
            continue
        family, key = cycle[0]
        chain = " -> ".join(f"{node_family} {node_key}" for node_family, node_key in cycle)
        message = f"the dependencies form a cycle: {chain}"
        yield context.issue("reference/cycle", message, Family(family), key)


# --- Parents --------------------------------------------------------------------------------------


def _serves_issue(
    context: CheckContext, family: Family, key: str, output: TargetOutput
) -> Issue | None:
    """Return the warning that the mark of the target output of the record `key` draws, or None.

    The marks of an endeavor record whose own `serves` resolves to no record, or names another
    family than a standing output, are reported once, on the endeavor record, by
    `check_endeavor_serves`.
    """
    resolution = output.resolution
    if output.mark is None or resolution is None:
        return None
    if output.mark is OutputMark.UNRESOLVED_SERVES:
        return unresolved(
            context, resolution, (family, key), "serves", f"the {family} has no target output"
        )
    if output.mark is OutputMark.SERVES_OTHER_FAMILY and resolution.named is not None:
        named = resolution.named
        message = (
            f"the serves {written(resolution.target)} of the {family} {key} names the "
            f"{named.family} {named.key}, which is neither a deliverable, an asset nor an "
            f"endeavor record; the {family} has no target output"
        )
        return context.issue("output/serves", message, family, key, Severity.WARNING)
    return None


def check_unresolved_serves(context: CheckContext) -> Iterator[Issue]:
    """A loose task or a work package whose `serves` names a missing record draws
    `reference/unresolved`, one that names an excluded identifier `reference/excluded`, and one
    that names a record of another family `output/serves`; all three are warnings.

    A task of a work package takes the target output of its work package, which is checked once,
    on the work package.
    """
    loaded = context.loaded
    for task in plan_tasks(loaded.plan):
        if work_package_of(loaded.plan, task.key) is not None:
            continue
        family = task_family(loaded.plan, task.key)
        output = task_output(task, loaded, context.index)
        issue = _serves_issue(context, family, task.key, output)
        if issue is not None:
            yield issue
    for package in loaded.plan.work_packages.values():
        output = work_package_output(package, loaded, context.index)
        issue = _serves_issue(context, Family.WORK_PACKAGE, package.key, output)
        if issue is not None:
            yield issue


def _standing(named: Named) -> bool:
    """Whether a named record is a standing output: an asset, or a deliverable that states
    `completes: false`."""
    record = named.record
    if named.family == Family.ASSET and isinstance(record, Asset):
        return True
    return (
        named.family == Family.DELIVERABLE
        and isinstance(record, Deliverable)
        and not record.is_one_shot
    )


def check_endeavor_serves(context: CheckContext) -> Iterator[Issue]:
    """The `serves` of an endeavor record that names a missing record draws `reference/unresolved`,
    one that names an excluded identifier `reference/excluded`, and one that names a record other
    than a standing deliverable or an asset `output/serves`; each is a warning located at the
    endeavor record, whether or not a task or a work package serves that endeavor.
    """
    loaded = context.loaded
    for endeavor in loaded.plan.endeavors.values():
        repository = loaded.repository(Family.ENDEAVOR, endeavor.id)
        resolution = context.index.resolve(endeavor.serves, repository)
        issue = unresolved(
            context,
            resolution,
            (Family.ENDEAVOR, endeavor.id),
            "serves",
            "the tasks and the work packages that serve the endeavor record have no target output",
        )
        if issue is not None:
            yield issue
        named = resolution.named
        if resolution.status is not Status.FOUND or named is None or _standing(named):
            continue
        kind = "one-shot deliverable" if named.family == Family.DELIVERABLE else named.family
        message = (
            f"the serves {written(endeavor.serves)} of the endeavor record {endeavor.id} names the "
            f"{kind} {named.key}, which is neither a standing deliverable nor an asset"
        )
        yield context.issue(
            "output/serves", message, Family.ENDEAVOR, endeavor.id, Severity.WARNING
        )


# --- Derived deliverables -------------------------------------------------------------------------


def check_derived_deliverables(context: CheckContext) -> Iterator[Issue]:
    """A `derived_from` that resolves to no record draws a warning, as an entry of `depends_on`
    does; one that names a record other than a deliverable is an error `reference/family`; the
    sources form no cycle, a deliverable derived from itself included, and each cycle is an error
    `reference/cycle`."""
    loaded = context.loaded
    sources: dict[str, str] = {}
    for deliverable in loaded.plan.deliverables.values():
        if deliverable.derived_from is None:
            continue
        repository = loaded.repository(Family.DELIVERABLE, deliverable.id)
        resolution = context.index.resolve(deliverable.derived_from, repository)
        named = resolution.named
        if resolution.status is not Status.FOUND or named is None:
            issue = unresolved(
                context,
                resolution,
                (Family.DELIVERABLE, deliverable.id),
                "derived_from",
                "the deliverable names no source",
            )
            if issue is not None:
                yield issue
        elif named.family != Family.DELIVERABLE:
            message = (
                f"the derived_from {written(deliverable.derived_from)} of the deliverable "
                f"{deliverable.id} names the {named.family} {named.key}, which is not a deliverable"
            )
            yield context.issue("reference/family", message, Family.DELIVERABLE, deliverable.id)
        else:
            sources[deliverable.id] = named.key
    yield from _derived_cycles(context, sources)


def _derived_cycles(context: CheckContext, sources: Mapping[str, str]) -> Iterator[Issue]:
    """Report each cycle of the sources of the deliverables once, located at its member that comes
    first in the plan, with its members in the order of the sources from that member."""
    order = list(context.loaded.plan.deliverables)
    reported: set[frozenset[str]] = set()
    for start in order:
        path: list[str] = []
        current = start
        while current in sources and current not in path:
            path.append(current)
            current = sources[current]
        if current not in path:
            continue
        members = path[path.index(current) :]
        if frozenset(members) in reported:
            continue
        reported.add(frozenset(members))
        first = min(members, key=order.index)
        rotated = [*members[members.index(first) :], *members[: members.index(first)], first]
        message = "the deliverables derive from one another in a cycle: " + " -> ".join(rotated)
        yield context.issue("reference/cycle", message, Family.DELIVERABLE, first)


# --- Parties and members --------------------------------------------------------------------------


PartyUse = tuple[Family, str, str, PartyRef]


def _output_parties(context: CheckContext) -> Iterator[PartyUse]:
    """Yield the parties that the outputs name: `accountable_to`, and the deadline and the
    `reached_by` of each milestone, unless `reached_by` names the agent."""
    plan = context.loaded.plan
    for deliverable in plan.deliverables.values():
        if deliverable.accountable_to is not None:
            reference = PartyRef(key=deliverable.accountable_to)
            yield Family.DELIVERABLE, deliverable.id, "accountable_to", reference
    outputs: list[tuple[Family, Deliverable | EndeavorRecord]] = [
        *((Family.DELIVERABLE, record) for record in plan.deliverables.values()),
        *((Family.ENDEAVOR, record) for record in plan.endeavors.values()),
    ]
    for family, output in outputs:
        for milestone in output.milestones:
            if milestone.deadline is not None and milestone.deadline.party is not None:
                field = f"deadline of the milestone {milestone.id}"
                yield family, output.id, field, milestone.deadline.party
            if milestone.reached_by != AGENT:
                field = f"reached_by of the milestone {milestone.id}"
                yield family, output.id, field, PartyRef(key=milestone.reached_by)


def _work_parties(context: CheckContext) -> Iterator[PartyUse]:
    """Yield the parties that the work names: `supplied_by`, the requests, the deadlines of tasks
    and the waits."""
    plan = context.loaded.plan
    for package in plan.work_packages.values():
        if package.supplied_by is not None:
            yield Family.WORK_PACKAGE, package.key, "supplied_by", package.supplied_by
    for task in plan_tasks(plan):
        family = task_family(plan, task.key)
        request = None if task.coordination is None else task.coordination.request
        if request is not None and request.party is not None:
            yield family, task.key, "party of the request", request.party
        if task.deadline is not None and task.deadline.party is not None:
            yield family, task.key, "party of the deadline", task.deadline.party
    for wait in plan.waits.values():
        if wait.party is not None:
            yield Family.WAIT, wait.key, "party", wait.party


def _party_references(context: CheckContext) -> Iterator[PartyUse]:
    """Yield each reference to a party: the family and the key of the record that states it, the
    field, and the reference."""
    yield from _output_parties(context)
    yield from _work_parties(context)
    for family, key, events in records_with_events(context):
        for event in events:
            if event.to is not None and event.to.party is not None:
                field = f"to of the event {event.event}"
                yield family, key, field, PartyRef(key=event.to.party)


def check_parties(context: CheckContext) -> Iterator[Issue]:
    """A party named by its key is declared in `settings/parties.yml`; an occasional party, written
    `{name: ...}`, is exempt. An undeclared key is an error `reference/party`, and a key whose
    entry the loader excluded draws the warning `reference/excluded`."""
    loaded = context.loaded
    for family, key, field, reference in _party_references(context):
        party = reference.key
        if party is None or party in loaded.plan.parties:
            continue
        if (Family.PARTY, party) in loaded.excluded:
            consequence = "the record names no declared party"
            yield excluded(context, (family, key), field, party, consequence)
            continue
        message = (
            f"the {field} of the {family} {key} names the party {party}, which "
            "settings/parties.yml does not declare; an occasional party is written {name: ...}"
        )
        yield context.issue("reference/party", message, family, key)


def check_members(context: CheckContext) -> Iterator[Issue]:
    """The field `by` of every event names `user` or a declared member, and `to: {member: <key>}`
    names a declared member; a key absent from the team is an error `reference/member`, and a key
    whose entry the loader excluded draws the warning `reference/excluded`."""
    loaded = context.loaded
    for family, key, events in records_with_events(context):
        for event in events:
            named = [("by", event.by)] if event.by is not None and event.by != USER else []
            if event.to is not None and event.to.member is not None:
                named.append(("to", event.to.member))
            for field, member in named:
                if member is None or member in loaded.plan.members:
                    continue
                where = f"{field} of the event {event.event}"
                if (Family.MEMBER, member) in loaded.excluded:
                    consequence = "the event names no declared member"
                    yield excluded(context, (family, key), where, member, consequence)
                    continue
                message = (
                    f"the {where} of the {family} {key} names the member {member}, which "
                    "settings/team.yml does not declare"
                )
                yield context.issue("reference/member", message, family, key)


# --- Milestones -----------------------------------------------------------------------------------


def _milestone_defect(context: CheckContext, package: WorkPackage, milestone: str) -> str | None:
    """Return why the milestone of a work package names no milestone of the roadmap of its parent,
    or None when it does, or when its `serves` resolves to no record."""
    repository = context.loaded.repository(Family.WORK_PACKAGE, package.key)
    resolved = context.index.resolve_serves(package.serves, repository)
    if resolved is None:
        return "but states no serves, whose roadmap holds the milestone"
    if isinstance(resolved, Overhead):
        return "but serves the overhead, which has no roadmap"
    named = resolved.named
    if resolved.status is not Status.FOUND or named is None:
        return None
    record = named.record
    roadmap = record.milestones if isinstance(record, (Deliverable, EndeavorRecord)) else ()
    if any(entry.id == milestone for entry in roadmap):
        return None
    if roadmap:
        return f"which the roadmap of the {named.family} {named.key} does not hold"
    return f"but the {named.family} {named.key} that it serves has no roadmap"


def check_milestones(context: CheckContext) -> Iterator[Issue]:
    """The `milestone` of a work package names the `id` of a milestone in the roadmap of the record
    that its `serves` names; a `serves` absent or `overhead`, a record without a roadmap, or an
    `id` absent from it is an error `reference/milestone`. A `serves` that resolves to no record is
    reported by `check_unresolved_serves` alone."""
    for package in context.loaded.plan.work_packages.values():
        if package.milestone is None:
            continue
        defect = _milestone_defect(context, package, package.milestone)
        if defect is not None:
            aim = f"the work package {package.key} aims at the milestone {package.milestone}"
            message = f"{aim}, {defect}"
            yield context.issue("reference/milestone", message, Family.WORK_PACKAGE, package.key)
