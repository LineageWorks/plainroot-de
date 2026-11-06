# Architecture and Design Considerations

**Status:** recommendation for discussion, not an approved implementation plan.

## Recommendation: Consumer-Validated Core

Build this as a PlainrootDE/PlainrootOS project, using relevant Plainroot libraries and keeping the agent-facing contract agent-neutral. Codex is the first supported integration, through a shared skill, but the service and public client contract should not require Codex. Exercise the boundaries with real consumers before freezing public APIs or proposing new shared-library functionality.

## Fit of the Selected Consumer

`~/Projects/Games/CapitalismGameRoot/` is a strong first pilot for agent memory. Its current documentation describes a headless C++17 simulation, a versioned JSON Lines agent interface, deterministic state hashes, and a scripted agent test that records and replays actions. These provide an observable workflow for testing whether relevant context improves decisions across sessions. An external agent adapter can call the memory client without making the game link against or depend on the service.

The proposed integrations share one Codex skill and client workflow, usable
with or without the Plainroot Agentic IDE:

1. **In-game agents:** use the skill in `CapitalismGameRoot` to validate cross-session retrieval, scoping, and measured usefulness against repeatable gameplay scenarios.
2. **Standalone Codex:** keep the skill and `plainroot-memory` client available to Codex in any supported project without depending on `plainroot-ide` or IDE-owned state.
3. **Plainroot Agentic IDE:** make an optional memory-tool adapter available after its planned UI and core components are ready. It consumes the same service and records as standalone Codex, validating software-development workflows as a second application domain.

The game pilot does not prove that memory is useful for coding work. The planned Agentic IDE provides that second use case. The service and skill should remain use-case-neutral; these consumers are validation steps, not a whitelist of supported tasks.


The skill is the first Codex-facing integration and workflow layer, not the storage API. It should use a supported typed client or CLI supplied by the memory project, never access the database directly, and keep working rules consistent across consumers. The memory service does not launch Codex or depend on the IDE. The IDE's Codex app-server adapter and its Memory tool adapter are separate; the latter uses the same service contract as the standalone skill/client. A thin MCP adapter is a future option if multiple MCP-capable consumers need it, and should wrap the service contract rather than create new storage or memory semantics. By default each integration should resolve and use only the active project's scope; sharing memories across the game, IDE, or user-wide scope should require explicit policy and authorization. Project keys partition records but are not authorization boundaries between same-user processes; the service must enforce identity and scope grants before claiming per-agent or cross-application isolation. Which operations the Codex skill performs automatically (for example, recall at task start) and which require user approval (especially durable writes) remain design decisions. See [delegation and memory model](delegation-model.md) for the proposed admin-agent hierarchy and task-memory presets.

Keep the game's save/load system distinct from agent memory. Save files restore versioned simulation state; memory should hold concise, scoped context such as strategy lessons, decisions, or user goals. A useful experiment would compare agent runs with and without retrieved context on repeatable scenarios, then check whether memories help without causing stale or misleading actions.

Keep model prompting, summarization choices, agent tools, and UI composition in the consumer or orchestration layer. The service owns persistence, scoped access, migrations, retention, and retrieval. A small typed client separates consumers from the service protocol. The admin agent creates delegation briefs and task memories; the memory daemon should not become an agent runner.

## Private and Shared Memory

Treat each agent's private memory as its default, isolated scope. Agents may explicitly connect to shared spaces for coordinated work. A shared space can hold lightweight task organization, common goals, decisions, and interests for a project or group. Each shared space has a designated coordinator agent. The coordinator has its own private memory, kept distinct from the shared space, and accesses shared records through its coordinator permissions. Its role is to organize and maintain that shared space; it is not the storage service itself.

Joining a space should grant only its declared permissions; it must not expose or merge an agent's private memory automatically. Sharing a private item should be an explicit publish/copy operation with a visible destination. The coordinator may organize shared task and goal context and surface conflicts, but its exact write authority, conflict-resolution powers, and human oversight remain to be defined. The shared space should remain inspectable and recoverable if its coordinator is unavailable or replaced.

