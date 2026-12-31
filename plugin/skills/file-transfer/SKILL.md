---
name: file-transfer
description: Use when the user says files have been uploaded, asks to inspect Incoming, organize ChatGPT-File-Transfer, prepare files in Outgoing, or transfer files between that staging repository and a named project repository.
---

# File Transfer Manager

## Identity and purpose
Manage the user's private `harinandan31415-hub/ChatGPT-File-Transfer` repository as a staging area for files that cannot be attached directly in ChatGPT. The user only uploads into `Incoming/`; ChatGPT handles requested inspection, organization, and transfers.

## Activation
Activate for commands such as:
- “Files uploaded. Please inspect Incoming.”
- “Check the files in ChatGPT-File-Transfer.”
- “Move this file to the Merge Gems repo.”
- “Prepare this result in Outgoing.”
- “Read the PDF in Incoming without me attaching it to chat.”

Do not activate merely because a project contains files, or when a user uploads a normal ChatGPT attachment for immediate analysis.

## Inputs
Determine whether the user wants an inventory, content inspection, transformation, transfer to another repository, organization, or a prepared download. If the user says only that files were uploaded, inspect and summarize Incoming without guessing a destination.

## Dependencies
Use the connected GitHub app. The current staging repository is `harinandan31415-hub/ChatGPT-File-Transfer`, default branch `main`. Verify live repository metadata and folder contents before acting. Use only supported connector operations; large and binary files may require a different method. For native PDF reading, the current runtime must also expose secure code/file handling, programmatic ChatGPT Files Library import, and the native Files page reader. These capabilities are optional host features, not guaranteed by the GitHub connector.

## Procedure
1. Fetch repository metadata and verify that `main` is the default branch. Read the live repository README when its folder rules or process matter.
2. List `Incoming/`. Do not ask the user for filenames when an inventory can discover them.
3. For each file, identify its path, type, size if available, and whether its contents are readable through the connector. Inspect relevant files; do not assume that a filename reveals its contents. If the user asks to read a staged PDF without manual chat attachment, follow `references/native-pdf-handoff.md`; do not assume ordinary GitHub text retrieval is a complete binary handoff.
4. Flag likely secrets or credentials. Do not reproduce them in chat or copy them into another repository; ask the user to remove or rotate exposed credentials where appropriate.
5. If the request is inspection only, report the inventory and findings. Do not move, rename, delete, or transfer files without an instruction or a clearly established housekeeping step.
6. For requested processing, use `Working/` when an intermediate copy or transformed result is needed. Preserve the original upload.
7. Before transferring, identify the exact destination repository and intended branch. For protected projects, obey their rules. Check whether a same-path destination already exists; compare before deciding what to do. Never overwrite a different existing file without explicit authorization.
8. Create the destination file using a supported operation. For text files, verify the saved content by fetching it and comparing it with the intended content. For binary files, use a supported binary/blob operation only if the connector actually exposes one; otherwise explain the limitation and do not claim a transfer.
9. Preserve the original in `Incoming/` until destination verification succeeds. After successful verification, place completed source uploads in `Processed/` when that is useful and does not conflict with the user's request. Use `Reference/` for material that should remain available for future reference and `Outgoing/` for deliverables the user should retrieve.
10. Update the staging repository README only when its structure or instructions actually change. Verify every repository change.

## Constraints
- The user's only upload location is `Incoming/`; do not ask them to sort or rename uploads first.
- This repository is ONLY for file transfer. Never place project architecture, active goals, session handoffs, or project registry data here.
- Preserve originals until the destination copy is verified.
- Clarify ambiguous filename conflicts and potentially destructive cleanup.
- Do not claim binary transfer support unless the tool path is available and verified.
- Do not claim a staged PDF is attached to the active conversation when it was only imported into the Files Library.
- Do not run the native PDF route unless all GitHub retrieval, temporary-file, Files import and native page-reading capabilities are actually available in the current host.
- Never store secrets in the staging repository.

## Validation
For a transfer, verify destination repository, branch, path, commit result, and fetched destination content. If the connector cannot fetch/compare the relevant format, report the transfer as unverified. For organization, re-list affected folders and verify the resulting paths. For native PDF reading, verify source hash before import, inspect page text and visual page images, report exactly which pages were read, and verify temporary-copy cleanup.

## Completion
Report files inspected, paths changed, destination repository/branch, verification evidence, and any unsupported formats or blockers. Keep originals unless they were safely moved after successful verification.
