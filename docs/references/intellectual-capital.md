---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Intellectual capital
  - Human capital
  - Structural capital
  - Relational capital
  - Customer capital
  - Social capital
---
# Intellectual capital

Intellectual capital divides the intangible resources of an organization into three kinds: human capital, structural capital and relational capital. Three frameworks published in 1997 name the three kinds differently [edvinsson1997] [stewart1998] [sveiby1997]. A later review reports a consensus on this "tripartite model" [petty2009]. Social capital is a resource held by one agent through a network [bourdieu1986].

## Three kinds

Intellectual capital is "organized knowledge that can be used to produce wealth" [stewart1998]. The three frameworks name its kinds as follows:

| Kind | Edvinsson and Malone, Skandia value scheme | Stewart | Sveiby, Intangible Assets Monitor |
| --- | --- | --- | --- |
| human capital | human capital [nilsson2004] | human capital [stewart1998] | employee competence [petty2009] |
| structural capital | organizational capital [fiedorczuk2016] | structural, or organizational, capital [stewart1998] | internal structure [nilsson2004] |
| relational capital | customer capital [fiedorczuk2016] | customer capital [stewart1998] | external structure [nilsson2004] |

- **Human capital** covers "the skills/competences, training and education, and experience and value characteristics of an organisation's workforce" [petty2009].
- **Structural capital** is "the knowledge embedded in organisational structures and processes" [petty2009]. Structural capital also "packages human capital and permits it to be used again and again to create value" [td1997]. The internal structure includes the management, the systems and the software of the organization [nilsson2004].
- **Relational capital** "comprises relationships with customers and suppliers, brand names, trademarks and reputation" [petty2009]. Customer capital is the value of the relationship of an organization with its target customers [td1997], and it "belongs to both the buyer and the seller, jointly and severally" [stewart1998].

The Skandia value scheme nests these kinds instead of setting them side by side. Intellectual capital consists of human capital and structural capital [nilsson2004]. Structural capital divides into customer capital and organizational capital, and organizational capital divides into innovation capital and process capital [fiedorczuk2016]. Thus, customer capital is a part of structural capital in this scheme alone.

The frameworks treat intellectual capital as a stock that varies. The Intangible Assets Monitor reports the "stock of intellectual capital" of a firm, to show how it "is enhanced or diminished over time" [petty2009].

> [!WARNING] Claims not checked
> The books of Edvinsson and Malone and of Sveiby could not be read, so their kinds are stated from secondary sources. The definitions of Stewart come from an excerpt and a review.

## Social capital

Social capital is "the aggregate of the actual or potential resources which are linked to possession of a durable network" of relationships "of mutual acquaintance and recognition" [bourdieu1986]. Social capital is possessed by an agent. Its volume "depends on the size of the network of connections he can effectively mobilize", and on the capital held by each of those connections [bourdieu1986].

The network lasts only while it is maintained. "The reproduction of social capital presupposes an unceasing effort of sociability, a continuous series of exchanges in which recognition is endlessly affirmed and reaffirmed" [bourdieu1986].

## Bearing on `horai`

