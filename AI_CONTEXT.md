# Workflow Manager — AI Context

## Purpose
Maintain the modular private Workflow Manager plugin and make its reusable workflows available in supported ChatGPT conversations.

## Repository rules
- Source repository: harinandan31415-hub/Workflow-Manager.
- GitHub reports the source repository as PUBLIC (verified 2026-12-31); do not change visibility without explicit authorization. The installed plugin remains PRIVATE.
- Keep implementation work on `feature/workflow-manager-v0.1` until the user explicitly chooses integration.
- Never commit implementation work to `main`.
- Read `docs/ACTIVE_GOAL.md` and `docs/SESSION_HANDOFF.md` when resuming.
- Plugin source lives under `plugin/`; the shared contract and registry live under `core/`.

## Architecture
- Agent Plugins 1.0 private personal plugin.
- One dispatcher skill plus six independent workflow skills.
- The exact existing GitHub connector binding lives in `plugin/.app.json`; never store credentials.
- A GitHub source commit does not update the installed plugin; update the release explicitly and verify file ingestion.
- Installed package version: 0.4.1.
- Current installed release ID: `splugrel_6b369e5bb58881919dd9c7e4b4be4593`.
- CI lives in `.github/workflows/validate.yml` and must configure Git SHA-256 object format before checkout.

## Modules
- `workflow-manager`: routing and shared behavior.
- `file-transfer`: dedicated ChatGPT-File-Transfer repository only; handles repository intake, inventory and verified transfers.
- `project-continuity`: resumes work from each project's own GitHub repository.
- `goal-manager`: one active GitHub-backed goal per project.
- `workflow-authoring`: creates future modules using `core/WORKFLOW_CONTRACT.md`.
- `conversation-archive`: guides full-chat export, user-operated local PDF-to-Markdown conversion, safe project-repository filing and chat rollover.

## Standard conversation rollover
When a project chat is approaching its context limit, the user's established workflow is:
1. Use Ctrl+P in the chat and save the complete conversation as a PDF in the local PDFs folder.
2. Run the user's local Python PDF-to-Markdown tool and produce a Markdown transcript.
3. Check that the Markdown contains the full conversation, then remove secrets and information that should not be committed.
4. Add the Markdown file to `docs/chat-archives/` in the project repository. Use `main` only when that project's branch rules permit it; never bypass a protected-branch or project-specific restriction.
5. Move the finished conversation into the matching ChatGPT Project.
6. Start a new chat with "Let's continue with [project]"; then use "Let's continue our work fast" to resume the active goal.

The local export and Python conversion are user-operated. The plugin cannot press Ctrl+P, inspect local folders or execute the user's local Python utility. Do not claim those steps are complete without confirmation. The PDF remains in the user's local PDFs folder; only the reviewed Markdown transcript is filed in the project repository.

## Archive authority and boundaries
- Project repositories remain the durable source of truth for live code, branch state, active goals and handoffs.
- Conversation archives are historical context only. Verify decisions against the current repository and project context files before acting.
- Read only relevant archive files; do not load every transcript by default.
- Never archive credentials, tokens or secrets.
- ChatGPT-File-Transfer is ONLY for transferring files/folders when direct uploads are blocked; it is not a conversation archive store or project registry.
- Merge Gems: never modify `main`; work only on `v1-next`.
- Scratch MCP: never modify `main`; work only on `v5-next`. PR #2 stays OPEN + DRAFT with base `v5-foundation`.
- Glasshouse: verify the intended branch before edits.
- Project-specific context belongs in its own project repository.
- Preserve uploaded originals until a transfer destination has been verified.
- Do not store secrets or credentials in source or plugin.
- Never claim tests, permissions, activation or client compatibility without current evidence.

## Validation
Run `python -m unittest discover -s tests -v` and `python tests/validate_plugin.py`.
