# Workflow Manager — AI Context

## Purpose
Maintain the modular private Workflow Manager plugin and make its reusable workflows available in supported ChatGPT conversations.

## Repository rules
- Source repository: harinandan31415-hub/Workflow-Manager (private).
- Keep implementation work on feature/workflow-manager-v0.1 until the user explicitly chooses integration.
- Do not commit implementation work to main.
- Read docs/ACTIVE_GOAL.md and docs/SESSION_HANDOFF.md when resuming.
- Plugin source lives under plugin/; module contract and registry live under core/.

## Architecture
- Agent Plugins 1.0 private personal plugin.
- One dispatcher skill plus independent workflow skills.
- Exact existing GitHub connector binding lives in plugin/.app.json; never store credentials.
- Existing plugin URL and release IDs are recorded in docs/SESSION_HANDOFF.md.
- A GitHub source commit does not update the installed plugin; update the release explicitly and verify file ingestion.

## Modules
- workflow-manager: routing and shared behavior.
- file-transfer: dedicated ChatGPT-File-Transfer repository only.
- project-continuity: resumes from each project's own GitHub repository.
- goal-manager: one active GitHub-backed goal per project.
- workflow-authoring: creates future modules using core/WORKFLOW_CONTRACT.md.

## Invariants
- ChatGPT-File-Transfer is ONLY for file transfers when direct ChatGPT uploads are blocked. User uploads into Incoming/ and pushes. Do not use it as a project registry or context store.
- Project-specific context belongs in its own project repository.
- Merge Gems: only v1-next, never main.
- Scratch MCP: only v5-next, never main; PR #2 stays OPEN + DRAFT, base v5-foundation.
- Glasshouse: verify intended branch before edits.
- Preserve uploaded originals until transfer destination has been verified.
- Do not store secrets or credentials in source or plugin.
- Never claim tests, permissions, activation or client compatibility without current evidence.

## Validation
Run `python -m unittest discover -s tests -v` and `python tests/validate_plugin.py`.
