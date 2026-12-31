# Workflow Manager — Architecture and Design

Date: 2026-12-31
Status: staged-PDF reading capability removed from the source package and installed release; six workflows remain.

## Intent

Maintain one expandable private plugin that makes reusable workflows available in ordinary ChatGPT conversations. The aim is to avoid copying long instructions between chats and provide one consistent entry point for future workflows.

## Goals

- Provide a central dispatcher and independently maintained modules.
- Support natural-language activation and explicit @Workflow Manager invocation.
- Reuse the already-connected GitHub app.
- Make new modules inexpensive to add, test and release.
- Keep durable project state in each project's own GitHub repository.
- Preserve useful conversation history across context-window rollovers without treating old transcripts as live project state.

## Non-goals

- Do not make model context infinite or promise background execution.
- Do not make the plugin operate the browser print dialog, access local folders or execute local Python programs without a verified tool.
- Do not turn ChatGPT-File-Transfer into a project registry or conversation archive store.
- Do not turn File Transfer Manager into a general document parser.
- Do not create one monolithic skill.
- Do not add hosted or local MCP backends for unsupported document processing.
- Do not publish publicly; plugin discoverability remains private.

## Architecture

- `plugin/plugin.json`: Agent Plugins 1.0 manifest and display metadata.
- `plugin/.app.json`: exact connected GitHub app dependency.
- `plugin/agents/openai.yaml`: invocation policy.
- `plugin/skills/workflow-manager/SKILL.md`: dispatcher and shared behavior.
- `plugin/skills/file-transfer/SKILL.md`: staging-repository intake, inventory and supported file transfers.
- `plugin/skills/project-continuity/SKILL.md`: project resumption and session handoff.
- `plugin/skills/goal-manager/SKILL.md`: goal lifecycle.
- `plugin/skills/workflow-authoring/SKILL.md`: future workflow creation.
- `plugin/skills/conversation-archive/SKILL.md`: full-chat archival and context rollover.
- `.github/workflows/validate.yml`: CI for unit tests and package validation.

The source repository's `core/WORKFLOW_CONTRACT.md` defines the module contract. `core/REGISTRY.md` stores module identity, activation signals, dependencies and responsibility. `core/SHARED_RULES.md` defines evidence, Git and data-boundary rules.

## GitHub integration

The plugin dependency references the existing connected GitHub app. Do not package credentials. Verify that the dependency and tools work after plugin creation; if unavailable on the user's account, report that clearly.

File Transfer Manager uses supported GitHub operations for repository metadata, file listings, readable text files and verified transfers. It must not claim to inspect the contents of binary documents when the connector cannot return readable content.

## State boundaries

- Workflow Manager repository: plugin source, shared conventions, registry, tests and releases.
- Individual project repositories: architecture, active goals, session handoffs and historical chat archives.
- ChatGPT-File-Transfer: files temporarily uploaded for transfer when direct uploads are blocked; never project context or chat archives.
- Local PDFs folder: user's original exported conversation PDFs.
- Local Python utility: user-operated conversion from PDF to Markdown for the separate Conversation Archive workflow only.
- Current conversation: temporary working context.

## Standard module contract

Every module defines identity, purpose, activation, required inputs, dependencies, ordered procedure, constraints, validation evidence, and completion conditions. Modules have one clear responsibility; shared rules are not copied inconsistently.

## Initial capabilities

### Workflow Manager Core

Recognizes explicit invocation and natural-language aliases, selects the relevant module, sequences multi-module requests and avoids unrelated activation. Ask one focused question only when ambiguity materially changes an action.

### File Transfer Manager

Uses only ChatGPT-File-Transfer/Incoming for uploads. Inspects supported repository metadata and readable file information, handles transfers to the correct project repository when authorized, verifies destination content and preserves originals until verification. It does not parse private staged PDFs or claim to read unsupported binary formats. The transfer repository never becomes a project registry or archive store.

### Project Continuity

Identifies the repository, verifies intended branch, HEAD, PRs and CI, reads AI_CONTEXT.md, docs/ACTIVE_GOAL.md and docs/SESSION_HANDOFF.md when present, then inspects only relevant files. It consults only relevant chat archives for historical decisions after reading the live context files. It obeys branch and PR rules. During substantial work, it updates the active goal and handoff, distinguishing documentation-only commits from code changes.

### Goal Manager

Keeps one active goal per project unless requested otherwise. Each goal records objective, measurable done criteria, constraints, validation, progress, checkpoint and next action. Supports set, status, pause, resume, change and verified completion. Never marks a goal complete before checking every done criterion.

### Workflow Authoring

Creates new modules using the shared contract, unique skill names, activation rules, dependencies, tests and registry updates. New modules must not silently alter unrelated workflows.

### Conversation Archive

Supports a rollover loop: export the full current chat to PDF with Ctrl+P into the user's local PDFs folder; run the user's local Python PDF-to-Markdown converter; inspect the resulting Markdown for completeness and remove secrets; add the Markdown under docs/chat-archives/ in the relevant project's own repository; move the chat into the corresponding ChatGPT Project; then start a new chat with the established project-resume prompt followed by the fast continuation prompt. The user performs local export and conversion manually. Use main only if the project's rules allow it; never violate a protected branch or PR constraint. Archives supplement, but never replace, live project context.

## Invocation examples

- @Workflow Manager — inspect Incoming.
- @Workflow Manager — let's continue with Merge Gems.
- Let's continue with Merge Gems.
- Let's continue our work fast.
- Archive this conversation for Merge Gems.
- Export this chat before we switch conversations.
- Set a new goal: ...
- What's our current goal?
- Pause the goal.
- Add a workflow for research synthesis.

## Risks and compatibility

The GitHub connector may not expose directory listing, readable binary content, or write operations on every client; report unavailable operations rather than inventing success. The plugin cannot operate the local Ctrl+P/PDF/Python workflow.

## Acceptance criteria

1. A private plugin retains the established plugin identity and exact GitHub app dependency.
2. The package contains one dispatcher and six workflow skills.
3. The validator passes manifest, skill, registry and dependency checks.
4. Plugin Creator confirms expected files and release identity.
5. The user can invoke the plugin in supported ChatGPT clients, subject to account eligibility; web and desktop are tested separately.
6. The original operational workflows remain separate modules.
7. Project context and file-transfer boundaries are preserved.
8. Conversation Archive documents the complete Ctrl+P → local PDF → local Python → Markdown → project repository → ChatGPT Project rollover path.
9. Archive filing respects each repository's live branch and PR rules; historical transcripts never override current project state.

## Repository visibility note

The installed Workflow Manager plugin is PRIVATE. GitHub metadata currently reports the Workflow-Manager source repository as PUBLIC, despite older documentation describing it as private. This discrepancy was observed on 2026-12-31 and was not changed in this work; review repository visibility before adding confidential source material.
