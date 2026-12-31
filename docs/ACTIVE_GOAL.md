# Active Goal — Workflow Manager v0.3

## Status
ACTIVE — 0.3.0 released; runtime/client acceptance and visual PDF capability remain open
## Objective
Maintain and validate the private modular ChatGPT Workflow Manager plugin, including seven independent workflows and a PDF Reader that can retrieve and analyse PDFs directly from the private GitHub staging repository without manual chat attachment, user-side conversion or FileSystem MCP.

## Definition of Done
- [x] Workflow Manager's modular source architecture, dispatcher, module registry and supporting contract are maintained in its source repository.
- [x] Seven independent workflow skills are packaged: Workflow Manager Core, File Transfer, PDF Reader, Project Continuity, Goal Manager, Workflow Authoring and Conversation Archive.
- [x] PDF Reader is integrated into the dispatcher and packaged registry; File Transfer routes staged PDF content requests to it.
- [x] The exact connected GitHub app binding is preserved without embedding credentials.
- [x] A real PDF from ChatGPT-File-Transfer was retrieved as Base64, decoded in memory and verified as a 382,839-byte PDF 1.4 file with seven pages.
- [x] Text was extracted from all seven pages of the real PDF without a direct chat attachment, Files Library import, FileSystem MCP or user-side format conversion.
- [x] The SHA-256 Git object-format requirement is handled in CI before checkout.
- [x] GitHub Actions run 53000687770 passed on source/test checkpoint bae2847a7d222cfa5ad91a1220455a939a9aeb12afd99110d7c835a03fd2d84a: all 22 unit tests passed and python tests/validate_plugin.py passed.
- [x] The source manifest is version 0.3.0 and preserves the existing plugin identity, GitHub app binding, title, descriptions and default prompts.
- [x] The existing private personal plugin was updated to version 0.3.0 without changing its plugin ID, scope, audience or App binding.
- [x] Plugin Creator read-back confirmed the 0.3.0 root and compatibility manifests, PDF Reader skill and reference, dispatcher route, packaged registry entry and File Transfer route.
- [x] Plugin Creator inventory contains all seven skill directories and 18 total files, with zero missing paths and zero size-limited paths.
- [ ] The current ChatGPT runtime skill catalog exposes pdf-reader in a fresh conversation; this conversation's catalog refresh still lists only the six previous Workflow Manager skills.
- [ ] The user confirms seven-module discovery and a staged-PDF text read in regular ChatGPT web; desktop is tested separately.
- [ ] A PDF page is visually rendered from the original staged PDF and inspected for visual fidelity, diagrams and screenshots.
- [ ] Scanned-PDF OCR is tested with a real scanned PDF or explicitly accepted as unsupported for the release/runtime.
- [ ] End-to-end activation and action tests for File Transfer, PDF Reader, Project Continuity, Goal Manager, Workflow Authoring and Conversation Archive are exercised individually.
- [ ] The user completes one end-to-end Conversation Archive smoke test: Ctrl+P PDF export, local Python conversion, Markdown review, and verified repository filing.
## Constraints
- Keep the installed plugin private; no public directory submission.
- Source implementation remains on feature/workflow-manager-v0.1 until the user explicitly chooses integration; do not modify main.
- The installed plugin is version 0.3.0, release splugrel_6b36848192908191878328232659268e.
- PDF Reader uses the existing GitHub app and supported in-memory ChatGPT code execution only. Do not use FileSystem MCP, a local tunnel, new credentials or a hosted PDF MCP service.
- Do not emit large Base64 payloads into conversation text. If the active runtime cannot orchestrate GitHub fetch and in-memory parsing safely, stop and report the blocker.
- Visual rendering and OCR are distinct capabilities; never claim either based only on text extraction.
- Local PDF export and PDF-to-Markdown conversion for Conversation Archive remain user-operated.
- Project archives belong under docs/chat-archives/ in the relevant project repository, not in ChatGPT-File-Transfer.
- Merge Gems remains v1-next only, never main. Scratch MCP remains v5-next only, never main; PR #2 remains OPEN + DRAFT with base v5-foundation.
- Glasshouse: verify intended branch before edits.
- No credentials in source; no unverified success claims.
- GitHub currently reports the Workflow-Manager source repository as PUBLIC (observed 2026-12-31), although the installed plugin is PRIVATE. No visibility change was made. Review the repository setting before adding confidential material.
## Validation
- GitHub Actions run: https://github.com/harinandan31415-hub/Workflow-Manager/actions/runs/53000687770.
- Run head SHA: bae2847a7d222cfa5ad91a1220455a939a9aeb12afd99110d7c835a03fd2d84a.
- Unit tests: Ran 22 tests; OK.
- Structural validator: Workflow Manager validation PASSED: manifest, app binding, skills, module contract and registry are structurally valid.
- The first CI attempt failed during checkout because the SHA-1-initialized runner could not fetch this repository's SHA-256-format object ID. CI was corrected to configure init.defaultObjectFormat sha256 before checkout; the subsequent run passed.
- Plugin Creator 0.3.0 read-back: 18 files, seven skills, no missing paths, no size-limited paths.
- Runtime skill catalog in this conversation: six Workflow Manager skill URIs are returned; pdf-reader is not currently listed. Fresh-chat and web/desktop acceptance remain open.
- Real PDF test: fetch_file returned Base64 and GitHub blob SHA. Decoded original is 382,839 bytes, signature %PDF-1.4, seven pages. All seven pages had text extracted in memory.
- Visual page rendering and OCR have not been verified.
## Progress
- The PDF Reader source module was implemented with a dedicated skill, capability reference, dispatcher entry, registry entry, activation scenarios and unit tests.
- File Transfer now handles intake/transfers and delegates staged-PDF content analysis to PDF Reader.
- An Actions workflow was added for unit tests and structural validation. It configures Git SHA-256 before checkout, matching the repository's object format.
- The final validated source/test checkpoint is bae2847a7d222cfa5ad91a1220455a939a9aeb12afd99110d7c835a03fd2d84a.
- The installed private personal plugin was updated to 0.3.0. Plugin Creator confirms the PDF Reader skill and references were ingested alongside the six existing skills.
- In this current conversation, the Plugin Creator source inventory shows seven installed skills but the runtime skill catalog has not yet surfaced the new PDF Reader URI. This needs a fresh-chat/client refresh, not a guessed skill URI.
- The sample PDF's text content was fully extracted in memory; its visual layout and screenshots have not been rendered.
- OCR is not treated as available or verified in this release/runtime.
- The source repository's actual GitHub visibility is PUBLIC; no change was made. The installed plugin's discoverability remains PRIVATE.
## Current checkpoint
- Repository: harinandan31415-hub/Workflow-Manager
- Working branch: feature/workflow-manager-v0.1
- Last fully tested source/test checkpoint: bae2847a7d222cfa5ad91a1220455a939a9aeb12afd99110d7c835a03fd2d84a
- main: 043961bfe8500adfb6a3b99f22f33750eca70ffd0f83e49a2a855bce5a446185 (unchanged)
- Latest passing Actions run: 53000687770
- Installed plugin ID: plugins_6b33a684ab38819197166667addf3e1a
- Installed version: 0.3.0
- Current installed release ID: splugrel_6b36848192908191878328232659268e
- Scope/audience: USER / PRIVATE
## Next Action
In a fresh ChatGPT conversation, rediscover Workflow Manager skills and verify PDF Reader discovery and staged-PDF reading in web; test desktop separately. Then investigate verified PDF visual rendering and decide whether OCR remains unsupported. Keep the source branch unchanged unless a verified defect or new requirement warrants another commit.
