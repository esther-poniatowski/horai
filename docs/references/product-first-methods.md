---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Product-first methods
  - Paper written first
  - Walking skeleton
  - Backward design
  - Pretesting effect
---
# Product-first methods

Product-first methods fix an early, whole object for the final product before the preparatory work: either an incomplete state of that product, or a test of its final performance. Four such methods belong to research, software design, curriculum design and the psychology of learning.

## Methods

### Paper written first

The paper is written before the research, and not after it [peytonjones2016]. Writing first has three stated effects:

- writing forces the author to be clear and focused [peytonjones2016];
- writing makes explicit the points still not understood by the author [peytonjones2016];
- writing makes possible a dialogue with others, for a reality check, critique and collaboration [peytonjones2016].

Writing papers is "a primary mechanism for doing research (not just for reporting it)" [peytonjones2016]. The single idea of the paper need not be known exactly when writing starts, but it must be known when writing ends [peytonjones2016].

### Walking skeleton

A walking skeleton is "a thinly connected functioning architecture" [cockburn_bio]. As quoted from *Crystal Clear*, the skeleton is "a tiny implementation of the system that performs a small end-to-end function" [adzic2014]. The skeleton "need not use the final architecture, but it should link together the main architectural components" [adzic2014]. Then, the architecture and the functionality can evolve in parallel [adzic2014].

### Backward design

Backward design plans a unit of curriculum in three stages, in this order [mctighe2014]:

1. identify the desired results;
2. determine the assessment evidence that shows whether the students have achieved those results;
3. plan the learning experiences and instruction.

The three stages must align [mctighe2014]. The content stated in the first stage must be the content assessed in the second stage and taught in the third [mctighe2014]. The term "backward" has two senses [mctighe2014]. First, planning starts from the desired results. Second, the order reverses a frequent practice: curriculum planning that lists the activities first, with "little, if any, attention to assessment evidence" [mctighe2014].

> [!WARNING] Claims not checked
> The book *Crystal Clear* could not be read. Therefore, the definition of the walking skeleton is stated from a secondary quotation, and only that quotation fixes its order: the architecture and the functionality evolve after the skeleton. The book *Understanding by Design* was not read, and its stages are stated from the white paper of its authors.

### Testing before study

[Retrieval practice](learning-science.md) tests the learner after study. Testing before study raised posttest scores above those obtained with a longer reading time [richland2009]. In the test condition of five experiments, participants answered questions on the concepts of an essay before reading it [richland2009]. In the extended-study condition, participants received a longer time to read [richland2009]. The test condition scored higher on the posttest in every experiment [richland2009]. The effect held on the items missed on the pretest, the only items analyzed [richland2009]. All five experiments used one essay about vision [richland2009].

## Bearing on `horai`

- **Shared pattern.** Each method fixes an early, whole object before the preparatory work. In the paper written first and in backward design, that object also directs the preparatory work. The object takes one of two kinds:
  - a state of the product itself, such as the draft paper or the walking skeleton;
  - a test of the final performance, such as the assessment evidence of backward design or the pretest.
- **Early milestone.** The decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md) applies the shared pattern. The [roadmap](../kernel/objects/milestone.md#^roadmap) template of each type places an [early milestone on the product](../kernel/objects/milestone.md#^early-milestone) near its start. The criterion of that milestone is a state of the product or a test of its final performance. Examples are the argument plan of an article and a minimal version of a tool that runs end to end.
- **Bounded preparatory work.** The sources checked set no time box on the preparatory work. `horai` bounds the work that precedes the early milestone by its budget and by the checkpoint. That budget follows the predictability of the work, as any budget does, under the decision on [milestones and roadmaps](../adr/milestones-and-roadmaps.md). Exploratory preparatory work receives an [appetite](../kernel/objects/appetite.md#^appetite), taken from [Shape Up](shape-up.md). Routine preparatory work receives an estimate. When that estimate is consumed, the work reaches a checkpoint.
- **Transfer to one agent.** The transfer is doubtful at four points:
  - the walking skeleton links the main architectural components of a system, and the sources checked state no counterpart for a theory learned;
  - one effect of writing first, the dialogue with others, requires a reader other than the agent [peytonjones2016];
  - in backward design, the teacher sets the assessment evidence and the student supplies it, whereas one agent both sets and meets its own criteria;
  - the pretesting effect was measured on one essay, and the abstract reports no study that spans weeks, such as learning a theory.

## Sources

- [peytonjones2016] ✓ [Peyton Jones, "How to write a great research paper", slides of the talk, Microsoft Research](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/07/How-to-write-a-great-research-paper.pdf)
- [cockburn_bio] ✓ [Cockburn, biography, on the site of the author](https://alistaircockburn.com/Bio)
- [adzic2014] ✓ (secondary, quoting Cockburn, *Crystal Clear*, Addison-Wesley, 2004) [Adzic, "Forget the walking skeleton – put it on crutches", 2014](https://gojko.net/2014/06/09/forget-the-walking-skeleton-put-it-on-crutches/)
- [mctighe2014] ✓ [McTighe and Wiggins, "Improve curriculum, assessment, and instruction using the Understanding by Design framework", white paper, Association for Supervision and Curriculum Development (ASCD), 2014](https://jaymctighe.com/wp-content/uploads/2024/10/UbD-White-Paper.pdf)
- [richland2009] ✓ (abstract) [Richland, Kornell and Kao, "The pretesting effect: do unsuccessful retrieval attempts enhance learning?", *Journal of Experimental Psychology: Applied*, 15(3), 2009, pp. 243–257](https://doi.org/10.1037/a0016496)
