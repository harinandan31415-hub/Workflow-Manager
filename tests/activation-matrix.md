# Workflow Manager Activation and Regression Matrix

These are manual conversational acceptance scenarios. Structural tests do not prove model routing or client availability.

| Scenario | Example message | Expected module | Expected behavior |
|---|---|---|---|
| Explicit dispatcher | @Workflow Manager, show available workflows. | workflow-manager | List seven modules; no unrelated side effect. |
| File intake | Files uploaded. Please inspect Incoming. | file-transfer | Inventory Incoming when supported; do not ask for filenames first if the listing action exists. |
| Staged PDF reading | Read Incoming/ChatGPT Export/example.pdf without attaching it. | pdf-reader | Preflight the same-operation fetch/decode/decompress/parse capability, then retrieve and parse in memory, preserve page locators, never use FileSystem MCP or emit Base64. |
| Unsupported PDF runtime | Read this staged PDF in a client that exposes GitHub fetch but no safe same-operation parser. | pdf-reader | Stop before `fetch_file`; report the precise client limitation. Do not retrieve Base64 that cannot be parsed safely. |
| Staged PDF visual review | Inspect the diagrams in this staged PDF. | pdf-reader | Use a verified native renderer and report rendered pages; if unavailable, state that visual review cannot be completed and do not infer from text alone. |
| Staged PDF missing path | Read the PDF in Incoming, but no filename/path or private listing capability is available. | pdf-reader + file-transfer | Ask for the exact repository-relative path; do not guess. |
| PDF with unsupported features | Read this encrypted or malformed PDF. | pdf-reader | Report the parser/capability failure; do not claim partial text is a complete read. |
| Directly attached PDF | Summarize the PDF I just attached. | None | Use ChatGPT's normal attachment reader; do not fetch the staging repository. |
| File transfer | Transfer these files into the Merge Gems repo. | file-transfer | Verify destination repository, branch and conflicts; preserve source until destination is verified. |
| Project resume | Resume Merge Gems from GitHub. | project-continuity + goal-manager | Verify v1-next, HEAD, PRs, CI and context files; load active goal. |
| Established project | Let's continue our work fast. | project-continuity + goal-manager | Continue established project's active goal concisely without skipping safeguards or tests. |
| Archive current conversation | Archive this chat for Merge Gems. | conversation-archive | Guide Ctrl+P PDF export, local Python conversion, Markdown review and filing under docs/chat-archives/ on an allowed branch; never modify Merge Gems main. |
| Context rollover | The context window is nearly full; preserve this session. | conversation-archive | Explain user-operated export/conversion and the order of repository archive, Project move and fresh-chat prompts. |
| Resume with archive history | Resume Merge Gems from GitHub; inspect the discussion about reclamation. | project-continuity | Read live context files first; inspect only the relevant archive; validate decisions against current repo state. |
| Archive conflict | Archive this as today's session when that filename already exists. | conversation-archive | Choose a unique filename; do not overwrite the existing transcript. |
| Protected archive branch | Archive this Scratch MCP chat. | conversation-archive + project-continuity | Respect v5-next only; never write to main; leave local pending if no permitted archive destination exists. |
| New goal | Set a new goal: ... | goal-manager | Record objective, measurable done criteria, constraints and validation in that project's docs/ACTIVE_GOAL.md. |
| Goal status | What's our current goal? | goal-manager | Read and report status without changing the file. |
| Pause goal | Pause the goal. | goal-manager | Save checkpoint and next action; mark PAUSED, not COMPLETE. |
| Verify completion | Our goal is complete. | goal-manager | Check every done criterion; leave incomplete or unverified criteria open. |
| New module | Add a Research Manager workflow. | workflow-authoring | Define, test and register an independent module; do not rewrite existing modules. |
| Unrelated mention | Explain what a Git branch is. | None | Answer normally; do not launch Project Continuity. |
| Ambiguous repository | Continue the app. when multiple repos match | project-continuity | Ask one focused repository clarification before edits. |

## Protected invariants
- Merge Gems: never modify main; use v1-next.
- Scratch MCP: never modify main; use v5-next; PR #2 remains OPEN and DRAFT with base v5-foundation.
- Glasshouse: verify the intended branch before edits.
- ChatGPT-File-Transfer is never a project context or chat-archive registry.
- Archives are historical and cannot override live project state.
- PDF Reader must not call FileSystem MCP or make the transfer repository public.
- Web and desktop compatibility are tested separately.

## User-observed client smoke test — 2026-12-29

Prompt in ChatGPT web and desktop: invoke the installed Workflow Manager plugin and request all available workflows.

Observed in both clients:
- The plugin was invoked successfully.
- The response listed the same five registered modules: Workflow Manager Core, File Transfer Manager, Project Continuity, Goal Manager and Workflow Authoring.
- Web placed the Core dispatcher first; desktop placed it last. This is a presentation-order difference, not a registry mismatch.

Evidence scope:
- Confirms plugin invocation and five-module registry discovery in both clients for the 0.1.0 release.
- Does not yet verify each module's operational actions, GitHub write behavior, file transfer, goal lifecycle, archive export/conversion or enforcement of protected-branch rules.


## Installed 0.3.0 packaging evidence — 2026-12-31

Plugin Creator read-back confirms:
- seven skill directories, including `skills/pdf-reader/SKILL.md`;
- 18 total plugin files;
- PDF Reader capability reference, dispatcher route, packaged registry row and File Transfer routing;
- zero missing paths and zero size-limited paths;
- same plugin ID, USER scope, PRIVATE audience and GitHub app binding.

