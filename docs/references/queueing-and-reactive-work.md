---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Queueing and reactive work
  - Classes of service
  - Maker's schedule
  - Interrupts
  - Reserve for requests
---
# Queueing and reactive work

## Results of queueing theory

For a single server with arrivals at random at rate $\lambda$ and exponential service at rate $\mu$, the utilization is $\rho = \lambda/\mu$, and the mean wait before service is

$$W_q = \frac{\rho}{\mu\,(1 - \rho)}.$$

The wait is unbounded as $\rho \to 1$. Kingman's approximation extends the result to general distributions: the wait keeps the factor $\rho/(1-\rho)$, multiplied by a term that grows with the variability of the arrivals and of the service [kingman1961].

## Service in windows

A server that attends a queue only at set times is a *polling* or *vacation* system. Its waiting time is dominated by the interval between two visits, and the load accumulated over an interval must be cleared in one visit. The relevant quantity is then the distribution of the load per visit, not the utilization alone [takagi1986].

## Practices

- **Classes of service.** Kanban distinguishes classes of items by the profile of their cost of delay, such as expedite, fixed date, standard and intangible, and serves each under its own policy [anderson2010]. Kanban University defines a class of service as "a specific level of service … established through a defined set of policies" [kanban-glossary].
- **Maker's schedule.** Graham opposes the schedule of a manager, cut in hours, to that of a maker, who needs half-days without interruption, and observes that one meeting can destroy a half-day of the second kind. Graham places his office hours at the end of the day, so that they compress the day without interrupting it [graham2009].
- **Interrupts apart from project work.** The book *Site Reliability Engineering* (SRE) of Google separates the handling of interrupts from project work. Each person should know, at the start of each day, whether the day holds project work or interrupts. The handling of tickets should be a full-time role [sre2016].
- **Reactive blocks.** Newport blocks the periods of open-ended reactivity like any other obligation, and gives each such block a fallback task for the time left unfilled by requests [newport-blocking].
- **Reserves of a budget.** In the Project Management Body of Knowledge (PMBOK), as one textbook presents it, a contingency reserve covers the risks identified by the team, the "known-unknowns". The contingency reserve is included in the cost baseline and allocated to each affected activity or work package. A management reserve covers the "unknown-unknowns", and applies to the whole budget, with no allocation to an activity [oguz-budget].

## Bearing on `horai`

- A person who serves requests only within request windows is a polling system. The [reserve](../kernel/processes/reactive-work.md#^reserve) is therefore sized on a quantile of the load per request window, and the condition $\rho < 1$ is kept only as the condition of stability.
- The [class of service](../adr/classes-of-service.md) of a task takes the four classes of Kanban, and is computed from the recorded fields of the task. A response mode, stated optionally per party, sets the speed of the agent's answer to a kind of request.
- The [request windows](../kernel/objects/horizon.md#^window) between blocks apply the maker's schedule to requests: arrivals are batched so that a block is not cut.
- The request windows apply the separation of the SRE book and the reactive blocks of Newport: the requests are served in spans of their own, and an unused request window returns to the plan, as the fallback task of Newport does.
- The reserve that serves requests matches neither reserve of the PMBOK exactly. Its load is identified and estimated from the logs, as for a contingency reserve. The reserve is held for the whole plan, as a management reserve is, since the category of a request is unknown when its time is set aside.
- The assumptions of the model are rough for one person: the service is not exponential, and the arrivals are not independent. The result is used for its direction, not for its values.

## Sources

- [kingman1961] ○ Kingman, "The single server queue in heavy traffic", *Mathematical Proceedings of the Cambridge Philosophical Society*, 57(4), 1961, pp. 902–904
- [anderson2010] ○ Anderson, *Kanban: Successful Evolutionary Change for Your Technology Business*, Blue Hole Press, 2010
- [graham2009] ○ Graham, "Maker's Schedule, Manager's Schedule", 2009
- [takagi1986] ○ Takagi, *Analysis of Polling Systems*, MIT Press, 1986
- [sre2016] Beyer, Jones, Petoff and Murphy (eds.), *Site Reliability Engineering*, O'Reilly, 2016, chapter 29, "Dealing with Interrupts", <https://sre.google/sre-book/dealing-with-interrupts/>
- [newport-blocking] Newport, "Deep Habits: The Importance of Planning Every Minute of Your Work Day", <https://calnewport.com/deep-habits-the-importance-of-planning-every-minute-of-your-work-day/>
- [oguz-budget] Oguz, *Project Management*, 2nd edition, section 9.4, "Establishing the Project Budget", <https://pressbooks.ulib.csuohio.edu/projectmanagement2ndedition/chapter/9-4-establishing-the-project-budget/>, which presents the reserves of the PMBOK
- [kanban-glossary] Kanban University, "Glossary", <https://kanban.university/glossary/>