Shared records should retain the authoring agent or person, source/provenance, timestamps, scope, and revision history. Support clear read/contribute/manage permissions, identify the designated coordinator, and surface conflicting or stale entries rather than silently overwriting them. Retrieved shared text remains untrusted context and cannot grant authority to act. The service should enforce identity and scope grants; a caller-supplied agent name or shared OS-user account alone is not sufficient proof of identity or isolation.

Keep shared coordination focused. Structured task, goal, and interest records may help agents stay aligned. Shared records may be contextual or authoritative; defer the distinction, ownership rules, and lifecycle semantics for later design work. Keep the initial storage and client model flexible enough to represent both without assuming every shared note is a source of truth or turning all memory into a task tracker.

## Suggested Development Stages

1. Inspect `~/Projects/Games/CapitalismGameRoot/`, integrate the skill into a representative in-game agent workflow, and define what continuity means for that task.
2. In the Plainroot project family, implement a private core, a service, a typed client, and one agent adapter as a vertical slice. Reuse relevant Plainroot libraries and record any missing shared capability as a proposal rather than duplicating it in the service.
3. Demonstrate save, process restart, relevant retrieval, correction, and deletion with the real consumer.
4. Refine memory lifecycle and retrieval from observed failures; then stabilize and version the client and protocol.
5. Stabilize and release the service as a PlainrootDE/OS component with a usable standalone Codex skill/client path. The planned Agentic IDE can add an optional adapter after its UI/core are ready and the service contract is stable; validate that it uses the same records and gate any hard runtime dependency on a release candidate.

One possible project shape, to decide later, is `plainroot-agent-memory` containing the service, public typed clients, private implementation core, tests, and canonical source of the first Codex skill. Use `plainroot-core` for errors, logging, paths, and lifecycle where its API is ready; evaluate `plainroot-config` for typed, versioned role presets and delegation profiles. Keep agent memory data owned by this service, not `plainroot-settingsd`. Do not pull `plainroot-ui`, Wayland, Vulkan, or the toolkit into the daemon; a future management UI or Agentic IDE can use those layers as an application consumer. Propose additions to shared libraries only after this service and its consumers demonstrate a repeated need. The specific in-game agent host and integration mechanism still need inspection.

## Existing Project Fit: `agentmemory`

