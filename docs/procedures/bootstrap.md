---
tags:
  - procedure
index: "[Procedures](docs/procedures/_index.md)"
aliases:
  - Bootstrap
  - Installing the method
---
# Bootstrap

> [!QUESTION] Goal: how is the method installed on an existing inventory of tasks, without the installation becoming tooling work of its own?

The installation is a work package of the overhead, and receives the appetite `bootstrap_appetite`. Its output is the settings of the new plan. The bootstrap installs the [minimal core](../kernel/foundations/core-and-options.md#^core), and the options turned on at step 2. The steps keep the settings, in the folder `settings/`, apart from the plan records, and the domain profile apart from the agent settings, as the decision on [settings, profiles and records](../adr/settings-and-profiles.md) states.

1. **Membership.** Check the situation against the [conditions of the class](../kernel/foundations/problem-class.md#^conditions). If discretion is below `discretion_min`, install the degraded mode.
2. **Domain profile.** Take the [domain profile](../specification/domain-profile-record.md) of the domain from the [profiles](../profiles/_index.md), or the default domain profile that `horai` ships. Declare in `settings/domain-profile.yml` only the further activities, each with its `direction`, the further types of output and types of deliverable, the further kinds of party in `party_kinds`, and the overrides of declared ones.
3. **Agent settings.** Fill the [agent settings](../specification/agent-settings-record.md), in `settings/agent-settings.yml`:
   - the roles of the agent, under `roles`, each with its `description` and the party that evaluates it in `evaluated_by`;
   - the [aims](../kernel/objects/role-and-aim.md), in one list under `aims`, each on a deliverable type or on a type of asset, with its `type`, its `roles`, its optional thresholds and its optional `commitment_criteria`;
   - the [buckets](../kernel/objects/bucket.md) of the outer side, each on the deliverables of one role or on types of asset, and each with its optional cap `active_max`. Their shares cover every category of that side that holds a target output, with a positive amount on a bucket that holds the deliverables or the assets of each aim;
   - the buckets of the inner side, each on a direction, optionally `within` a bucket of the outer side;
   - the reserve of the overhead, `PT1H25M` per week by default, and, where reactive work is on, the reserve that serves requests;
   - the reserve for repairs, whose amount is a prior until the log records the load of the repairs;
   - the scale of worth in `worth`, and the hours of high energy in `energy`;
   - the overrides of the policies in `parameters`, each with its reason;
   - the options in `enabled_mechanisms`: turn on only the options whose modulator is clearly present.
4. **Typical week.** Fill the [typical week](../specification/typical-week-record.md):
   - the spans available on each weekday;
   - the recurring appointments fixed by others, and the appointments held without a fixed slot;
   - the predictability of a week, and the working time of a poor week.
5. **Deliverables, assets and endeavors.** List the deliverables, each naming its aim in `aim`. State `completes: false` on each deliverable type whose deliverables never complete, such as the platform of a team, and override it on a deliverable whose type holds both kinds. Declare as an asset, in `plan/assets/<id>.yml` with its aim, each output kept for the future work of the agent. Declare the indicators of each [standing output](../kernel/objects/output.md#^standing), a standing deliverable or an asset, in `indicators`, each with its `description`. Give each indicator of its standard its `bound`, its `level` and, for an indicator read over a period, its `per`. An indicator of the standard may also state an [alert](../kernel/objects/role-and-aim.md#^alert). Record the observed values of the indicators of a standing output in the log of indicators, `log/indicators/<year>.yml`, in entries that name the output in `output`, and not in the record of the output. Declare each bounded effort on a standing output as an [endeavor record](../kernel/objects/output.md#^endeavor-record), `plan/endeavors/<id>.yml`, that names that output in `serves`. Commit the first [endeavors](../kernel/objects/milestone.md#^endeavor) by the [step of commitment](../kernel/processes/plannings.md#^endeavor-commitment) of the plannings: in each bucket of the outer side that states a cap, commit at most `active_max` endeavors, each by the event `committed`. Give each committed endeavor its [roadmap](../kernel/objects/milestone.md#^roadmap), from the template of its [type of endeavor](../kernel/objects/milestone.md#^endeavor-type) when the type gives one, and record in `reached_on` the date of each milestone already reached. Record each date relied on by a party as a [deadline](../kernel/objects/deadline.md#^deadline-placement) on the milestone or the task concerned, with the party. Declare in the file of the parties each [party](../kernel/objects/external-party.md#^party) that a record names, unless it is occasional, with its `kind` among the kinds of party of the domain profile. Declare each [member](../kernel/objects/member.md) in the [team file](../specification/team-record.md).
6. **Work packages.** For each active endeavor, state the [work packages](../kernel/objects/work-package.md) of its next milestone only. Each work package names its parent in `serves` and the milestone in `milestone`, and states its `output` and its `acceptance_criteria`, or a question to answer.
7. **Attachment.** Attach each existing task that is still current to a work package, or record it as a [loose task](../kernel/objects/work-hierarchy.md#^loose-tasks). A loose task names its parent by the [parent rule](../kernel/objects/work-hierarchy.md#^parent-rule). Keep each task in the store of actions of the folder whose files it touches, and give it its activity. Enter the other tasks in the inbox, for the first week planning to empty, and move ideas to the ideas file. Give each task that awaits a party its [request](../kernel/objects/external-party.md#^waiting), with the date `sent_on`, and open the [wait](../adr/wait-records.md) named by the request, with its expected return `expects` and the date of its `follow_up_on`. Record as a wait each awaited event requested by no task, with its `party`. Make each task that needs the response depend on the wait, by `depends_on: {on: <key of the wait>}`.
8. **Calendar.** Place in the typical week the fixed blocks first, among them each block that carries a floor of the outer side, then the request windows between the blocks, then the other blocks. Label each block, in its field `serves`, with one bucket of the outer side or with the overhead, or leave it general. Place the blocks of high complexity in the hours of high energy. Record each departure already known, such as an appointment of one date or an absence, in the [calendar of dates](../specification/calendar-record.md).
9. **First round.** Run a [round planning](round-planning.md), with the end of the round set on the next date of the party to whom the agent is accountable, or on the cadence of the agent.

> [!WARNING] Trial
> The first round is a trial of the installation. Any other option is turned on afterwards only when a decision of the round lacked it.
