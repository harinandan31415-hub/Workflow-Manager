# Active Goal — Workflow Manager v0.2

## Status
ACTIVE — Conversation Archive module, release update and operational smoke tests

## Objective
Maintain and validate the private modular ChatGPT Workflow Manager plugin, including the Conversation Archive workflow for preserving complete chat history as Markdown in each project's repository and resuming safely in a fresh chat.

## Definition of Done
- [x] Private GitHub source repository contains the approved architecture and implementation plan.
- [x] Dispatcher and original four workflow modules are packaged.
- [x] Plugin manifest, GitHub app binding and bundled skills are structurally validated locally.
- [x] Five validator unit tests pass.
- [x] Private personal plugin is created; plugin ID and release URL are recorded.
- [x] Plugin Creator confirms the original five skills and references are ingested, with no missing or size-limited files.
- [x] User verifies plugin invocation and five-module registry discovery in a fresh regular ChatGPT web conversation.
- [x] User verifies plugin invocation and five-module registry discovery separately in the ChatGPT desktop app.
- [x] Regression matrix documents file-transfer boundaries and protected project branch rules.
- [ ] Conversation Archive module is added to the source registry and packaged plugin.
- [ ] Local test suite and structural validator pass after the archive-module update.
- [ ] Installed private plugin is updated and its new release and ingested files are verified.
- [ ] User completes one end-to-end archive smoke test: Ctrl+P PDF export, local Python conversion, Markdown review, and verified repository filing on a permitted branch.
- [ ] User confirms the updated plugin discovers six modules in ChatGPT web and desktop.
- [ ] End-to-end action tests for File Transfer, Project Continuity, Goal Manager and Workflow Authoring are exercised individually.

## Constraints
- Keep the plugin private; no public directory submission.
- Initial implementation remains skills-based and reuses the existing GitHub app; do not add a hosted MCP server without demonstrated need.
- Local PDF export and PDF-to-Markdown conversion are user-operated; the plugin must not claim local access or execution.
- Project archives belong under docs/chat-archives/ in the relevant project repository, not in ChatGPT-File-Transfer.
- Use main for an archive only when the project's own rules permit it. Merge Gems remains v1-next only, never main. Scratch MCP remains v5-next only, never main; PR #2 remains OPEN + DRAFT with base v5-foundation.
- Project context belongs in each project's own repository.
- Glasshouse: verify intended branch before edits.
- No credentials in source; no unverified success claims.

## Validation
- Existing baseline: python -m unittest discover -s tests -v — 5 tests passed on 2026-12-29.
- Existing baseline: python tests/validate_plugin.py — manifest, app binding, skills, module contract and registry passed on 2026-12-29.
- Existing installed release: version 0.1.0, Plugin ID plugins_6b33a684ab38819197166667addf3e1a, Release ID splugrel_6b33a685fa1881918caef9df87408c15.
- Updated validation and release evidence will be recorded after the Conversation Archive source changes are tested and installed.

## Progress
- Original five-module package created and installed.
- Plugin Creator confirmed all original skill and reference files were ingested.
- User verified five-module registry discovery in regular ChatGPT web and desktop on 2026-12-29.
- Source was fast-forward integrated into main on 2026-12-29; the feature branch remains available as the implementation branch.
- User has now established a chat-rollover procedure: Ctrl+P to local PDF, local Python conversion to Markdown, repository archive, move chat into the corresponding ChatGPT Project, and resume in a new chat.

## Current checkpoint
- Repository: harinandan31415-hub/Workflow-Manager
- Working branch: feature/workflow-manager-v0.1
- Starting HEAD for the Conversation Archive extension: 043961bfe8500adfb6a3b99f22f33750eca70ffd0f83e49a2a855bce5a446185
- Installed plugin is still version 0.1.0 until the release update is verified.

## Next action
Finish source changes, run the complete local validation suite, update the private plugin to version 0.2.0, then perform the user-side archive smoke test and six-module web/desktop discovery checks.
