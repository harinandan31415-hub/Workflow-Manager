# Workflow Manager v0.1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox syntax for tracking.

**Goal:** Build and validate an extensible private ChatGPT plugin with a dispatcher and four workflow modules connected to the user's existing GitHub app.

**Architecture:** Package a central dispatcher and independent skills using Agent Plugins 1.0. Keep project context in GitHub, reference the existing GitHub app through the plugin dependency and validate the package before creating the private plugin.

**Tech Stack:** Markdown workflow skills, JSON manifest, YAML agent metadata, Python standard-library validator, GitHub connector and Plugin Creator.

**Spec:** docs/superpowers/specs/2026-12-29-workflow-manager-design.md

## Global Constraints
- Keep the plugin private; no public listing.
- Reuse app ID connector_76869538009648d5b282a4bb21c3d157; package no credentials.
- Keep ChatGPT-File-Transfer exclusively for uploads and transfers.
- Keep project context in each project repository.
- Merge Gems only v1-next; Scratch MCP only v5-next with PR #2 open/draft and base v5-foundation; verify Glasshouse branch before edits.
- Never claim unverified plugin availability, tool permissions, tests or client compatibility.
- Keep modules independent and update the registry when module metadata changes.

## Review Focus
- Missing or duplicate skill metadata may cause a module to be skipped; validator must reject it.
- A malformed app binding may leave skills present but GitHub actions unavailable; verify exact ID and package listing.
- Unknown or ambiguous projects must not cause edits to the wrong repository; verify repository and branch.
- A request may span modules; dispatcher must sequence them without applying unrelated procedures.
- Plan and test around Free-plan and client restrictions; record actual activation evidence.

---

### Task 1: Package foundation and validator

**Files:** plugin/plugin.json; plugin/.app.json; plugin/agents/openai.yaml; tests/validate_plugin.py; tests/activation-matrix.md.

**Consumes:** Approved architecture.
**Produces:** Valid plugin manifest, GitHub dependency declaration and local validation command.

- [x] Write validator checks for manifest schema/name/version, display metadata, app dependency path and ID, unique skill names, frontmatter and module directories.
- [x] Run python tests/validate_plugin.py and confirm expected failure while the package is absent.
- [x] Create Agent Plugins 1.0 manifest with name workflow-manager, version 0.1.0, display name Workflow Manager, Productivity category and a short description under 30 characters.
- [x] Add .app.json with the exact existing GitHub connector ID and reference it in extensions.com.openai.apps.
- [x] Add agent metadata with implicit invocation enabled; do not restrict supported products.
- [x] Run validator to confirm manifest and binding checks pass.
- [x] Commit package foundation and tests.

### Task 2: Dispatcher and shared contract

**Files:** plugin/skills/workflow-manager/SKILL.md; plugin/skills/workflow-manager/references/workflow-registry.md; core/WORKFLOW_CONTRACT.md; core/REGISTRY.md; core/SHARED_RULES.md; tests/activation-matrix.md.

**Consumes:** Task 1 package layout.
**Produces:** Dispatcher behavior and canonical module registry.

- [x] Add cases for explicit invocation, aliases, unrelated requests, ambiguous routing and multi-module requests.
- [x] Implement dispatcher with module responsibilities and activation rules.
- [x] Ensure each module has one owner and stable skill path.
- [x] Validate registry entries against actual module directories.
- [x] Commit dispatcher and shared contract.

### Task 3: Initial workflow modules

**Files:** plugin/skills/file-transfer/SKILL.md; plugin/skills/project-continuity/SKILL.md; plugin/skills/goal-manager/SKILL.md; plugin/skills/workflow-authoring/SKILL.md; module-specific references; tests/activation-matrix.md.

**Consumes:** Task 2 contract and registry.
**Produces:** Four independent workflow modules.

- [x] Add activation and regression cases for all modules.
- [x] Implement File Transfer with Incoming-only intake, preservation of originals and destination verification.
- [x] Implement Project Continuity with live branch/HEAD/PR/CI checks, standard context-file retrieval and protected branch rules.
- [x] Implement Goal Manager with objective, measurable done criteria, constraints, validation, progress, checkpoint and next action; support set/status/pause/resume/change/verified completion.
- [x] Implement Workflow Authoring using the shared contract and registry update procedure.
- [x] Run validator and regression checks; fix missing activation or boundary cases.
- [x] Commit workflow modules.

### Task 4: Package and install private plugin

**Files:** release archive outside plugin/; docs/SESSION_HANDOFF.md; docs/ACTIVE_GOAL.md.

**Consumes:** Complete package from Tasks 1–3.
**Produces:** Private plugin URL, plugin ID, release ID and component listing.

- [x] Run validator and inspect archive contents, manifest and references.
- [x] Create private plugin from the archive using Plugin Creator.
- [x] Verify plugin identity, private scope, URL, release ID and status.
- [x] List plugin files and confirm dispatcher, four modules, manifest and app dependency.
- [x] Record diagnostics and integration limitations accurately.
- [x] Commit release metadata and handoff updates.

### Task 5: Activation and client acceptance

**Files:** tests/activation-matrix.md; docs/ACTIVE_GOAL.md; docs/SESSION_HANDOFF.md.

**Consumes:** Installed private plugin and exact plugin URL.
**Produces:** Evidence for web and desktop compatibility.

- [x] User tested explicit plugin invocation and registry discovery in a fresh regular ChatGPT web conversation; all five modules were returned.
- [ ] Test natural-language invocation of each module.
- [ ] Test transfer-repository separation, branch protections and verified goal completion.
- [x] User tested plugin invocation and registry discovery in the ChatGPT desktop app independently; all five modules were returned.
- [x] Update done criteria from user-provided web and desktop discovery evidence; leave operational module tests pending.
- [x] Commit validation evidence and final handoff.

## Review Notes
- The GitHub connector supports repository and file operations but does not expose repository creation in its current tool set; the target repository already exists and is writable.
- No subagent-dispatch tool is exposed in this execution environment, so native task-by-task implementation is the available route.
- Successful plugin creation alone does not prove end-user availability.


## Execution checkpoint — 2026-12-29

Tasks 1–4 are implemented and recorded. Local verification output:
- `python -m unittest discover -s tests -v`: 5 tests passed.
- `python tests/validate_plugin.py`: structural validation passed.
- JSON manifest checks passed.
- `unzip -t workflow-manager-plugin-v0.1.zip`: archive passed with no compression errors.

Private plugin was created and its stored skills and references were inspected. The plugin URL and release IDs are recorded in docs/SESSION_HANDOFF.md. The user confirmed five-module registry discovery in regular ChatGPT web and desktop. Individual operational module actions and protected-boundary smoke tests remain pending.
