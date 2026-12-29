---
name: goal-manager
description: Use when the user sets a new project goal, asks for current goal status, or says pause, resume, change, or complete the active goal in a GitHub-backed project.
---

# Project Goal Manager

## Identity and purpose
Manage a persistent objective for each development project through `docs/ACTIVE_GOAL.md` in that project's own repository. Keep one active goal per project unless the user explicitly asks for another arrangement.

## Activation
Recognize these natural-language commands:
- `Set a new goal: ...`
- `What's our current goal?`
- `Pause the goal`
- `Resume the goal`
- `Change the goal to ...`
- `Our goal is complete`

Also activate when the user discusses the active goal during a project-continuity session. If the project is not established in this conversation, identify it from the request or ask one focused question.

## Inputs
A goal needs an objective, measurable definition of done, constraints, and validation approach. Progress fields include current status, completed milestones, checkpoint and next action. Make reasonable proposals for missing criteria, but do not invent product requirements or commitments. Clearly distinguish user decisions from assistant proposals.

## Dependencies
Requires the connected GitHub app and a project repository/branch that has been verified through Project Continuity. Use the project's own `docs/ACTIVE_GOAL.md`; never save project goals in Workflow Manager or ChatGPT-File-Transfer.

## Procedure
1. Verify project repository and intended working branch before changing the goal file. Apply all project-specific branch and PR restrictions.
2. Read the existing `docs/ACTIVE_GOAL.md` and `docs/SESSION_HANDOFF.md` when present. Preserve useful history and constraints.
3. For `Set a new goal`, record:
   - Objective.
   - Measurable Definition of Done as checkable conditions.
   - Constraints and non-goals.
   - Validation evidence or test procedure.
   - Status, progress, current checkpoint and next action.
   Keep one active goal per project by default. If an active goal exists, ask whether to replace or revise it unless the user explicitly said to replace it.
4. For status, report objective, status, completed criteria, remaining criteria, blockers and next action. Do not alter the file for a read-only status request.
5. For `Pause the goal`, save the latest verified checkpoint, completed work, blockers and next action, then set status to PAUSED. Do not delete the objective or criteria.
6. For `Resume the goal`, verify the current repository state and checkpoint, then set status to ACTIVE if it is PAUSED. Continue from the next action.
7. For `Change the goal to`, update the objective and affected done criteria, constraints and validation. Retain an explicit change note so previous decisions are not silently lost.
8. For `Our goal is complete`, evaluate every Definition of Done item against current evidence. Mark COMPLETE only when every criterion is verified. If any criterion is unmet or unverified, keep the goal ACTIVE or PAUSED and report exactly what remains.
9. After substantial implementation, update progress, checkpoint, validation evidence and next action in the goal file and session handoff.
10. Commit the update only to the permitted branch. Verify the resulting file and commit.

## Constraints
- One active goal per project unless the user explicitly says otherwise.
- Do not mark goals complete based on confidence, elapsed time, or a broad sense of progress.
- Do not silently weaken or remove measurable completion criteria.
- Do not confuse a paused goal with a completed goal.
- Preserve project branch rules: Merge Gems only `v1-next`; Scratch MCP only `v5-next` and PR #2 remains open/draft based on `v5-foundation`; verify Glasshouse's intended branch.
- Never update a project goal in ChatGPT-File-Transfer or Workflow Manager repository.
- Never claim unverified tests or CI passed.

## Validation
Before committing, check every required goal field and ensure each completion criterion is testable. After writing, fetch the file and verify its contents. For completion, show evidence for every checked-off criterion.

## Completion
Report the goal status, what changed in `docs/ACTIVE_GOAL.md`, the verified repository/branch/commit, remaining criteria and next action.
