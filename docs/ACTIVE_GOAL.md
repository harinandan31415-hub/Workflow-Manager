# Active Goal — Workflow Manager v0.3

## Status
ACTIVE — PDF Reader module source integration and runtime acceptance

## Objective
Maintain and validate the private modular ChatGPT Workflow Manager plugin, including seven independent workflows and a PDF Reader that can retrieve and analyse PDFs directly from the private GitHub staging repository without manual chat attachment, user-side conversion or FileSystem MCP.

## Definition of Done
- [x] Private GitHub source repository contains the approved architecture and implementation plan.
- [x] Dispatcher and original four workflow modules are packaged.
- [x] Plugin manifest, GitHub app binding and bundled skills are structurally validated locally.
- [x] Original five validator tests passed on the initial package.
- [x] Private personal plugin is created; plugin ID and release URL are recorded.
- [x] Plugin Creator confirms all original skills and references are ingested.
- [x] User verifies original five-module registry discovery in ChatGPT web and desktop (2026-12-29).
- [x] Regression matrix documents file-transfer boundaries and protected project branch rules.
- [x] Conversation Archive module is added to the source dispatcher, registry, continuity workflow and package.
- [x] Eight baseline unit-test methods were executed directly on the prior source checkpoint.
- [x] Structural validator passed on the prior source checkpoint.
- [x] Installed private plugin updated to version 0.2.0; Plugin Creator confirmed six skills, no missing paths and no size-limited paths.
- [x] PDF Reader module specification, dedicated skill, references, dispatcher route, registry entry and activation scenarios are added to the source package.
- [x] Real staged PDF retrieved from the private GitHub repository as Base64; original PDF signature, 382,839-byte decoded size, seven-page structure and GitHub blob SHA verified.
- [x] Text extracted from all seven pages of the real PDF in memory without direct attachment, a derived document, or FileSystem MCP.
- [ ] New PDF Reader tests and the complete Workflow Manager validator pass on the exact committed source checkpoint.
- [ ] Visual rendering of a PDF page is verified from the original staged PDF; text extraction alone does not satisfy this criterion.
- [ ] Scanned-PDF OCR capability is either tested or explicitly documented as unsupported in the active runtime.
- [ ] Installed private plugin is updated to source version 0.3.0 and Plugin Creator confirms all seven skills and references are ingested.
- [ ] User confirms seven-module discovery and a staged-PDF read in ChatGPT web; desktop is tested separately.
- [ ] User completes one end-to-end Conversation Archive smoke test: Ctrl+P PDF export, local Python conversion, Markdown review, and verified repository filing.
- [ ] End-to-end action tests for File Transfer, PDF Reader, Project Continuity, Goal Manager, Workflow Authoring and Conversation Archive are exercised individually.

## Constraints
- Keep the plugin private; no public directory submission.
- Source implementation remains on feature/workflow-manager-v0.1 until the user explicitly chooses integration; do not modify main.
- The installed plugin remains at 0.2.0 until a separate, verified 0.3.0 release is completed.
- PDF Reader uses the existing GitHub app and supported in-memory ChatGPT code execution only. Do not use FileSystem MCP, a local tunnel, new credentials or a hosted PDF MCP service.
- Do not emit large Base64 payloads into conversation text. If the active runtime cannot orchestrate GitHub fetch and in-memory parsing safely, stop and report the blocker.
- Visual rendering and OCR are distinct capabilities; never claim either based only on text extraction.
- Local PDF export and PDF-to-Markdown conversion for Conversation Archive remain user-operated.
- Project archives belong under docs/chat-archives/ in the relevant project repository, not in ChatGPT-File-Transfer.
- Use main for an archive only when the project's own rules permit it. Merge Gems remains v1-next only, never main. Scratch MCP remains v5-next only, never main; PR #2 remains OPEN + DRAFT with base v5-foundation.
- Project context belongs in each project's own repository.
- Glasshouse: verify intended branch before edits.
- No credentials in source; no unverified success claims.

## Validation
- Prior source checkpoint: eight unit-test methods invoked directly — all passed (five validator tests plus three archive contract tests).
- Prior source checkpoint: `python tests/validate_plugin.py` passed.
- The Python tool's unittest discovery CLI wrapper failed during its own argument/discovery handling in the earlier environment; standard discovery was not claimed as passing.
- Installed plugin 0.2.0: Plugin Creator confirmed six skill files, zero missing paths and zero size-limited paths.
- GitHub Actions returned zero workflow runs and zero check runs on the prior checkpoint; no CI pass is claimed.
- Current real-PDF test: `fetch_file` returned Base64 and GitHub blob SHA. Decoded original is 382,839 bytes, signature `%PDF-1.4`, seven pages. All seven pages had text extracted in memory.
- Visual page rendering, OCR, new source tests, plugin release and user-side client acceptance remain separate open checks.

## Progress
- Original five-module package created and installed.
- User verified five-module registry discovery in regular ChatGPT web and desktop on 2026-12-29.
- User-established rollover flow is documented: Ctrl+P to local PDF, local Python conversion to Markdown, review and secret removal, archive in project repo, move chat into matching ChatGPT Project, then resume in a new chat.
- Conversation Archive skill added; Project Continuity now reads live context first and selectively consults relevant archives.
- Native PDF handoff had previously been documented as a Files Library import route; real connector testing showed that the GitHub fetch result alone does not provide a Files Library item, so that dependency was removed rather than assumed.
- On 2026-12-31, the exact test PDF was retrieved from `harinandan31415-hub/ChatGPT-File-Transfer` `main`, path `Incoming/ChatGPT Export/Build PDF Exporter Extension — PDF (Our Tool 2).pdf`.
- In-memory decoding verified the original PDF header, seven-page structure and blob identity. Text was extracted from all seven pages, including the exporter's requirements, v0.2.0 changes, test counts and open live-browser verification.
- A dedicated PDF Reader module is being added to Workflow Manager. It explicitly avoids FileSystem MCP, does not create a converted deliverable and keeps visual rendering/OCR claims separate from text extraction.
- Existing six modules remain separate; File Transfer Manager routes PDF content analysis to PDF Reader.

## Current checkpoint
- Repository: harinandan31415-hub/Workflow-Manager
- Working branch: feature/workflow-manager-v0.1
- Pre-change feature HEAD: 1ae2d12e721fa53a2f208a7036ca57c55666ea9bdb2b424dd972d427c51f2b22
- main remains at: 043961bfe8500adfb6a3b99f22f33750eca70ffd0f83e49a2a855bce5a446185
- Installed plugin ID: plugins_6b33a684ab38819197166667addf3e1a
- Installed version: 0.2.0
- Current installed release ID: splugrel_6b34d09ec2a08191ae5d7b05ba5d2066
- Intended source package version: 0.3.0

## Next Action
Complete source validation and verify the branch commit. Then update the private installed plugin to 0.3.0 only after package ingestion is checked; separately test visual rendering and seven-module activation in web and desktop.
