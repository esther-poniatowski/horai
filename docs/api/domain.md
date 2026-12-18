<a id="domain"></a>

# Domain

<a id="module-horai.domain.records"></a>

<a id="records"></a>

## Records

Typed records of a plan, built from validated files.

Each class mirrors one record of the specification. A record is built only from a file that its
schema has validated, so the constructors trust the shape of their input and convert its notations.

<a id="horai.domain.records.occurrence_in_month"></a>

### horai.domain.records.occurrence_in_month(day)

Return the rank of day among the dates of its weekday in its month, and whether it is
the last of them.

### Examples

```pycon
>>> occurrence_in_month(date(2026, 11, 24))
(4, True)
```

<a id="horai.domain.records.keyed"></a>

### horai.domain.records.keyed(mapping)

Return the entries of a mapping keyed by identifier, each with its key in the field id.

### Examples

```pycon
>>> keyed({"a": {"x": 1}, "b": None})
[{'id': 'a', 'x': 1}, {'id': 'b'}]
```

<a id="horai.domain.records.PartyRef"></a>

### *class* horai.domain.records.PartyRef(id=None, name=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A party named by a record: a declared one by its identifier, an occasional one by name.

<a id="horai.domain.records.PartyRef.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.PartyRef.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.PartyRef.from_data"></a>

#### *classmethod* from_data(data)

Build a reference from an identifier, a mapping {name}, or None.

<a id="horai.domain.records.Allocation"></a>

### *class* horai.domain.records.Allocation(mode, bound, amount, per='week', events=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The time that a stream receives: a share of the plannable time, or a reserve.

<a id="horai.domain.records.Allocation.mode"></a>

#### mode *: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal)['share', 'reserve']*

<a id="horai.domain.records.Allocation.bound"></a>

#### bound *: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal)['at_least', 'at_most', 'exact']*

<a id="horai.domain.records.Allocation.amount"></a>

#### amount *: [float](https://docs.python.org/3/builtins/functions.html#float) | [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

<a id="horai.domain.records.Allocation.per"></a>

#### per *: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal)['day', 'week', 'cycle', 'event']* *= 'week'*

<a id="horai.domain.records.Allocation.events"></a>

#### events *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Allocation.from_data"></a>

#### *classmethod* from_data(data)

Build an allocation from a validated entry of a stream.

<a id="horai.domain.records.Stream"></a>

### *class* horai.domain.records.Stream(id, description, yields, triggered_by, allocation=None, complexity=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A class of work declared by the profile: what it yields, and what triggers it.

The attribute complexity states the demand of the work of the stream on the agent, the default
of its tasks; the blocks of a stream of high complexity belong at the hours of high energy.

<a id="horai.domain.records.Stream.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Stream.description"></a>

#### description *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Stream.yields"></a>

#### yields *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

<a id="horai.domain.records.Stream.triggered_by"></a>

#### triggered_by *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Stream.allocation"></a>

#### allocation *: [Allocation](#horai.domain.records.Allocation) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Stream.complexity"></a>

#### complexity *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Stream.from_data"></a>

#### *classmethod* from_data(data)

Build a stream from one entry of the field streams of a profile.

<a id="horai.domain.records.Stage"></a>

### *class* horai.domain.records.Stage(id, phase, predictability=None, prior_margin=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A stage of a deliverable: the phase from which it exists as a milestone, and its defaults.

The defaults predictability and prior_margin replace those of the type of the deliverable
when they are stated.

<a id="horai.domain.records.Stage.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Stage.phase"></a>

#### phase *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Stage.predictability"></a>

#### predictability *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Stage.prior_margin"></a>

#### prior_margin *: [float](https://docs.python.org/3/builtins/functions.html#float) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Stage.from_data"></a>

#### *classmethod* from_data(data)

Build a stage from one validated entry of a field stages.

<a id="horai.domain.records.stages_from"></a>

### horai.domain.records.stages_from(data)

Return the stages of a validated field stages, in their order.

<a id="horai.domain.records.DeliverableType"></a>

### *class* horai.domain.records.DeliverableType(id, description, predictability, starting_phase, prior_margin=None, stages=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A type of deliverable, with the defaults of each deliverable of the type.

<a id="horai.domain.records.DeliverableType.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.DeliverableType.description"></a>

#### description *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.DeliverableType.predictability"></a>

#### predictability *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.DeliverableType.starting_phase"></a>

#### starting_phase *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.DeliverableType.prior_margin"></a>

