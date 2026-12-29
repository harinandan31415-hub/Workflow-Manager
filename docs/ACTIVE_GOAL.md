# Active Goal — Workflow Manager v0.1

## Status
ACTIVE — implementation and user-side activation verification

## Objective
Build, validate and install a modular private ChatGPT Workflow Manager plugin with a dispatcher, File Transfer, Project Continuity, Goal Manager and Workflow Authoring modules, integrated with the existing GitHub app.

## Definition of Done
- [x] Private GitHub source repository contains the approved architecture and implementation plan.
- [x] Dispatcher and four initial workflow modules are packaged.
- [x] Plugin manifest, GitHub app binding and bundled skills are structurally validated locally.
- [x] Five validator unit tests pass.
- [x] Private personal plugin is created; plugin ID and release URL are recorded.
- [x] Plugin Creator confirms all five skills and references are ingested, with no missing or size-limited files.
- [x] Plugin source is synchronized to the feature branch.
- [ ] User verifies explicit plugin invocation in a fresh regular ChatGPT web conversation.
- [ ] User verifies desktop operation separately, or records that the desktop client does not expose the plugin.
- [x] Regression matrix documents file-transfer boundaries and protected project branch rules.

## Constraints
- Keep the plugin private; no public directory submission.
- Initial implementation is skills-based and reuses the existing GitHub app; do not add a hosted MCP server without demonstrated need.
- ChatGPT-File-Transfer remains exclusively for file transfer.
- Project context belongs in each project's own repository.
- Merge Gems: only v1-next, never main.
- Scratch MCP: only v5-next, never main; PR #2 stays open/draft with base v5-foundation.
- Glasshouse: verify intended branch before edits.
- No credentials in source; no unverified success claims.

## Validation
- Local command: `python -m unittest discover -s tests -v` — 5 tests passed.
- Local command: `python tests/validate_plugin.py` — manifest, app binding, skills, module contract and registry passed.
- Plugin Creator file listing: 15 paths including five SKILL.md files and their references; missing_paths and size_limited_paths were empty.
- Plugin metadata: scope USER, discoverability PRIVATE, version 0.1.0.
- Client activation is not verifiable by repository or Plugin Creator tools; it requires a user-side check.

## Progress
- Architecture approved 2026-12-29.
- Plugin source and workflows implemented.
- Private plugin created and stored files inspected.
- Plugin Creator's returned source was copied into this feature branch.
- Current implementation branch: feature/workflow-manager-v0.1.

## Current checkpoint
Plugin ID: plugins_6b33a684ab38819197166667addf3e1a
Release ID: splugrel_6b33a685fa1881918caef9df87408c15
Plugin URL: https://chatgpt.com/plugins/plugins_6b33a684ab38819197166667addf3e1a
Current source checkpoint before this documentation/test sync: 910d7682e4d32834ea8ba31f5e585f4511974b6c9acc749958ed698bcf889727

## Next action
Verify the plugin opens and activates in a fresh regular ChatGPT web conversation; then test desktop separately. Record observed results before marking the goal complete.
