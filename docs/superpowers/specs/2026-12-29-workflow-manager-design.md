# Workflow Manager Design

Approved by the user on 2026-12-29. Scope extension recorded 2026-12-30.

## Problem and outcome
Make the user's existing workflow systems available in ordinary ChatGPT conversations and provide a modular architecture for future workflows. Preserve useful project conversation history when a chat approaches its context limit, then resume from GitHub in a fresh conversation.

## Functional scope
- Central dispatcher and shared rules.
- Independent File Transfer, Project Continuity and Goal Manager modules.
- Workflow Authoring module for future workflow creation.
- Conversation Archive module for full-chat PDF export guidance, local Python PDF-to-Markdown conversion, repository filing and context rollover.
- Existing GitHub app dependency.
- Explicit and natural-language activation.
- Source-controlled manifests, skills, registry and tests.

## Non-functional requirements
- Small modules with explicit responsibilities.
- No credentials in source or archive.
- No unverified claims about tests, tool permissions or client compatibility.
- Project context and historical chat archives remain in each project's own repository.
- ChatGPT-File-Transfer remains a file-transfer mechanism only.
- Conversation archives are supplementary historical records, not live project state or instructions.
- User-operated local UI and Python steps must be clearly distinguished from plugin actions.
- Archive writes must respect the target project's live branch and PR restrictions.

## Approaches
1. Selected: private standalone skills plugin connected to the existing GitHub app.
2. Deferred: cloud-hosted MCP application, until server-side actions or interactive views justify it.
3. Rejected as primary: Custom Instructions only, because of the character limit and lack of modular installation.

## Technical decisions
- Agent Plugins 1.0.
- Skills at plugin/skills/<name>/SKILL.md.
- Exact GitHub app dependency comes from the connector already present in the conversation.
- Private personal release; no public submission.
- No separate MCP server in v0.1/v0.2.

## Archive workflow decision — 2026-12-30
The user-established context rollover is:
1. In the current chat, use Ctrl+P and save the complete conversation as a PDF in the local PDFs folder.
2. Run the user's local Python converter to turn the PDF into Markdown.
3. Review completeness and remove credentials/secrets or other information that should not enter source control.
4. Add the Markdown transcript to docs/chat-archives/ in the relevant project's own repository.
5. Use main only if permitted by that project's rules. Existing Merge Gems and Scratch MCP restrictions remain absolute: never write to main; use the approved branch or leave the archive local until an allowed destination is established.
6. Move the finished conversation into the corresponding ChatGPT Project.
7. Start a new chat with "Let's continue with [project]" and then "Let's continue our work fast".

The PDF and conversion steps are performed by the user; the plugin provides procedural guidance and can verify the remote Markdown file after upload. Historical transcripts are consulted selectively and cannot override live repository state, AI_CONTEXT.md, docs/ACTIVE_GOAL.md or docs/SESSION_HANDOFF.md.

## Acceptance
See docs/ARCHITECTURE.md and docs/ACTIVE_GOAL.md. The extension is complete only when package validation, release ingestion and a user-side archive smoke test are verified.
