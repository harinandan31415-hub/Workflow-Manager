# Active Goal — Workflow Manager v0.1

## Status
ACTIVE

## Objective
Build, validate and install a modular private ChatGPT Workflow Manager plugin with a central dispatcher, File Transfer, Project Continuity, Goal Manager and Workflow Authoring modules, integrated with the user's existing GitHub app.

## Definition of Done
- [ ] Private GitHub source repository contains architecture, plugin source, registry and tests.
- [ ] Manifest and all bundled skills pass the local validator.
- [ ] GitHub app dependency uses the verified app ID and contains no credentials.
- [ ] Private plugin is created successfully and its exact URL is recorded.
- [ ] Plugin Creator confirms the expected package components.
- [ ] A fresh regular ChatGPT web conversation can invoke the plugin on the user's account.
- [ ] Desktop compatibility is separately tested or explicitly left pending.
- [ ] File-transfer and project-state boundaries and protected branch rules have regression coverage.

## Constraints
- Private plugin; no public directory submission.
- Skills-based first release using existing GitHub app; no hosted MCP server without demonstrated need.
- ChatGPT-File-Transfer remains exclusively for file transfer.
- Merge Gems: only v1-next, never main.
- Scratch MCP: only v5-next, never main; PR #2 stays open/draft with base v5-foundation.
- Glasshouse: verify intended branch before edits.
- No credentials in the repo; no unverified success claims.

## Validation
- Run python tests/validate_plugin.py.
- Inspect archive layout, manifests and referenced assets.
- Verify plugin creation result and plugin file listing.
- Exercise activation scenarios for every module.
- Test web and desktop separately.

## Progress
- Architecture approved 2026-12-29.
- Private repository discovered and verified.
- Architecture and plan are being recorded before implementation.

## Checkpoint
Starting main HEAD: 14b011ec76606e7eaaf52875fd4f31b200768ede55b3f1ab272e98d8ecc1eba6. Plugin source has not yet been created.

## Next action
Review the implementation plan, then implement package foundation, dispatcher, workflow modules and validation.
