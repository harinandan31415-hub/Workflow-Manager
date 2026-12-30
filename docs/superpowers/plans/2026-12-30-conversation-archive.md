# Conversation Archive — Implementation Plan

**Goal:** Add a modular Workflow Manager capability for preserving full chat history as project-local Markdown and continuing in a fresh ChatGPT conversation.

**Architecture:** Add a Conversation Archive skill, route it through the dispatcher, update Project Continuity so it reads archives selectively after live project context, and update shared policy, registry, tests and release metadata.

**Constraints**
- Keep all source changes on feature/workflow-manager-v0.1 until the user explicitly chooses integration.
- Do not write this Workflow Manager extension to main.
- The user operates Ctrl+P, the local PDFs folder and the local Python conversion tool.
- Archive under docs/chat-archives/ in the relevant project repository, but never violate that project's branch restrictions.
- Merge Gems remains v1-next only; Scratch MCP remains v5-next only with PR #2 open/draft and base v5-foundation.
- Do not store secrets or claim local conversion is complete without evidence.

## Tasks
- [x] Define the six-step context rollover process and authority boundaries.
- [x] Add Conversation Archive as an independent skill and register it.
- [x] Route archive requests from the central dispatcher.
- [x] Update Project Continuity to consult only relevant historical transcripts.
- [x] Update shared contract, architecture and project context.
- [x] Add manual activation and regression scenarios.
- [x] Add a unit test for archive-workflow invariants.
- [ ] Run all Python unit tests and the structural package validator from a local checkout.
- [ ] Commit source and documentation changes to feature/workflow-manager-v0.1.
- [ ] Update the private installed plugin to version 0.2.0 and verify all six skills were ingested.
- [ ] User performs a full archive rollover smoke test and confirms web/desktop discovery.

## Validation expectations
- Unit tests and structural validator must pass on the exact source checkpoint.
- Inspect changed files and commit metadata after the GitHub write.
- Confirm the feature branch moved by fast-forward from the recorded parent; main remains unchanged.
- Confirm Plugin Creator's returned release ID and file listing; do not infer installation from the source commit.
