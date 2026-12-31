# Workflow Registry

Canonical registry for modules packaged in plugin/skills/.

| Module | Skill path | Responsibility | Activation examples | Dependencies |
|---|---|---|---|---|
| Workflow Manager Core | workflow-manager/SKILL.md | Dispatch and shared rules | @Workflow Manager; workflow command | None |
| File Transfer Manager | file-transfer/SKILL.md | Manage ChatGPT-File-Transfer, including file intake, inventory and verified transfers | Files uploaded; inspect Incoming; transfer files | GitHub app |
| PDF Reader | pdf-reader/SKILL.md | Read and analyse PDFs directly from private GitHub staging with in-memory parsing after runtime preflight | Read/analyse a staged PDF without manual attachment; compare staged PDFs | Existing GitHub app; same-operation code execution with a supported PDF parser |
| Project Continuity | project-continuity/SKILL.md | Resume a project from its own repository | Resume X from GitHub; continue with X | GitHub app |
| Goal Manager | goal-manager/SKILL.md | One active goal per project | Set/status/pause/resume/change/complete goal | GitHub app |
| Workflow Authoring | workflow-authoring/SKILL.md | Create and register future modules | Add/create a workflow | None |
| Conversation Archive | conversation-archive/SKILL.md | Archive a full chat as Markdown in its project repository and support rollover | Archive this chat; export this conversation; context is nearly full | User-operated browser/Python steps; GitHub app for repository verification |

## Registry maintenance
Every module addition, rename, removal or behavior change updates:
1. This registry.
2. Dispatcher module map and activation rules.
3. tests/activation-matrix.md and relevant regression cases.
4. Package validation and plugin version metadata.
5. docs/SESSION_HANDOFF.md.
