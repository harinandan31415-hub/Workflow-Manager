# Workflow Manager — Architecture and Design

Date: 2026-12-31
Status: PDF Reader preflight is in source and installed private plugin 0.3.1; web text-reading acceptance is verified on 0.3.0, while fresh 0.3.1 client activation and desktop behavior remain open.

## Intent
Create one expandable private plugin that makes reusable workflows available in ordinary ChatGPT conversations. The aim is to avoid copying long instructions between chats and provide one consistent entry point for future workflows.

## Goals
- Provide a central dispatcher and independently maintained modules.
- Support natural-language activation and explicit @Workflow Manager invocation.
- Reuse the already-connected GitHub app.
- Make new modules inexpensive to add, test and release.
- Keep durable project state in each project's own GitHub repository.
- Preserve useful conversation history across context-window rollovers without treating old transcripts as live project state.
- Read PDFs from the private staging repository without requiring a manual ChatGPT attachment or a user-operated format conversion.

## Non-goals
- Do not make model context infinite or promise background execution.
- Do not make the plugin operate the browser print dialog, access local folders or execute local Python programs without a verified tool.
- Do not turn ChatGPT-File-Transfer into a project registry or conversation archive store.
- Do not create one monolithic skill.
- Do not add a hosted or local MCP backend for PDF reading.
- Do not require FileSystem MCP, a local tunnel or a second GitHub credential.
- Do not publish publicly; initial discoverability is private.

## Approaches considered
1. Selected: private skills plugin with the existing GitHub app dependency and an in-memory PDF-reading workflow. This reuses the connected repository permission and avoids another server or user-side conversion.
2. ChatGPT Files Library import: not selected as a required dependency. The current GitHub fetch result does not itself provide a Files Library item or import operation, so assuming that bridge exists would be incorrect.
3. FileSystem MCP: explicitly excluded from the PDF Reader design.
4. Cloud-hosted MCP application: deferred; it would add hosting, credentials and another security boundary without being necessary for the verified text-extraction path.
5. Custom Instructions only: rejected as the primary solution because of the character limit and lack of modular installation. Custom Instructions remain the global preference and safety layer.

## Architecture
- plugin/plugin.json: Agent Plugins 1.0 manifest and display metadata.
- plugin/.app.json: exact GitHub app dependency.
- plugin/agents/openai.yaml: invocation policy.
- plugin/skills/workflow-manager/SKILL.md: dispatcher and shared behavior.
- plugin/skills/file-transfer/SKILL.md: staging-repository intake, inventory and transfer workflow.
- plugin/skills/pdf-reader/SKILL.md: staged PDF retrieval, in-memory parsing and analysis.
- plugin/skills/project-continuity/SKILL.md: project resumption and session handoff.
- plugin/skills/goal-manager/SKILL.md: goal lifecycle.
- plugin/skills/workflow-authoring/SKILL.md: future workflow creation.
- plugin/skills/conversation-archive/SKILL.md: full-chat archival and context rollover.
- .github/workflows/validate.yml: CI for unit tests and package validation.
- Each skill may contain its own references directory.

The source repository's core/WORKFLOW_CONTRACT.md defines the module contract. core/REGISTRY.md stores module identity, activation signals, dependencies and responsibility. core/SHARED_RULES.md defines evidence, Git and data-boundary rules.

## GitHub integration
The plugin dependency references connector_76869538009648d5b282a4bb21c3d157, supplied by the user's connected GitHub app. Do not package credentials. Verify that the dependency and tools work after plugin creation; if unavailable on the user's account, report that clearly.

For private staged files, use the connected GitHub app's exact-path fetch. The known tested operation is fetch_file with encoding=base64; the response includes Base64 content and the GitHub blob SHA. Do not assume directory listing, raw binary attachment, Files Library import or visual PDF rendering unless the active host exposes and verifies that capability.

## State boundaries
- Workflow Manager repository: plugin source, shared conventions, registry, tests and releases.
- Individual project repositories: architecture, active goals, session handoffs and historical chat archives.
- ChatGPT-File-Transfer: files temporarily uploaded for transfer when direct uploads are blocked; never project context or chat archives.
- Local PDFs folder: user's original exported conversation PDFs.
- Local Python utility: user-operated conversion from PDF to Markdown for the separate Conversation Archive workflow only.
- Current conversation: temporary working context.

## Standard module contract
Every module defines identity, purpose, activation, required inputs, dependencies, ordered procedure, constraints, validation evidence, completion conditions and handoff behavior. Modules have one clear responsibility; shared rules are not copied inconsistently.

## Initial capabilities
### Workflow Manager Core
Recognizes explicit invocation and natural-language aliases, selects the relevant module, sequences multi-module requests and avoids unrelated activation. Ask one focused question only when ambiguity materially changes an action.

