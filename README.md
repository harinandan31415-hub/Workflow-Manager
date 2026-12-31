# Workflow Manager

A private, modular ChatGPT plugin for discovering and running reusable workflows in ordinary ChatGPT conversations.

## Installed private plugin

- Plugin: Workflow Manager
- Installed version: 0.2.0 (source package is being prepared for 0.3.0)
- Scope: personal (USER)
- Discoverability: PRIVATE
- Plugin URL: https://chatgpt.com/plugins/plugins_6b33a684ab38819197166667addf3e1a

The installed release is tracked separately from this GitHub source. Changes committed here require a new plugin release to reach the installed copy.

## Modules

- Workflow Manager Core: intent recognition and dispatch.
- File Transfer Manager: the dedicated ChatGPT-File-Transfer repository and safe transfers.
- PDF Reader: direct in-memory reading and analysis of staged PDFs through the existing GitHub connection, without FileSystem MCP or manual chat attachment.
- Project Continuity: resumes work from each project's own GitHub repository.
- Goal Manager: one active GitHub-backed goal per project.
- Workflow Authoring: creates and registers future modules.
- Conversation Archive: guides Ctrl+P PDF export, local Python conversion to Markdown, safe project archive storage and context rollover.

## Repository structure

- plugin/ — installable plugin manifest, existing GitHub app binding and workflow skills.
- core/ — shared module contract, rules and registry.
- tests/ — structural validator, unit tests and manual activation matrix.
- docs/ — architecture, active goal, session handoff and implementation plans.

## Source-of-truth boundaries

This repository is the canonical source for Workflow Manager plugin code, shared conventions, registry and tests. Individual project repositories store their own context, goals, handoffs and historical chat archives. ChatGPT-File-Transfer remains exclusively a file-transfer repository.

Conversation archives belong in docs/chat-archives/ within the relevant project repository. The default target is main only when the project's own branch rules permit it. Archives supplement live project context; they do not replace AI_CONTEXT.md, docs/ACTIVE_GOAL.md or docs/SESSION_HANDOFF.md.

## Validation

Run:

    python -m unittest discover -s tests -v
    python tests/validate_plugin.py

The validator uses only the Python standard library. The plugin is private and is not a public directory submission.

## Client compatibility

Successful plugin packaging does not prove that the plugin can be invoked in every ChatGPT plan or client. Verify regular ChatGPT web and desktop separately; record observed outcomes in docs/ACTIVE_GOAL.md and docs/SESSION_HANDOFF.md.
