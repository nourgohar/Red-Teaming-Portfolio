# Platform Product Specification

**Product:** NOUR GOHAR | RED TEAM FIELD SCHOOL  
**Repository:** RedTeam-Agent (educational platform direction supersedes the previous AI Agent Core roadmap)  
**Audience:** One learner preparing for Junior and Mid-Level Red Team Operator roles.

## Product intent

A premium, local-first interactive course combining theory, safe practical exercises, diagnostic placement, interview practice, evidence capture, and professional reporting. The platform is a learning guide, not an offensive agent or lab controller.

## Learner profile and uncertainty

### Verified requirements

The requester specified a 14-day interview sprint, a 90-day learning path, React + TypeScript + Vite, responsive UI, offline/local content, IndexedDB progress and notes, import/export, no external API dependency, cloud DB, telemetry, embedded AI key, arbitrary host shell command execution, or autonomous exploitation. Practical work must remain isolated/local or explicitly authorized. Existing scaffold must be preserved; Phase 1 asks for documentation only.

### Provisional learner claims

Approximately eight years in information security and penetration testing; practical experience needing refresh; Red Team specialization; Parrot Security 7.4; Burp Suite Professional; basic Python; M2 Pro with 16 GB RAM and limited disk; interview deadline in 14 days. These claims guide suggestions but must not bypass diagnostics.

### Unknown until assessed

Skill level by domain, daily study capacity, target job description and sector, current installed lab versions, free storage, accessibility preferences, language preference, and whether interview is technical/practical/panel format. Platform onboarding should capture optional answers locally and allow “skip/unknown.”

## Experience principles

- Premium but restrained field-school identity: editorial typography, dark ink/graphite foundation, warm paper surfaces for reading, a single high-visibility signal color, clear focus states, generous spacing, purposeful progress visualization. Avoid militaristic imagery, fake terminal output, and gamified offensive scoring.
- Responsive from small phone to desktop; lesson content remains readable and usable by keyboard and screen reader.
- Show the distinction between concept, authorized lab practice, evidence, reflection, and assessment.
- Clearly label provisional assumptions, assessed proficiency, and unassessed domains.
- No runtime network dependency. External resources are plain links, with local reference metadata and offline alternatives.

## Product information architecture

1. **Dashboard:** 14-day sprint / 90-day path toggle, next activity, diagnostic status, time budget, progress and resume.
2. **Diagnostic:** domain assessments, confidence, evidence notes, results, recommendations, retake history.
3. **Learning path:** day/week map, prerequisites, outcomes, theory cards, practical lab, guided challenge, independent challenge, reflection, gate.
4. **Lab workspace:** static instructions, synthetic artifacts, checklists, evidence notes, stop conditions, cleanup checklist. Never launches shell commands or controls target applications.
5. **Interview room:** question bank, scenario prompt, response timer (optional), self-assessment rubric, answer notes and retry.
6. **Evidence notebook:** findings, evidence references, assumptions, scope, impact, remediation, ATT&CK mapping, and report preview/export.
7. **Resources:** version-aware local resource catalog and offline materials.
8. **Settings/data:** privacy explanation, export/import, reset/delete, accessibility, study-time preferences.

## Course content schema

Each course unit must provide:

- Stable `id`, title, module, day/week placement, estimated minutes, version, and prerequisites.
- Audience gate: junior, mid-level extension, or both.
- Learning outcomes with observable verbs and assessment criteria.
- Theory: key terms, diagrams or synthetic examples, common misconceptions, and citations.
- Practical exercise: authorization boundary, environment, setup prerequisites, exact safe steps for the learner to perform manually, expected observations, evidence checklist, stop conditions, cleanup, and no-lab alternative.
- Guided lab and independent challenge, with hints separated from scoring.
- Interview question/scenario and model answer rubric (criteria, not a script to memorize).
- Rubric, pass threshold, remediation links, ATT&CK mapping where relevant, and source/version metadata.
- Explicit marking of content that is conceptual only, simulated, or requires an independently authorized local lab.

## Local data and privacy model

- IndexedDB stores learner profile choices, module completion, diagnostic attempts, notes, evidence drafts, rubric scores, bookmarks, and content version references.
- No account, cloud database, telemetry, analytics beacon, external AI API, or embedded key.
- Export is explicit user action to a documented JSON format with schema version and timestamp. Warn that notes may be sensitive; never export automatically.
- Import validates schema, size, field types, and version; show a preview and require user confirmation before replacing/merging. Reject executable content and unknown fields where appropriate.
- Delete/reset is discoverable and offers a clear confirmation. Keep content separate from learner data so course updates do not erase progress.
- Content is packaged locally. The app should operate with network disabled after initial local launch.

## Safety and boundaries

The application does not execute commands, spawn processes, access lab targets, send traffic, run payloads, provide autonomous exploitation, or manage C2. Exercises are instructional materials, synthetic evidence, or manually completed local labs. Every lab page presents scope and stop conditions. Any future integration or host automation requires a separate product and safety review; it is outside this specification.

