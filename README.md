# Workflow Manager

A modular private ChatGPT plugin for discovering and running reusable workflows in ordinary ChatGPT conversations.

## Installed private plugin

- Plugin: Workflow Manager
- Latest package version: 0.4.1
- Scope: personal (USER)
- Discoverability: PRIVATE
- Plugin ID: `plugins_6b33a684ab38819197166667addf3e1a`
- Plugin URL: https://chatgpt.com/plugins/plugins_6b33a684ab38819197166667addf3e1a
- Current release ID: `splugrel_6b369e5bb58881919dd9c7e4b4be4593`

Version 0.4.1 contains six independent workflows. The plugin ID, personal scope, private audience, existing GitHub app binding and default prompts are preserved. Source commits still require a separate plugin release.

## Modules

- Workflow Manager Core: intent recognition, dispatch and shared conventions.
- File Transfer Manager: the dedicated ChatGPT-File-Transfer repository, intake, inventory and verified file transfers.
- Project Continuity: resumes work from each project's own GitHub repository and reads current project context.
- Goal Manager: one active GitHub-backed goal per project, with measurable completion criteria.
- Workflow Authoring: creates and registers future independent modules.
- Conversation Archive: guides user-operated Ctrl+P PDF export, local Python conversion to Markdown, safe project archive storage and context rollover.

## Repository structure

- `plugin/` — installable plugin manifest, existing GitHub app binding and workflow skills.
- `core/` — shared module contract, rules and registry.
- `tests/` — structural validator, unit tests and manual activation matrix.
- `.github/workflows/` — GitHub Actions validation workflow.
- `docs/` — architecture, active goal, session handoff and implementation plans.

## Source-of-truth boundaries

This repository is the canonical source for Workflow Manager plugin code, shared conventions, registry and tests. Individual project repositories store their own context, goals, handoffs and historical chat archives. ChatGPT-File-Transfer remains exclusively a file-transfer repository.

Conversation archives belong in `docs/chat-archives/` within the relevant project repository. The default target is `main` only when the project's own branch rules permit it. Archives supplement live project context; they do not replace `AI_CONTEXT.md`, `docs/ACTIVE_GOAL.md` or `docs/SESSION_HANDOFF.md`.

## Validation

Run:

```sh
python -m unittest discover -s tests -v
python tests/validate_plugin.py
```

The validator uses only the Python standard library. GitHub Actions runs both commands. CI configures Git SHA-256 object format before checkout because this repository uses SHA-256 Git object IDs. The installed plugin is private and is not a public directory submission.

## Client compatibility

Successful plugin packaging does not prove that the plugin can be invoked in every ChatGPT plan or client. Verify regular ChatGPT web and desktop separately; record observed outcomes in `docs/ACTIVE_GOAL.md` and `docs/SESSION_HANDOFF.md`. File-transfer content inspection is limited to what the connected GitHub operations can return as readable text. Conversation Archive's local export and conversion steps remain user-operated.

## Source repository visibility

GitHub metadata currently reports this source repository as PUBLIC (verified 2026-12-31), although earlier project notes described it as private. No visibility change was made. The installed Workflow Manager plugin itself remains PRIVATE. Review the repository setting before adding confidential source material.
