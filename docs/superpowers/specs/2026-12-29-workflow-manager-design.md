# Workflow Manager Design

Approved by the user on 2026-12-29.

## Problem and outcome
Make the user's two previous workflow systems available in ordinary ChatGPT conversations and provide a modular architecture for future workflows.

## Functional scope
- Central dispatcher and shared rules.
- Independent File Transfer, Project Continuity and Goal Manager modules.
- Workflow Authoring module for future expansion.
- Existing GitHub app dependency.
- Explicit and natural-language activation.
- Source-controlled manifests, skills, registry and tests.

## Non-functional requirements
- Small modules with explicit responsibilities.
- No credentials in source or archive.
- No unverified claims about tests, tool permissions or client compatibility.
- Project context remains in each project's own repository.
- ChatGPT-File-Transfer remains a file-transfer mechanism only.
- New modules can be added without modifying unrelated modules.

## Approaches
1. Selected: private standalone skills plugin connected to the existing GitHub app.
2. Deferred: cloud-hosted MCP application, until server-side actions or interactive views justify it.
3. Rejected as primary: Custom Instructions only, because of the character limit and lack of modular installation.

## Technical decisions
- Agent Plugins 1.0.
- Skills at plugin/skills/<name>/SKILL.md.
- Exact GitHub app dependency comes from the connector already present in the conversation.
- Private first release; no public submission.
- No separate MCP server in v0.1.

## Acceptance
See docs/ARCHITECTURE.md. Success requires plugin creation, component ingestion and real activation in regular ChatGPT on the user's account. Desktop compatibility is an independent check.
