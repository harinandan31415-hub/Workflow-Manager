# Workflow Manager — AI Context

## Purpose
Maintain the modular private Workflow Manager plugin and make its reusable workflows available in supported ChatGPT conversations.

## Repository rules
- Source repository: harinandan31415-hub/Workflow-Manager.
- GitHub currently reports this source repository as PUBLIC (verified 2026-12-31); earlier notes describing it as private are stale. Do not change visibility without explicit authorization. The installed plugin remains PRIVATE.
- Keep implementation work on feature/workflow-manager-v0.1 until the user explicitly chooses integration.
- Do not commit implementation work to main.
- Read docs/ACTIVE_GOAL.md and docs/SESSION_HANDOFF.md when resuming.
- Plugin source lives under plugin/; module contract and registry live under core/.

## Architecture
- Agent Plugins 1.0 private personal plugin.
- One dispatcher skill plus independent workflow skills.
- Exact existing GitHub connector binding lives in plugin/.app.json; never store credentials.
- Existing plugin URL and release IDs are recorded in docs/SESSION_HANDOFF.md.
- Installed plugin version is 0.3.1; current release ID is splugrel_6b369176580c8191a2107a8f54e0efa2.
- A GitHub source commit does not update the installed plugin; update the release explicitly and verify file ingestion.
- CI lives in .github/workflows/validate.yml and must configure Git SHA-256 object format before checkout.

## Modules
- workflow-manager: routing and shared behavior.
- file-transfer: dedicated ChatGPT-File-Transfer repository only; handles repository intake, inventory and transfers.
- pdf-reader: reads and analyses PDFs directly from private GitHub staging using the existing GitHub app and in-memory PDF processing; preflights same-operation binary processing before fetch; does not depend on FileSystem MCP or manual chat attachments.
- project-continuity: resumes work from each project's own GitHub repository.
- goal-manager: one active GitHub-backed goal per project.
- workflow-authoring: creates future modules using core/WORKFLOW_CONTRACT.md.
- conversation-archive: guides full-chat PDF export, user-operated local PDF-to-Markdown conversion, safe project-repository filing and chat rollover.

## Native staged-PDF reading
- The PDF Reader is a Workflow Manager skill, not a separate MCP server.
- Use the existing connected GitHub app to fetch an exact repository path as Base64, then decode and parse the original bytes in memory in a supported ChatGPT code-execution environment without emitting the Base64 into the conversation.
- Keep parsing in memory. Do not require FileSystem MCP, Files Library import, a local tunnel, a hosted MCP backend, or user-side conversion.
- PDF text extraction was verified on the seven-page staged PDF named in docs/ACTIVE_GOAL.md on 2026-12-31. The exact source byte count, GitHub blob SHA and page-extraction scope are recorded there.
- Fresh ChatGPT web acceptance is verified for 0.3.0: the installed plugin listed all seven workflows and completed an explicit staged-PDF text-reading request without a direct attachment. A subsequent desktop 0.3.0 test fetched the private GitHub blob but could not decode/parse it safely. Source 0.3.1 and the installed 0.3.1 package now require a same-operation capability preflight before fetch. The fresh-desktop expected-stop behavior and full desktop parsing remain unverified. Visual page rendering and scanned-PDF OCR remain unverified.
- If the active runtime cannot safely retrieve and parse the binary in memory, stop. Never dump large Base64 into conversation context or guess a substitute file path.

## Standard conversation rollover
When a project chat is approaching its context limit, the user's established workflow is:
1. Use Ctrl+P in the chat and save the complete conversation as a PDF in the local PDFs folder.
2. Run the user's local Python PDF-to-Markdown tool and produce a Markdown transcript.
3. Check that the Markdown contains the full conversation, then remove secrets and information that should not be committed.
4. Add the Markdown file to docs/chat-archives/ in the project repository. Use main only when that project's branch rules permit it; never bypass a protected-branch or project-specific restriction.
5. Move the finished conversation into the matching ChatGPT Project.
6. Start a new chat with "Let's continue with [project]"; then use "Let's continue our work fast" to resume the active goal.

The local PDF export and Python conversion are user-operated. The plugin cannot press Ctrl+P, inspect local folders, or execute the user's local Python utility. Do not claim those steps are complete without confirmation. The PDF remains in the user's local PDFs folder; the Markdown transcript is the project-repository archive.

## Archive authority and boundaries
- Project repositories remain the durable source of truth for live code, branch state, active goals and handoffs.
- Conversation archives are historical context only. Verify decisions against the current repository and project context files before acting.
- Read only relevant archive files; do not load every transcript by default.
- Never archive credentials, tokens or secrets.
- ChatGPT-File-Transfer is ONLY for transferring files/folders when direct uploads are blocked; it is not a conversation archive store or project registry.
- For Merge Gems, never modify main; work only on v1-next.
- For Scratch MCP, never modify main; work only on v5-next. PR #2 stays OPEN + DRAFT with base v5-foundation.
- For Glasshouse, verify the intended branch before edits.
- Project-specific context belongs in its own project repository.
- Preserve uploaded originals until a transfer destination has been verified.
- Do not store secrets or credentials in source or plugin.
- Never claim tests, permissions, activation or client compatibility without current evidence.

## Validation
Run `python -m unittest discover -s tests -v` and `python tests/validate_plugin.py`.

## Current PDF Reader acceptance
- The existing private personal plugin was updated to 0.3.1; Plugin Creator read-back confirms seven workflows, 18 files, zero missing paths and zero size-limited paths. Both manifests report 0.3.1, and the PDF Reader preflight skill/reference are present.
- A fresh ChatGPT web conversation listed all seven workflows and exposed the exact `skills://plugins/workflow-manager/pdf-reader` URI. In a subsequent explicit request, the installed 0.3.0 plugin fetched and processed the staged seven-page PDF in memory, returning page-by-page summaries and extraction diagnostics without a direct attachment. This is user-observed web end-to-end acceptance. The desktop 0.3.0 test fetched the same exact private blob and confirmed it was not an LFS pointer, but execution stopped before decoding/parsing. Version 0.3.1 adds a same-operation capability preflight before fetch; a fresh client smoke test is still required to confirm the updated runtime behavior.
- GitHub Actions run `53000687770` passed on source/test checkpoint `bae2847a7d222cfa5ad91a1220455a939a9aeb12afd99110d7c835a03fd2d84a`: 22 tests and the structural validator passed.
- Preflight regression RED run `53008123049` failed as expected because the new preflight section was absent.
- Final 0.3.1 source run `53008642073` passed on HEAD `b808a0931ce803449260dd5228e8ecd116cc87fdb806811822c0ae8159719188`: 23 tests and the structural validator passed.
- Actions run `53001587984` passed on documentation-only HEAD `8d317453b32491ae5cf1e2b76b987a91c945f30b0e5045fd42ee2efb4489e0d4`: 22 unit tests and the structural validator passed.
- Latest Actions run `53004446758` passed on documentation-only HEAD `266714218f44bc7e280bea5a785f3092f7bd434f6222d6dbc544e72f3334d8df`: 22 unit tests and the structural validator passed.
- Visual PDF page rendering and scanned-PDF OCR remain unverified. The current conversation's skill-resource cache did not refresh after plugin update, despite Plugin Creator confirming package ingestion; verify the updated skill in a fresh chat.
