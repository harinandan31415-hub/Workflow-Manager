# Workflow Registry

Canonical registry for modules packaged in plugin/skills/.

| Module | Skill path | Responsibility | Activation examples | Dependencies |
|---|---|---|---|---|
| Workflow Manager Core | workflow-manager/SKILL.md | Dispatch and shared rules | @Workflow Manager; workflow command | None |
| File Transfer Manager | file-transfer/SKILL.md | Manage ChatGPT-File-Transfer | Files uploaded; inspect Incoming; transfer files | GitHub app |
| Project Continuity | project-continuity/SKILL.md | Resume a project from its own repository | Resume X from GitHub; continue with X | GitHub app |
| Goal Manager | goal-manager/SKILL.md | Manage one active goal per project | Set/status/pause/resume/change/complete goal | GitHub app |
| Workflow Authoring | workflow-authoring/SKILL.md | Define and register new modules | Add/create a workflow | None |

## Registry maintenance
Every module addition, rename, removal or behavior change updates:
1. This registry.
2. Dispatcher module map and activation rules.
3. tests/activation-matrix.md and relevant regression cases.
4. Package validation and plugin version metadata.
5. docs/SESSION_HANDOFF.md.
