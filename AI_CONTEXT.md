# Workflow Manager — AI Context

## Purpose
Build and maintain a modular private ChatGPT plugin for reusable workflows in regular ChatGPT conversations across supported clients.

## Repository
- Repository: harinandan31415-hub/Workflow-Manager
- Default branch: main
- Visibility: private
- This repository is the source of truth for the plugin package, workflow modules, tests and documentation.

## Architecture
- Agent Plugins 1.0 package.
- Each workflow is a separate skill under plugin/skills/<module-name>/SKILL.md.
- workflow-manager is the central dispatcher.
- Modules follow core/WORKFLOW_CONTRACT.md.
- The existing GitHub app is referenced via plugin/.app.json. Never store credentials.
- Keep the first release skills-based; do not add a hosted MCP server without a demonstrated need.

## Initial modules
1. workflow-manager — dispatcher and shared behavior.
2. file-transfer — ChatGPT-File-Transfer workflow.
3. project-continuity — project resumption and handoffs.
4. goal-manager — one active goal per project.
5. workflow-authoring — future module creation and registration.

## Non-negotiable boundaries
- ChatGPT-File-Transfer is ONLY for transferring files/folders when direct ChatGPT uploads are blocked. The user uploads into Incoming/ and pushes. Never use it as a project registry or context store.
- Project context belongs in each individual project's own repository.
- Merge Gems: work only on v1-next, never main.
- Scratch MCP: work only on v5-next, never main; PR #2 must remain OPEN and DRAFT with base v5-foundation.
- Glasshouse: verify the intended branch before edits.
- Never claim unverified tests, CI, transfers, permissions or plugin capabilities succeeded.
- Preserve originals until transfers are verified.
- Never store credentials, tokens or secrets in Git.

## Current goal and handoff
See docs/ACTIVE_GOAL.md and docs/SESSION_HANDOFF.md.

## Change policy
Keep modules independent. Update the registry, tests, active goal and handoff when adding or changing modules. A GitHub source commit does not automatically update the installed plugin.