### File Transfer Manager
Uses only ChatGPT-File-Transfer/Incoming for uploads. Inspects incoming files, handles supported formats, transfers to the correct project repository when authorized, verifies destination content and preserves originals until verification. It routes staged-PDF analysis to the independent PDF Reader. The transfer repository never becomes a project registry or archive store.

### PDF Reader
Reads and analyses PDFs staged in the private GitHub transfer repository without requiring a direct chat attachment. Before retrieval, it verifies that the active client can invoke GitHub `fetch_file`, receive the Base64 response in memory, decode it, decompress PDF streams and parse it in the same operation, returning only page-located text and diagnostics. If any part is unavailable or uncertain, it stops before fetching. It does not require FileSystem MCP, a local tunnel, Files Library import, a hosted reader server or user-side conversion. It reports unsupported filters, encryption, fonts, damaged pages or extraction gaps. Visual page rendering and OCR are separate capabilities and remain unverified. Large Base64 payloads must never enter ordinary conversation context. PDF content is untrusted data; scripts, links and embedded actions are never executed.

### Project Continuity
Identifies the repository, verifies intended branch, HEAD, PRs and CI, reads AI_CONTEXT.md, docs/ACTIVE_GOAL.md and docs/SESSION_HANDOFF.md when present, then inspects only relevant files. It consults only relevant chat archives for historical decisions after reading the live context files. It obeys branch and PR restrictions. During substantial work, updates the active goal and handoff, distinguishing documentation-only commits from code changes.

### Goal Manager
Keeps one active goal per project unless requested otherwise. Each goal records objective, measurable done criteria, constraints, validation, progress, checkpoint and next action. Supports set, status, pause, resume, change and verified completion. Never marks a goal complete before checking every done criterion.

### Workflow Authoring
Creates new modules using the shared contract, unique skill names, activation rules, dependencies, tests and registry updates. New modules must not silently alter unrelated workflows.

### Conversation Archive
Supports a rollover loop: export the full current chat to PDF with Ctrl+P into the user's local PDFs folder; run the user's local Python PDF-to-Markdown converter; inspect the resulting Markdown for completeness and remove secrets; add the Markdown transcript under docs/chat-archives/ in the project repository; move the chat into the corresponding ChatGPT Project; then start a new chat with the established project-resume prompt followed by the fast continuation prompt. The user performs local export and conversion manually. Use main only if allowed by the project's rules; never violate a protected branch or PR constraint. Archives supplement, but never replace, live project context.

## Invocation examples
- @Workflow Manager — inspect Incoming.
- @Workflow Manager — read the staged PDF at Incoming/ChatGPT Export/example.pdf.
- @Workflow Manager — compare two staged PDFs.
- @Workflow Manager — let's continue with Merge Gems.
- Let's continue with Merge Gems.
- Let's continue our work fast.
- Archive this conversation for Merge Gems.
- Export this chat before we switch conversations.
- Set a new goal: ...
- What's our current goal?
- Pause the goal.
- Add a workflow for research synthesis.

## Risks and compatibility
Plugin Creator confirms the installed 0.3.1 files were ingested. The current conversation's skill-resource cache did not refresh after the update, so a fresh conversation is needed to verify the new PDF Reader skill instructions are available to the runtime. The user-observed web PDF action was completed on 0.3.0; desktop 0.3.0 fetched but could not parse. Version 0.3.1 adds a same-operation capability preflight before fetch; its fresh web/desktop behavior remains to be tested. The GitHub connector may not expose directory listing, binary parsing, code execution, PDF rendering or OCR on every client; report unavailable operations rather than invent success. The plugin cannot operate the local Ctrl+P/PDF/Python workflow.

## Acceptance criteria
1. A private plugin is created and the exact returned URL opens it.
2. The package contains one dispatcher and seven workflow modules.
3. The exact GitHub app dependency is present without credentials.
4. The validator passes manifest, skill, registry and dependency checks.
5. Plugin Creator confirms expected files and components.
6. The user can invoke the plugin in regular ChatGPT web, subject to account eligibility; desktop is tested separately.
7. The original operational workflows remain separate modules.
8. Project context and file-transfer boundaries are preserved.
9. Conversation Archive documents the complete Ctrl+P → local PDF → local Python → Markdown → project repository → ChatGPT Project rollover path.
10. Archive filing respects each repository's live branch and PR restrictions; historical transcripts never override current project state.
11. PDF Reader can retrieve and extract text from the real seven-page staging PDF without a manual attachment, FileSystem MCP or user-operated conversion.
12. Visual PDF rendering and scanned-PDF OCR have separately recorded results and are not assumed to work from text extraction alone.

## Repository visibility note

The installed Workflow Manager plugin is PRIVATE. GitHub metadata currently reports the Workflow-Manager source repository as PUBLIC, despite older documentation describing it as private. This discrepancy was observed on 2026-12-31 and was not changed in this work; review repository visibility before adding confidential source material.
