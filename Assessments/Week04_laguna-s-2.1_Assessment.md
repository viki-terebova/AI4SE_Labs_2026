# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The student implemented a well-structured agentic requirements-refinement pipeline in LangGraph with four LLM-backed nodes and three deterministic nodes, using three distinct models (gpt-4o-mini, gpt-5-mini, gpt-6-luna) with a bounded feedback loop between review and revision. The pipeline loads a corpus of .txt and .eml documents, extracts candidate requirements, consolidates duplicates, reviews quality, validates deterministically, and renders a single structured Markdown document with unique IDs, traceability, priorities, glossary, and source coverage. All 14 ANS/OS requirements are met.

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

### Evidence for each met requirement

**ANS1** — requirements_refiner/graph.py:234-256 — `ExtractCandidatesNode`, `ConsolidateRequirementsNode`, `ReviewQualityNode`, and `ReviseRequirementsNode` each call an LLM runner (via `_invoke_structured` in nodes.py:34-55) that performs structured-output inference with a Pydantic schema. Four LLM-invoking nodes exceed the minimum of three.

**ANS2** — requirements_refiner/graph.py:233 — `_load_node` (named `load_documents` in the graph) deterministically discovers and chunks `.txt`/`.eml` files using `loaders.load_documents`; graph.py:257 — `validate_deterministically` (`validate_state` in validation.py:371) checks IDs, sources, priorities, and coverage without any LLM; graph.py:259 — `_render_node` (`assign_ids_and_render`) deterministically renders Markdown via `renderer.render_markdown`; graph.py:258 — `_best_effort_node` (`finalize_best_effort`) computes review/validation issue counts deterministically.

**ANS3** — requirements_refiner/graph.py:265-273 — The `needs_revision` routing function checks the `review_report.approved` field from `ReviewQualityNode` and routes to `revise_requirements`; graph.py:273 — `graph.add_edge(REVISION_NODE, REVIEW_NODE)` closes the loop so revision output is fed back into review. The revision budget (`_revision_budget_remaining` in graph.py:43-46) bounds the loop to prevent infinite cycles. The deterministic validation node also routes back to revision via `validation_route` (graph.py:68-77).

**ANS4** — requirements_refiner/config.py:11-13 — Three distinct models are configured: `EXTRACTOR_MODEL = "gpt-4o-mini"`, `CONSOLIDATOR_MODEL = "gpt-5-mini"`, `REVIEWER_MODEL = "gpt-6-luna"`. The `validate_models_are_distinct` model validator (config.py:51-64) enforces that all three are distinct at runtime. These are wired to separate structured clients in llm_factory.py:57-103.

**ANS5** — requirements.txt:1 — `langgraph>=1.0,<2.0` is declared as a dependency; requirements_refiner/graph.py:223 — `from langgraph.graph import END, START, StateGraph`; graph.py:232 — `StateGraph(RequirementsState)` constructs the graph over the shared TypedDict state; graph.py:285 — `graph.compile()` compiles the executable LangGraph runnable.

**OS1** — requirements_refiner/renderer.py:158-304 — `render_markdown` produces a single Markdown string with structured sections (Document Information, Purpose and Scope, Priority Scale, Glossary, Requirements grouped by category, Blacklist, Traceability Matrix, Source Coverage); graph.py:170-203 — `_render_node` writes this to one atomic `.md` file via `write_markdown` (renderer.py:307-332). The generated output/requirements.md is a single structured document.

**OS2** — requirements_refiner/renderer.py:137-155 — `assign_stable_ids` assigns unique display IDs (`REQ-FUN-001`, `REQ-NFR-001`, `REQ-CON-001`, `REQ-DOC-001`, `BL-001`) using per-category counters without mutating draft objects; schemas.py:137 — `RequirementDraft.draft_id` and schemas.py:157 — `BlacklistEntry.draft_id` are required unique identifiers; graph.py:234 and _validate_consolidation (nodes.py:94-158) enforce draft_id uniqueness at the LLM boundary.