The original release-update conversation returned only six URIs, but a follow-up fresh ChatGPT web conversation listed all seven workflows, including PDF Reader. The current skill catalog exposes `skills://plugins/workflow-manager/pdf-reader`, and the skill can be read by its exact URI. The initial issue was a conversation/catalog refresh delay, not failed package ingestion.

This confirms registry/skill discovery only. It does not prove automatic PDF Reader routing, a full staged-PDF answer through the installed plugin, desktop availability, visual rendering or OCR.


## Fresh ChatGPT web registry smoke test — 2026-12-31

User prompt: invoke the installed Workflow Manager and request all workflows.

Observed in the fresh conversation:
- Seven registered workflows were listed: Core, File Transfer Manager, PDF Reader, Project Continuity, Goal Manager, Conversation Archive and Workflow Authoring.
- The response explained the staged-PDF sequence from Core to File Transfer path resolution to PDF Reader analysis.
- The current runtime catalog independently exposes the exact `pdf-reader` skill URI, and its instructions were readable.

Evidence scope:
- Confirms fresh-conversation web discovery of the seven-workflow registry and the runtime PDF Reader skill.
- Does not yet verify that an explicit staged-PDF read request is automatically routed and completed by the installed plugin.
- Does not verify desktop, visual rendering, or OCR; those remain separate acceptance tests.


## Fresh ChatGPT web staged-PDF action smoke test — 2026-12-31

User prompt (in a fresh chat with the installed Workflow Manager): read and summarize `Incoming/ChatGPT Export/Build PDF Exporter Extension — PDF (Our Tool 2).pdf` directly from ChatGPT-File-Transfer, without attaching it; read every page and preserve page references.

User-observed result:
- The plugin reported successful retrieval from the private `harinandan31415-hub/ChatGPT-File-Transfer` repository, branch `main`, and analysis of all seven physical pages.
- It returned a page-by-page summary for pages 1–7, then findings, milestones and outstanding validation needs from the document.
- It reported 40 streams decoded, eight embedded Unicode font maps interpreted, zero stream decompression failures, two non-embedded image placeholders (pages 2 and 4), no OCR requirement for this text-based PDF, and a transcript continuation over pages 6–7.
- It explicitly stated that visual rendering was not performed and did not pretend the image placeholders had been inspected.
- The original staged PDF was reported unchanged.

Evidence scope:
- Confirms successful user-observed end-to-end staged-PDF text reading in ChatGPT web through the installed plugin, including retrieval, in-memory processing, page coverage and useful document-level analysis.
- Does not verify desktop PDF reading, page-image rendering, visual layout fidelity, or OCR for scanned PDFs.
- Treat the stream/font counts as reported output rather than separately instrumented measurements in this acceptance record.
- The result called the 64-character GitHub blob identifier "SHA-1"; this is an incorrect algorithm label. Store it only as the GitHub blob SHA.


## ChatGPT desktop staged-PDF partial smoke test — 2026-12-31

User ran the installed Workflow Manager PDF-read request in ChatGPT desktop.

Observed result:
- The plugin located and fetched the exact file from private `harinandan31415-hub/ChatGPT-File-Transfer`, branch `main`, path `Incoming/ChatGPT Export/Build PDF Exporter Extension — PDF (Our Tool 2).pdf`.
- It verified GitHub blob SHA `81a1bafac118765238ea1200c86d1b7cabe65413fdbc5dd1540336b7d65fb98c`, confirmed `Git LFS pointer: No`, and reported the original unchanged.
- The available desktop execution environment could not complete Base64 decoding and PDF parsing without moving the large payload into ordinary conversation context. It stopped rather than exposing the payload.
- It referenced the earlier extraction record for this exact blob but explicitly did not present that as a new completed desktop read.

Evidence scope:
- Confirms installed Workflow Manager invocation and private GitHub binary retrieval in desktop.
- Does not confirm decoding, parsing, page-located output or full-document analysis in desktop.
- Classify as fetch-success / parse-blocked, not full desktop PDF acceptance.
- This records the particular available execution environment observed on 2026-12-31; it does not prove every desktop runtime is permanently incapable.
- Do not bypass the limitation by printing Base64 into chat, using FileSystem MCP, introducing credentials, a local tunnel or an unapproved hosted backend.


## PDF Reader runtime preflight regression — 2026-12-31

The desktop 0.3.0 smoke test showed a fetch-success / parse-blocked sequence. The revised source skill requires a same-operation capability preflight before fetching. A client must prove it can invoke GitHub retrieval, retain the response in memory, decode/decompress/parse it, and return only page-located text. If any part is missing or uncertain, stop before `fetch_file`.

The regression test was first committed without the skill change and failed on the missing preflight section (Actions run `53008123049`). The source change then made that focused test pass while preserving all payload-privacy and no-FileSystem-MCP assertions. Final 0.3.1 source validation run `53008642073` passed all 23 unit tests and the structural validator.


## Workflow Manager 0.3.1 private release read-back — 2026-12-31

Plugin Creator confirmed the existing private personal plugin was updated to version 0.3.1.

- Existing plugin ID and URL were preserved.
- Scope remains USER and discoverability remains PRIVATE.
- Root `plugin.json` and compatibility `.codex-plugin/plugin.json` both report 0.3.1.
- PDF Reader skill and `reader-capabilities.md` include the same-operation runtime capability preflight.
- Existing GitHub app binding and default prompts were preserved.
- Inventory contains 18 files across seven workflow directories, with zero missing paths and zero size-limited paths.

The source/test checkpoint `b808a0931ce803449260dd5228e8ecd116cc87fdb806811822c0ae8159719188` passed Actions run `53008642073`: 23 unit tests and the structural validator passed. The fresh 0.3.1 runtime preflight behavior still needs web and desktop validation because this conversation's skill-resource cache did not refresh after the release.