#### prior_margin *: [float](https://docs.python.org/3/builtins/functions.html#float) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.DeliverableType.stages"></a>

#### stages *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Stage](#horai.domain.records.Stage), ...]* *= ()*

<a id="horai.domain.records.DeliverableType.from_data"></a>

#### *classmethod* from_data(data)

Build a type from one entry of the field deliverable_types of a profile.

<a id="horai.domain.records.Profile"></a>

### *class* horai.domain.records.Profile(name, streams, deliverable_types, enabled_mechanisms, worth_scale, parameters, energy=<factory>, recurrences=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The configuration of the kernel for one domain.

<a id="horai.domain.records.Profile.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Profile.streams"></a>

#### streams *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Stream](#horai.domain.records.Stream)]*

<a id="horai.domain.records.Profile.deliverable_types"></a>

#### deliverable_types *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [DeliverableType](#horai.domain.records.DeliverableType)]*

<a id="horai.domain.records.Profile.enabled_mechanisms"></a>

#### enabled_mechanisms *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](https://docs.python.org/3/library/typing.html#typing.Any)]]*

<a id="horai.domain.records.Profile.worth_scale"></a>

#### worth_scale *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Profile.parameters"></a>

#### parameters *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](https://docs.python.org/3/library/typing.html#typing.Any)]*

<a id="horai.domain.records.Profile.energy"></a>

#### energy *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[int](https://docs.python.org/3/builtins/functions.html#int), [int](https://docs.python.org/3/builtins/functions.html#int)], ...]]*

<a id="horai.domain.records.Profile.recurrences"></a>

#### recurrences *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]*

<a id="horai.domain.records.Profile.from_data"></a>

#### *classmethod* from_data(data)

Build a profile from a validated settings/profile.yml.

<a id="horai.domain.records.Profile.daily_marks"></a>

#### *property* daily_marks *: [int](https://docs.python.org/3/builtins/functions.html#int)*

Maximum number of tasks marked for one day.

<a id="horai.domain.records.Profile.allocation_tolerance"></a>

#### *property* allocation_tolerance *: [float](https://docs.python.org/3/builtins/functions.html#float)*

Admitted difference between the hours of a stream and its exact share, as a fraction.

<a id="horai.domain.records.Request"></a>

### *class* horai.domain.records.Request(party, expects, sent=None, follow_up=None, fallback=None, received=None, review_test=None, accepted=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An exchange with a party that a task opens: sent, awaited, received, then processed.

A request with a review_test delegates work: its output is checked against that test, and the
review is complete once accepted bears a date.

<a id="horai.domain.records.Request.party"></a>

#### party *: [PartyRef](#horai.domain.records.PartyRef)*

<a id="horai.domain.records.Request.expects"></a>

#### expects *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Request.sent"></a>

#### sent *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Request.follow_up"></a>

#### follow_up *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Request.fallback"></a>

#### fallback *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Request.received"></a>

#### received *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Request.review_test"></a>

#### review_test *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Request.accepted"></a>

#### accepted *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Request.from_data"></a>

#### *classmethod* from_data(data)

Build a request from a validated field request, or return None.

<a id="horai.domain.records.Task"></a>

### *class* horai.domain.records.Task(id, action, parent, stream=None, committed_week=None, origin='chosen', budget=None, completed=None, held_since=None, depends_on=(), scheduled=None, request=None, risk=None, importance=None, steps=(), request_kind=None, prepares=None, non_negotiable=None, recurs=None, details=None, complexity=None, created=None, started=None, cancelled=None, consumed_by=(), produces='result', answer=None, options=(), chosen=None, rationale=None, record=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A task, held in the store of its parent, among the loose tasks, or in the holding file.

The attribute parent is the identifier of the milestone or the question that holds the task,
or None. A loose task has no parent and names its stream; a task of the holding file has
neither. A loose task that recurs names its rule in recurs, holds in completed the date of
its last completion, and reopens once its rule counts enough periods begun since then. The
attribute risk holds the level of risk and its reason; depends_on holds the identifiers of
the milestones, questions or tasks that must be done first.

The attribute produces is result for a task that produces a part of its result, answer
for a task that answers a question, whose action then holds the question, and decision
for a task that chooses among options. The answer, the chosen option, the rationale
and the link record to the note that holds them are all optional.

<a id="horai.domain.records.Task.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Task.action"></a>

#### action *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Task.parent"></a>

