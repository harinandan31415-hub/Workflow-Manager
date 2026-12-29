# Session Handoff — Workflow Manager

Updated: 2026-12-29

## Current state
- Private repository: https://github.com/harinandan31415-hub/Workflow-Manager
- Default branch: main
- Starting HEAD: 14b011ec76606e7eaaf52875fd4f31b200768ede55b3f1ab272e98d8ecc1eba6
- Approved architecture: private skills plugin with central dispatcher and separate workflow modules, reusing the existing GitHub app.
- No plugin code or release has been created yet.

## Approved scope
- Workflow Manager Core
- File Transfer Manager
- Project Continuity
- Goal Manager
- Workflow Authoring
- Future modules added through a shared contract and registry.

## Boundaries
- Workflow Manager repository stores plugin source and shared workflow definitions.
- Each project repository stores its own project context and active goal.
- ChatGPT-File-Transfer remains exclusively a file-transfer repository.
- Preserve Merge Gems, Scratch MCP and Glasshouse branch rules in AI_CONTEXT.md.

## Decisions
- Skills-based first release; no hosted MCP server yet.
- Existing GitHub app dependency, no credentials.
- Source commit and installed-plugin release are separate.
- Bundled-skill availability and the GitHub app binding must be tested on the user's Free account.

## Validation
- Private repo, permissions, default branch and initial HEAD verified.
- Architecture and implementation plan are documentation-only changes.
- Plugin packaging, file validation, app binding, web activation and desktop activation remain untested.

## Next action
Review docs/superpowers/plans/2026-12-29-workflow-manager-v0-1.md. After approval, implement and validate the package, create the private plugin, then test web and desktop use.
