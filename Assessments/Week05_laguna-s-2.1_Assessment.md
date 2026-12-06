# Assessment by laguna-s-2.1

## Week 05 Designing — Task 1
- Awarded: 1.5b out of 1.5b
- The submission thoroughly discusses the RentYourExpert requirements and proposes three genuinely distinct architectures: a layered monolith, a modular monolith, and microservices. Each proposal includes components, request flow, data storage, deployment model, advantages, disadvantages, and a dedicated "Problemy pri implementácii" section that identifies concrete low-level challenges — cascading deletes when removing experts, cross-module data coordination, and distributed-system concerns such as timeouts, retries, and message ordering. The discussion is prefaced with a structured requirements summary that explicitly separates facts from assumptions (e.g., small development team, normal web-app load), and a comparison table with a justified conclusion. One weakness is that the conversation record is a post-hoc summary rather than annotated excerpts, so the grader cannot independently verify the assistant was instructed to "write notes" at the session start, though the preamble claims it. As an improvement, the student could add a glossary node for domain terms or a traceability matrix mapping user stories to architectural components, and could validate the output schema in code to harden the report-generation pipeline.

## Week 05 Designing — Task 2
- Awarded: 1.5b out of 1.5b
- The ADR (ADR-001: Modularny monolit pre RentYourExpert) is informative, well-structured, and complete. It includes state, context, decision criteria, a comparison table of considered options, the decision with a Mermaid flowchart, a data and security section, consequences (advantages/disadvantages), risks, and decision-revocation conditions. The accompanying report documents three iterative refinements: the first version lacked a clear option comparison; the second added the comparison table and module ownership; the third added the diagram, security rules, disadvantages, and revocation conditions. A notable strength is that the ADR deliberately omits concrete technologies (per the assignment) while still specifying data ownership and authorization rules. A weakness is that the comparison is qualitative rather than scored, making the "best" choice somewhat subjective. As an improvement, the student could add a weighted scoring matrix to make the decision more objective, and could include a deployment timeline for re-evaluation.

## Week 05 Designing — Task 3
- Awarded: 2b out of 2b
- The skill `navrh-architektury` exists as a real skill file in the repository (`.agents/skills/navrh-architektury/SKILL.md`) with a six-step workflow and six rules. It correctly captures the full iterative process: extract architecture-relevant facts from requirements (separating assumptions), propose at least three real architectures, compare them under consistent criteria, recommend one with honest trade-offs, produce an ADR with all required sections, and verify coverage. The skill enforces key constraints such as not inventing workload/budget/team-size assumptions, separating architectural style from technology choice, and explaining transactions/permissions/consistency where they affect the decision. The comparison report is substantive, with a six-row table contrasting the baseline (manual, iterative) and skill-assisted (structured, first-version-complete) approaches, and a conclusion that notes human review remains necessary. A weakness is that the report describes the skill-based session in prose but does not include the actual ADR or architecture output as an artifact, so the claim of a "more complete first version" is not independently verifiable. As an improvement, the student could attach the actual output files from the skill-based session and add quantitative metrics (e.g., iteration count, time-to-completion) to make the comparison more rigorous.

| Task | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| Task 1 — Architecture discussion with ≥3 different architectures, trade-offs, and low-level implementation pain points | YES | 1.5b | |
| Task 2 — ADR created, iterated, and inspected, with conversation record | YES | 1.5b | |
| Task 3 — Skill created and used to reproduce tasks, with a comparison report | YES | 2b | |

### Evidence for each met requirement

**Task 1** — `Tasks/Task_1_report.md:20-98` — Three architectures (Navrh 1: Vrstveny monolit, Navrh 2: Modularny monolit, Navrh 3: Mikrosluzby), each with Vyhody, Nevyhady, and Problemy pri implementácii sections — satisfies the ≥3 architectutres, trade-offs, and low-level pain-points requirement.

**Task 2** — `Tasks/Task_2_ADR.md:1-100` and `Tasks/Task_2_report.md:1-23` — Final ADR with all required sections plus a report documenting three iterative modifications — satisfies the ADR creation, iteration, inspection, and conversation-record requirement.

**Task 3** — `.agents/skills/navrh-architektury/SKILL.md:1-24` and `Tasks/Task_3_report.md:1-38` — A real skill file with workflow and rules, plus a comparison report with a detailed table — satisfies the skill creation, reproduction, and comparison requirement.