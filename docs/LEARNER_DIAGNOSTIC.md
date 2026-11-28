# Learner Diagnostic — Red Team Field School

**Brand:** NOUR GOHAR | RED TEAM FIELD SCHOOL  
**Purpose:** Establish a measured starting point before adapting the 14-day interview sprint and 90-day course. This diagnostic is educational and does not test external systems.

## Learner information status

### Verified within this project

- The learner has requested a personalized Red Team learning platform and a diagnostic before proficiency assumptions are made.
- The learner requested a 14-day interview preparation track and a 90-day learning target.
- The platform should work locally/offline, avoid external APIs and telemetry, and never execute arbitrary host shell commands.

These facts are verified as stated requirements, not independently verified personal credentials.

### Provisional, self-reported profile

- Approximately eight years in information security and penetration testing.
- Practical experience exists but needs refreshing.
- Red Team is the primary specialization.
- Parrot Security 7.4, Burp Suite Professional, basic Python.
- MacBook M2 Pro, 16 GB RAM, limited free disk space.
- Interview deadline in 14 days.

Use these details to suggest defaults, never to skip assessment or label a competency as passed.

### Awaiting assessment

Current proficiency in networking, Windows internals, Active Directory, Linux, web/API security, cloud identity, adversary emulation, C2 concepts, OPSEC, detection awareness, scripting, evidence handling, reporting, and interview communication. Also confirm daily study time, interview role description, available local lab applications, and free disk space.

## Administration

- Suggested duration: 90–120 minutes, split into sessions if needed.
- Modes: closed-note recall (20 min), open-reference practicals (45–60 min), written debrief (20 min), confidence rating (5 min).
- Every task is a self-contained prompt, local synthetic artifact, or explicitly authorized lab. The platform never launches commands, scans, contacts targets, or runs payloads.
- Record answer, evidence/notes, elapsed time, confidence (1–5), hint use, and assessor rubric. Permit “not yet assessed.”

## Diagnostic sections and scoring

Score each domain 0–4 using the common rubric below. Do not infer a pass from years of experience or tool familiarity.

| Domain | Prompt or safe task | Evidence of proficiency |
|---|---|---|
| Networking | Explain a supplied packet-flow diagram; identify where DNS, routing, TLS, and proxy boundaries matter. | Correct flow, trust boundaries, assumptions, and useful validation evidence. |
| Linux | Given a synthetic process/file/permission snapshot, explain likely privilege boundaries and propose non-invasive validation. | Accurate permissions/process reasoning; no destructive changes. |
| Windows | Explain token, service, process, and logging concepts from a provided fictional host profile. | Distinguishes identity, integrity, service context, and evidence needed. |
| Active Directory | Draw a trust/ACL relationship from a fictional directory graph and identify a safe validation plan. | Correct graph reasoning, scope checks, likely impact, and defensive observables. |
| Web/API | Review a bundled fictional HTTP request/response and API schema; identify hypotheses and propose safe tests. | Reproducible evidence, authorization checks, input/identity boundaries, impact and remediation. |
| Cloud identity | Interpret a synthetic role/permission graph and identify excessive privilege paths. | Correct principal/resource/action reasoning; tenant boundary and audit evidence. |
| Adversary emulation/C2 | Map a fictional exercise objective to a bounded emulation plan and explain C2 lifecycle concepts. | Objective-led, minimally intrusive plan with stop conditions and detection coordination; no live C2. |
| OPSEC/detection | Review fictional telemetry and engagement constraints; explain operational risk and likely detections. | Balances visibility, safety, rules of engagement, and transparent reporting; no evasion instructions. |
| Python/automation | Read a short local-only pseudocode/data transformation task; describe tests and failure handling. | Clear, bounded automation design; safe input handling; no shell execution or network calls. |
| Evidence/reporting | Turn a synthetic finding packet into a concise finding with reproduction conditions and remediation. | Traceable evidence, scope, impact, confidence, limitations, and actionable remediation. |
| Interview communication | Give a 3-minute incident/engagement walkthrough and answer a scope-change scenario. | Structured explanation, sound judgment, clear uncertainty and escalation. |

## Common 0–4 rubric

