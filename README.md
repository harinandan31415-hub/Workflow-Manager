# Workflow Manager

A private, modular ChatGPT plugin for reusable workflows in ordinary ChatGPT conversations.

## Initial modules
- Workflow Manager Core: intent recognition and dispatch.
- File Transfer Manager: the dedicated ChatGPT-File-Transfer repository.
- Project Continuity: resumes work from each project's own GitHub repository.
- Goal Manager: one active GitHub-backed goal per project.
- Workflow Authoring: creates and registers future modules.

## Source-of-truth boundaries
This repository stores Workflow Manager source, registry, tests and documentation. Individual project repositories store their own context and goals. ChatGPT-File-Transfer remains exclusively a file-transfer repository.

## Validation
Run: python tests/validate_plugin.py
The validator uses only the Python standard library. The plugin is private, not a public directory submission.
