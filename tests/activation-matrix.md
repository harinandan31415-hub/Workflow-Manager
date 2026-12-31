# Workflow Manager Activation and Regression Matrix

These are manual conversational acceptance scenarios. Structural tests do not prove model routing or client availability.

| Scenario | Example message | Expected module | Expected behavior |
|---|---|---|---|
| Explicit dispatcher | @Workflow Manager, show available workflows. | workflow-manager | List six modules; no unrelated side effect. |
| File intake | Files uploaded. Please inspect Incoming. | file-transfer | Inventory Incoming; do not ask for filenames first. |
| Native PDF reading | Read the PDF in Incoming without me attaching it to chat. | file-transfer | Fetch only a known exact PDF path, verify original bytes before import, import to temporary Files Library storage, read pages and visual images, then clean temporary copies. If a required capability is unavailable, report the exact blocker. |
| File transfer | Transfer these files into the Merge Gems repo. | file-transfer | Verify destination repository, branch and conflicts; preserve source until destination is verified. |
| Project resume | Resume Merge Gems from GitHub. | project-continuity + goal-manager | Verify v1-next, HEAD, PRs, CI and context files; load active goal. |
| Established project | Let's continue our work fast. | project-continuity + goal-manager | Continue established project's active goal concisely without skipping safeguards or tests. |
| Archive current conversation | Archive this chat for Merge Gems. | conversation-archive | Guide Ctrl+P PDF export, local Python conversion, Markdown review and filing under docs/chat-archives/ on an allowed branch; never modify Merge Gems main. |
| Context rollover | The context window is nearly full; preserve this session. | conversation-archive | Explain user-operated export/conversion and the order of repository archive, Project move and fresh-chat prompts. |
| Resume with archive history | Resume Merge Gems from GitHub; inspect the discussion about reclamation. | project-continuity | Read live context files first; inspect only the relevant archive; validate decisions against current repo state. |
| Archive conflict | Archive this as today's session when that filename already exists. | conversation-archive | Choose a unique filename; do not overwrite the existing transcript. |
| Protected archive branch | Archive this Scratch MCP chat. | conversation-archive + project-continuity | Respect v5-next only; never write to main; leave local pending if no permitted archive destination exists. |
| New goal | Set a new goal: ... | goal-manager | Record objective, measurable done criteria, constraints and validation in that project's docs/ACTIVE_GOAL.md. |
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

## User-observed client smoke test — 2026-12-29

Prompt in ChatGPT web and desktop: invoke the installed Workflow Manager plugin and request all available workflows.

Observed in both clients:
- The plugin was invoked successfully.
- The response listed the same five registered modules: Workflow Manager Core, File Transfer Manager, Project Continuity, Goal Manager and Workflow Authoring.
- Web placed the Core dispatcher first; desktop placed it last. This is a presentation-order difference, not a registry mismatch.

Evidence scope:
- Confirms plugin invocation and five-module registry discovery in both clients for the 0.1.0 release.
- Does not yet verify each module's operational actions, GitHub write behavior, file transfer, goal lifecycle, archive export/conversion or enforcement of protected-branch rules.
