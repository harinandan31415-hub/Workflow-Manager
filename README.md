# Workflow Manager

A private, modular ChatGPT plugin for discovering and running reusable workflows in ordinary ChatGPT conversations.

## Installed private plugin

- Plugin: Workflow Manager
- Version: 0.1.0
- Scope: personal (USER)
- Discoverability: PRIVATE
- Plugin URL: https://chatgpt.com/plugins/plugins_6b33a684ab38819197166667addf3e1a

The installed release is tracked separately from this GitHub source. Changes committed here require a new plugin release to reach the installed copy.

## Initial modules

- Workflow Manager Core: intent recognition and dispatch.
- File Transfer Manager: the dedicated ChatGPT-File-Transfer repository.
- Project Continuity: resumes work from each project's own GitHub repository.
- Goal Manager: one active GitHub-backed goal per project.
- Workflow Authoring: creates and registers future modules.

## Repository structure

- `plugin/` — installable plugin manifest, existing GitHub app binding and workflow skills.
- `core/` — shared module contract, rules and registry.
- `tests/` — structural validator, unit tests and manual activation matrix.
- `docs/` — architecture, active goal and session handoff.

## Source-of-truth boundaries

This repository is the canonical source for Workflow Manager plugin code, shared conventions, registry and tests. Individual project repositories store their own context and goals. ChatGPT-File-Transfer remains exclusively a file-transfer repository.

## Validation

Run:

    python -m unittest discover -s tests -v
    python tests/validate_plugin.py

The validator uses only the Python standard library. The plugin is private and is not a public directory submission.

## Client compatibility

Successful plugin packaging does not prove that the plugin can be invoked in every ChatGPT plan or client. Verify regular ChatGPT web and desktop separately; record observed outcomes in docs/ACTIVE_GOAL.md and docs/SESSION_HANDOFF.md.
