<!--
SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Added sections:
- Simplicity principle
- Spec-Driven Development principle
- User-Friendly Interface principle
- Basic Feature Set principle
- Pure Python Implementation principle
- Agentic Development principle
- Additional Constraints section
- Development Workflow section
- Updated Governance section

Modified principles:
- Simplicity: Keep the app minimal, in-memory (no database, use lists/dicts), console-based
- Spec-Driven: All features must be generated from specs using AI (Qwen/SpecifyPlus). No manual coding
- User-Friendly: Clear menu, error handling for invalid inputs
- Features: Only Basic Level – Add, Delete, Update, View, Mark Complete
- Language: Python 3, no external libs (pure Python)
- Agentic: Use AI agents for generation and refinement

Removed sections: None

Templates requiring updates:
✅ .specify/templates/plan-template.md - Updated Constitution Check section
✅ .specify/templates/spec-template.md - Updated Functional Requirements section
✅ .specify/templates/tasks-template.md - Updated Foundational Tasks section
⚠ No runtime guidance docs to update (no README.md found)

Follow-up TODOs: None
-->
# Todo App Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Core Principles

### Simplicity
<!-- Example: I. Library-First -->
Keep the app minimal, in-memory (no database, use lists/dicts), console-based.
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

### Spec-Driven Development
<!-- Example: II. CLI Interface -->
All features must be generated from specs using AI (Qwen/SpecifyPlus). No manual coding.
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

### User-Friendly Interface
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
Clear menu, error handling for invalid inputs.
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

### Basic Feature Set
<!-- Example: IV. Integration Testing -->
Only Basic Level – Add, Delete, Update, View, Mark Complete.
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

### Pure Python Implementation
<!-- Example: V. Observability, VI. Versioning & Breaking Changes, VII. Simplicity -->
Python 3, no external libs (pure Python).
<!-- Example: Text I/O ensures debuggability; Structured logging required; Or: MAJOR.MINOR.BUILD format; Or: Start simple, YAGNI principles -->

### Agentic Development
Use AI agents for generation and refinement.

## Additional Constraints

All features must be specifiable and implementable through AI agents. Code should be designed for future extensibility.

## Development Workflow

Features must be developed through spec-driven approach using AI agents. Each feature should be testable in the console environment.

## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

Refine specs until AI generates correct code. Test in console: Run app, verify all features work. Reusable: Design for future phases (e.g., tasks as dicts with id, description, completed).
<!-- Example: All PRs/reviews must verify compliance; Complexity must be justified; Use [GUIDANCE_FILE] for runtime development guidance -->

**Version**: 1.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->