- **Three pairs.** The kinds group the assets of `horai`, one of its [output classes](../kernel/objects/output.md#^output-class), with the examples of the decision on [outputs, capital and investments](../adr/outputs-capital-and-investments.md):
  - the competence of the agent and its knowledge of the field correspond to human capital;
  - the tools, the suite of the tools, the templates and the notes on the literature correspond to structural capital;
  - the network of contacts and the visibility of the agent correspond to relational capital.
- **Nature and kind.** The [nature](../kernel/objects/output.md#^nature) of an asset, `artifact` or `attainment`, coincides with one division of intellectual capital. The artifacts form structural capital, and the attainments form human and relational capital. `horai` draws no line between a human and a relational attainment, since no rule reads that distinction, as the decision on outputs, capital and investments states.
- **Holder.** In an organization, two observations separate human from structural capital by control. First, structural capital is "what is left when the employees go home at night" [skyrme2011]. Second, an employer has insufficient control over a team of skilled staff, under the accounting standard IAS 38 as reported in [cost and financial accounting](cost-and-financial-accounting.md). One agent of `horai` holds its competence and its structural assets alike, so control does not separate these two kinds. Social capital matches this agent more closely, since an agent possesses it.
- **Relational capital held jointly.** Relational capital remains apart from the other two kinds. Customer capital belongs jointly to both parties, and social capital depends on the capital of each connection. Therefore, the agent does not control its network alone. IAS 38 usually denies customer relationships the status of intangible asset on the same ground, under [goodwill and internally generated intangibles](cost-and-financial-accounting.md#^goodwill).
- **Stock and direction.** Capital read as a stock is diminished and replenished, as a fixed asset is depreciated and as social capital is reproduced only through continued exchanges. The [direction](../kernel/objects/activity.md#^direction) of a task on an asset matches these two movements. A task maintains when it retains the [standard](../kernel/objects/role-and-aim.md#^standard) of the asset or restores it, as *reconnecting* keeps a contact active. A task improves when it raises that standard. The frameworks and the direction compare different terms. The frameworks compare the stock across periods, whereas the direction compares an output with its declared standard.
- **Stock over time.** The Intangible Assets Monitor reports the stock to show how it changes over time. `horai` reads the level of an asset at a date from the values of its indicators. The agent records those values in the log of indicators. An aim on a type of asset may bound such an indicator by a threshold `{indicator, bound, level, per}`, as the decision on [aims, criteria and thresholds](../adr/aims-criteria-and-thresholds.md) states. The threshold is read on each asset of that type at the close of each period.

## Sources

- [stewart1998] ✓ (preface to the paperback edition, in the excerpt reproduced by LeadershipNow) [Stewart, *Intellectual Capital: The New Wealth of Organizations*, Doubleday, paperback edition, 1998, first published in 1997](https://leadershipnow.com/leadershop/8381-3excerpt.html)
- [td1997] ✓ (p. 57) [Review of Stewart, *Intellectual Capital*, *Training & Development*, September 1997](https://assets.td.org/m/2a09b10abb51d79/original/Books-September-1997.pdf)
- [petty2009] ✓ [Petty, Cuganesan, Finch and Ford, "Intellectual Capital and Valuation: Challenges in the Voluntary Disclosure of Value Drivers", *Journal of Finance and Accountancy*; the year 2009 is read from the file, and the volume was not confirmed](https://jo.aabri.com/manuscripts/09177.pdf)
- [nilsson2004] ✓ (pp. 415–416) [Nilsson and Ford, "Introducing intellectual potential", *Journal of Intellectual Capital*, 5(3), 2004, pp. 414–425](https://lup.lub.lu.se/search/files/10870796/2004_Nilsson_Ford_IIP.pdf)
- [fiedorczuk2016] ✓ (p. 20, citing Marr, Schiuma and Neely, 2004) [Fiedorczuk and Michalczuk, "Significance of Skandia achievements in the development of approaches to conceptualization and assessment models of national intellectual capital", *Optimum. Studia Ekonomiczne*, 5(83), 2016](https://repozytorium.uwb.edu.pl/jspui/bitstream/11320/5257/1/02_Fiedorczuk_Michalczuk.pdf)
- [skyrme2011] ✓ [David Skyrme Associates, "Intellectual Capital", KM Basics, updated 19 February 2011](https://skyrme.com/kmbasics/ic.htm)
- [bourdieu1986] ✓ [Bourdieu, "The Forms of Capital", translated by Nice, in Richardson (ed.), *Handbook of Theory and Research for the Sociology of Education*, Greenwood, 1986, pp. 241–258](https://www.marxists.org/reference/subject/philosophy/works/fr/bourdieu-forms-capital.htm)
- [edvinsson1997] ○ Edvinsson and Malone, *Intellectual Capital: Realizing Your Company's True Value by Finding Its Hidden Brainpower*, HarperBusiness, 1997
- [sveiby1997] ○ Sveiby, *The New Organizational Wealth: Managing and Measuring Knowledge-Based Assets*, Berrett-Koehler, 1997