**OS3** — requirements_refiner/prompts.py:55 — the consolidation system prompt instructs the LLM to "Merge only semantically equivalent candidates"; prompts.py:86-87 — the review system prompt directs checking "semantic duplicates, contradictions, terminology"; requirements_refiner/validation.py:292-311 — `_check_exact_duplicates` runs deterministic normalization-based duplicate detection on names and descriptions; requirements_refiner/nodes.py:299-338 — `_normalise_candidates` deduplicates identical extraction artifacts before consolidation. The 29 generated requirements are all distinct capabilities.

**OS4** — requirements_refiner/schemas.py:143 — `RequirementDraft.source_refs` captures the provenance documents for each requirement; renderer.py:228 — each requirement renders a `**Sources:**` line; renderer.py:260-278 — a Traceability Matrix maps each requirement/blacklist ID to its source documents and merged candidate IDs; prompts.py:71-77 — the consolidation output contract enforces that `source_refs` MUST equal the complete union of source_refs from merged candidate IDs; validation.py:145-176 — `_check_sources` rejects requirements referencing sources absent from the manifest.

**OS5** — requirements_refiner/schemas.py:139-140 — `RequirementDraft.name` (short descriptive name) and `RequirementDraft.description` (paragraph-length explanation) are required fields; renderer.py:225-232 — each requirement renders as `#### {assigned_id} — {name}` followed by the description as a paragraph block; requirements_refiner/validation.py:314-332 — `_check_paragraph_quality` enforces a minimum of 25 words or 2 sentence endings per description, ensuring paragraph-length explanations.

**OS6** — requirements_refiner/schemas.py:141-142 — `RequirementDraft.priority` (High/Medium/Low) and `priority_rationale` are required; renderer.py:191-196 — the document includes a "Priority Scale" section explaining High (essential), Medium (important but deferrable), and Low (optional enhancement); renderer.py:227 — each requirement renders `**Priority:**` and `**Priority rationale:**`; validation.py:126-142 — `_check_priorities` validates that priorities are within the allowed enum set.

**OS7** — requirements_refiner/prompts.py:57 — the consolidation system prompt instructs "Use stable, consistent terminology and write normative descriptions in the form 'The system shall ...'"; prompts.py:86-87 — the review system prompt directs checking "terminology" and "contradictions"; schemas.py:188 — `ReviewReport.terminology_findings` captures terminology issues; renderer.py:197-207 — a "Glossary and Terminology" section is included in the output document; prompts.py:62-67 — conflict-resolution precedence rules ensure contradictory requirements are not silently merged.

**OS8** — requirements_refiner/prompts.py:68-69 — the consolidation system prompt requires "Every true candidate must be represented by a requirement or justified blacklist entry"; requirements_refiner/validation.py:179-289 — `_check_candidate_coverage` verifies that every candidate with `is_requirement=true` appears exactly once in either a final requirement or the blacklist, and detects missing, overlapping, repeated, or unknown candidate assignments; renderer.py:281-302 — a Source Coverage section lists all 20 input documents and their derived items; the README confirms 33 extracted items consolidated into 29 requirements.

**OS9** — requirements_refiner/schemas.py:156-163 — `BlacklistEntry` has `name`, `description`, `reason`, and `classification` (BlacklistClassification enum: CONFLICTING, NONSENSICAL, OUT_OF_SCOPE, OBSOLETE, UNSUPPORTED at schemas.py:46-51); requirements_refiner/prompts.py:66-67 — the consolidation system prompt directs putting rejected/conflicting requirements in the blacklist with a concrete reason and classification; renderer.py:242-258 — a `## Blacklist` section renders each entry with its classification, sources, and reason; validation.py:110-122 — `_check_required_fields` validates that blacklist entries populate their `reason` and `classification` fields. The output document contains the blacklist section; in this run no items were discarded so the section notes "No identified requirements were discarded."
