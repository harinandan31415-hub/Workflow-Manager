# Packaged workflow registry

| Module | Skill | Activation examples | Responsibility |
|---|---|---|---|
| Workflow Manager Core | workflow-manager | @Workflow Manager; choose/run/manage a workflow | Dispatch and shared conventions |
| File Transfer Manager | file-transfer | Files uploaded; inspect Incoming; transfer a file | Staging repository file operations |
| Project Continuity | project-continuity | Resume X from GitHub; continue with X | Project context, branches, PRs, CI and handoffs |
| Goal Manager | goal-manager | Set/status/pause/resume/change/complete goal | GitHub-backed active goal lifecycle |
| Conversation Archive | conversation-archive | Archive this chat; export this conversation; context is nearly full | PDF-to-Markdown rollover and project transcript filing |
| Workflow Authoring | workflow-authoring | Add a workflow; create a module | New module design, tests and registration |

## Dispatch rules

Use the narrowest matching module. A project resume with an established active goal uses Project Continuity first and Goal Manager second. When preserving a chat before rollover, use Conversation Archive; the user performs Ctrl+P and local Python conversion, and repository filing must respect branch restrictions. Project Continuity may consult a relevant archive for historical decisions after reading live project context. File inspection and transfer are handled by File Transfer Manager; do not load project goal/context procedures unless the user also asks for project development. Creating a reusable capability uses Workflow Authoring. Do not invoke every module for every request.
