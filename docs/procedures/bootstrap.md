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
2. **Domain profile.** Take the [domain profile](../specification/domain-profile-record.md) of the domain from the [profiles](../profiles/_index.md), or the default domain profile that `horai` ships. Declare in `settings/domain-profile.yml` only the further activities, types of output and types of deliverable, and the overrides of declared ones. Turn on only the options whose modulator is clearly present.
3. **Agent settings.** Fill the [agent settings](../specification/agent-settings-record.md), in `settings/agent-settings.yml`:
   - the roles of the agent;
   - the [aims](../kernel/objects/role-and-aim.md) of each role, with their optional targets and their optional `admission` criteria;
   - the [buckets](../kernel/objects/bucket.md), whose shares on the outer side cover every category of that side that holds a final output, with a positive amount on a bucket that holds the deliverable type of each aim;
   - the reserve of the overhead, `PT1H45M` per week by default, and, where reactive work is on, the reserve that serves requests;
   - the hours of high energy, whose place among the settings remains open.
4. **Typical week.** Fill the [typical week](../specification/typical-week-record.md):
   - the spans available on each weekday;
   - the recurring appointments fixed by others, and the appointments held without a fixed slot;
   - the predictability of a week, and the working time of a poor week.
5. **Deliverables and assets.** List the deliverables, each naming its role and its deliverable type, admit at most `active_deliverables_max`, and tag each with its [phase](../kernel/objects/phase.md). Declare as an asset each capability or process asset that a work package will name in `serves`. Record each date that a party relies on as a [deadline](../kernel/objects/deadline.md) on the level that it concerns. Declare in the file of the parties each [party](../kernel/objects/external-party.md#^party) that a record names, unless it is occasional. Declare each [member](../kernel/objects/member.md) in the [team file](../specification/team-record.md).
6. **Work packages.** For each active deliverable in validation or in delivery, state its [work packages](../kernel/objects/work-package.md), each with its `output` and its `acceptance_criteria`. For each one in exploration, state its explorations, each with its `question`.
7. **Attachment.** Attach each existing task that is still current to a work package, or record it as a [loose task](../kernel/objects/work-hierarchy.md#^loose-tasks). A loose task of an activity of the overhead names the overhead, and any other loose task names no parent. Keep each task in the store of actions of the folder whose files it touches, and give it its activity. Enter the other tasks in the inbox, for the first week planning to empty, and move ideas to the ideas file. Give each task that awaits a party its [request](../kernel/objects/external-party.md#^waiting), with the date `sent`, and open the [wait](../adr/wait-records.md) named by the request, with its expected return `expects` and the date of its `follow_up`. Record as a wait each awaited event requested by no task, with its `party`. Make each task that needs the response depend on the wait, by `depends_on: {on: <key of the wait>}`.
8. **Calendar.** Place in the typical week the fixed blocks first, among them each block that carries a floor of the outer side, then the request windows between the blocks, then the other blocks. Label each block, in its field `serves`, with one bucket of the outer side or with the overhead, or leave it general. Place the blocks of high complexity in the hours of high energy. Record each departure already known, such as an appointment of one date or an absence, in the [calendar of dates](../specification/calendar-record.md).
9. **First round.** Run a [round planning](round-planning.md), with the end of the round set on the next date of the party to whom the agent is accountable, or on the cadence of the agent.

> [!WARNING] Trial
> The first round is a trial of the installation. Any other option is turned on afterwards only when a decision of the round lacked it.
