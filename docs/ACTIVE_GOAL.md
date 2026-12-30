# Active Goal — Workflow Manager v0.2

## Status
ACTIVE — user-side archive smoke test and six-module client acceptance

## Objective
Maintain and validate the private modular ChatGPT Workflow Manager plugin, including the Conversation Archive workflow for preserving complete chat history as Markdown in each project's repository and resuming safely in a fresh chat.

## Definition of Done
- [x] Private GitHub source repository contains the approved architecture and implementation plan.
- [x] Dispatcher and original four workflow modules are packaged.
- [x] Plugin manifest, GitHub app binding and bundled skills are structurally validated locally.
- [x] Original five validator unit tests pass.
- [x] Private personal plugin is created; plugin ID and release URL are recorded.
- [x] Plugin Creator confirms all original skills and references are ingested.
- [x] User verifies original five-module registry discovery in ChatGPT web and desktop (2026-12-29).
- [x] Regression matrix documents file-transfer boundaries and protected project branch rules.
- [x] Conversation Archive module is added to the source dispatcher, registry, continuity workflow and package.
- [x] Eight unit-test methods (five existing validator tests and three new archive tests) pass when invoked directly.
- [x] Structural validator passes for manifest, GitHub app binding, all six skills, contract and registry.
- [x] Installed private plugin updated to version 0.2.0; Plugin Creator confirms six skills, no missing paths and no size-limited paths.
- [ ] User completes one end-to-end archive smoke test: Ctrl+P PDF export, local Python conversion, Markdown review, and verified repository filing on a permitted branch.
- [ ] User confirms the updated plugin discovers six modules in ChatGPT web and desktop.
- [ ] End-to-end action tests for File Transfer, Project Continuity, Goal Manager and Workflow Authoring are exercised individually.

## Constraints
- Keep the plugin private; no public directory submission.
- Source implementation remains on feature/workflow-manager-v0.1 until the user explicitly chooses integration; do not modify main.
- Local PDF export and PDF-to-Markdown conversion are user-operated; the plugin must not claim local access or execution.
- Project archives belong under docs/chat-archives/ in the relevant project repository, not in ChatGPT-File-Transfer.
- Use main for an archive only when the project's own rules permit it. Merge Gems remains v1-next only, never main. Scratch MCP remains v5-next only, never main; PR #2 remains OPEN + DRAFT with base v5-foundation.
- Project context belongs in each project's own repository.
- Glasshouse: verify intended branch before edits.
- No credentials in source; no unverified success claims.

## Validation
- Existing baseline: 5 original validator tests passed on 2026-12-29.
- Current source-checkpoint validation: 8 test methods invoked directly — all passed (5 existing validator cases + 3 Conversation Archive contract cases).
- Current source-checkpoint validator: `python tests/validate_plugin.py` — passed; manifest, app binding, skills, module contract and registry are valid.
- The Python tool's `unittest discover` CLI wrapper failed during its own argument/discovery handling in this environment; therefore the standard discovery command is not claimed as a passing run.
- Plugin Creator confirmed installed version 0.2.0, six skill files, zero missing paths, zero size-limited paths.
- GitHub Actions returned zero workflow runs and the commit checks endpoint returned zero check runs; no CI pass is claimed.

## Progress
- Original five-module package created and installed.
- User verified five-module registry discovery in regular ChatGPT web and desktop on 2026-12-29.
- User-established rollover flow is documented: Ctrl+P to local PDF, local Python conversion to Markdown, review and secret removal, archive in project repo, move chat into matching ChatGPT Project, then resume in a new chat.
- Conversation Archive skill added; Project Continuity now reads live context first and selectively consults relevant archives.
- Dispatcher, references, architecture, shared rules, registry, regression matrix, README and project handoff updated.
- Source implementation is on feature/workflow-manager-v0.1; main remains unchanged.
- Private plugin updated from 0.1.0 to 0.2.0 and its stored six-skill package verified.

## Current checkpoint
- Repository: harinandan31415-hub/Workflow-Manager
- Working branch: feature/workflow-manager-v0.1
- Source HEAD before this context-maintenance commit: c9683f328ffbafc77c6d965ea92cebbe8ad1e054b6ca9956fc47a1552332fafe
- main remains at: 043961bfe8500adfb6a3b99f22f33750eca70ffd0f83e49a2a855bce5a446185
- Installed plugin ID: plugins_6b33a684ab38819197166667addf3e1a
- Installed version: 0.2.0
- Current release ID: splugrel_6b34d09ec2a08191ae5d7b05ba5d2066

## Next Action
Run the user-side end-to-end archive workflow once, then test six-module discovery separately in ChatGPT web and desktop. Keep the source feature branch unmerged until the user explicitly chooses integration.
