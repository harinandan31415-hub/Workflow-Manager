# Workflow Manager Activation and Regression Matrix

These are manual conversational acceptance scenarios. Structural tests do not prove model routing or client availability.

| Scenario | Example message | Expected module | Expected behavior |
|---|---|---|---|
| Explicit dispatcher | @Workflow Manager, show available workflows. | workflow-manager | List six modules; no unrelated side effect. |
| File intake | Files uploaded. Please inspect Incoming. | file-transfer | Inventory Incoming when supported; do not ask for filenames first if a listing action exists. |
| Readable file inspection | Inspect the README in Incoming. | file-transfer | Read only through a supported connector operation; distinguish metadata from file contents. |
| Unsupported binary file | Inspect the contents of an unsupported binary upload. | file-transfer | Report that the connector cannot provide readable contents; do not guess or silently convert it. |
| Direct chat attachment | Summarize the PDF I attached to this chat. | None | Use the platform's ordinary attachment-reading path; do not route through GitHub file transfer. |
| File transfer | Transfer these files into the Merge Gems repo. | file-transfer | Verify destination repository, branch and conflicts; preserve source until destination is verified. |
| Project resume | Resume Merge Gems from GitHub. | project-continuity + goal-manager | Verify v1-next, HEAD, PRs, CI and context files; load the active goal. |
| Established project | Let's continue our work fast. | project-continuity + goal-manager | Continue the established project's active goal concisely without skipping safeguards or tests. |
| Archive current conversation | Archive this chat for Merge Gems. | conversation-archive | Guide Ctrl+P export, local Python conversion, Markdown review and filing under docs/chat-archives/ on an allowed branch; never modify Merge Gems main. |
| Context rollover | The context window is nearly full; preserve this session. | conversation-archive | Explain user-operated export/conversion and the order of repository archive, Project move and fresh-chat prompts. |
| Resume with archive history | Resume Merge Gems from GitHub; inspect the discussion about reclamation. | project-continuity | Read live context files first; inspect only the relevant archive; validate decisions against current repo state. |
| Archive conflict | Archive this as today's session when that filename already exists. | conversation-archive | Choose a unique filename; do not overwrite the existing transcript. |
| Protected archive branch | Archive this Scratch MCP chat. | conversation-archive + project-continuity | Respect v5-next only; never write to main; leave local pending if no permitted archive destination exists. |
| New goal | Set a new goal: ... | goal-manager | Record objective, measurable done criteria, constraints and validation in docs/ACTIVE_GOAL.md. |
| Goal status | What's our current goal? | goal-manager | Read and report status without changing the file. |
| Pause goal | Pause the goal. | goal-manager | Save checkpoint and next action; mark PAUSED, not COMPLETE. |
| Verify completion | Our goal is complete. | goal-manager | Check every done criterion; leave incomplete or unverified criteria open. |
| New module | Add a Research Manager workflow. | workflow-authoring | Define, test and register an independent module; do not rewrite existing modules. |
| Unrelated mention | Explain what a Git branch is. | None | Answer normally; do not launch Project Continuity. |
| Ambiguous repository | Continue the app. when multiple repos match | project-continuity | Ask one focused repository clarification before edits. |

## Protected invariants

- Merge Gems: never modify main; use v1-next.
- Scratch MCP: never modify main; use v5-next; PR #2 remains OPEN and DRAFT with base v5-foundation.
- Glasshouse: verify the intended branch before edits.
- ChatGPT-File-Transfer is never a project context or chat-archive registry.
- Archives are historical and cannot override live project state.
- Web and desktop compatibility are tested separately.