The upstream [`rohitg00/agentmemory`](https://github.com/rohitg00/agentmemory) is a strong reference and possible prototype backend, but it is not a drop-in match for this proposal. Its README documents integrations for many agent runtimes through MCP and REST, local storage, capture/recall, inspection and deletion, and multi-agent actions such as shared tasks, leases, and signals. That offers useful prior art for agent adapters and shared coordination.

Important gaps against the current direction:

- Its documented service API is loopback HTTP/REST plus MCP; I found no Unix domain socket transport. Supporting our preferred transport would require an adapter or upstream change.
- Agent separation uses `AGENT_ID` tagging with shared or isolated recall modes. Shared is the documented default, and callers can set an agent ID per request; this does not match private-by-default, permission-enforced shared spaces.
- It has task actions and coordination primitives, but I found no designated coordinator-agent role with separate private memory and scoped authority over a shared space.
- Its integrations focus heavily on coding-session capture. The game consumer would need an adapter and a focused evaluation of what is captured; Codex and other coding-agent integrations are already a close fit.
- Its documented surface is broad (many MCP tools and REST endpoints). Validate a small workflow before inheriting that scope.

Recommendation: study its integration patterns and, if useful, run a limited Codex or game-agent workflow against it. Do not adopt it as the architecture baseline unless its transport, private/shared authorization, and coordinator gaps are acceptable or can be addressed cleanly. This review is based on upstream documentation, not a source build or security audit. The project declares an [Apache-2.0 license](https://github.com/rohitg00/agentmemory/blob/main/LICENSE).

GPT-6-Astra reviewed the proposal and identified security, delegation, and lifecycle invariants to settle before implementation. See the [full review and MVP recommendations](astra-review.md).

## Data and Retrieval

Start with explicit or user-approved concise records: decisions, project facts, task handoffs, and source references. Keep the record model generic rather than encoding game- or IDE-specific schemas. Each record should carry user/project/session scope, provenance, creation and update times, optional expiry, and correction/deletion semantics. Distinguish user-confirmed information from agent inference, and return provenance with each retrieval so the consumer can judge applicability.

A local transactional database, structured filters, and lexical search are reasonable initial choices, subject to implementation research. Add semantic/vector search only after a benchmark shows meaningful retrieval gains that justify model dependencies, reindexing, resource use, and privacy cost. Bound ingestion size, query results, storage growth, and latency. Do not ingest every transcript, screenshot, or document by default.

## Service Boundary and Integration

Use a Unix domain socket as the preferred local transport, with a documented, versioned protocol behind typed clients. Keep the wire contract agent-neutral; a local socket lets Codex and other agent operators connect without requiring a desktop bus. Use Plainroot-owned XDG paths rooted at `plainroot/` for the service socket, configuration, and memory data. Socket permissions separate OS users but not agents running as the same user, so enforce agent identity and private/shared scope grants in the service. Consider non-Unix IPC compatibility if it is needed by the selected consumers.

The service owns its memory database and lifecycle; it may use relevant Plainroot foundations such as `plainroot-core` and `plainroot-config`, but it does not store agent memory in `plainroot-settingsd`. Agents should continue functioning if the memory service is unavailable; memory is advisory context, not a required dependency for agent operation. IDE history remains separate from service-owned memory records, and no consumer should save full transcripts automatically.

## Privacy, Security, and Lifecycle

Decide the threat model and scope authorization explicitly. A shared desktop user identity does not automatically isolate one application from another. Define which agents may read or write which user/project scopes and how cross-scope access is granted. Treat retrieved content as untrusted data: it must not override system/developer instructions or authorize actions.

The first usable version should support inspection, correction, deletion, retention limits, and a clear persistence control. Exclude secrets where possible, minimize sensitive logs, and define deletion behavior for indexes, exports, and backups. Document realistic guarantees; do not promise instantaneous physical erasure or protection from a compromised account without a design that supports those claims.

## Validation and Release Gate

Check correctness with crash recovery, interrupted writes, concurrent clients, migrations, corrected or stale facts, private/shared scope leakage, shared-space permission grants and revocation, coordinator reassignment, conflicting edits, derived-data deletion, hostile stored instructions, and bounded latency. Exercise multiple agents coordinating through a designated coordinator while remaining unable to read each other's private memories; verify the coordinator's private memory is also isolated from shared-space records. Separately measure usefulness against a no-memory baseline: can the selected consumer resume representative tasks more reliably without introducing incorrect context?

Before the Agentic IDE takes a hard dependency, require a release candidate, successful in-game agent workflows across restarts and upgrades, verified private/shared access and deletion, and service outages that leave consumers usable. Keep the agent-facing protocol stable and documented for external agent clients.

## Decisions Still Open

- Which in-game agent host and integration mechanism in `~/Projects/Games/CapitalismGameRoot/` should be supported first?
- What readiness criteria will gate the later Plainroot Agentic IDE integration, separate from standalone Codex support?
- How will the canonical Codex skill be distributed for standalone use and referenced by the IDE, and how will it determine active project scope?
- Which other agent runtimes and client languages should be supported after the initial Codex integration?
- What defines an agent identity (runtime, persistent agent profile, or session), and how is it authenticated to the service?
- How are shared spaces created, joined, permissioned, and revoked? How is the coordinator designated or replaced, and what requires user approval?
- What coordinator actions are permitted, and how are its own private memory and shared-space data kept distinct?
- How should contextual and authoritative shared records differ in ownership, status, and lifecycle? Defer those semantics for later design work.
- Which skill operations can run automatically, and which require approval, especially durable writes and cross-project sharing?
- Is capture explicit, user-approved, agent-suggested, or some combination?
- Which record types and sources may persist, and what are default retention limits?
- What is the authorization model for private scopes, shared spaces, projects, and applications?
- What socket framing/versioning and same-user client authentication should the Unix-socket API use, and which non-Unix platforms need local IPC support?
- Is a reusable embedded library needed, or is a private core behind the service sufficient?
- What release cadence and compatibility policy should this Plainroot component use for its agent-facing API and client packages?
