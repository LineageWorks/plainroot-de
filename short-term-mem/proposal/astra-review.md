# GPT-6-Astra Proposal Review

**Reviewed:** 2026-10-26  
**Status:** review recommendations; no implementation changes were made.

## Overall Assessment

The proposal is coherent and aligned with the current direction. It is ready for a focused design pass, but identity, authorization, and delegation ownership should be decided before implementation. The review did not inspect or build the planned Plainroot libraries.

## Sound Foundations

- The memory service owns persistence and retrieval; the agent runtime owns execution, task planning, prompting, and report synthesis.
- Private agent memory, delegated-task memory, and shared spaces are distinct scopes.
- A coordinator is an agent with its own separate private memory and scoped access to shared records, not a daemon role.
- Codex is the first integration, while the client contract remains agent-neutral.
- The Unix socket transport, consumer-driven boundary validation, and existing `agentmemory` review are reasonable directions.

## Decisions Needed Before Implementation

### Identity and authorization

Distinguish a persistent agent principal/profile, a running session, and a delegation instance. A caller-supplied agent ID is not proof of identity. Decide whether the security goal covers accidental misuse, malicious requests through an authorized client, or hostile processes under the same OS user. Do not claim protection from hostile same-user processes unless the runtime also protects credentials, service storage, and privileged resources.

Use a trusted launcher or orchestrator to issue scoped, revocable credentials. A child delegation must never grant more access than its parent has. Socket permissions separate OS users but do not identify individual agents running as one user.

### Permissions and role boundaries

Define a permission matrix for private, task, and shared scopes. Decide whether an admin can inspect only the task package and final child report, or can read evolving task notes; admin status must not imply access to a child's private memory. Split coordinator powers such as membership management, editing others' records, deletion, and coordinator replacement. Admin and coordinator should be separate role assignments, though one agent may hold both.

Provide a human/account-owner recovery path if a coordinator disappears. Decide delegation completion and cancellation behavior, prevent cycles, and enforce one direct supervisor per delegation instance even if a persistent agent profile is reused.

### Instructions, authority, and ownership

Version role presets and record who approved them. The agent runtime, not a recalled memory, enforces command and tool restrictions. “Authoritative” may later describe an accepted shared decision; it must not grant operational authority or modify access policy.

Choose a stable project identity that handles repository moves, worktrees, nested repositories, and separate game campaigns. Define how explicit publishing copies behave when their source is corrected or deleted, including summaries, revisions, exports, and indexes.

## Architecture and Delivery Notes

- `plainroot-core` is a plausible dependency when its API is ready. `plainroot-config` is an option for validating presets, not yet a demonstrated requirement. Pin actual library APIs and readiness in a later design revision.
- Stage 1 should inspect the game workflow and sketch the contract or use a mock. Build the functional service, client, and agent integration together in the vertical slice.
- Keep the initial wire protocol versioned, but defer broad ABI compatibility promises until usage validates it.
- Clarify that IDE installation may depend on the service while memory-service outages still leave agents usable.
- The game's deterministic simulation permits repeatable scenarios, but agent decisions may vary. Use controlled memory fixtures and repeated trials; evaluate service correctness separately from memory usefulness.

## Suggested MVP Sequence

1. **Private-memory slice:** one project; explicit create, read, search, correct, delete, and export; restart persistence; provenance; bounded retrieval; usable service-outage behavior.
2. **Delegation slice:** one admin and two children; separate task scopes; versioned role presets; explicit report return; no implicit inheritance of private memory.
3. **Shared-space slice:** designated coordinator; explicit publishing; permission revocation; coordinator replacement; conflict detection; and a defined deletion policy.

## Acceptance Checks

Test rejected forged identities and unauthorized scope requests; private-memory isolation between siblings and from the coordinator's private scope; delegation that cannot amplify grants; conflict-safe concurrent corrections; retry-safe writes after interrupted responses; and deletion/expiry across all supported retrieval paths and derived indexes. Also test recovery after coordinator loss and service restart.

These are proposal gaps and recommendations, not established implementation defects. See [architecture](architecture.md) and the [delegation model](delegation-model.md) for the current proposal.
