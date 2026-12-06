# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 4b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: ToT is quite different from structure-imposing frameworks, nice choice

## Task 2
- Awarded: 1b
- Commentary: nice comparison, I appreciate enlisting model comparison; visualisations are considered from Task 4

## Task 3
- Awarded: 1b
- Commentary: good option here, feels like some variation to F1 score; it punishes big deviations from expected results set size

## Task 4
- Awarded: 1b
- Commentary: nice analysis and reasonings; look up also violin plots - e.g. for inference times; missing here is assessment of significance of differences between reasonings (with statistical tests)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: nice that you organize the code into multiple files; I appreciate the configurable overlapping chunking of documents; good that you restrict iteration count; careful about SUPPORTED_SUFFIXES - what if a different corpus contained more file types?; nice that you use explicit HTML parsing rather than just cramming it into an LLM; UNTRUSTED_DATA_RULES is cool - both that you apply anti-prompt-injection defense, and that you define it once and then reuse; you use a whole bunch of interesting classifications - requirement category, priority basis, blacklist classification, review severity, review issue category -> this enables potentially delagating these classifications to small specialized classifiers, both relieving pressure on LLMs and forming stricter bounds for them -> this would be a nice challenge; appreciated extra features of the output document - preface about AI models, purpose and scope, glossary (it should have been shown here instead of vaguely referenced), verificantion hint (nice basis for making acceptance criteria later), traceability metrix, source coverage
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

# Week 05 Designing
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: I can't recover your involvement from the notes, but we have 3 suggested architectures with pros and cons, and a ruling decision

## Task 2
- Awarded: 1b
- Commentary: nice revisions that added neccessary parts initially missed (pros/cons,...); ADR is straightforward and understandable, but explicit statement on why the final decision was made the way it was is missing

## Task 3
- Awarded: 2b
- Commentary: nice that the skill lead to better and faster results, at least in some aspects; in general, after you have spent a lengthy session conversing with your LLM solving a problem or task, you can persist the lessons learnt as a skill, enabling you to solve similar task with less conversation and simpler prompt - of course, it always depends in your intentions, concrete problem, and your environment; careful about Slovak in skills - you do use only simple letters, so the problem of unusual characters is solved, but morphological richness (pekny/pekneho/peknemu/....) can lead to trouble discovering skill, especially if you apply grep-searching patterns; of course, skills are primarily for you, so unless transferability is your intention, they are allright that way, especially if you find that they work well in your setup, and machine translation is easy to do; workflow in the skill is rather simple, but that much more general; the RULES section is nice, maybe QUALITY CHECKS or something like that might improve it further, or at least guard consistency across problem instances; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on