#### parent *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)*

<a id="horai.domain.records.Task.stream"></a>

#### stream *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.committed_week"></a>

#### committed_week *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.origin"></a>

#### origin *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= 'chosen'*

<a id="horai.domain.records.Task.budget"></a>

#### budget *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.completed"></a>

#### completed *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.held_since"></a>

#### held_since *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.depends_on"></a>

#### depends_on *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Task.scheduled"></a>

#### scheduled *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.request"></a>

#### request *: [Request](#horai.domain.records.Request) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.risk"></a>

#### risk *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)] | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.importance"></a>

#### importance *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.steps"></a>

#### steps *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [bool](https://docs.python.org/3/builtins/functions.html#bool)], ...]* *= ()*

<a id="horai.domain.records.Task.request_kind"></a>

#### request_kind *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.prepares"></a>

#### prepares *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.non_negotiable"></a>

#### non_negotiable *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.recurs"></a>

#### recurs *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.details"></a>

#### details *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.complexity"></a>

#### complexity *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.created"></a>

#### created *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.started"></a>

#### started *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.cancelled"></a>

#### cancelled *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[date](https://docs.python.org/3/library/datetime.html#datetime.date), [str](https://docs.python.org/3/builtins/stdtypes.html#str)] | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.consumed_by"></a>

#### consumed_by *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Task.produces"></a>

#### produces *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= 'result'*

<a id="horai.domain.records.Task.answer"></a>

#### answer *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.options"></a>

#### options *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Task.chosen"></a>

#### chosen *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.rationale"></a>

#### rationale *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.record"></a>

#### record *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Task.from_data"></a>

#### *classmethod* from_data(data, parent)

Build a task from one validated entry of a mapping of tasks, its key in id.

<a id="horai.domain.records.Task.is_open"></a>

#### *property* is_open *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

Whether the task is neither cancelled nor completed for good; a recurring task is
completed for good only by its cancellation.

<a id="horai.domain.records.Task.is_waiting"></a>

#### *property* is_waiting *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

its request is sent and its response not received.

* **Type:**
  Whether the task waits for a party

<a id="horai.domain.records.Task.hands_off"></a>

#### *property* hands_off *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

its request
is not sent yet.

* **Type:**
  Whether completing the next act of the task starts the delay of a party

<a id="horai.domain.records.Task.risk_order"></a>

#### *property* risk_order *: [int](https://docs.python.org/3/builtins/functions.html#int)*

high, medium, unstated, low.

* **Type:**
  The position of the risk of the task in the selection

<a id="horai.domain.records.Item"></a>

### *class* horai.domain.records.Item(id, kind, title, stream, tasks=(), deliverable=None, stage=None, status='open', predictability=None, budget=None, cycle=None, rank=None, origin='chosen', non_negotiable=None, depends_on=(), estimate=None, deadline=None, success_criteria=(), consumed_by=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A parent of level 3: a milestone or a question.

The selection rule counts a question as a milestone, so one class holds the two kinds. The
attribute title holds the objective of a milestone, or the question of a question. A
milestone without a deliverable serves its stream directly. A milestone that holds a stage of
its deliverable names it in stage.

<a id="horai.domain.records.Item.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Item.kind"></a>

#### kind *: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal)['milestone', 'question']*

<a id="horai.domain.records.Item.title"></a>

#### title *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Item.stream"></a>

#### stream *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Item.tasks"></a>

#### tasks *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Task](#horai.domain.records.Task), ...]* *= ()*

<a id="horai.domain.records.Item.deliverable"></a>

#### deliverable *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Item.stage"></a>

#### stage *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Item.status"></a>

#### status *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= 'open'*

<a id="horai.domain.records.Item.predictability"></a>

#### predictability *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Item.budget"></a>

#### budget *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Item.cycle"></a>

#### cycle *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Item.rank"></a>

#### rank *: [int](https://docs.python.org/3/builtins/functions.html#int) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Item.origin"></a>

#### origin *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= 'chosen'*

<a id="horai.domain.records.Item.non_negotiable"></a>

#### non_negotiable *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Item.depends_on"></a>

#### depends_on *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Item.estimate"></a>

#### estimate *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta), [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta), [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)] | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Item.deadline"></a>

#### deadline *: [Deadline](#horai.domain.records.Deadline) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Item.success_criteria"></a>

#### success_criteria *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Item.consumed_by"></a>

#### consumed_by *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Item.from_data"></a>

