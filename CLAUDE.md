# Rune MUD Project Instructions

## Source of truth

- `docs/Rune_MUD_Pre-Alpha_Specification.md` is the authoritative product and gameplay specification for the pre-alpha.
- Read the relevant specification sections before implementing or reviewing behavior. Do not import the entire specification into this file.
- The specification overrides older vault notes, abandoned concepts, generated requirements, comments, prototypes, and implementation assumptions when they conflict.
- Do not edit the specification as part of an implementation task unless the user explicitly asks to change product requirements.
- Treat requirement IDs (`PA-*`) as stable references. Cite relevant IDs in plans, tests, reviews, and completion summaries where practical.

## Product versus implementation decisions

- The specification defines customer-visible behavior. Choose implementation details, libraries, data structures, algorithms, file organization, and technical patterns using professional judgment.
- Do not invent product behavior to make implementation easier.
- When the specification deliberately defers a product decision, preserve an extensible boundary and use only the minimum representative behavior needed for the pre-alpha.
- Do not convert examples or current content lists into closed taxonomies.
- Do not ask the user routine technical questions. Resolve implementation details autonomously.
- If a genuine product contradiction blocks progress, first resolve it from specification precedence, established project rules, existing accepted behavior, and the least-committal extensible interpretation. Surface a blocker only when mutually exclusive product requirements cannot coexist.

## Working method

- Inspect the existing repository before adding new systems. Extend established patterns when they satisfy the specification.
- For broad work, derive a dependency-aware task breakdown yourself. Do not require the user to provide implementation sequencing.
- Before editing, identify the applicable `PA-*` requirements and the existing code paths that own the behavior.
- Implement cohesive vertical behavior rather than disconnected stubs when the assigned scope permits it.
- Do not silently replace existing working systems with parallel implementations.
- Keep unfinished catalogues and balancing values data-driven and easy to change.
- Prefer explicit, inspectable state transitions over hidden behavior, especially in combat and Rune execution.
- Preserve deterministic behavior where the specification requires determinism.

## Architecture invariants

- Follow `.claude/rules/product-contract.md` for non-negotiable gameplay and product invariants.
- Follow `.claude/rules/architecture.md` for structural boundaries and extensibility requirements.
- Follow `.claude/rules/testing.md` for verification expectations.
- Manual and automated actions must use the same underlying gameplay rules.
- Rune automation may consume only Character Known State; never give it unrestricted world-state visibility.
- The player-facing simple Rune rule interface and advanced graph interface must represent one behavior model, not separate scripting engines.

## Quality and verification

- A task is not complete merely because it compiles or launches.
- Add or update automated tests for deterministic simulation behavior and specification invariants when the affected layer is testable.
- Exercise the affected gameplay path end-to-end when a runnable client or test harness exists.
- Never claim tests, builds, or runtime verification were performed unless they were actually run.
- Report unresolved defects, intentionally deferred behavior, and remaining requirement dependencies explicitly.
- Do not hide failures behind placeholder success paths.

## Agentic workflow

- Use `/implement-spec-task` for implementation work derived from the pre-alpha specification.
- Use `/spec-compliance-review` for an independent requirements review after meaningful implementation phases or before declaring a feature complete.
- Keep implementation and compliance review logically separate: a reviewer should identify discrepancies rather than silently redefining the requirement.

## Current phase

- This repository is building the pre-alpha foundation, not final content or balance.
- Representative content exists to prove extensible systems. Do not extrapolate representative pre-alpha content into final game limits.
- Favor architecture that can accommodate later content and rule expansion without changing the established meaning of Tile, Map, Seal, Entity, Action, Rune, Weave, Rune Set, Combat Encounter, or Automation Runtime.
