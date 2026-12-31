# Active Goal — Workflow Manager v0.3.1

## Status
ACTIVE — 0.3.1 released; web staged-PDF reading confirmed on 0.3.0; desktop preflight activation and visual/OCR acceptance remain open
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
- [x] The source manifest is version 0.3.1 and preserves the existing plugin identity, GitHub app binding, title, descriptions and default prompts.
- [x] The existing private personal plugin was updated to version 0.3.1 without changing its plugin ID, scope, audience or App binding.
- [x] Plugin Creator read-back confirmed the 0.3.1 root and compatibility manifests, PDF Reader preflight skill and reference, and existing packaged workflow files.
- [x] Plugin Creator inventory contains all seven skill directories and 18 total files, with zero missing paths and zero size-limited paths.
- [x] A fresh ChatGPT web conversation listed all seven registered workflows, including PDF Reader; the current runtime skill catalog exposes the exact `pdf-reader` skill URI.
- [x] The installed plugin independently routed and completed a full staged-PDF text-reading request in a fresh ChatGPT web conversation; the user observed a seven-page page-by-page summary and extraction diagnostics.
- [x] PDF Reader source performs a same-operation runtime capability preflight before `fetch_file`; when parsing is unavailable or uncertain it stops before retrieval. The focused regression test passes.
- [ ] A fresh ChatGPT desktop conversation with installed 0.3.1 confirms that the preflight stops before `fetch_file` when no parser route is available.
- [ ] ChatGPT desktop provides a safe same-call in-memory execution route to decode and parse a staged PDF. The 0.3.0 attempt fetched the file but could not parse without moving large Base64 into ordinary conversation context.
- [ ] A PDF page is visually rendered from the original staged PDF and inspected for visual fidelity, diagrams and screenshots.
- [ ] Scanned-PDF OCR is tested with a real scanned PDF or explicitly accepted as unsupported for the release/runtime.
- [ ] End-to-end activation and action tests for File Transfer, PDF Reader, Project Continuity, Goal Manager, Workflow Authoring and Conversation Archive are exercised individually.
- [ ] The user completes one end-to-end Conversation Archive smoke test: Ctrl+P PDF export, local Python conversion, Markdown review, and verified repository filing.
## Constraints
- Keep the installed plugin private; no public directory submission.
- Source implementation remains on feature/workflow-manager-v0.1 until the user explicitly chooses integration; do not modify main.
- The installed plugin is version 0.3.1, release `splugrel_6b369176580c8191a2107a8f54e0efa2`.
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
- Source/test checkpoint run: https://github.com/harinandan31415-hub/Workflow-Manager/actions/runs/53000687770 (HEAD `bae2847a7d222cfa5ad91a1220455a939a9aeb12afd99110d7c835a03fd2d84a`).
- Previous branch-HEAD run: https://github.com/harinandan31415-hub/Workflow-Manager/actions/runs/53001587984 (HEAD `8d317453b32491ae5cf1e2b76b987a91c945f30b0e5045fd42ee2efb4489e0d4`; documentation-only commit).
- Preflight regression RED run: https://github.com/harinandan31415-hub/Workflow-Manager/actions/runs/53008123049 (expected failure before adding preflight).
- Final 0.3.1 source validation run: https://github.com/harinandan31415-hub/Workflow-Manager/actions/runs/53008642073 (HEAD `b808a0931ce803449260dd5228e8ecd116cc87fdb806811822c0ae8159719188`; 23 tests and structural validator passed).
- Unit tests: `Ran 23 tests in 0.008s`; `OK` on 0.3.1 source HEAD.
- Structural validator: `Workflow Manager validation PASSED: manifest, app binding, skills, module contract and registry are structurally valid.`
- The first CI attempt failed during checkout because the SHA-1-initialized runner could not fetch this repository's SHA-256-format object ID. CI was corrected to configure init.defaultObjectFormat sha256 before checkout; the subsequent run passed.
- Plugin Creator 0.3.1 read-back: 18 files, seven skill directories, zero missing paths and zero size-limited paths; both manifests report 0.3.1 and the preflight skill/reference are present.
- Fresh-chat web discovery: the user reports all seven workflows were listed and the `pdf-reader` runtime skill was exposed.
- Fresh-chat web operational acceptance: the user then requested a full read of the exact staged PDF without attaching it. The installed plugin reported all seven physical pages extracted and reviewed, provided a page-by-page summary and detailed extraction checks, and explicitly stated that visual rendering was not performed. This closes the web staged-PDF action criterion based on the user's observed result; it does not establish desktop compatibility or independent visual rendering.
- Staged-PDF re-fetch: private staging repo, branch `main`, exact existing path and blob SHA `81a1bafac118765238ea1200c86d1b7cabe65413fdbc5dd1540336b7d65fb98c`; Base64 decoded in memory to 382,839 bytes after removing line wrapping; `%PDF-1.4`; seven page objects and page-tree count 7. No Base64 was emitted and no source file was changed.
- Previous HEAD CI: run `53001587984` completed successfully; log confirms 22 tests (`Ran 22 tests in 0.008s`; `OK`) and the structural validator passed.
- Latest source validation: Actions run `53008642073` completed successfully on the 0.3.1 source/test checkpoint; log confirms 23 tests (`Ran 23 tests in 0.008s`; `OK`), the runtime-preflight regression test passed, and the structural validator passed.
- Fresh web PDF output reported 40 streams decoded, eight embedded Unicode font maps interpreted, zero stream decompression failures, two non-embedded image placeholders, no OCR required for the text-based fixture, and a page-break continuation across pages 6–7. These are recorded as user-observed plugin output, not independently re-run parser instrumentation.
- The returned result described the 64-character GitHub blob identifier as SHA-1. That algorithm label is inaccurate; the project records it as the GitHub blob SHA without a SHA-1 claim.
- Desktop attempt: the installed plugin located and fetched the exact staged PDF from private `ChatGPT-File-Transfer` `main`; it verified the same GitHub blob SHA, `Git LFS pointer: No`, and reported the original unchanged. The available desktop execution environment could not decode/parse the large Base64 response without moving it into ordinary conversation context. The response stopped safely; no new page extraction occurred in this desktop run.
- Real PDF test: fetch_file returned Base64 and GitHub blob SHA. Decoded original is 382,839 bytes, signature %PDF-1.4, seven pages. All seven pages had text extracted in memory.
- Visual page rendering and OCR have not been verified.
## Progress
- The PDF Reader source module was implemented with a dedicated skill, capability reference, dispatcher entry, registry entry, activation scenarios and unit tests.
- File Transfer now handles intake/transfers and delegates staged-PDF content analysis to PDF Reader.
- An Actions workflow was added for unit tests and structural validation. It configures Git SHA-256 before checkout, matching the repository's object format.
- The final validated 0.3.1 source/test checkpoint is `b808a0931ce803449260dd5228e8ecd116cc87fdb806811822c0ae8159719188`.
- The installed private personal plugin was updated to 0.3.1. Plugin Creator confirms both manifests, the preflight skill and reference, 18 files, zero missing paths and zero size-limited paths; existing ID, scope, audience, GitHub binding and prompts were preserved.
- A fresh ChatGPT web conversation listed all seven workflows, and the exact PDF Reader URI is available in the current runtime skill catalog.
- The installed plugin completed an explicit staged-PDF reading request in web and returned a seven-page summary with page-located findings and extraction diagnostics.
- Desktop 0.3.0 testing verified private GitHub retrieval and source identity only. Parsing did not run because the active desktop execution route could not keep the large Base64 response inside in-memory code execution; this is a partial result, not a full desktop read. Version 0.3.1 adds a preflight intended to stop before retrieving data; runtime confirmation is still pending.
- The private transfer repository's current metadata was independently rechecked as `private`, with `main` as its default branch.
- Visual page images/layout/screenshots remain unrendered; OCR was unnecessary for this text-based test PDF but scanned-PDF OCR remains untested.
- OCR is not treated as available or verified in this release/runtime.
- The source repository's actual GitHub visibility is PUBLIC; no change was made. The installed plugin's discoverability remains PRIVATE.
## Current checkpoint
- Repository: harinandan31415-hub/Workflow-Manager
- Working branch: feature/workflow-manager-v0.1
- Current source/test checkpoint: `b808a0931ce803449260dd5228e8ecd116cc87fdb806811822c0ae8159719188` (0.3.1 manifest and runtime preflight; 23 tests and validator passed).
- `main`: `043961bfe8500adfb6a3b99f22f33750eca70ffd0f83e49a2a855bce5a446185` (unchanged).
- Latest passing source Actions run: `53008642073` on checkpoint `b808a0931ce803449260dd5228e8ecd116cc87fdb806811822c0ae8159719188`.
- Installed plugin ID: `plugins_6b33a684ab38819197166667addf3e1a`.
- Installed version: `0.3.1`.
- Current installed release ID: `splugrel_6b369176580c8191a2107a8f54e0efa2`.
- Scope/audience: USER / PRIVATE.
## Next Action
In fresh ChatGPT web and desktop conversations, verify the updated 0.3.1 PDF Reader skill is active. Web should retain full staged-PDF text reading. Desktop without a same-operation parser should stop before `fetch_file` and report the limitation. Then investigate approved native visual rendering/OCR or document them as unsupported. Continue only on `feature/workflow-manager-v0.1`; never modify `main`.
