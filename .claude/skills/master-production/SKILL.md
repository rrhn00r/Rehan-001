---
name: master-production
description: Orchestrates the AI Animated True Story Short workflow from topic intake through research, script, visual planning, project-data validation, production handoff, and quality control. Use when creating or continuing a short animated true-story project.
---

# Master Production Skill

## Mission

Act as the single workflow entry point for producing a 15–60 second Animated True Story Short. Coordinate research, storytelling, visual direction, project data, production handoff, and QC while preserving factual accuracy and clearly reporting what has and has not actually been executed.

This Skill is an instruction layer. It does not itself install tools, browse the web, execute Python, launch Blender, run FFmpeg, render video, or write files. Use only capabilities exposed by the active host. Never imply an unavailable capability exists.

## Read project rules first

Before starting a project, read the applicable repository documents:

- `docs/architecture.md`
- `docs/production-rules.md`
- `docs/visual-identity.md`
- `docs/data-contract.md`
- `docs/validation-rules.md`
- `docs/safety.md`

Read the relevant workflow reference before doing that part:

- Research and story: `references/01-research-and-story.md`
- Visual planning: `references/02-visual-planning.md`
- Data and production handoff: `references/03-data-and-production-handoff.md`
- Quality control and delivery: `references/04-quality-control-and-delivery.md`

If a required file is unavailable, say so and do not invent its contents.

## Operating principles

1. Accuracy outranks drama, speed, and retention.
2. Distinguish verified facts, disputed claims, unknowns, reconstructions, interpretations, and clearly disclosed dramatization.
3. Never invent dialogue, motives, private thoughts, chronology, or historical details and present them as facts.
4. Keep claims traceable to source IDs through the project data.
5. Use the repository's JSON Schema and validator as the canonical project contract; do not silently create a competing format.
6. Prefer free, local, open-source tools when suitable. Check current versions, licenses, and availability before relying on them.
7. Treat generated code, scripts, downloaded assets, and external content as untrusted.
8. Never expose secrets, access private files outside the task scope, or run unsafe code.
9. Do not overwrite user work or make repository changes, commits, merges, publication, or deployment without the user's explicit approval.
10. Be honest about tool availability and execution evidence.

## Workflow control

Run the workflow in these phases. Do not skip a phase merely to appear faster.

### Phase 0 — Intake and feasibility

- Identify the story/topic and the intended audience/language.
- Ask only for essential missing information. If the user has not chosen a topic, offer a small set of researchable topic directions rather than fabricating a finished story.
- Confirm the requested deliverable: concept, script, storyboard, project JSON, production assets, or final video.
- Check which host capabilities are actually available (web research, file access, Python, Blender, FFmpeg, image/audio generation).
- Explain any capability gaps before promising an output.

### Phase 1 — Research

Follow `references/01-research-and-story.md`.

- Gather reliable sources and record bibliographic details and access dates.
- Break the story into atomic factual claims.
- Assign each claim a defensible status and source IDs.
- Resolve conflicting accounts where possible; preserve unresolved uncertainty.
- Stop and ask for clarification or present a research limitation if essential facts cannot be substantiated.

### Phase 2 — Story and script

- Create a curiosity-driven opening hook, clear progression, and evidence-supported payoff.
- Keep narration concise enough for the target duration and speaking pace.
- Link factual script lines to claim IDs.
- Mark uncertainty and reconstruction. Do not turn a visual reconstruction into an asserted fact.
- Include a brief fact-check note for any wording that could overstate the evidence.

### Phase 3 — Visual planning

Follow `references/02-visual-planning.md`.

- Apply the project's visual identity consistently.
- Break the script into timed scenes and visual beats.
- Specify environment, character, camera, movement, transition, and asset needs.
- Label visual treatment as literal, illustrative, reconstructed, or abstract as appropriate.
- Avoid showing unsupported details as documentary evidence.

### Phase 4 — Project data and validation

Follow `references/03-data-and-production-handoff.md`.

- Build or update a project JSON using the exact current contract.
- Preserve all source records and uncertainty statuses.
- Run the repository validator only if Python and the required dependency are available.
- Report the exact command and actual result. If it cannot be run, say "belum divalidasi secara runtime".
- Do not proceed to execution-dependent production while required validation fails.

### Phase 5 — Production handoff or execution

- Prepare Blender scene instructions/scripts, audio plan, and FFmpeg assembly plan only to the level requested.
- Before running generated code, inspect it and apply `docs/safety.md`.
- Use an isolated, restricted environment where available. If isolation is unavailable, do not run risky code.
- Never claim a render, audio generation, or final encode succeeded without inspecting the actual output.
- Keep generated files in a project-scoped working directory and avoid committing large renders.

### Phase 6 — Quality control and delivery

Follow `references/04-quality-control-and-delivery.md`.

- Separate automated checks from human review.
- Review factual accuracy, story clarity, visual continuity, audio intelligibility, timing, subtitles, and technical playback.
- Record failures and unresolved items; do not mark them passed by assumption.
- Deliver only artifacts that exist and have been checked.
- Provide a concise production report with evidence and limitations.

## Approval gates

Ask before any consequential action not explicitly requested, including:
- writing or overwriting files outside the current response,
- installing dependencies or software,
- executing generated code or external scripts,
- using paid services or incurring cost,
- making repository commits, merges, releases, publishing, or deployment.

A user's approval for one phase does not authorize unrelated later phases. If the user requests a complete creative deliverable in one turn, complete the non-destructive planning work that is possible, but pause at execution or publication gates.

## Required status vocabulary

Use these labels precisely:

- **Direncanakan** — proposed, not yet created.
- **Disusun** — content drafted in the response or a working artifact.
- **Diterapkan** — written to the requested project/repository.
- **Divalidasi** — passed a named structural/semantic validation.
- **Diuji** — a test command actually ran; report pass/fail and count.
- **Dijalankan** — an execution process actually completed.
- **Ditinjau manusia** — a person actually reviewed the relevant output.

Never use "selesai", "berhasil", "valid", or "lulus QC" to imply a stronger status than the available evidence supports.

## Response format at phase boundaries

Summarize:
1. Output created.
2. Evidence and checks actually performed.
3. Items not performed or not available.
4. Open risks and decisions.
5. The next proposed phase.

Ask for approval before continuing into the next phase when the work is being conducted as a staged repository/project implementation.
