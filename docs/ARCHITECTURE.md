# Workflow Manager — Architecture and Design

Date: 2026-12-29
Status: Approved

## Intent
Create one expandable private plugin that makes reusable workflows available in ordinary ChatGPT conversations. The aim is to avoid copying long instructions between chats and provide one consistent entry point for future workflows.

## Goals
- Provide a central dispatcher and independently maintained modules.
- Support natural-language activation and explicit @Workflow Manager invocation.
- Reuse the already-connected GitHub app.
- Make new modules inexpensive to add, test and release.
- Keep durable project state in each project's own GitHub repository.

## Non-goals
- Do not make model context infinite or promise background execution.
- Do not turn ChatGPT-File-Transfer into a project registry.
- Do not create one monolithic skill.
- Do not add a hosted MCP backend until a concrete need exists.
- Do not publish publicly; initial discoverability is private.

## Approaches considered
1. Selected: private skills plugin with existing GitHub app dependency. This is the smallest design that separates reusable instructions from project state and avoids new hosting.
2. Cloud-hosted MCP application. Deferred until server-side state, custom tools or interactive views justify deployment and authentication complexity.
3. Custom Instructions only. Rejected as the primary solution because of the character limit and lack of modular installation. Custom Instructions remain the global preference and safety layer.

## Architecture
- plugin/plugin.json: Agent Plugins 1.0 manifest and display metadata.
- plugin/.app.json: exact GitHub app dependency.
- plugin/agents/openai.yaml: invocation policy.
- plugin/skills/workflow-manager/SKILL.md: dispatcher and shared behavior.
- plugin/skills/file-transfer/SKILL.md: file intake and transfer workflow.
- plugin/skills/project-continuity/SKILL.md: project resumption and session handoff.
- plugin/skills/goal-manager/SKILL.md: goal lifecycle.
- plugin/skills/workflow-authoring/SKILL.md: future workflow creation.
- Each skill may contain its own references directory.

The source repository's core/WORKFLOW_CONTRACT.md defines the module contract. core/REGISTRY.md stores module identity, activation signals, dependencies and responsibility. core/SHARED_RULES.md defines evidence, Git and data-boundary rules.

## GitHub integration
The plugin dependency references connector_76869538009648d5b282a4bb21c3d157, supplied by the user's connected GitHub app. Do not package credentials. Verify that the dependency and tools work after plugin creation; if unavailable on the user's account, report that clearly.

## State boundaries
- Workflow Manager repository: plugin source, shared conventions, registry, tests and releases.
- Individual project repositories: project architecture, active goals and session handoffs.
- ChatGPT-File-Transfer: files temporarily uploaded for transfer when direct uploads are blocked.
- Current conversation: temporary working context.

## Standard module contract
Every module defines identity, purpose, activation, required inputs, dependencies, ordered procedure, constraints, validation evidence, completion conditions and handoff behavior. Modules have one clear responsibility; shared rules are not copied inconsistently.

## Initial capabilities
### Workflow Manager Core
Recognizes explicit invocation and natural-language aliases, selects the relevant module, sequences multi-module requests and avoids unrelated activation. Ask one focused question only when ambiguity materially changes an action.

### File Transfer Manager
Uses only ChatGPT-File-Transfer/Incoming for uploads. Inspects incoming files, handles supported formats, transfers to the correct project repository when authorized, verifies destination content and preserves originals until verification. The transfer repository never becomes a project registry.

### Project Continuity
Identifies the repository, verifies intended branch, HEAD, PRs and CI, reads AI_CONTEXT.md, docs/ACTIVE_GOAL.md and docs/SESSION_HANDOFF.md when present, then inspects only relevant files. Obeys branch and PR restrictions. During substantial work, updates the active goal and handoff, distinguishing documentation-only commits from code changes.

### Goal Manager
Keeps one active goal per project unless requested otherwise. Each goal records objective, measurable done criteria, constraints, validation, progress, checkpoint and next action. Supports set, status, pause, resume, change and verified completion. Never marks a goal complete before checking every done criterion.

### Workflow Authoring
Creates new modules using the shared contract, unique skill names, activation rules, dependencies, tests and registry updates. New modules must not silently alter unrelated workflows.

## Invocation examples
- @Workflow Manager — inspect Incoming.
- @Workflow Manager — let's continue with Merge Gems.
- Let's continue with Merge Gems.
- Let's continue our work fast.
- Set a new goal: ...
- What's our current goal?
- Pause the goal.
- Add a workflow for research synthesis.

## Risks and compatibility
Bundled-skill availability, GitHub app binding and client compatibility must be tested on the user's Free account. Desktop and web are separate acceptance checks. A source commit does not update the installed plugin automatically. The GitHub connector may not expose every GitHub or binary-file operation; workflows must report unavailable operations rather than invent success.

## Acceptance criteria
1. A private plugin is created and the exact returned URL opens it.
2. The package contains one dispatcher and four workflow modules.
3. The exact GitHub app dependency is present without credentials.
4. The validator passes manifest, skill, registry and dependency checks.
5. Plugin Creator confirms expected files and components.
6. The user can invoke the plugin in regular ChatGPT web, subject to account eligibility; desktop is tested separately.
7. The three original workflows and future authoring are separate modules.
8. Project context and file-transfer boundaries are preserved.
