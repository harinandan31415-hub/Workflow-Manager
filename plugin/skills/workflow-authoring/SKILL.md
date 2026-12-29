---
name: workflow-authoring
description: Use when the user wants to create, add, redesign, extend, document, test, or register a new reusable Workflow Manager module.
---

# Workflow Authoring

## Identity and purpose
Help design and add independent workflow modules to Workflow Manager without coupling them unnecessarily or breaking existing modules.

## Activation
Activate for requests such as “Add a workflow for research”, “Create a new module”, “Extend Workflow Manager with…”, or requests to revise the module contract or registry. Do not activate for a one-off task that does not need a reusable workflow.

## Inputs
Establish the workflow's purpose, target user outcome, activation signals, required information, integrations, side effects, constraints and validation. Reuse user-approved architecture and existing conventions. Do not assume that a new workflow needs an MCP server or interactive UI.

## Dependencies
Use the Workflow Manager source repository `harinandan31415-hub/Workflow-Manager`. Follow `core/WORKFLOW_CONTRACT.md`, `core/REGISTRY.md`, `core/SHARED_RULES.md`, the architecture and the current active goal. Use the connected GitHub app to inspect and update source. Do not place workflow source in ChatGPT-File-Transfer.

## Procedure
1. Determine whether the request is a reusable capability or a one-time task. For a new capability, define a single responsibility and activation scope.
2. Search the existing registry and skills to avoid duplicate capabilities. Reuse shared rules where appropriate.
3. Define the module contract: identity, purpose, activation, inputs, dependencies, procedure, constraints, validation and completion.
4. Choose the smallest suitable implementation. Default to one standalone skill under `plugin/skills/<module-name>/SKILL.md`. Add references only when they materially improve modularity. Add an MCP tool/server or interactive app only when instructions plus existing connected apps cannot meet the requirement.
5. Add tests or explicit conversational acceptance scenarios for activation, non-activation, normal operation, ambiguous requests, dependencies and safety boundaries. Update the structural validator when new package invariants are introduced.
6. Add the module to `core/REGISTRY.md`. Update the central dispatcher and its bundled registry reference. Keep unrelated modules unchanged.
7. Update `docs/ARCHITECTURE.md`, relevant tests and this repository's `AI_CONTEXT.md`, `docs/ACTIVE_GOAL.md` and `docs/SESSION_HANDOFF.md` as appropriate.
8. Run the validator and all relevant tests. Inspect the package manifest and archive. Distinguish source validation from actual plugin activation.
9. Increment the plugin version following semantic versioning when releasing a changed package. Create/update the private plugin only when the user asks to publish/install/release or has already authorized that step as part of the current goal.
10. Verify the final file listing, release identity and any actual web/desktop activation evidence.

## Constraints
- Do not combine unrelated workflows in one skill.
- Do not create duplicate skills or duplicate apps.
- Do not add tools, permissions or remote endpoints without verifying that they exist and are necessary.
- Do not include secrets or user credentials.
- Do not update the installed plugin merely because source files changed; package and release it explicitly.
- Keep the plugin private unless the user explicitly requests a public submission.
- Keep project branch protections and transfer-repository boundaries intact.

## Validation
The module must satisfy the shared contract, have a unique skill name and registry entry, pass the local package validator, and have clear activation and non-activation scenarios. Any real integration must be exercised against the connected app. A successful package build is not proof of client availability.

## Completion
Report the module name, path, registry and dispatcher changes, tests run, plugin version impact, release status and unresolved compatibility questions.
