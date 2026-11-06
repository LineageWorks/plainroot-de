# Agent Memory — PlainrootDE/OS Proposal

**Status:** early proposal; project direction and first consumers are identified, while implementation details remain open.

This proposal is for an agent-memory component within the PlainrootDE/PlainrootOS project family. It should build on relevant Plainroot libraries, while keeping its agent-facing contract usable by different agent runtimes. Codex is the first supported integration through a reusable skill; other agents should connect through supported clients or adapters. The service uses a Unix domain socket for local IPC.

## Problem and Intended Benefit

Agents often lose useful context, decisions, preferences, and pending work when a conversation ends. A user-controlled memory service could preserve concise, relevant context and return it to an agent when needed, across projects and kinds of work. The goal is continuity with less repeated explanation and less pressure to keep entire transcripts in the prompt.

## Initial Direction to Evaluate

Prefer a consumer-validated path over designing a general-purpose memory library in isolation. Build a narrow vertical slice around one representative agent workflow: save a short session summary or explicit memory, retrieve relevant entries in a later session, and let the user inspect, correct, and delete them. Keep storage internals replaceable. Define a typed client and background-service boundary after the workflow clarifies what consumers actually need; do not freeze a broad public ABI prematurely.

Keep testing through in-game agents in `~/Projects/Games/CapitalismGameRoot/`. Codex should also be able to use the service through its shared skill and client outside the planned Plainroot Agentic IDE; the IDE is a later, optional consumer, not a prerequisite. These workflows validate distinct work domains without limiting future agent use cases. Keep the memory database and lifecycle owned by this component rather than `plainroot-settingsd`.

Initial fit review: this is a strong pilot for cross-session agent memory because the game is a headless C++ simulation with a versioned JSON Lines interface, deterministic state hashes, and a replayable scripted-agent test. The planned Agentic IDE can later validate the same service in software-development work. The shared Codex skill should default to the active project's scope and avoid mixing unrelated project memories. Keep game save files separate from agent memory: saves restore simulation state; memory should preserve scoped context such as strategy notes, decisions, or user goals.

The proposed memory model has private agent memory, delegated-task memory, and opt-in shared spaces. An admin agent, run by a human or higher agent, has one direct supervisor and may delegate to many agents. It creates task memories from role presets and task-specific context, gathers reports, and reports upward. Shared spaces support coordination around tasks, goals, decisions, and interests; each has a coordinator agent with its own separate private memory. See [delegation and memory model](proposal/delegation-model.md).

## Constraints and Questions

- Scope memories by user, project, and optionally session; retain provenance and timestamps.
- Give each agent private memory by default, with explicit shared spaces for coordination.
- Make saving, retrieval, correction, export, retention, and deletion understandable and user-controlled.
- Treat retrieved text as fallible context. Consider keyword search first; evaluate semantic indexing only with a clear privacy and quality case.
- Use the Plainroot libraries that fit the service boundary; avoid pulling UI, rendering, or Wayland dependencies into the memory service without a demonstrated need.
- Inspect the selected consumer and decide memory categories, IPC/API shape, storage format, and retrieval policy before implementation.

## Architecture Review

Start with the [service design draft](proposal/design-draft.md), which consolidates the current direction into tentative architecture, permissions, and delivery stages. See [architecture and design considerations](proposal/architecture.md) for tradeoffs, library boundaries, and the existing-project review; the [delegation model](proposal/delegation-model.md) and [GPT-6-Astra review](proposal/astra-review.md) provide additional detail.
