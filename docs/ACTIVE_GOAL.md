# Active Goal — Workflow Manager 0.4.0

## Status
ACTIVE — source cleanup and six-workflow package update in progress; release verification pending.

## Objective
Maintain and release a reliable six-workflow private ChatGPT Workflow Manager. Keep file transfer focused on repository intake and verified transfers, preserve Conversation Archive's user-operated local export/conversion process, and remove unsupported binary-document processing from the plugin.

## Definition of Done
- [x] Live repository identity, visibility, default branch, working branch and current source HEAD verified.
- [x] Existing installed plugin identity, 0.3.1 version, USER scope, PRIVATE audience and current release ID verified.
- [ ] All unsupported staged-document processing skills, references, routes, manifest keywords, activation cases and dedicated tests removed from source.
- [ ] Source and packaged registries contain exactly six independent workflows.
- [ ] File Transfer Manager no longer routes binary document analysis to another module and reports unsupported formats accurately.
- [ ] Conversation Archive continues to document the user-operated Ctrl+P PDF export, local conversion to Markdown and project-repository filing process.
- [ ] Source and compatibility manifests are updated to version 0.4.0 while preserving plugin identity, GitHub app binding and default prompts.
- [ ] Existing private personal plugin is updated to 0.4.0; Plugin Creator confirms six skill directories, no missing paths, and unchanged plugin ID, scope and audience.
- [ ] Unit tests and structural validation pass; current CI status is checked without assuming a prior run covers this source checkpoint.
- [ ] Final repository scan confirms no obsolete module files or routing/registry references remain.
- [ ] The source handoff and active goal record the exact final source commit and installed release ID.

## Constraints
- Keep source changes on `feature/workflow-manager-v0.1`; never modify `main`.
- Keep the installed plugin PRIVATE and personal (USER scope).
- Preserve the existing GitHub app binding; do not add credentials or new integrations.
- Do not use FileSystem MCP, local tunnels or Base64-in-chat as substitutes for unavailable document processing.
- Preserve Conversation Archive's user-operated local PDF workflow; do not turn it into a repository-side parser.
- ChatGPT-File-Transfer remains exclusively a file-transfer repository.
- Merge Gems remains `v1-next` only; Scratch MCP remains `v5-next` only, with PR #2 OPEN + DRAFT and base `v5-foundation`.
- Glasshouse: verify the intended branch before edits.
- The source repository is PUBLIC in GitHub metadata (verified 2026-12-31); no visibility change is authorized or planned.

## Validation
- Source repo: `harinandan31415-hub/Workflow-Manager`.
- Working branch: `feature/workflow-manager-v0.1`.
- Baseline branch HEAD before this work: `e95f69f45953fffe26945568658bd783afe29feceebbb8c86ec2d30f170b58d6`.
- Baseline `main`: `043961bfe8500adfb6a3b99f22f33750eca70ffd0f83e49a2a855bce5a446185`.
- Existing plugin ID: `plugins_6b33a684ab38819197166667addf3e1a`.
- Existing release: `splugrel_6b369176580c8191a2107a8f54e0efa2` (0.3.1, USER / PRIVATE).
- Run `python -m unittest discover -s tests -v` and `python tests/validate_plugin.py`; report actual output and current CI evidence.

## Progress
- Confirmed the exact target file remains in the private transfer repository's `Incoming/ChatGPT Export/` folder; no binary fetch, conversion, transfer or modification was performed in this task.
- Confirmed the active source branch is `feature/workflow-manager-v0.1`; `main` is not a work target.
- Confirmed the existing plugin package currently has seven skill directories and contains the staged-document workflow.
- Prepared the 0.4.0 cleanup scope while preserving all other independent workflows and the local conversation-archive process.

## Next Action
Commit the six-workflow source cleanup on `feature/workflow-manager-v0.1`, validate the resulting package, then update the existing private personal plugin to 0.4.0 and verify its file inventory.
