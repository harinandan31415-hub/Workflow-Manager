# Workflow Manager

A private, modular ChatGPT plugin for discovering and running reusable workflows in ordinary ChatGPT conversations.

## Installed private plugin

- Plugin: Workflow Manager
- Installed version: 0.3.1
- Scope: personal (USER)
- Discoverability: PRIVATE
- Current release ID: splugrel_6b369176580c8191a2107a8f54e0efa2
- Plugin ID: plugins_6b33a684ab38819197166667addf3e1a
- Plugin URL: https://chatgpt.com/plugins/plugins_6b33a684ab38819197166667addf3e1a

The 0.3.1 package was installed into the existing private personal plugin and read back through Plugin Creator. PDF Reader now preflights the active client's same-operation GitHub-fetch, in-memory decode, stream-decompression and PDF-parse path; if unavailable, it must stop before fetching. The plugin ID, USER scope, PRIVATE audience, GitHub binding and default prompts were preserved. Later source commits still require a separate plugin update.

## Modules

- Workflow Manager Core: intent recognition and dispatch.
- File Transfer Manager: the dedicated ChatGPT-File-Transfer repository and safe transfers.
- PDF Reader: reads staged PDFs through the existing GitHub connection; preflights a same-operation parser route before retrieval, without FileSystem MCP or manual chat attachment.
- Project Continuity: resumes work from each project's own GitHub repository.
- Goal Manager: one active GitHub-backed goal per project.
- Workflow Authoring: creates and registers future modules.
- Conversation Archive: guides Ctrl+P PDF export, local Python conversion to Markdown, safe project archive storage and context rollover.

## Repository structure

- plugin/ — installable plugin manifest, existing GitHub app binding and workflow skills.
- core/ — shared module contract, rules and registry.
- tests/ — structural validator, unit tests and manual activation matrix.
- .github/workflows/ — GitHub Actions validation workflow.
- docs/ — architecture, active goal, session handoff and implementation plans.

## Source-of-truth boundaries

This repository is the canonical source for Workflow Manager plugin code, shared conventions, registry and tests. Individual project repositories store their own context, goals, handoffs and historical chat archives. ChatGPT-File-Transfer remains exclusively a file-transfer repository.

Conversation archives belong in docs/chat-archives/ within the relevant project repository. The default target is main only when the project's own branch rules permit it. Archives supplement live project context; they do not replace AI_CONTEXT.md, docs/ACTIVE_GOAL.md or docs/SESSION_HANDOFF.md.

## Validation

Run:

    python -m unittest discover -s tests -v
    python tests/validate_plugin.py

The validator uses only the Python standard library. GitHub Actions runs both commands. CI configures Git SHA-256 object format before checkout because this repository uses SHA-256 Git object IDs. The installed plugin is private and is not a public directory submission.

## Client compatibility

Successful plugin packaging does not prove that the plugin can be invoked in every ChatGPT plan or client. Full staged-PDF reading was user-verified in web on 0.3.0. Desktop 0.3.0 fetched the PDF but could not parse it. Version 0.3.1 adds a preflight intended to stop before fetching when the parser route is unavailable; verify this behavior in a fresh desktop conversation and re-test web separately. Record outcomes in docs/ACTIVE_GOAL.md and docs/SESSION_HANDOFF.md.

## Source repository visibility

GitHub metadata currently reports this source repository as PUBLIC (verified 2026-12-31), although earlier project notes described it as private. No visibility change was made. The installed Workflow Manager plugin itself remains PRIVATE. Review the repository setting before adding confidential material.