## Implementation direction (not authorized in this phase)

- React + TypeScript + Vite; Tailwind CSS with a small tokenized design system; select Kokonut UI components only where they improve usability and accessibility.
- Content as local versioned TypeScript/JSON/Markdown data with schema validation; avoid a server requirement.
- IndexedDB repository abstraction and versioned import/export. No dependency installation or application creation is part of this documentation deliverable.
- Unit-level content/schema tests and safety/privacy review before release; manual keyboard, responsive, offline, and data round-trip QA.

## Acceptance criteria for a future implementation

- Learner can complete diagnostic, receive transparent provisional placement, and follow either path without account or network.
- Every module includes theory, practical learning, guided and independent work, outcomes, prerequisites, rubric, safety boundary, and resource/version citations.
- Progress and notes persist locally; export/import round trip is validated; reset works.
- UI is responsive, keyboard navigable, readable, and branded.
- No runtime API key, telemetry, cloud storage, shell execution, scanning, exploitation, or target connectivity exists.

## Implementable course content schema (normative)

Represent content as versioned local JSON/TypeScript data validated against a runtime schema. The canonical record has:

- `schemaVersion`, `contentVersion`, `id`, `title`, `moduleId`, `day`, `sequence`, `estimatedMinutes`, `roleLevels`, `prerequisiteIds`, `tags`, and `optional`.
- `objectives[]`: stable ID, observable verb, condition/context, success measure, role level, and linked rubric dimensions.
- `theory`: concepts, definitions, diagrams/artifact references, misconceptions, citations, and `resourceRefs[]` with version/status metadata.
- `guidedDemo`: instructor walkthrough steps, expected reasoning checkpoints, and annotated expected result.
- `lab`: packet ID, synthetic/manual classification, scope statement, preconditions, isolation, numbered learner steps, expected observations, stop conditions, cleanup, troubleshooting branches, and no-download alternative. Disallow executable/script/command fields in schema and renderer.
- `challenge`: independent variant packet, prompt, allowed references, submission format, and attempt rules.
- `hints[]`: exactly three ordered levels (`concept`, `evidence`, `worked_reasoning`), disclosure state, and scoring impact; hints teach reasoning without hiding safety checks.
- `evidenceArtifacts[]`: type, required fields, sensitivity label, local storage key, export behavior, and assessment links.
- `interview[]`: prompt, follow-ups, expected reasoning indicators, red flags, response time, and rubric linkage.
- `reportingTask`: audience, template ID, required sections, quality criteria, and fact/inference distinction.
- `rubric`: dimensions with 0–4 behavioral anchors for junior and mid-level, critical flag, pass threshold, safety override, and assessor/self-score mode.
- `completionRules`: required items, minimum scores, safety gate, retries, deferred/waived optional content behavior, and completion timestamp.
- `remediation[]`: linked lesson/challenge IDs, recommended order, retest policy, and evidence retention rule.
- `resourceVerification[]`: canonical URL, publisher, version/revision, stable/development/rolling status, verified date, applicable modules, license/offline status.

Daily schedule is explicit data, not computed from week labels: each day 1–90 has one ordered core assignment, estimated duration, optional extension, rest/recovery flag, and gate. Day-specific sprint core may be shared with the 90-day curriculum by reference; progress is keyed to assignment ID and completion can carry forward only when content version and assessment evidence match. Deferred days remain visible and do not silently shift day numbers.

## Local progress behavior

IndexedDB records content version, assignment state (`not-started`, `in-progress`, `deferred`, `complete`, `needs-remediation`), elapsed self-reported minutes, answers/notes, evidence artifacts, hint use, rubric scores by role, attempt history, and remediation links. Dashboard completion is derived from required completion rules, not simple clicks. Users can mark a day deferred and use recovery assignments; assessments remain transparent. Import/export must preserve schema version and course version, validate data before write, preview merge/replace, and remain entirely local.

## Hardware, storage and lab policy

- Target: MacBook M2 Pro, 16 GB RAM; profile remains provisional. Core platform bundle target ≤25 MiB; default synthetic lab packet bundle ≤10 MiB total, with individual packet target ≤1 MiB. Text-first and compressed JSON/CSV; no bundled VM or container images.
- Optional downloadable assets require explicit opt-in, exact size, source/license, checksum, and a synthetic no-download equivalent. The app never fetches them automatically.
- Baseline memory expectation: modern browser plus platform under 1 GB incremental working set for content-only lessons; no claim for external lab applications. Avoid parallel local VMs; at most one optional lab VM at a time, and none required. 16 GB host RAM is shared with macOS and Burp/Parrot; learner must assess free memory before manual lab use.
- Reuse existing Parrot and Burp only when learner confirms versions and isolation; use saved requests and synthetic artifacts by default. WebGoat is optional only if already installed and explicitly isolated. Cloud identity is optional, synthetic by default, and never requires an account. No GOAD full or multiple VMs.