#### *classmethod* from_data(kind, data)

Build an item from a validated entry of a store of actions, its key in id.

<a id="horai.domain.records.Item.planned_budget"></a>

#### *property* planned_budget *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta) | [None](https://docs.python.org/3/builtins/constants.html#None)*

Return the authored budget, or else the PERT value of the three durations, or None.

<a id="horai.domain.records.Item.is_open"></a>

#### *property* is_open *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

Whether the item is still open.

<a id="horai.domain.records.Deadline"></a>

### *class* horai.domain.records.Deadline(date, strictness, party=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A date that a party relies on, with its strictness and, optionally, the party.

<a id="horai.domain.records.Deadline.date"></a>

#### date *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

<a id="horai.domain.records.Deadline.strictness"></a>

#### strictness *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Deadline.party"></a>

#### party *: [PartyRef](#horai.domain.records.PartyRef) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Deadline.from_data"></a>

#### *classmethod* from_data(data)

Build a deadline from a validated field deadline, or return None.

<a id="horai.domain.records.Party"></a>

### *class* horai.domain.records.Party(id, name, relations=(), class_of_service=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A party declared in the file of the parties, with its relations to the agent.

<a id="horai.domain.records.Party.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Party.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Party.relations"></a>

#### relations *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Party.class_of_service"></a>

#### class_of_service *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]*

<a id="horai.domain.records.Party.from_data"></a>

#### *classmethod* from_data(data)

Build a party from one validated entry of the file of the parties.

<a id="horai.domain.records.Purpose"></a>

### *class* horai.domain.records.Purpose(id, title, description=None, deadline=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A purpose, spanning the strategic horizon.

<a id="horai.domain.records.Purpose.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Purpose.title"></a>

#### title *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Purpose.description"></a>

#### description *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Purpose.deadline"></a>

#### deadline *: [Deadline](#horai.domain.records.Deadline) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Deliverable"></a>

### *class* horai.domain.records.Deliverable(id, title, purpose, type, status, phase=None, stages=None, accountable_to=None, deadline=None, derived_from=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A result handed to the world or to a party, of one type declared by the profile.

The attributes phase and stages hold what the file states; the type supplies them when the
file states none, through Plan.phase_of and Plan.stages_of.

<a id="horai.domain.records.Deliverable.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Deliverable.title"></a>

#### title *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Deliverable.purpose"></a>

#### purpose *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Deliverable.type"></a>

#### type *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Deliverable.status"></a>

#### status *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Deliverable.phase"></a>

#### phase *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Deliverable.stages"></a>

#### stages *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Stage](#horai.domain.records.Stage), ...] | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Deliverable.accountable_to"></a>

#### accountable_to *: [PartyRef](#horai.domain.records.PartyRef) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Deliverable.deadline"></a>

#### deadline *: [Deadline](#horai.domain.records.Deadline) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Deliverable.derived_from"></a>

#### derived_from *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Block"></a>

### *class* horai.domain.records.Block(start, length, stream)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A block of one day: one stream for one contiguous span.

<a id="horai.domain.records.Block.start"></a>

#### start *: [time](https://docs.python.org/3/library/datetime.html#datetime.time)*

<a id="horai.domain.records.Block.length"></a>

#### length *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

<a id="horai.domain.records.Block.stream"></a>

#### stream *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Block.from_data"></a>

#### *classmethod* from_data(data)

Build a block from a validated entry of a day.

<a id="horai.domain.records.Appointment"></a>

### *class* horai.domain.records.Appointment(id, start, length, stream, party, title=None, places=None, first=None, every_weeks=1, in_month=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A block of one day fixed by a party: recurring in the typical week, or on one date.

A recurring appointment is held on its weekday from its first date first, when stated, every
every_weeks weeks counted from that date, or only at the in_month occurrences of its
weekday in each month, 1 for the first and -1 for the last.

<a id="horai.domain.records.Appointment.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Appointment.start"></a>

#### start *: [time](https://docs.python.org/3/library/datetime.html#datetime.time)*

<a id="horai.domain.records.Appointment.length"></a>

#### length *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

<a id="horai.domain.records.Appointment.stream"></a>

#### stream *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Appointment.party"></a>

#### party *: [PartyRef](#horai.domain.records.PartyRef)*

<a id="horai.domain.records.Appointment.title"></a>

#### title *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Appointment.places"></a>

#### places *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Appointment.first"></a>

#### first *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Appointment.every_weeks"></a>

