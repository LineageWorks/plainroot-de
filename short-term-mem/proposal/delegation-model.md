# Delegation and Agent Memory Model

**Status:** proposed behavior; authority and memory lifecycle need further design.

## Agent Hierarchy

An **admin agent** is launched by exactly one supervisor: either the human user or a higher-level agent. An admin may delegate work to many child agents. A child can receive admin responsibility itself, forming additional levels.

```text
Human or higher-level agent
└── Admin agent
    ├── Analysis agent
    ├── Planning agent
    ├── Coding agent
    └── Testing agent
```

The admin receives the assignment, divides it into tasks, creates scoped memory for each delegate, collects reports, coordinates shared task context, and returns a synthesized report to its direct supervisor. Each child reports to its delegating admin. Reports should include results, evidence or artifacts, tests, uncertainty, and proposed durable memories.

The memory service supports this workflow; it is not itself the agent runner or planner. Delegation and report synthesis belong to the agent runtime or orchestration layer.

## Memory Given to a Delegate

Create a distinct task-memory scope for each delegation. Seed it from an approved preset and task-specific input instead of copying the admin agent's entire private memory. Keep these inputs distinguishable:

- **Role preset:** reusable instructions such as role purpose, allowed commands/tools, operating guidelines, and report format. Presets should be versioned and validated; they are instructions, not learned memories.
- **Delegation brief:** objective, relevant context, constraints, expected output, success criteria, and memory permissions for the task.
- **Retrieved memory:** relevant entries from the child agent's private memory or shared spaces it may access, returned with scope and provenance.
- **Task memory:** notes, observations, and intermediate results created during the delegated task. Retention or promotion after completion follows policy.

This separation lets the agent distinguish trusted role guidance, the current assignment, and fallible historical context. A preset must not silently turn untrusted memory into commands.

## Private, Task, and Shared Scopes

Each agent retains a private memory scope. An admin creates a task scope for each delegate and grants only the access required for that assignment. A shared task or project space is coordinated by a designated coordinator agent, which also has its own private memory. Coordinator identity and permissions remain separate from shared records.

Agents do not inherit all of an admin's private memory. The admin selects and records the context it passes. Child findings remain attributed to the child until reviewed or explicitly published to a shared scope. The admin may retain a concise report in its own memory and ask the coordinator to update shared task, goal, or decision records.

Shared entries may be contextual or authoritative. Preserve provenance, authorship, and revisions, while leaving the detailed authority distinction, ownership, and status lifecycle for later design.

## Lifecycle and Controls

- Bind each task-memory scope to its delegating admin, child agent, task, and project.
- Support expiry or cleanup when the task completes; promote reusable lessons only through an explicit policy.
- Let admins inspect the memory package they created and the final report returned.
- Keep private, task, and shared memories separately inspectable, exportable, correctable, and deletable.
- Record who created, changed, shared, or removed information. Surface conflicts instead of silently merging them.

## Validation

Start with `CapitalismGameRoot`: an admin delegates analysis, planning, and testing; each child receives only its role preset and authorized task context; the admin gathers reports and updates the shared task space. Verify a child cannot read another child's private or task memory, and that the admin can report results to its supervisor with provenance.

Later, use the same model in the Plainroot Agentic IDE once its UI and core are ready. This should validate the presets and delegation flow in a second work domain.