- **0 — Not demonstrated:** no answer, unsafe scope assumptions, or materially incorrect reasoning.
- **1 — Foundational:** recognizes terms but cannot connect them to evidence or safe procedure.
- **2 — Developing:** mostly sound with prompts; misses important assumptions, validation, or impact.
- **3 — Job-ready for junior gate:** independently correct, scoped, evidence-led, and communicates limitations.
- **4 — Mid-level signal:** prioritizes ambiguity and impact, adapts method, coordinates stakeholders, explains detection and remediation, and mentors through reasoning.

Any unsafe scope behavior caps the relevant domain at 0 until a remediation reflection is completed. This is a learning gate, not a judgment of character.

## Adaptive placement and gates

- A domain at 0–1 receives prerequisite refreshers and guided labs before independent work.
- A domain at 2 receives short targeted practice and a retest.
- A domain at 3 may proceed to independent challenges and junior competency evidence.
- A domain at 4 may use mid-level extension tasks but still completes cross-domain capstones.
- **Junior readiness gate:** at least 3 in scope/safety, evidence/reporting, communication, and all domains required by the target job; no unremediated safety failure. This is a course completion indicator, not a hiring guarantee.
- **Mid-level readiness gate:** repeatable 3–4 performance across all core domains, with 4-level evidence in planning, ambiguity management, emulation/detection coordination, reporting, and stakeholder communication.

## Learner record and privacy

Store diagnostic answers, notes, scores, confidence, timestamps, and course selections locally in IndexedDB. Make export/import user-initiated and explain that exported files may contain sensitive notes. No account, telemetry, cloud sync, or automatic upload. Provide delete/reset controls. Diagnostic content is versioned so retakes can be compared fairly.

## Role gate rubric dimensions

Score each dimension 0–4. A gate requires evidence artifacts and a scenario response; tool names or confidence alone score 0. Level anchors: 0 unsafe/incorrect or absent; 1 terminology only; 2 partially correct with prompts; 3 independently sound junior performance with clear scope and evidence; 4 independent, adaptive mid-level judgment that weighs alternatives, impact, detection, and stakeholder needs.

| Dimension | Junior evidence at 3 | Mid-Level evidence at 4 |
|---|---|---|
| Technical investigation | Tests a hypothesis against supplied evidence; records limitations. | Independently prioritizes competing hypotheses and requests only decision-relevant evidence. |
| Enumeration reasoning | Explains a bounded order of checks from an authorized synthetic scope and what each result means. | Adapts prioritization to constraints, uncertainty, impact, and stopping conditions; does not equate volume with quality. |
| AD attack-path analysis | Correctly traces synthetic graph prerequisites, blockers, and remediation. | Compares paths, confidence, blast radius, falsifiers, and least-disruptive validation; explains alternatives. |
| Web/API analysis | Produces reproducible, minimal evidence of an authorization/input issue and fix. | Reasons about business context, impact, test limits, and validation plan under changing constraints. |
| Emulation planning | States objective, scope, safe simulation, expected evidence, and stop rule. | Designs objective-led emulation with measurable outcomes, dependencies, deconfliction, expected telemetry, and fallback. |
| Operational risk | Identifies impact and escalates uncertainty. | Makes and documents proportional proceed/pause/stop decisions; communicates tradeoffs and obtains required approval. |
| OPSEC | Describes exposure and rules without evasion behavior. | Balances operational exposure, safety, transparency, and objective; does not conceal activity from authorized stakeholders. |
| Detection awareness | Identifies likely data sources and plausible alert implications. | Correlates synthetic signals, acknowledges blind spots, coordinates with defenders, and adjusts plan responsibly. |
| Decision-making | Uses scope, evidence, and stop criteria to decide. | Independently revises priorities under new evidence, time pressure, or impact while maintaining scope. |
| Reporting | Delivers traceable finding, confidence, impact, remediation. | Synthesizes campaign-level evidence, separates facts/inference, prioritizes, and adapts technical/executive messages. |
| Debriefing | Explains work and accepts questions/corrections. | Leads constructive debrief, resolves disagreement with evidence, captures lessons and owners. |

**Junior gate:** score ≥3 on safety/scope, investigation, relevant technical domains, evidence/reporting, communication/debrief; all other required role domains ≥2 with remediation plan. **Mid-Level gate:** score ≥3 in every dimension and ≥4 in operational planning, independent investigation, emulation, risk/scope, detection-aware decision-making, reporting, and debriefing across two distinct scenarios. Repeat on a fresh synthetic packet. Any safety/scope score <3 blocks both gates.