#### every_weeks *: [int](https://docs.python.org/3/builtins/functions.html#int)* *= 1*

<a id="horai.domain.records.Appointment.in_month"></a>

#### in_month *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[int](https://docs.python.org/3/builtins/functions.html#int), ...]* *= ()*

<a id="horai.domain.records.Appointment.occurs_on"></a>

#### occurs_on(day)

Whether the recurring appointment is held on day, a date of its weekday.

<a id="horai.domain.records.Appointment.weekly_share"></a>

#### *property* weekly_share *: [float](https://docs.python.org/3/builtins/functions.html#float)*

The mean number of occurrences in a week.

<a id="horai.domain.records.Appointment.from_data"></a>

#### *classmethod* from_data(data)

Build an appointment from a validated entry of a day.

<a id="horai.domain.records.Unplaced"></a>

### *class* horai.domain.records.Unplaced(id, length, stream, party, title=None, times=1, every_weeks=1, first=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An appointment without a fixed slot, which the calendar of dates places times per period.

The period is every_weeks weeks, counted from first when it exceeds one week, or a calendar
month when every_weeks is None. A period of one week is the current week.

<a id="horai.domain.records.Unplaced.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Unplaced.length"></a>

#### length *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

<a id="horai.domain.records.Unplaced.stream"></a>

#### stream *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Unplaced.party"></a>

#### party *: [PartyRef](#horai.domain.records.PartyRef)*

<a id="horai.domain.records.Unplaced.title"></a>

#### title *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Unplaced.times"></a>

#### times *: [int](https://docs.python.org/3/builtins/functions.html#int)* *= 1*

<a id="horai.domain.records.Unplaced.every_weeks"></a>

#### every_weeks *: [int](https://docs.python.org/3/builtins/functions.html#int) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= 1*

<a id="horai.domain.records.Unplaced.first"></a>

#### first *: [date](https://docs.python.org/3/library/datetime.html#datetime.date) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Unplaced.period_of"></a>

#### period_of(day)

Return the first and the last date of the period that holds day, or None for a
period of one week, which is the current week.

<a id="horai.domain.records.Unplaced.weekly_share"></a>

#### *property* weekly_share *: [float](https://docs.python.org/3/builtins/functions.html#float)*

The mean number of occurrences in a week.

<a id="horai.domain.records.Unplaced.from_data"></a>

#### *classmethod* from_data(data)

Build an unplaced appointment from a validated entry of the typical week.

<a id="horai.domain.records.TypicalDay"></a>

### *class* horai.domain.records.TypicalDay(spans, appointed=(), blocks=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One weekday of the typical week: its available spans, and what they hold.

<a id="horai.domain.records.TypicalDay.spans"></a>

#### spans *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[int](https://docs.python.org/3/builtins/functions.html#int), [int](https://docs.python.org/3/builtins/functions.html#int)], ...]*

<a id="horai.domain.records.TypicalDay.appointed"></a>

#### appointed *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Appointment](#horai.domain.records.Appointment), ...]* *= ()*

<a id="horai.domain.records.TypicalDay.blocks"></a>

#### blocks *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Block](#horai.domain.records.Block), ...]* *= ()*

<a id="horai.domain.records.TypicalDay.from_data"></a>

#### *classmethod* from_data(data)

Build a typical day from a validated entry of the field days.

<a id="horai.domain.records.TypicalDay.available"></a>

#### *property* available *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

The total length of the available spans of the day.

<a id="horai.domain.records.TypicalWeek"></a>

### *class* horai.domain.records.TypicalWeek(predictable, poor_week, days=<factory>, weekly_hours=None, unplaced=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The time of the agent in a typical week, and its placement among the streams.

The attribute days is empty when the agent states only the weekly hours.

<a id="horai.domain.records.TypicalWeek.predictable"></a>

#### predictable *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

<a id="horai.domain.records.TypicalWeek.poor_week"></a>

#### poor_week *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

<a id="horai.domain.records.TypicalWeek.days"></a>

#### days *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [TypicalDay](#horai.domain.records.TypicalDay)]*

<a id="horai.domain.records.TypicalWeek.weekly_hours"></a>

#### weekly_hours *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.TypicalWeek.unplaced"></a>

#### unplaced *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Unplaced](#horai.domain.records.Unplaced), ...]* *= ()*

<a id="horai.domain.records.TypicalWeek.from_data"></a>

#### *classmethod* from_data(data)

