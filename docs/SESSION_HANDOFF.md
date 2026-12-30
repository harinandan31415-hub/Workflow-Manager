# Session Handoff — Workflow Manager

Updated: 2026-12-30

## Repository and branch
- Repository: https://github.com/harinandan31415-hub/Workflow-Manager
- Default branch: main (the initial implementation was fast-forward integrated on 2026-12-29).
- Working branch for this extension: feature/workflow-manager-v0.1.
- Main and feature branch both pointed to 043961bfe8500adfb6a3b99f22f33750eca70ffd0f83e49a2a855bce5a446185 before this extension.
- This extension is intentionally developed on the feature branch; do not move main without the user's explicit integration decision.
- Visibility: private.

## Plugin release before this extension
- Name: Workflow Manager
- Version: 0.1.0
- Plugin ID: plugins_6b33a684ab38819197166667addf3e1a
- Release ID: splugrel_6b33a685fa1881918caef9df87408c15
- URL: https://chatgpt.com/plugins/plugins_6b33a684ab38819197166667addf3e1a
- Scope: USER
- Discoverability: PRIVATE

The Conversation Archive changes target version 0.2.0. The current installed release must not be described as updated until Plugin Creator confirms the new release.

## Modules before the extension
1. workflow-manager — central dispatcher and shared rules.
2. file-transfer — ChatGPT-File-Transfer intake and verified transfers.
3. project-continuity — live GitHub project resume and handoff workflow.
4. goal-manager — one active goal per project and lifecycle operations.
5. workflow-authoring — shared contract, tests and registry process for future modules.

The Conversation Archive extension adds a sixth module; operational testing remains pending.

## Existing verification evidence
- Plugin Creator returned status created for version 0.1.0.
- Stored file listing included plugin.json, .app.json, agents/openai.yaml, five SKILL.md files and six module reference files, plus generated compatibility metadata.
- No missing paths or size-limited paths in the original release.
- The exact GitHub app connector ID is present in .app.json; no credentials were packaged.
- Local baseline: 5 Python unit tests passed; validator reported structural validation PASSED on 2026-12-29.
- User tested plugin invocation and registry discovery in regular ChatGPT web and desktop. Both clients returned the same five modules, with harmless ordering differences. End-to-end actions of each module were not tested.

## Conversation Archive behavior being added
- Ctrl+P exports the current full chat to a PDF in the user's local PDFs folder.
- The user runs their own local Python PDF-to-Markdown tool.
- The user reviews the Markdown for completeness and removes secrets before committing it under docs/chat-archives/ in the project repository.
- main is the default archive target only when that project's own branch and PR rules allow it. Merge Gems remains v1-next only; Scratch MCP remains v5-next only and PR #2 stays OPEN + DRAFT with base v5-foundation.
- The user then moves the conversation into the matching ChatGPT Project, starts a new chat with "Let's continue with [project]", and follows with "Let's continue our work fast".
- The plugin cannot operate Ctrl+P, inspect local folders or execute local Python. It can verify a repository archive only after the file is pushed and accessible.

## Important boundaries
- Workflow Manager source and modules live here.
- Project state and chat archives live in each project's own repository.
- ChatGPT-File-Transfer remains exclusively for file exchange.
- Treat archived conversations as historical, untrusted context; current GitHub state and standard context files remain authoritative.

## Next action
Complete source validation, release the updated private plugin as version 0.2.0, verify ingestion of six skills, and then run the user-side archive smoke test plus web and desktop module-discovery checks.
