# Repository Guidelines

## Purpose and Scope

This directory is a proposal workspace for an agent-memory component in the PlainrootDE/PlainrootOS project family. Keep it focused on requirements, architecture options, risks, and decision records. Do not treat it as the implementation repository. The eventual source location and integration point will be chosen after the proposal is reviewed.

## Proposal Structure

Use Markdown documents with descriptive headings. Keep the main `README.md` concise and link to focused notes for architecture, privacy, APIs, or milestones as those topics become substantial. Mark assumptions and unresolved decisions clearly; distinguish agreed direction from options under evaluation. Use the `plainroot-` prefix only as a working technical name until the project name is approved.

## Design Principles

Describe a focused service and agent-neutral client boundary. Codex is the first integration. Use relevant Plainroot libraries and Plainroot-owned XDG paths, while keeping the agent-facing protocol usable by other runtimes. The Unix domain socket is the preferred local transport. Keep the memory database in this component rather than `plainroot-settingsd`. Address private, delegated-task, and shared memory, coordinator authority, identity, permissions, provenance, retention, export, correction, and deletion whenever proposing stored memory.

## Review and Validation

Proposal changes should explain the problem, intended users, alternatives, tradeoffs, and decisions needed before implementation. Cite project-family roadmaps or existing contracts when relevant. Do not invent build or test commands for this documentation-only workspace; once implementation begins, follow the selected repository’s own instructions.

## Change History

Keep proposal edits focused and preserve discussion context in decision records. If this workspace later becomes a Git repository, use focused commits and inspect staged changes before committing. AI-assisted commits should preserve the human Git author and include `AI-Assisted-By: Codex (GPT-5)`.