Build the typical week from a validated settings/typical-week.yml.

<a id="horai.domain.records.TypicalWeek.capacity"></a>

#### *property* capacity *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta)*

the stated hours, or the sum of the spans.

* **Type:**
  The working time of a typical week

<a id="horai.domain.records.TypicalWeek.minimum_span"></a>

#### *property* minimum_span *: [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta) | [None](https://docs.python.org/3/builtins/constants.html#None)*

The shortest available span of the week, or None when no span is stated.

<a id="horai.domain.records.Cycle"></a>

### *class* horai.domain.records.Cycle(id, start, end, cool_down=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A cycle of the plan, ending with its cool-down.

<a id="horai.domain.records.Cycle.id"></a>

#### id *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.Cycle.start"></a>

#### start *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

<a id="horai.domain.records.Cycle.end"></a>

#### end *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

<a id="horai.domain.records.Cycle.cool_down"></a>

#### cool_down *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[date](https://docs.python.org/3/library/datetime.html#datetime.date), [date](https://docs.python.org/3/library/datetime.html#datetime.date)] | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Cycle.contains"></a>

#### contains(day)

Whether a day falls within the cycle.

<a id="horai.domain.records.DayChange"></a>

### *class* horai.domain.records.DayChange(blocks=None, added_blocks=(), removed_blocks=(), appointments=(), cancelled=(), moved=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The departures of one date from the typical week.

The blocks replace those of the typical day when they are stated; a value None keeps those of
the typical day. The removed blocks, named by their start, and the
added blocks then apply to the blocks of the date.

<a id="horai.domain.records.DayChange.blocks"></a>

#### blocks *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Block](#horai.domain.records.Block), ...] | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.DayChange.added_blocks"></a>

#### added_blocks *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Block](#horai.domain.records.Block), ...]* *= ()*

<a id="horai.domain.records.DayChange.removed_blocks"></a>

#### removed_blocks *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[time](https://docs.python.org/3/library/datetime.html#datetime.time), ...]* *= ()*

<a id="horai.domain.records.DayChange.appointments"></a>

#### appointments *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Appointment](#horai.domain.records.Appointment), ...]* *= ()*

<a id="horai.domain.records.DayChange.cancelled"></a>

#### cancelled *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.DayChange.moved"></a>

#### moved *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[time](https://docs.python.org/3/library/datetime.html#datetime.time), [timedelta](https://docs.python.org/3/library/datetime.html#datetime.timedelta) | [None](https://docs.python.org/3/builtins/constants.html#None)]]*

<a id="horai.domain.records.DayChange.from_data"></a>

#### *classmethod* from_data(data)

Build the departures of one date from a validated entry of the field days.

<a id="horai.domain.records.Absence"></a>

### *class* horai.domain.records.Absence(start, end, reason=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A range of whole dates on which the agent is unavailable, with its reason.

<a id="horai.domain.records.Absence.start"></a>

#### start *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

<a id="horai.domain.records.Absence.end"></a>

#### end *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

<a id="horai.domain.records.Absence.reason"></a>

#### reason *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Absence.from_data"></a>

#### *classmethod* from_data(data)

Build an absence from a validated entry of the field unavailable: to defaults to
from, for an absence of one date.

<a id="horai.domain.records.Absence.contains"></a>

#### contains(day)

Whether the absence covers day.

<a id="horai.domain.records.ClockEntry"></a>

### *class* horai.domain.records.ClockEntry(at, event, task=None, recalled=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A mark of the start or the stop of work, written by the tool or recalled by the agent.

<a id="horai.domain.records.ClockEntry.at"></a>

#### at *: [datetime](https://docs.python.org/3/library/datetime.html#datetime.datetime)*

<a id="horai.domain.records.ClockEntry.event"></a>

#### event *: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal)['start', 'stop']*

<a id="horai.domain.records.ClockEntry.task"></a>

#### task *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.ClockEntry.recalled"></a>

#### recalled *: [bool](https://docs.python.org/3/builtins/functions.html#bool)* *= False*

<a id="horai.domain.records.ClockEntry.from_data"></a>

#### *classmethod* from_data(data)

Build a clock entry from a validated entry of a clock log.

<a id="horai.domain.records.DecisionEntry"></a>

### *class* horai.domain.records.DecisionEntry(date, milestone, checkpoint_decision, rationale=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The decision taken at a checkpoint or at the completion of an item.

<a id="horai.domain.records.DecisionEntry.date"></a>

