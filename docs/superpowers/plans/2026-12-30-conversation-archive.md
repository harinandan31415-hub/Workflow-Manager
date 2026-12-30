# Conversation Archive — Implementation Plan

**Goal:** Add a modular Workflow Manager capability for preserving full chat history as project-local Markdown and continuing in a fresh ChatGPT conversation.

**Architecture:** Add a Conversation Archive skill, route it through the dispatcher, update Project Continuity so it reads archives selectively after live project context, and update shared policy, registry, tests and release metadata.

## Constraints
- Keep all source changes on feature/workflow-manager-v0.1 until the user explicitly chooses integration.
- Do not write this Workflow Manager extension to main.
- The user operates Ctrl+P, the local PDFs folder and the local Python conversion tool.
- Archive under docs/chat-archives/ in the relevant project repository, but never violate that project's branch restrictions.
- Merge Gems remains v1-next only; Scratch MCP remains v5-next only with PR #2 open/draft and base v5-foundation.
- Do not store secrets or claim local conversion is complete without evidence.

## Tasks
- [x] Define the rollover process and authority boundaries.
- [x] Add Conversation Archive as an independent skill and register it.
- [x] Route archive requests through the dispatcher.
- [x] Update Project Continuity to consult relevant historical transcripts only after live context.
- [x] Update shared contract, architecture and project context.
- [x] Add manual activation and regression scenarios.
- [x] Add unit tests for archive-workflow invariants.
- [x] Run all eight test methods (five existing validator cases and three new archive cases); all passed when invoked directly.
- [x] Run the structural package validator; passed.
- [x] Commit source and documentation changes to feature/workflow-manager-v0.1.
- [x] Update the private installed plugin to version 0.2.0; verify six skills, no missing files and no size-limited files.
- [ ] User performs a full archive rollover smoke test and confirms six-module web/desktop discovery.

## Validation expectations
- Eight direct test-method invocations passed. The Python runtime's unittest discovery CLI wrapper failed due environment-level argument/discovery handling, so no standard discovery pass is claimed.
- Structural validator passed for manifest, GitHub app binding, all skills, contract and registry.
- Plugin Creator verified the current release's six skills and absence of missing/size-limited files.
- GitHub Actions reported no workflow runs and check-runs reported no checks.
- Main remained unchanged; source work stays on feature/workflow-manager-v0.1.
