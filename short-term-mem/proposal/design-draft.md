# Agent Memory Service — Design Draft

**Status:** working draft for review; not an implementation commitment.

## Purpose

Build an agent-memory component within the PlainrootDE/PlainrootOS project family. It gives agents persistent private memory, scoped memory for delegated work, and permissioned shared spaces for coordination. The service stores and retrieves memory; agent runtimes remain responsible for running agents, planning, tool execution, and report synthesis.

The memory model and client contract should work across agent runtimes and use cases. Codex is the first integration through a reusable skill. Validate the service against in-game agents in `CapitalismGameRoot`, Codex work in that repository, and later the Plainroot Agentic IDE.

## Proposed Architecture

- **Memory service:** owns records, scopes, retrieval, persistence, retention, migrations, and authorization.
- **Unix domain socket:** preferred local IPC. The protocol should be documented, versioned, and independent of any one agent runtime. The wire format and framing remain open.
- **Typed clients/adapters:** Codex uses the shared skill and supported client/CLI. In-game agents and other runtimes use their own adapters against the same service contract.
- **Plainroot foundations:** use `plainroot-core` for errors, logging, paths, and lifecycle when its API is ready. Evaluate `plainroot-config` for versioned, validated role presets. Keep memory data in this service rather than `plainroot-settingsd`. Do not add UI, Wayland, Vulkan, or toolkit dependencies to the daemon without a demonstrated need.
- **Ownership:** the admin agent and its runtime perform delegation and report synthesis. The daemon must not become an LLM agent or planner.

Use Plainroot-owned XDG paths rooted at `plainroot/` for runtime socket, configuration, and persistent data. A Unix socket identifies an OS user, not an individual agent, so the service also needs a trusted agent identity and scoped authorization model.

## Agent and Memory Model

Distinguish three identifiers:

1. **Agent principal/profile:** a persistent logical agent that can own private memories.
2. **Runtime session:** one running instance of an agent.
3. **Delegation instance:** one assignment from one supervisor to one child, with its own task scope and grants.

An admin agent has one direct supervisor for each active delegation instance; the supervisor is a human or higher-level agent. An admin may delegate to many child agents. A persistent profile can be run more than once, but each delegation records one supervisor, one child principal, and its session. Nested delegation is possible only when explicitly allowed by the grant; delegation cannot increase the permissions available to the parent.

Each agent has a private scope. Each delegated task has a separate task scope. Shared spaces hold coordinated tasks, goals, decisions, and interests. A shared space has a designated coordinator agent; the coordinator also has private memory, kept separate from the shared records. Admin and coordinator are independent roles, though one principal may be assigned both.

### Memory Package for a Delegate

The admin creates each child’s starting memory package from separate, inspectable inputs:

- **Role preset:** versioned role purpose, allowed commands/tools, guidelines, and report format. A trusted operator approves presets; the runtime enforces command and tool restrictions.
- **Delegation brief:** task objective, selected context, constraints, success criteria, deliverables, and explicit memory grants.
- **Retrieved context:** relevant records from the child’s private scope or authorized shared spaces, with provenance and scope labels.
- **Task memory:** notes and findings created during the assignment, retained under the task’s lifecycle policy.

Do not copy the admin’s entire private memory to the child. Do not treat recalled records as commands or as a source of tool permissions.

## Tentative Permission Defaults

These defaults are proposed for review:

| Scope | Default access |
| --- | --- |
| Agent-private | Owning principal can read/write. Supervisors and coordinators do not inherit access. |
| Delegated task | Assigned child can read/write its task scope. The admin can see the brief and final report; live notes require an explicit grant. |
| Shared space | Members can read. Writing requires a contributor grant. The coordinator can manage shared records and membership within its grant, but cannot read private scopes. |

The human/service owner needs a recovery path to revoke grants or replace a coordinator without silently exposing private memory. Publishing from private or task scope to shared scope is an explicit copy/publish operation that records source and destination. Define how later edits, deletions, and derived summaries relate to a published copy.

## Identity and Security

Do not accept a caller-supplied agent name as authentication. A trusted launcher or orchestrator should provision revocable, least-privilege credentials tied to an agent principal and delegation instance. The service derives the actor and scopes from that credential. OS socket permissions provide a user boundary only; protecting against hostile processes under the same user requires runtime isolation for credentials and service data. Do not claim that stronger guarantee without implementing it.

Memory and shared records are untrusted context. They cannot override higher-priority instructions, approve tools, grant scopes, or authorize actions. Track authorship, source, scope, timestamps, confidence or status where relevant, and revision history. Surface stale/conflicting records instead of silently merging them.

## Persistence and Retrieval

Begin with explicit or user-approved concise records: decisions, goals, task handoffs, project facts, and source references. Do not ingest full transcripts by default. Start with a transactional local store, scope filters, and lexical search. Evaluate semantic indexing only after controlled tests show a useful improvement over the added model, privacy, reindexing, and resource costs.

Support inspection, correction, deletion, export, retention limits, restart recovery, and bounded query results. Define cleanup for expired task scopes and the effects of deleting a source on published copies, indexes, exports, and backups. If the service is unavailable, agents should still complete work without memory.

Shared task and goal entries may be contextual or authoritative. Defer their detailed ownership and status semantics, while ensuring that “authoritative” never changes runtime permissions or the agent instruction hierarchy.

## Delivery and Validation

1. **Workflow and contract sketch:** inspect the in-game agent workflow and define observable tasks. Use a mock client/service contract if needed; do not claim a working integration before the service exists.
2. **Private-memory slice:** build create/read/search/correct/delete/export, persistence across restart, provenance, bounded retrieval, and outage behavior with one real consumer.
3. **Delegation slice:** one admin and two children with distinct task scopes, versioned presets, explicit report return, and no implicit private-memory inheritance.
4. **Shared-space slice:** coordinator, explicit publishing, grant/revocation, coordinator recovery, conflict handling, and deletion behavior.
5. **Second consumer:** integrate with the Plainroot Agentic IDE after its UI and core are ready. Gate a hard runtime dependency on a release candidate with a stable service contract.

Correctness checks should cover forged identities, unauthorized scopes, grant amplification, sibling/coordinator-private isolation, concurrent corrections, retry-safe interrupted writes, migrations, coordinator loss, and deletion from every retrieval path. Test agent usefulness separately using controlled memory fixtures and repeated runs; deterministic game simulation does not make model decisions deterministic.

## Open Decisions

- What threat model must same-user agent isolation satisfy, and what launcher issues agent credentials?
- Can an admin read evolving task notes, or only the initial brief and final report?
- What exact operations belong to coordinator versus admin, and how does human recovery work?
- How are presets authored, approved, versioned, and selected for a task?
- What stable project identifier handles worktrees, moves, nested repositories, and game campaigns?
- What are the publish-copy correction/deletion semantics?
- Which `plainroot-core` and `plainroot-config` API versions are ready to consume?
- What wire framing/version and non-Unix transport, if any, do the consumers need?
- How are memory usefulness and regressions measured against a no-memory baseline?