#### date *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

<a id="horai.domain.records.DecisionEntry.milestone"></a>

#### milestone *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.DecisionEntry.checkpoint_decision"></a>

#### checkpoint_decision *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.DecisionEntry.rationale"></a>

#### rationale *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.DeviationEntry"></a>

### *class* horai.domain.records.DeviationEntry(date, policy, deviation, cycle=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A deviation from a policy, recorded at a weekly review.

<a id="horai.domain.records.DeviationEntry.date"></a>

#### date *: [date](https://docs.python.org/3/library/datetime.html#datetime.date)*

<a id="horai.domain.records.DeviationEntry.policy"></a>

#### policy *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.DeviationEntry.deviation"></a>

#### deviation *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="horai.domain.records.DeviationEntry.cycle"></a>

#### cycle *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.DayPlan"></a>

### *class* horai.domain.records.DayPlan(marked, main=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

The plan of one day, written by the daily planning: the marked tasks and the main task.

<a id="horai.domain.records.DayPlan.marked"></a>

#### marked *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

<a id="horai.domain.records.DayPlan.main"></a>

#### main *: [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.DayPlan.from_data"></a>

#### *classmethod* from_data(data)

Build the plan of a day from a validated entry of a log of days.

<a id="horai.domain.records.Plan"></a>

### *class* horai.domain.records.Plan(profile=None, typical_week=None, parties=<factory>, purposes=<factory>, deliverables=<factory>, items=<factory>, loose=(), holding=(), archive=(), inbox=(), ideas=(), cycles=<factory>, dates=<factory>, absences=(), reviews=(), days=<factory>, clock=(), decisions=(), deviations=(), sources=<factory>, excluded=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

All the records of one plan, indexed by identifier.

<a id="horai.domain.records.Plan.profile"></a>

#### profile *: [Profile](#horai.domain.records.Profile) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Plan.typical_week"></a>

#### typical_week *: [TypicalWeek](#horai.domain.records.TypicalWeek) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

<a id="horai.domain.records.Plan.parties"></a>

#### parties *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Party](#horai.domain.records.Party)]*

<a id="horai.domain.records.Plan.purposes"></a>

#### purposes *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Purpose](#horai.domain.records.Purpose)]*

<a id="horai.domain.records.Plan.deliverables"></a>

#### deliverables *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Deliverable](#horai.domain.records.Deliverable)]*

<a id="horai.domain.records.Plan.items"></a>

#### items *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Item](#horai.domain.records.Item)]*

<a id="horai.domain.records.Plan.loose"></a>

#### loose *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Task](#horai.domain.records.Task), ...]* *= ()*

<a id="horai.domain.records.Plan.holding"></a>

#### holding *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Task](#horai.domain.records.Task), ...]* *= ()*

<a id="horai.domain.records.Plan.archive"></a>

#### archive *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Task](#horai.domain.records.Task), ...]* *= ()*

<a id="horai.domain.records.Plan.inbox"></a>

#### inbox *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Plan.ideas"></a>

#### ideas *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="horai.domain.records.Plan.cycles"></a>

#### cycles *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Cycle](#horai.domain.records.Cycle)]*

<a id="horai.domain.records.Plan.dates"></a>

#### dates *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[date](https://docs.python.org/3/library/datetime.html#datetime.date), [DayChange](#horai.domain.records.DayChange)]*

The departures of single dates from the typical week.

<a id="horai.domain.records.Plan.absences"></a>

#### absences *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Absence](#horai.domain.records.Absence), ...]* *= ()*

The ranges of dates on which the agent is unavailable.

<a id="horai.domain.records.Plan.reviews"></a>

#### reviews *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[date](https://docs.python.org/3/library/datetime.html#datetime.date), ...]* *= ()*

The dates of the weekly reviews held, in order; each starts a week of commitment.

<a id="horai.domain.records.Plan.days"></a>

#### days *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[date](https://docs.python.org/3/library/datetime.html#datetime.date), [DayPlan](#horai.domain.records.DayPlan)]*

The plans of the days, written by the daily planning.

<a id="horai.domain.records.Plan.clock"></a>

#### clock *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[ClockEntry](#horai.domain.records.ClockEntry), ...]* *= ()*

<a id="horai.domain.records.Plan.decisions"></a>

#### decisions *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[DecisionEntry](#horai.domain.records.DecisionEntry), ...]* *= ()*

<a id="horai.domain.records.Plan.deviations"></a>

