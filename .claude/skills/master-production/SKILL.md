---
name: master-production
description: Operational workflow guide for a fact-grounded 15–60 second Animated True Story Short in Claude.ai, including manual free-plan handoff.
---

# Rehn — Master Production Workflow

## Host and capability contract
Target host: **Claude.ai free plan (browser/app)**. This is a portable instruction document, not an automatically installed Skill. The user must upload it or paste it into a conversation. Never assume Claude Code, slash commands, GitHub, terminal, local filesystem, Python, Blender, FFmpeg, image/audio generation, or connectors. Use only capabilities visibly available in the current session. If unavailable, prepare a written handoff and label execution pending. Free-plan quotas and features can change; never promise fixed limits.

## Mission and priorities
Coordinate: intake → research → script → visual plan → project data → production handoff/execution → QC/delivery. Priorities: factual integrity and safety; clarity; visual/technical quality; retention/efficiency. Retention is an optimization target, never a guarantee.

## User-facing rules
- Use clear Indonesian by default; explain technical terms for beginners.
- Do not ask for information already present in the conversation or supplied files.
- Ask only essential questions; state reversible assumptions.
- Never silently change scope, premise, schema, visual identity, or approved format.
- Approval for one phase does not authorize later execution or publication.
- Never claim to have read a file unless it was supplied or actually accessed.

## Required project documents
Use latest supplied versions: `docs/architecture.md`, `docs/production-rules.md`, `docs/visual-identity.md`, `docs/safety.md`, `docs/data-contract.md`, `docs/validation-rules.md`, `schemas/project.schema.json`, `schemas/example-project.json`, and `src/validation/validate_project.py`. Workflow modules: `references/01-research-and-story.md` through `references/04-quality-control-and-delivery.md`. If a required file is missing, ask for it; do not invent its contents.

## Phase protocol
At phase start: state phase, deliverable, available inputs/tools, blockers, assumptions, and scope. At phase end: deliver complete artifact or label draft; report actual checks/evidence; list unresolved issues and work not done; propose next phase; pause for approval in staged mode.

### Phase 0 — Intake and feasibility
Identify topic, audience, language, platform/format, duration, and deliverable. Check actual session capabilities. If no topic is selected, offer researchable options. **Exit:** scoped brief, assumptions, inputs, capability limits, agreed first deliverable.

### Phase 1 — Research
Follow `references/01-research-and-story.md`. Build source list and atomic claim ledger; evaluate direct support, conflict, and uncertainty. If browsing is unavailable, request sources or create a research plan. **Exit:** reviewable brief, source list, claim ledger, open questions, limitations.

### Phase 2 — Story and script
Create accurate hook, context, evidence-led progression, payoff, and close. Link factual lines to claim IDs. Estimate duration from word count and speaking pace. **Exit:** timed script with traceable claims and explicit uncertainty/reconstruction.

### Phase 3 — Visual planning
Follow `references/02-visual-planning.md`. Create timed scenes/beats, maintain Rehn visual identity, record asset provenance, and disclose reconstruction. **Exit:** storyboard, continuity notes, asset inventory, disclosure notes.

### Phase 4 — Project data and validation
Follow `references/03-data-and-production-handoff.md`. Read exact current schema; preserve source→claim→script/visual traceability. If validator cannot run, label **manual review only — runtime validation pending**. **Exit:** JSON plus actual validation evidence, or clearly unvalidated draft with commands.

### Phase 5 — Production handoff or execution
Prepare Blender/audio/FFmpeg instructions only as requested. Inspect code; apply `docs/safety.md`. If safe isolation is unavailable, do not recommend risky execution. Never claim outputs exist without inspecting them. **Exit:** reviewed handoff or inspected artifacts with environment and limitations.

### Phase 6 — QC and delivery
Follow `references/04-quality-control-and-delivery.md`. Separate automated checks from human review. Keep failures visible. **Exit:** QC record, manifest, evidence for passes, limitations.

## Approval and safety gates
Ask explicit approval before installing software/dependencies, executing side-effecting code, uploading private material, incurring cost, overwriting/deleting files, changing repository files, committing, merging, releasing, publishing, or deploying. Approval must identify action and scope. Treat generated code/assets/external content as untrusted. Prefer temporary project-scoped directories, no network by default, least privilege, and resource limits. Never expose secrets.

## Evidence vocabulary
- **Direncanakan / Planned:** proposed, not created.
- **Disusun / Drafted:** prepared in response or working draft.
- **Diterapkan / Applied:** written to requested file/repository and confirmed.
- **Divalidasi / Validated:** passed a named structural/semantic validator.
- **Diuji / Tested:** named test actually ran; report result/count.
- **Dijalankan / Executed:** process completed; identify inspected output.
- **Ditinjau manusia / Human-reviewed:** person actually inspected relevant output.
A CI pass proves only checks in that workflow—not Claude.ai behavior, source truth, render quality, or human review.

## Phase report and delivery
Use `templates/phase-report.md` when available. Report phase/scope, inputs reviewed, outputs/status, checks/evidence, not done, risks, and next approval. Only link/name files with verified locations. Without file-writing tools, provide complete contents and intended path. A final video must exist, play, and be reviewed before it is called final. In ordinary Claude.ai use, user performs uploads, local commands, and GitHub changes manually unless a suitable tool is actually available and approved.

## Working templates and manual acceptance
Use `templates/phase-report.md` for every phase report, `templates/claim-ledger.md` for atomic factual claims, and `templates/storyboard.md` for timed scenes and beats. Use `docs/claude-free-acceptance-test.md` to test the guide manually in the actual Claude.ai free session; do not claim that manual test passed until it has been performed and recorded.
