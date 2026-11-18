---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Risk and uncertainty
  - Risk matrix
  - Typology of uncertainty
---
# Risk and uncertainty

These methods rate the risk of a piece of work, and type the uncertainty that a research gap carries.

## Methods

**ISO 31000 and PMBOK risk matrices**: risk is usually rated as probability × impact [iso31000] [pmbok].

**Fischhoff's Typology of Uncertainty**: used in risk analysis and policy research, this model categorizes research gaps by the source of uncertainty: ==FIX: the attribution of this typology to Fischhoff is not verified; "deep uncertainty" is usually credited to other authors==

- epistemic uncertainty: lack of data or measurements
- aleatory uncertainty: inherent randomness in a system
- deep uncertainty: disagreement among experts on the underlying model itself.

## Bearing on `horai`

- A task of `horai` states its risk as a level with its reason, `high`, `medium` or `low`, as the decision on [keyed records, groups of fields and requests](../adr/keyed-records-groups-and-requests.md) records, and not as a product of probability and impact.
- No rule of `horai` reads the typology of uncertainty.

## Sources

- [iso31000] ○ International Organization for Standardization, *ISO 31000, Risk management – Guidelines*, 2018
- [pmbok] ○ Project Management Institute, *A Guide to the Project Management Body of Knowledge*