#### deviations *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[DeviationEntry](#horai.domain.records.DeviationEntry), ...]* *= ()*

<a id="horai.domain.records.Plan.sources"></a>

#### sources *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]*

For each identifier of a record or of a task, the path of its file, relative to the plan.

<a id="horai.domain.records.Plan.excluded"></a>

#### excluded *: [set](https://docs.python.org/3/builtins/stdtypes.html#set)[[str](https://docs.python.org/3/builtins/stdtypes.html#str)]*

Identifiers of the records whose file failed its validation. A computation that needs one of
them is reported as undefined instead of being computed on a partial plan.

<a id="horai.domain.records.Plan.tasks"></a>

#### tasks()

Return every task of a milestone or a question with its item, then every loose task.

<a id="horai.domain.records.Plan.find_task"></a>

#### find_task(identifier)

Return the task of this identifier with its item, None for a loose task, or None.

<a id="horai.domain.records.Plan.stream_of"></a>

#### *static* stream_of(item, task)

Return the stream of a task: that of its item, or its own for a loose task.

<a id="horai.domain.records.Plan.phase_of"></a>

#### phase_of(deliverable)

Return the phase of a deliverable: its own, or else the starting phase of its type.

<a id="horai.domain.records.Plan.stages_of"></a>

#### stages_of(deliverable)

Return the stages of a deliverable: its own, or else those of its type.

<a id="horai.domain.records.Plan.stage_defaults"></a>

#### stage_defaults(deliverable, stage)

Return the predictability and the prior margin of a stage: its own, else its type’s.

<a id="module-horai.domain.time"></a>

<a id="time"></a>

## Time

Conversion of the ISO 8601 notations used by the records of a plan.

The records hold dates, hours of the day, timestamps and durations as strings, which their schemas
validate. This module converts them, once, into the types of the standard library.

<a id="horai.domain.time.parse_duration"></a>

### horai.domain.time.parse_duration(text)

Convert an ISO 8601 duration in days, hours and minutes.

* **Parameters:**
  **text** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str)) – A duration such as `PT4H`, `PT1H30M` or `P1D`.
* **Returns:**
  The duration.
* **Return type:**
  timedelta
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If the text is not a duration of the admitted form.

### Examples

```pycon
>>> parse_duration("PT1H30M")
datetime.timedelta(seconds=5400)
```

<a id="horai.domain.time.format_duration"></a>

### horai.domain.time.format_duration(value)

Write a duration in the notation that parse_duration reads, rounded to the minute.

### Examples

```pycon
>>> format_duration(timedelta(hours=1, minutes=45))
'PT1H45M'
>>> format_duration(timedelta(0))
'PT0M'
```

<a id="horai.domain.time.parse_date"></a>

### horai.domain.time.parse_date(text)

Convert an ISO 8601 date such as `2026-11-13`.

<a id="horai.domain.time.parse_time"></a>

### horai.domain.time.parse_time(text)

Convert an hour of the day such as `09:30`.

<a id="horai.domain.time.parse_timestamp"></a>

### horai.domain.time.parse_timestamp(text)

Convert an ISO 8601 timestamp, which must carry the offset of its time zone.

* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If the timestamp has no offset.

### Examples

```pycon
>>> parse_timestamp("2026-11-13T09:02+01:00").utcoffset()
datetime.timedelta(seconds=3600)
```

<a id="horai.domain.time.pert"></a>

### horai.domain.time.pert(optimistic, probable, pessimistic)

Compute the PERT value of three durations, (optimistic + 4 probable + pessimistic) / 6.

### Examples

```pycon
>>> pert(timedelta(hours=4), timedelta(hours=5), timedelta(hours=12))
datetime.timedelta(seconds=21600)
```

<a id="horai.domain.time.parse_span"></a>

### horai.domain.time.parse_span(text)

Convert an interval of one day, such as `08:30-12:30`, into its bounds in minutes.

The end may be `24:00`, the end of the day. An interval that ends before it starts is
returned as written, and the check of the calendar reports it.

### Examples

```pycon
>>> parse_span("08:30-12:30")
(510, 750)
>>> parse_span("20:00-24:00")
(1200, 1440)
```

<a id="horai.domain.time.minute_of_day"></a>

### horai.domain.time.minute_of_day(moment)

Return the minutes after midnight of an hour of the day.

### Examples

```pycon
>>> minute_of_day(time(9, 30))
570
```
