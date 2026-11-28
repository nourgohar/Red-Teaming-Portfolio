# Learning Path Blueprint

**Brand:** NOUR GOHAR | RED TEAM FIELD SCHOOL  
**Purpose:** Complete curriculum specification for a 14-day interview sprint and a 90-day progression from diagnostic placement through Junior Operator competencies and Mid-Level Operator extension. This document defines educational structure; it does not authorize or implement offensive functionality.

## Learner profile: facts, assumptions, assessment

### Verified requirements

The learner requested a personalized practical and theoretical Red Team curriculum; preparation for Junior and Mid-Level Operator roles; a diagnostic before assigning proficiency; 14-day interview preparation and a 90-day target; both guided labs and independent challenges; interviews, scenario assessment, evidence/reporting, ATT&CK mapping, the listed technical domains, and practical rubrics. The platform is local-first and must not execute arbitrary host shell commands or autonomous exploitation.

### Provisional, self-reported profile

About eight years in information security and penetration testing; prior practical experience needing refresh; Red Team specialization; Parrot Security 7.4; Burp Suite Professional; basic Python; MacBook M2 Pro/16 GB with limited disk; interview in 14 days. These statements do not establish any competency or guarantee environment availability.

### Awaiting diagnostic or learner confirmation

Proficiency per domain, daily available study time, target role/job description, interview format, installed Parrot/WebGoat versions, free disk, cloud platform relevance, and preferred accessibility/language options. Diagnostic procedure and scoring are in `LEARNER_DIAGNOSTIC.md`.

## Course operating model

- **14-day sprint:** interview-focused 14-day sequence. Default daily workload is 2–3 focused hours; if less time is available, complete the starred core blocks and defer extensions. The deadline and duration are learner-reported and should be confirmed.
- **90-day path:** three phases, 13 weeks. Suggested pace 1–2 hours on five days per week, with one consolidation/rest day; stretch to match available time. Day 1–14 content aligns with the sprint; remaining days deepen practical judgment and mid-level ownership.
- Each day includes a theory block, safe practical block, guided lab, independent challenge, evidence artifact, and interview question/scenario. Some days pair a shared lab with different junior and mid-level outcomes.
- Practical work is either synthetic/offline or manually performed in a learner-confirmed isolated local lab (existing Parrot/WebGoat). The platform supplies instructions and captures notes; it never runs commands, scans, sends traffic, or controls applications.
- No large VM downloads, GOAD full, large C2 infrastructure, or multiple vulnerable apps. Every exercise has a no-install synthetic alternative, explicit scope, stop conditions, and cleanup.

## Competency levels

### Junior Operator

Can follow rules of engagement, maintain scope, explain a testing plan, conduct bounded checks in an authorized lab with supervision, interpret common Windows/Linux/network/web evidence, preserve reproducibility, map relevant behavior to ATT&CK, communicate uncertainty, and produce a clear finding with impact and remediation. Knows when to stop and escalate.

### Mid-Level Operator

Can translate objectives into a prioritized and bounded engagement plan; reason across identity, endpoint, network, web/API, and cloud identity; select minimally intrusive emulation behaviors; coordinate with detection/blue teams and stakeholders; adapt to unexpected evidence without scope drift; assess operational risk and OPSEC tradeoffs; mentor junior staff; synthesize campaign-level evidence into defensible reporting and actionable recommendations.

## Module blueprint and competency map

Every module requires stated prerequisites, measurable outcomes, theory, guided practice, independent challenge, evidence artifact, interview prompt, rubric, safety boundary, and versioned citations.

| ID / module | Prerequisites | Outcomes | Practical and evidence | ATT&CK relationship |
|---|---|---|---|---|
| M0 Diagnostic, scope, and engagement craft | None | Establish baseline; distinguish authorization, scope, rules, assumptions, and stop conditions. | Analyze fictional rules of engagement; produce scope checklist and escalation note. | Tactics/techniques are taxonomy only; no technique is performed. |
| M1 Networking and protocol foundations | M0 | Explain DNS, TCP/IP, routing, TLS, proxies, segmentation, and trust boundaries. | Annotate synthetic packet-flow and DNS/TLS timeline; evidence diagram with assumptions. | Map observable behavior only when relevant; avoid forcing mappings. |
| M2 Linux systems and evidence | M0–M1 | Explain users/groups, permissions, processes, services, logs, and common privilege boundaries. | Review static fictional host snapshot; create evidence-led triage note and safe validation plan. | Map fictional behaviors to ATT&CK with technique version citation. |
| M3 Windows internals and telemetry | M0–M1 | Explain processes, tokens, services, authentication, security boundaries, and audit sources. | Interpret synthetic process tree/event snippets; produce timeline and detection questions. | Map relevant behavior and data sources using pinned ATT&CK release. |
| M4 Active Directory and identity paths | M3 recommended | Read directory object, trust, group, and ACL relationships; identify risk and safe validation. | Synthetic graph challenge; explain hypothetical path, authorization checks, remediation, and evidence needs. | Identity/discovery/lateral movement concepts mapped descriptively; no live directory actions. |
| M5 Web and API assessment | M1; existing Burp useful but not required | Analyze HTTP, sessions, authorization, input handling, API schemas, and business logic safely. | Synthetic request/response packet; optional manual review of existing isolated WebGoat; produce reproducible finding. | Map applicable behaviors; focus on OWASP and evidence, not technique count. |
| M6 Scripting and repeatable analysis | Basic computer literacy; Python diagnostic informs pace | Read/write small data transformations, parse supplied logs, validate inputs, test edge cases. | Local synthetic JSON/CSV transformation design; evidence includes test cases and limitations. No shell/network calls. | Support mapping/report data quality, not execution. |
| M7 Adversary emulation and C2 concepts | M2–M4 | Explain objective-driven emulation, C2 architecture/lifecycle, control boundaries, and safe simulation. | Tabletop a fictional objective using static event cards; write emulation plan, detection coordination, and stop rules. | Map objectives to ATT&CK; cite version and distinguish plan from activity. |
| M8 OPSEC, detection, and engagement coordination | M0, M3, M7 | Reason about operational exposure, logging, alerting, safety, and stakeholder coordination. | Review synthetic telemetry and constraints; draft deconfliction and stop/escalation decision. | Relate behaviors to data sources and defensive detections; no evasion practice. |
| M9 Cloud identity | M3/M4 concepts | Read synthetic principal-role-resource-action graphs; explain excessive privilege and audit boundaries. | Review fictional cloud identity graph and log bundle; create risk memo and control recommendations. | Map only relevant identity behaviors to pinned ATT&CK cloud matrix. |
| M10 Evidence, reporting, and communication | M0; develops throughout | Maintain evidence integrity, distinguish fact/inference, rate confidence, communicate impact and remediation. | Assemble synthetic evidence bundle into finding and executive summary; present a 5-minute debrief. | Include justified ATT&CK mapping with version; allow “not applicable.” |
| M11 Integrated capstone and interview | M0–M10 | Plan, interpret evidence across domains, prioritize, communicate, and reflect at role level. | Fictional, bounded tabletop; deliver plan, evidence ledger, findings, ATT&CK map, detection collaboration, and oral defense. | Map campaign narrative with explicit confidence and mapping limitations. |

## Reusable module lesson pattern

1. **Orient (5–10 min):** role relevance, prerequisites, scope/safety, outcome checklist.
2. **Learn (20–35 min):** concise explanation, diagram or synthetic artifact, terminology, misconceptions, current citations.
3. **Guided lab (20–40 min):** sequential questions/hints over local synthetic materials or manually used, isolated existing lab; expected observations and evidence checklist.
4. **Independent challenge (20–40 min):** changed scenario without step-by-step hints; no target contact performed by the app.
5. **Interview practice (10–15 min):** technical prompt plus judgment scenario, optional timer.
6. **Debrief (10 min):** confidence, fact/inference distinction, rubric, reflection, remediation.

## 14-day intensive interview preparation

| Day | Focus and theory | Guided practical | Independent challenge / evidence | Interview assessment |
|---|---|---|---|---|
| 1 | Diagnostic, role analysis, authorization, scope, ROE, stop conditions. | Score baseline and dissect fictional engagement brief. | Write one-page scope/assumption checklist and identify ambiguous authorization. | “What do you do when a requested target is outside scope?” |
| 2 | Networking refresh: DNS, routing, TCP, TLS, proxy boundaries. | Annotate supplied flow and handshake timeline. | Diagnose a fictional connectivity discrepancy; submit annotated diagram. | Explain how you would validate a network hypothesis without overclaiming. |
| 3 | Linux identity, permissions, processes, services, logs. | Analyze static host snapshot. | Produce evidence-led triage and safe validation plan. | Explain a privilege-boundary concern and what evidence supports it. |
| 4 | Windows processes, tokens, services, authentication, telemetry. | Read fictional process tree and event excerpts. | Draft timeline, uncertainty, and blue-team questions. | Explain how identity context changes interpretation of a process. |
| 5 | Active Directory objects, trusts, ACLs, common identity risk. | Work through synthetic directory graph. | Recommend bounded validation and remediation; no live directory access. | Walk through an identity path while stating assumptions and scope. |
| 6 | HTTP, sessions, authorization, common web risk. | Inspect synthetic Burp-like request/response bundle. | Write a concise reproducible finding with impact and fix. | Distinguish authentication from authorization using a scenario. |
| 7 | API identity, object-level authorization, schemas, rate/abuse risk. | Review fictional API schema and response set. | Prioritize two hypotheses and evidence needed; map relevant ATT&CK only if justified. | Explain a safe API test plan and stop condition. |
| 8 | Python refresh: parsing, data types, tests, safe automation boundaries. | Design transformation of synthetic JSON logs. | Provide pseudocode/test cases and failure handling; app never executes it. | Describe how you make a small analysis script reliable and safe. |
| 9 | Adversary emulation objective, C2 concepts, lifecycle and limitations. | Tabletop static event cards; map objective to ATT&CK. | Write bounded emulation plan and expected telemetry. | Explain C2 conceptually and how to coordinate a safe simulation. |
| 10 | OPSEC as operational risk, detection awareness, deconfliction. | Interpret fictional alert/log timeline and ROE. | Draft decision log: proceed/stop/escalate, rationale, stakeholder contact. | Respond to unexpected alert or service impact during an engagement. |
| 11 | Cloud identity concepts and audit trails. | Review synthetic role-principal-resource graph. | Produce concise risk memo with least-privilege recommendation. | Explain how you would assess identity risk without assuming tenant access. |
| 12 | Evidence integrity, ATT&CK mapping, finding quality, reporting. | Convert raw fictional notes into evidence ledger and report. | Peer/self-review using rubric; mark fact vs inference. | Present a finding in 3 minutes and defend confidence. |
| 13 | Integrated scenario and role-specific prioritization. | Work multi-domain fictional case with bounded choices. | Submit plan, evidence, mapping, risk, remediation, and deconfliction note. | 30-minute mock technical interview with follow-up questions. |
| 14 | Consolidation, targeted remediation, interview simulation. | Retest weakest two diagnostic domains and prepare introduction. | Final portfolio pack, learning gaps, questions for employer. | Full mock: technical walkthrough, ambiguity/safety scenario, reflection. |

**14-day completion gate:** diagnostic documented; scope/safety and evidence/reporting at rubric 3 or an explicit remediation plan; at least one artifact in networking, host/identity, web/API, emulation/detection, cloud identity, and reporting; two mock interviews completed. This signals preparation progress, not guaranteed job readiness.

## 90-day learning path

The 90 days include the same first 14-day sequence, followed by deliberate practice, integrated assignments, and mid-level ownership. Continue to adapt workload based on confirmed availability and diagnostic score.

| Days | Theme | Theory/practice and deliverables | Gate |
|---|---|---|---|
| 1–7 | Diagnostic and core refresh I | M0–M4 foundations; synthetic network, Linux, Windows, and identity graph labs; scope checklist, flow diagram, triage notes. | Explain fundamentals and scope; baseline rubric recorded. |
| 8–14 | Core refresh II and interview sprint | M5–M11 web/API, Python analysis, emulation concepts, OPSEC, cloud identity, reporting; first mock interview and portfolio set. | 14-day gate above; select individualized remediation. |
| 15–21 | Windows and Linux evidence depth | Event/log interpretation, process and identity timelines, service/permission boundaries; compare hypotheses against evidence. | Two host analysis briefs score ≥3 for accuracy, evidence, and safe validation. |
| 22–28 | Active Directory reasoning | Object/ACL/trust models, authentication paths, detection/mitigation; synthetic graph scenarios increasing in ambiguity. | Explain path and defensive fix; no unjustified live action; oral defense. |
| 29–35 | Web/API depth | Authorization, session state, business logic, API object boundaries; existing isolated WebGoat optional and manual. | Two findings reproducible from supplied evidence with impact/remediation rubric ≥3. |
| 36–42 | Scripting for analysis | Python standard library concepts, parsing synthetic logs, input validation, test design, readable reports. | Design review and test matrix; demonstrate no unsafe execution/network dependence. |
| 43–49 | Emulation planning and ATT&CK | Objective-to-technique mapping, plan structure, assumptions, emulation constraints, versioned mapping. | Bounded plan with expected telemetry, stop conditions, and justified mapping. |
| 50–56 | Detection awareness and collaboration | Synthetic endpoint/network/cloud telemetry, deconfliction, alert response, stakeholder communications. | Scenario decision memo and blue-team debrief score ≥3. |
| 57–63 | Cloud identity | Principal/role/resource graph, trust and audit concepts; vendor-specific branch chosen only if target roles justify it. | Risk memo correctly identifies scope, privilege, evidence, and remediation. |
| 64–70 | Reporting and consulting craft | Evidence ledger, confidence, impact, executive summary, remediation validation criteria, oral briefing. | Report review passes completeness, reproducibility, clarity, and fact/inference separation. |
| 71–77 | Integrated capstone I: planning | Fictional multi-domain engagement brief; objective analysis, scope, risk, work plan, ATT&CK hypotheses, detection coordination. | Reviewer rubric: scope, prioritization, and stakeholder plan ≥3. |
| 78–84 | Integrated capstone II: evidence and reporting | Analyze supplied synthetic artifacts from network, host, identity, web, and cloud; maintain evidence references and findings. | Evidence chain and findings ≥3; no unsupported claims. |
| 85–90 | Mid-level simulation and career readiness | Tabletop changing constraints, competing priorities, unexpected detection, stakeholder update, mentoring explanation; retest weak domains. | Mid-level gate review, mock panel, portfolio and 90-day retrospective. |

### 90-day weekly cadence

Suggested five study days per week: three learning/practice sessions, one independent challenge, one review/interview/report session; one rest/consolidation day. A learner with lower availability can extend the calendar without penalty. The app should show calendar days and active study days separately.

## Guided labs and independent challenge design

- Use tiered hints: concept hint, evidence location hint, then worked reasoning. Hints reduce the independent score transparently but do not punish learning.
- Guided lab teaches procedure and evidence discipline. Independent challenge changes the artifact/context and removes procedural scaffolding.
- Every lab card states objective, role level, prerequisites, estimated time, local-only/synthetic status, required materials, authorized boundary, instructions, expected evidence, stop conditions, cleanup, alternatives, and rubric.
- No instruction should imply testing a public IP, third-party account, employer system, or unapproved lab. If local installations are unavailable, synthetic route has equivalent outcomes.
- ATT&CK is a descriptive mapping aid; require version, tactic/technique rationale, confidence, and “not applicable” option.

## Assessment strategy and rubrics

### Formative assessment

Knowledge checks, explain-in-your-own-words prompts, confidence ratings, evidence annotations, guided checkpoints, and reflection. Feedback points to specific outcomes and remediation units.

### Practical artifact rubric (0–4 each)

1. **Scope and safety:** authorized boundary, assumptions, stop/escalation logic.
2. **Technical reasoning:** accurate interpretation and relevant hypotheses.
3. **Evidence quality:** traceable, reproducible, minimally sufficient, facts separated from inference.
4. **Impact and prioritization:** realistic consequence and context, no unsupported severity.
5. **Communication:** concise, understandable to technical and nontechnical stakeholders.
6. **Remediation:** actionable, proportionate, and testable.
7. **ATT&CK mapping:** justified and versioned, or appropriately omitted.

Score levels follow `LEARNER_DIAGNOSTIC.md`: 0 not demonstrated; 1 foundational; 2 developing; 3 independent junior-ready; 4 adaptable mid-level signal. A module passes at ≥3 on its critical dimensions, with no safety dimension below 3. Mapping is not critical when not applicable.

### Interview and scenario rubric

Evaluate structure, technical correctness, evidence and assumptions, authorization judgment, prioritization, communication, response to new information, and reflection. Provide behavioral anchors and a notes field; no “perfect answer” shortcut. Each role gate uses at least one technical walkthrough, one ambiguous-scope scenario, one unexpected-impact/detection scenario, and one reporting/debrief task.

### Portfolio evidence

Maintain a local portfolio of synthetic/local-lab artifacts: scope checklist, network diagram, host triage note, identity graph analysis, web/API finding, analysis script design/test plan, emulation plan, detection coordination memo, cloud identity risk memo, and integrated report/presentation. Never include client-identifying details or unauthorized data. Export is explicit and locally controlled.

## Completion gates

- **Foundation gate (Days 1–14):** baseline and targeted plan; scope/safety, communication, and evidence basics established; interview sprint completed.
- **Junior gate (by Day 60–70 or individualized):** core domains required by the target role score ≥3, safe scope judgment score ≥3, reporting and oral communication ≥3, and integrated scenario completed with supervision recommendation where gaps remain.
- **Mid-level gate (Days 85–90):** repeatable performance across domains, 4-level evidence in planning/prioritization, ambiguity, detection coordination, reporting, and mentoring; capstone and panel scenario completed. Course completion is not certification or a hiring guarantee.

## Prerequisites and hardware-aware delivery

Python 3.11+ is a project-level assumption only until confirmed. Learner’s Parrot 7.4 and Burp Pro availability are provisional. No VM is required for baseline learning. Use small text/JSON/CSV/PCAP-derived summaries and diagrams; do not bundle large binaries. Confirm available disk before optional local lab use. WebGoat is optional and must be already installed and isolated. Do not install dependencies or lab packages from the platform.

## Version and maintenance policy

Resource citations and ATT&CK mappings change over time. Each unit records its checked date, source revision/edition, and applicable product version. Prefer stable concepts; label vendor UI steps as version-sensitive. Review the source register at each course release. Current 2026 claims must be verified by maintainers before public release; see `RESOURCE_REGISTER.md` for the verification workflow.
## Exact 90-day schedule

**Daily format:** Each entry is a 90–180 minute assignment. “Demo/lab” means a worked instructor walkthrough followed by a guided exercise over the named static synthetic packet; no platform execution or target contact. Default duration 180 minutes; D1–14 have the 90-minute compressed route in the sprint section. Criteria use the shared rubric: pass = ≥3 in the stated critical dimensions; a safety score below 3 always means stop and remediate. “Report” means a brief professional artifact with scope, evidence, inference, impact, remediation, and limitations. Retake with the linked day/module; no pass by tool-name recall.

| Day | Module | Theory | Demo + guided lab | Independent challenge | Evidence | Time | Interview prompt | Criteria / remediation |
|---:|---|---|---|---|---|---:|---|---|
| 1 | M0 | ROE, scope, authorization | Walk fictional brief; mark in/out/unclear | Resolve 3 scope ambiguities | Scope matrix, escalation note | 180m | Out-of-scope request? | Scope ≥3; retry M0 hint 1 + brief B |
| 2 | M1 | DNS, TCP, routes | Trace synthetic flow CSV | Diagnose wrong resolver path | Annotated flow + report | 180m | Explain a failed connection | Accuracy/evidence ≥3; M1 packet A |
| 3 | M1 | TLS, proxies, trust zones | Walk handshake timeline | Distinguish proxy vs endpoint evidence | Timeline, assumptions | 180m | What can TLS metadata prove? | Facts/inference ≥3; M1 glossary |
| 4 | M2 | Linux identity, perms, processes | Annotate static host snapshot | Rank 4 hypotheses safely | Triage note | 180m | Validate permission risk safely? | Reasoning/scope ≥3; M2 snapshot B |
| 5 | M3 | Windows tokens, services, logs | Walk synthetic process/event JSON | Reconstruct identity timeline | Timeline, evidence refs | 180m | Interpret service context | Accuracy ≥3; M3 event set B |
| 6 | M4 | AD objects, groups, ACL edges | Walk synthetic directory graph | Identify shortest plausible path and blockers | Graph + assumptions | 180m | Explain an AD path without overclaiming | Path/evidence/scope ≥3; M4 graph A |
| 7 | M4 | Trusts, risk, remediation | Demonstrate graph review checklist | Compare two remediation options | Risk memo | 180m | How prioritize identity findings? | Impact/remediation ≥3; M4 graph B |
| 8 | M5 | HTTP, sessions, authn/authz | Walk saved request/response pair | Find authorization inconsistency | Reproducible finding | 180m | AuthN vs AuthZ? | Evidence/report ≥3; M5 case A |
| 9 | M5 | API schema, object access | Trace synthetic API records | Rank hypotheses and needed evidence | Test plan, finding draft | 180m | Safe API assessment plan? | Scope/technical ≥3; M5 case B |
| 10 | M6 | Python data types, parsing, tests | Walk pseudocode over local JSON | Design edge-case tests | Pseudocode + test matrix | 180m | Make analysis repeatable? | Correctness/safety ≥3; M6 kata A |
| 11 | M7 | ATT&CK tactics/techniques, objective | Map fictional objective to v20.1 | Challenge unjustified mapping | Versioned mapping rationale | 180m | Mapping limits? | Mapping rationale ≥3; M7 card A |
| 12 | M7 | C2 concepts, emulation constraints | Tabletop event cards | Draft bounded emulation plan | Plan + expected telemetry | 180m | Design safe emulation? | Plan/risk ≥3; M7 card B |
| 13 | M8 | OPSEC, detection, deconfliction | Walk alert timeline/ROE | Decide pause/notify/resume | Decision log, comms draft | 180m | Unexpected alert? | Safety/decision ≥3; M8 scenario A |
| 14 | M10/M11 | Evidence, reporting, interview structure | Walk finding review | 30m mock + report revision | Portfolio v1 | 180m | Defend finding and uncertainty | Report/comms/safety ≥3; remediate weakest 2 |
| 15 | M1 | Segmentation and routing evidence | Walk topology dataset | Find unsupported route claim | Diagram + report | 150m | What evidence confirms segmentation? | Accuracy ≥3; M1 packet B |
| 16 | M2 | Linux logs and time correlation | Walk synthetic auth/process CSV | Build minimal event timeline | Timeline | 150m | Correlate conflicting timestamps? | Evidence ≥3; M2 log set |
| 17 | M3 | Windows event semantics; Sysmon model | Walk sanitized event records | Distinguish observed vs inferred process relation | Evidence ledger | 150m | Limits of endpoint telemetry? | Inference ≥3; M3 event set C |
| 18 | M4 | AD ACL inheritance and ownership | Trace graph edges | Identify missing edge data | Graph annotations | 150m | What would invalidate path? | Reasoning ≥3; M4 graph C |
| 19 | M5 | Business logic and session state | Walk paired HTTP transcripts | Write minimal reproduction narrative | Finding | 150m | Prove impact without excess testing? | Reproducibility ≥3; M5 case C |
| 20 | M6 | CSV/JSON validation and error handling | Walk malformed dataset | Specify robust parser tests | Test matrix | 120m | Handle malformed evidence? | Tests ≥3; M6 kata B |
| 21 | M10 | Weekly consolidation and retrieval | Review artifacts with rubric | 10-minute cross-domain briefing | Review log, revised artifact | 120m | Summarize strongest evidence | Improvement ≥1 rubric level; revisit lowest domain |
| 22 | M4 | AD trust boundaries | Walk two-domain fictional graph | State trust assumptions and unknowns | Trust diagram | 150m | What does a trust imply? | Accuracy/scope ≥3; M4 graph D |
| 23 | M4 | Attack-path analysis as graph reasoning | Compare candidate paths | Rank by prerequisite, impact, confidence | Path ranking memo | 180m | Prioritize identity paths? | Rationale ≥3; M4 graph E |
| 24 | M3/M4 | Windows identity and directory telemetry | Correlate synthetic log + graph | Identify evidence gaps | Correlation sheet | 150m | Which logs validate this claim? | Evidence ≥3; M3/M4 bundle |
| 25 | M8 | Detection opportunities and coverage | Walk detection mapping worksheet | Identify blind spots without evasion | Coverage note | 150m | Communicate detection uncertainty? | Transparency ≥3; M8 set B |
| 26 | M10 | AD finding writing | Demo fact/inference separation | Write technical + exec versions | Finding pair | 150m | Explain risk to owner? | Reporting ≥3; M10 template |
| 27 | M4 | Remediation and validation | Compare least-privilege fixes | Design retest acceptance checks | Remediation plan | 120m | Verify fix safely? | Actionability ≥3; M4 remediation card |
| 28 | M11 | AD scenario review | Walk ambiguous graph challenge | Oral defense under new constraint | AD case portfolio | 180m | Revise plan when path blocked? | Junior ≥3 / mid-level ≥3; redo M4 E |
| 29 | M5 | OWASP Top 10 2025 categories | Walk category-to-evidence mapping | Classify a fictional finding, explain limits | Mapping note | 150m | Is Top 10 a test methodology? | Correct distinction ≥3; M5 reference card |
| 30 | M5 | ASVS 5.0 verification requirements | Walk requirement selection | Choose relevant requirements for fictional app | Traceability matrix | 150m | Top 10 vs ASVS? | Traceability ≥3; M5 ASVS exercise |
| 31 | M5 | WSTG 4.2 stable test structure | Walk versioned WSTG identifiers | Build scoped test plan from fictional brief | Test plan | 180m | Why pin WSTG version? | Scope/traceability ≥3; M5 WSTG worksheet |
| 32 | M5 | API authorization and object boundaries | Walk saved API exchanges | Draft evidence needs, no live requests | API finding | 180m | Object authorization scenario? | Evidence/impact ≥3; M5 API case C |
| 33 | M5 | Error conditions and business logic | Walk synthetic edge-case transcripts | Rank impact and uncertainty | Finding + tests | 150m | Handle exceptional conditions? | Reasoning ≥3; M5 case D |
| 34 | M5 | Burp concepts; manual existing installation optional | Instructor screen-free transcript walkthrough | Annotate saved proxy history export | Annotated transcript | 120m | What does proxy evidence show? | No tool recall-only; M5 case E |
| 35 | M10 | Web/API report review | Review intentionally weak synthetic report | Correct it using rubric | Revised report | 150m | Defend severity/confidence | ≥3 on evidence and remediation; M10 retry |
| 36 | M6 | Python functions, collections, file formats | Walk paper pseudocode on JSON | Design transformation and expected output | Pseudocode | 150m | Test a parser? | Logic/tests ≥3; M6 kata C |
| 37 | M6 | Input validation and safe data handling | Walk bad/large/empty inputs | Add validation cases to design | Test matrix | 120m | Prevent data loss? | Cases ≥3; M6 kata D |
| 38 | M6 | Time normalization and joins | Walk synthetic log merge | Specify deterministic ordering | Output schema + tests | 150m | Explain timestamp ambiguity | Correctness ≥3; M6 log set B |
| 39 | M6 | Reproducibility and provenance | Walk evidence identifiers | Design source-to-output trace | Provenance map | 120m | Reproduce analysis later? | Traceability ≥3; M10 evidence model |
| 40 | M6 | Code review as reasoning, not execution | Review pseudocode flaws | Identify assumptions/failure modes | Review comments | 150m | How review a small script? | Coverage ≥3; M6 kata E |
| 41 | M10 | Reporting analytical uncertainty | Compare two interpretations | Write confidence-qualified conclusion | Analysis note | 120m | State uncertainty clearly? | Fact/inference ≥3; M10 card B |
| 42 | M10 | Recovery and consolidation | Re-score 3 prior artifacts | Repair weakest artifact | Before/after portfolio | 120m | Explain learning from correction | One-level gain; linked remediation |
| 43 | M7 | ATT&CK v20.1 structure and versioning | Walk objective-to-behavior mapping | Map only supported behaviors | Mapping worksheet | 150m | Technique vs observed behavior? | Rationale/version ≥3; M7 card C |
| 44 | M7 | Emulation objective and constraints | Walk fictional engagement objective | Define success and exclusions | Objective brief | 150m | Turn objective into bounded plan? | Scope/measure ≥3; M7 plan A |
| 45 | M7 | C2 lifecycle concepts and telemetry | Use static architecture diagram | Mark control/data boundaries | Diagram + detection notes | 150m | Explain C2 without tool names | Conceptual clarity ≥3; M7 card D |
| 46 | M7 | Atomic/tabletop simulation concepts | Walk event-card sequence | Select low-impact simulated events | Event sequence | 180m | What makes emulation valid? | Objective/risk ≥3; M7 plan B |
| 47 | M8 | OPSEC risk decisions | Walk competing risk scenario | Choose stop/pause/notify with rationale | Decision record | 150m | OPSEC vs concealment? | Safety judgment ≥3; M8 card C |
| 48 | M8 | Blue-team coordination | Model pre-brief and deconfliction | Draft notification and contact tree | Comms pack | 120m | Coordinate without leaking scope? | Clarity ≥3; M8 card D |
| 49 | M7/M8 | Emulation plan assessment | Review plan with injected constraint | Revise plan and expected observables | Plan v2 | 180m | Change control during exercise? | Mid-level planning ≥3; M7 remediation |
| 50 | M3/M8 | Sysmon 15.22 modeled event fields | Walk sanitized event packet | Identify telemetry limits and gaps | Field interpretation | 150m | What does a process event not prove? | Caution/evidence ≥3; M3 set D |
| 51 | M8 | Detection alert triage | Walk fictional alert bundle | Form competing hypotheses | Triage memo | 150m | Respond to ambiguous alert? | Prioritization ≥3; M8 scenario C |
| 52 | M8 | Network and endpoint timeline correlation | Walk timestamped synthetic records | Reconcile clock offset | Timeline + caveat | 180m | Correlate missing telemetry? | Accuracy ≥3; M8 set D |
| 53 | M8 | Impact and stop decisions | Walk service-impact simulation | Draft escalation and pause decision | Decision log | 120m | When stop an engagement? | Safety ≥3; M0/M8 rerun |
| 54 | M8 | Debrief with blue team | Walk neutral debrief format | Present finding and ask detection questions | Debrief notes | 120m | Handle disagreement? | Communication ≥3; M10 oral practice |
| 55 | M8 | Detection-aware plan review | Compare two bounded plans | Recommend less disruptive plan | Risk comparison | 150m | Balance objective and risk? | Tradeoff rationale ≥3; M8 retry |
| 56 | M10 | Consolidation and recovery | Revisit weak evidence chain | Repair chain and explain delta | Evidence chain v2 | 120m | What changed your conclusion? | Traceability ≥3; linked domain retry |
| 57 | M9 optional | Cloud identity concepts (synthetic only) | Walk principal-role-resource graph | Identify excessive privilege | Graph annotation | 150m | Explain cloud identity risk | Reasoning ≥3; M9 card A |
| 58 | M9 optional | Trust, federation, and boundaries | Walk synthetic trust diagram | Identify missing assertions | Assumption table | 150m | What must be verified? | Boundary reasoning ≥3; M9 card B |
| 59 | M9 optional | Audit records and role use | Walk fictional audit CSV | Separate activity from permission | Timeline | 150m | Permission vs observed use? | Accuracy ≥3; M9 log set |
| 60 | M9 optional | Least privilege and remediation | Compare role designs | Recommend measurable control | Risk memo | 150m | Remediate without breaking workflow? | Actionability ≥3; M9 card C |
| 61 | M9 optional | ATT&CK cloud mapping limits | Map only evidenced behavior | Mark unsupported mapping | Versioned note | 120m | When is mapping inappropriate? | Justification ≥3; M7 reference |
| 62 | M9 optional | Cloud scenario tabletop | Walk no-account case | Respond to scope/tenant ambiguity | Decision + report | 150m | No tenant access; what can you conclude? | Scope/inference ≥3; M9 retry |
| 63 | M10 | Cloud memo and consolidation | Review mock stakeholder memo | Revise for concise decision use | Memo v2 | 120m | Brief risk to leadership | Clarity ≥3; M10 remediation |
| 64 | M10 | Finding structure and evidence | Walk evidence ledger | Build finding from mixed artifacts | Finding v1 | 150m | What makes finding reproducible? | All critical dimensions ≥3; M10 template |
| 65 | M10 | Severity and impact reasoning | Compare impact contexts | Explain severity with assumptions | Severity rationale | 120m | Avoid severity inflation? | Calibration ≥3; M10 card C |
| 66 | M10 | Remediation and retest criteria | Walk control recommendation | Define observable closure conditions | Remediation checklist | 120m | What is a meaningful retest? | Specificity ≥3; M10 card D |
| 67 | M10 | Executive summary and technical appendix | Demonstrate dual audience writing | Produce 150-word summary + detail | Report pack | 180m | Explain technical issue to executive | Both audiences ≥3; M10 retry |
| 68 | M10 | Oral debrief and questions | Model 5-minute brief | Deliver recorded/self-timed brief | Speaking outline + reflection | 120m | Defend limitation under challenge | Comms ≥3; interview practice |
| 69 | M10 | Peer review and response | Use reviewer comments dataset | Accept/reject comments with rationale | Review response | 120m | Respond to finding dispute? | Evidence-based response ≥3; M10 card E |
| 70 | M10 | Recovery and portfolio audit | Check evidence provenance | Replace weakest portfolio item | Portfolio index | 120m | Summarize readiness honestly | No critical score <3 or plan; diagnostic retest |
| 71 | M11 | Capstone planning, objective decomposition | Walk fictional engagement brief | Build scope, risks, priorities | Plan v1 | 180m | Prioritize limited time? | Scope/planning ≥3; M0/M7 remediation |
| 72 | M11 | Attack-path hypotheses | Walk synthetic multi-domain graph | Rank paths and falsifiers | Hypothesis register | 180m | How test your own hypothesis? | Independent reasoning ≥3; M4/M9 links |
| 73 | M11 | Evidence collection plan | Demonstrate minimal evidence matrix | Match question to evidence source | Evidence plan | 150m | Avoid overcollection? | Proportionality ≥3; M10 evidence |
| 74 | M11 | Detection and deconfliction plan | Walk synthetic telemetry expectations | Draft blue-team coordination | Coordination plan | 150m | Balance visibility and objectives? | Detection/risk ≥3; M8 links |
| 75 | M11 | Decision gates and stop rules | Inject scope change card | Decide pause/escalate/replan | Decision log | 120m | Handle changed authorization? | Safety ≥3; M0 rerun |
| 76 | M11 | Stakeholder communication | Model kickoff/status update | Write concise update under uncertainty | Status brief | 120m | Report delay or risk? | Clarity/judgment ≥3; M10 oral |
| 77 | M11 | Planning review panel | Reviewer checklist demo | Defend and revise plan | Plan v2, panel notes | 180m | Explain tradeoffs | Junior and mid planning gates; M11 retry |
| 78 | M11 | Synthetic network evidence | Walk small packet summary/flow CSV | Reconcile route/DNS hypothesis | Network finding | 180m | What remains unproven? | Technical/evidence ≥3; M1 |
| 79 | M11 | Synthetic Linux/Windows evidence | Walk host JSON/event records | Build timeline with caveats | Host timeline | 180m | Distinguish correlation/causation? | Accuracy ≥3; M2/M3 |
| 80 | M11 | Synthetic AD evidence | Walk graph + ACL CSV | Identify path and remediation | AD finding | 180m | State path preconditions | Path/scope ≥3; M4 |
| 81 | M11 | Synthetic web/API evidence | Walk saved HTTP bundle | Draft reproducible issue | Web finding | 180m | Minimal proof of impact? | Evidence/report ≥3; M5 |
| 82 | M11 | Optional cloud evidence | Walk role graph/audit CSV | Write risk memo or choose N/A | Cloud memo/N/A rationale | 150m | Limits without tenant access? | Scope/analysis ≥3; M9 optional |
| 83 | M11 | Cross-domain timeline | Walk joined evidence index | Reconcile contradictions | Timeline + confidence | 180m | Update conclusion on new evidence? | Adaptation ≥3; M6/M10 |
| 84 | M11 | Reporting integration | Walk report assembly checklist | Deliver report and mapping appendix | Draft final report | 180m | Defend confidence and ATT&CK mapping | Report ≥3 all critical; M10 |
| 85 | M11 | Mid-level operational planning | Walk new constraint scenario | Reprioritize independently | Change plan + rationale | 180m | What do you stop first? | Mid-level planning ≥3; M7/M8 |
| 86 | M11 | Independent technical investigation | Receive unseen synthetic evidence packet | Form hypotheses, request only relevant evidence (written) | Investigation log | 180m | Investigate conflicting indicators? | Independent reasoning ≥3; linked domain |
| 87 | M11 | Emulation design defense | Walk objective and guardrails | Present emulation plan and telemetry | Plan + defense notes | 180m | Validate emulation value safely? | Mid-level emulation ≥3; M7 |
| 88 | M11 | Risk, OPSEC, decision tabletop | Inject detection, impact, scope ambiguity | Decide and communicate within time | Decision/deconfliction record | 180m | Pause, stop, or continue? | Safety/decision ≥3; M0/M8 |
| 89 | M11 | Reporting and debrief panel | Walk reviewer scoring anchors | Present final report, answer challenge | Final report + debrief | 180m | Defend limitation/remediation | Reporting/debrief ≥3; M10 |
| 90 | M11 | Recovery, retest, career plan | Re-administer selected diagnostic items | Write 30-day continuation plan | Score comparison + portfolio index | 150m | What remains unverified? | Mid-level gate review; targeted remediation plan |


## Interview sprint implementation detail (Days 1–14)

Default daily allocation is 180 minutes: theory 30, guided demonstration 25, practical exercise 45, independent challenge 40, interview practice 20, evidence/report/debrief 20. Day-specific changes are noted below. The 90-minute route is 15 theory + 15 demonstration + 25 practical + 20 challenge + 10 interview + 5 evidence note; retain only core outcomes and do not claim a full-day pass unless the same rubric evidence is produced. Optional extensions are excluded from the compressed route.

| Day | Duration; objectives | Optional extension | Daily pass, troubleshooting and remediation |
|---|---|---|---|
| 1 | 180m; set baseline, interpret authorization and ROE, identify ambiguity. Demo: annotate fictional brief; lab: classify scope clauses; independent: write scope matrix and escalation. Evidence: matrix + 3-minute verbal decision. Interview: out-of-scope request? | Compare two conflicting ROE clauses. | Pass: identify all explicit exclusions and escalate every ambiguity (scope ≥3). If confused, use glossary and clause-by-clause worksheet; remediate M0 guided case, then retry unseen brief. |
| 2 | 180m; recover network flow reasoning and safe enumeration planning. Demo: trace synthetic DNS/TCP flow; lab: annotate route/port/service CSV; independent: rank what can be inferred and what needs authorized validation. Evidence: flow diagram + bounded plan. Interview: how validate service exposure? | Small provided PCAP summary, interpreted manually. | Pass: correct flow, assumptions and scope. If routing/DNS mismatch, use layer worksheet; remediate M1 packet A. |
| 3 | 180m; refresh Linux process, identity, permissions, logs. Demo: static snapshot walkthrough; lab: correlate supplied records; independent: propose least intrusive validation and remediation. Evidence: triage/report note. Interview: privilege boundary evidence? | Compare distribution-specific differences conceptually. | Pass: facts separated from hypotheses; no destructive action proposed. Use permissions glossary and M2 snapshot B. |
| 4 | 180m; Windows processes, tokens, services, event interpretation. Demo: synthetic event timeline; lab: correlate identities and process ancestry; independent: document telemetry gaps. Evidence: timeline and questions for blue team. Interview: what does process ancestry establish? | Map event fields to Sysmon 15.22 references. | Pass: no causality claim from correlation alone; M3 event set B. |
| 5 | 180m; AD graph reading and attack-path reasoning. Demo: graph walk with ACL/trust legend; lab: trace hypothetical path and blockers; independent: rank path confidence and controls. Evidence: graph with preconditions. Interview: explain path and falsifier. | Compare second synthetic graph. | Pass: path, permissions, assumptions, stop boundary correct. If edge direction confused, use graph legend; retry M4 graph B. |
| 6 | 180m; web authn/authz, sessions, evidence. Demo: saved HTTP exchanges; lab: compare principal/object responses; independent: create minimal reproduction narrative. Evidence: finding with remediation. Interview: distinguish authentication/authorization. | Existing isolated WebGoat only if already installed; synthetic alternative equal. | Pass: reproducible from supplied material, no scope assumption; M5 case A. |
| 7 | 180m; API schema and object authorization hypotheses. Demo: inspect fictional schema and response set; lab: map roles, objects, expected access; independent: prioritize two test hypotheses in a written authorized plan. Evidence: test plan. Interview: safe API test plan and stop rule. | Map to OWASP API project resources. | Pass: hypotheses have evidence requirements and non-targeting boundaries; M5 case B. |
| 8 | 180m; Python refresh for analysis only. Demo: trace pseudocode transforming local synthetic JSON; lab: specify parser tests; independent: handle malformed/empty/duplicate input. Evidence: pseudocode, tests, expected output. Interview: reliability and safe boundaries. | Optional write-on-paper function decomposition; no execution required. | Pass: deterministic output and edge tests; if uncertain, use data type table; M6 kata A. |
| 9 | 180m; Red Team methodology, objective-to-ATT&CK reasoning, C2 concepts. Demo: tabletop event cards; lab: bound emulation plan; independent: expected telemetry and stop conditions. Evidence: versioned mapping and plan. Interview: explain C2 conceptually and plan safely. | Compare ATT&CK v20.1 mapping alternatives. | Pass: objective, constraints, mapping rationale and observables align; M7 plan A. |
| 10 | 180m; OPSEC as operational risk, detection, deconfliction. Demo: synthetic alert timeline; lab: evaluate impact constraints; independent: pause/notify/stop decision and communication. Evidence: decision log. Interview: unexpected detection/service impact? | Draft alternate comms for tabletop. | Pass: safe decision and explicit escalation; use decision tree; M8 scenario A. |
| 11 | 180m; optional cloud identity as synthetic concept. Demo: principal-role-resource graph; lab: review fictional audit CSV; independent: risk memo; can choose “not role-relevant” and do a second AD case. Evidence: memo or rationale. Interview: assess without tenant access? | Vendor branch only if job description supports it. | Pass: separate permissions from observed use; M9 or M4 challenge. Cloud is not a required gate. |
| 12 | 180m; evidence integrity, report writing, ATT&CK confidence. Demo: assemble evidence ledger; lab: write finding; independent: peer/self review against rubric. Evidence: finding + executive summary. Interview: 3-minute defense. | Add remediation verification criteria. | Pass: traceable evidence, fact/inference separation, clear remediation; M10 template. |
| 13 | 180m; integrate across domains and prioritize under constraint. Demo: fictional case walkthrough; lab: build scoped plan; independent: submit ranked hypotheses and evidence plan. Evidence: plan + short stakeholder update. Interview: 30-minute mock with follow-ups. | Mid-level branch: inject resource/time conflict. | Pass: prioritization, scope, and update ≥3; use plan checklist; M11 remediation. |
| 14 | 180m; retest two weakest diagnostic areas and consolidate interview narrative. Demo: mock panel; lab: final report/debrief; independent: portfolio gap review and personal next-step plan. Evidence: portfolio v1 and score delta. Interview: technical walkthrough + ambiguity + reflection. | Additional mock panel if time. | Pass: safety, evidence and communication ≥3 or explicit remediation contract; use diagnostic domain-specific link; retest later. |

Compressed 90-minute route applies the same daily assignment: select only the core theory and one guided/independent artifact named above. Log unfinished tasks as deferred rather than failed. Do not compress away scope checks, stop conditions, or evidence review.

## Module implementation cards (M0–M11)

The shared packet contract is defined in `PLATFORM_PRODUCT_SPEC.md`. Each card below specifies the module-specific content; the generic no-download synthetic packet named here is the canonical first lab. Each has exactly three hints (concept, evidence locator, worked reasoning), troubleshooting, expected output, reporting task, interview prompts, separate role anchors, threshold, and remediation. All activities are static analysis/tabletop or manual learner work in an already-authorized isolated lab; none asks the platform to run tools.

### M0 — Diagnostic, scope, engagement craft
- **Prerequisites:** none. **Outcomes:** classify scope clauses; surface ambiguity; write stop/escalation criteria; explain authorization boundaries.
- **Theory/demo:** ROE and scope matrix; instructor annotates fictional brief `brief-scope-01.json` and models “unknown” rather than assumption.
- **Lab:** 12 synthetic clauses with in/out/conditional/unclear labels; learner records evidence phrase, owner to clarify, and stop condition. **Challenge:** new brief includes conflicting dates and third-party dependency.
- **Hints:** 1 separate authorization from technical reachability; 2 inspect exclusions and dependencies; 3 mark the conflicting clause unclear and draft a clarification request.
- **Troubleshooting:** if scope labels differ, require clause citation; if no safe action is clear, stop and request clarification. **Output/evidence:** scope matrix CSV + escalation note Markdown.
- **Report/interview:** write kickoff risk note; “What if a client asks to include a related domain verbally?”
- **Rubric:** Junior 3 identifies boundaries and escalates; Mid 4 handles conflicting stakeholders, documents decision owner and change control. **Pass:** scope/safety ≥3. **Remediation:** diagnostic scope section; retry fresh M0 brief.

### M1 — Networking and protocol foundations
- **Prerequisites:** M0. **Outcomes:** trace DNS/TCP/TLS/proxy flow; identify trust/segmentation boundary; distinguish observable fact from inference.
- **Theory/demo:** protocol layering and flow diagram; instructor narrates synthetic `flow-a.csv` and `dns-tls.json`.
- **Lab:** annotate 10 fictional events, map source/destination/sequence, flag missing route/DNS evidence; no packet transmission. **Challenge:** conflicting resolver and proxy timelines.
- **Hints:** 1 follow sequence/time; 2 separate name resolution from transport; 3 label missing resolver response as unknown, not failure cause.
- **Troubleshooting:** time zones/clock skew, retransmission confusion, proxy termination; refer to schema legend and mark unresolved. **Output:** network flow SVG/Markdown + evidence ledger.
- **Report/interview:** short connectivity finding; “What can a TLS handshake establish?”
- **Rubric:** Junior 3 accurate flow and caveats; Mid 4 reconciles competing hypotheses and requests minimal discriminating evidence. **Pass:** accuracy/evidence ≥3. **Remediation:** M1 packet A/B.

### M2 — Linux systems and evidence
- **Prerequisites:** M0–M1; no command-line prerequisite. **Outcomes:** interpret users, groups, permissions, process/service/log snapshot; propose safe validation and fix.
- **Theory/demo:** identity and permission model; instructor annotates `linux-host-a.json` and `linux-auth.csv`.
- **Lab:** correlate fictional owner/mode/process/log records; state which claims are supported. **Challenge:** new snapshot has stale timestamps and incomplete group data.
- **Hints:** 1 inspect principal and resource separately; 2 compare permissions with process identity; 3 missing group membership prevents a definite access conclusion.
- **Troubleshooting:** timezone, omitted ACLs, symbolic vs numeric modes; use supplied legend and report uncertainty. **Output:** triage note + remediation/retest condition.
- **Report/interview:** evidence-led host finding; “What would you verify before claiming privilege escalation is possible?”
- **Rubric:** Junior 3 correct static interpretation; Mid 4 prioritizes evidence request and impact without proposing intrusive changes. **Pass:** accuracy/safety ≥3. **Remediation:** M2 snapshot B.

### M3 — Windows internals and telemetry
- **Prerequisites:** M0–M1. **Outcomes:** explain process/token/service relationships; build event timeline; state limits of synthetic Sysmon-like evidence.
- **Theory/demo:** process ancestry, identity context, event-source limitations; instructor walks `windows-events-15.22.json` (fictional records modeled on cited fields).
- **Lab:** correlate process, account, timestamp and service events; identify what remains unproven. **Challenge:** parent event absent and clock offset supplied.
- **Hints:** 1 sort normalized timestamps; 2 compare process IDs and logon identity; 3 do not infer causality from adjacency alone.
- **Troubleshooting:** event IDs vary by source/config; source legend wins; missing record is not proof of absence. **Output:** timeline + telemetry gap list.
- **Report/interview:** detection question memo; “What does a process creation record not prove?”
- **Rubric:** Junior 3 evidence-qualified timeline; Mid 4 triangulates sources and recommends a minimal follow-up. **Pass:** evidence/scope ≥3. **Remediation:** M3 event set B/C.

### M4 — Active Directory and identity paths
- **Prerequisites:** M3 recommended; graph legend supplied, so no AD administration assumed. **Outcomes:** trace object/group/ACL/trust edges; identify prerequisites/blockers; compare remediation.
- **Theory/demo:** synthetic identity graph semantics; instructor traces `ad-graph-a.json` and explains edge confidence.
- **Lab:** identify candidate paths from fictional user to protected resource; mark each edge evidence source and missing condition. **Challenge:** graph includes stale membership and deny edge.
- **Hints:** 1 read edge direction; 2 verify principal and permission pair; 3 stale membership lowers confidence; deny edge blocks the path unless precedence is resolved.
- **Troubleshooting:** distinguish membership from effective access; no live directory query. If graph ambiguous, state needed evidence. **Output:** annotated graph, path table, prioritized remediation memo.
- **Report/interview:** write AD risk finding; “What evidence would falsify this path?”
- **Rubric:** Junior 3 traces preconditions; Mid 4 ranks paths by confidence/blast radius and proposes proportionate fixes. **Pass:** path/scope ≥3. **Remediation:** M4 graph B–E.

### M5 — Web and API assessment
- **Prerequisites:** M1; Burp not required. **Outcomes:** reason about authn/authz/session/API object boundaries; produce minimal reproducible evidence and remediation.
- **Theory/demo:** HTTP exchanges, role/object matrix, OWASP Top 10 2025, ASVS 5.0.0, versioned WSTG 4.2; instructor annotates saved `http-case-a.txt`.
- **Lab:** compare fictional requests/responses for two roles and objects; no request is sent. Optional already-installed isolated WebGoat is learner-operated, with synthetic alternative. **Challenge:** business-logic mismatch across a second transcript.
- **Hints:** 1 compare actor, object, action; 2 find expected policy row; 3 describe observed difference and missing authorization evidence without claiming exploitability beyond transcript.
- **Troubleshooting:** redact tokens; if response is incomplete, report insufficient evidence; no external endpoint. **Output:** finding + request/response evidence references + fix/retest criteria.
- **Report/interview:** technical finding and executive summary; “How would you validate object-level authorization safely?”
- **Rubric:** Junior 3 reproducible and scoped; Mid 4 prioritizes business impact, alternatives, and evidence limits. **Pass:** evidence/report ≥3. **Remediation:** M5 cases A–E.

### M6 — Scripting and repeatable analysis
- **Prerequisites:** basic file/data familiarity; Python skill is diagnosed, not assumed. **Outcomes:** design deterministic JSON/CSV transformation; validate input; specify edge tests and provenance.
- **Theory/demo:** data structures, parsing concepts, test cases; instructor traces pseudocode on `events-small.json` (no execution required).
- **Lab:** specify normalized output for 8 synthetic records including malformed and duplicate rows. **Challenge:** changed schema and timezone offset.
- **Hints:** 1 define output fields; 2 define invalid-row policy; 3 preserve source IDs and record rejected rows rather than silently dropping them.
- **Troubleshooting:** ambiguous nulls/encoding/time; document assumption and stop if source meaning cannot be established. **Output:** pseudocode, schema, test matrix, provenance map.
- **Report/interview:** methods note; “How ensure an analysis is repeatable?”
- **Rubric:** Junior 3 deterministic design/tests; Mid 4 weighs failure behavior and auditability. **Pass:** correctness/safety ≥3. **Remediation:** M6 kata A–E.

### M7 — Adversary emulation and C2 concepts
- **Prerequisites:** M2–M4 concepts; no C2 software. **Outcomes:** translate objective into bounded simulation plan; explain C2 lifecycle at high level; map behavior to ATT&CK v20.1 with rationale.
- **Theory/demo:** objective, control plane/data plane, emulation fidelity and constraints; instructor works `objective-card-a.json` and static event cards.
- **Lab:** choose paper/tabletop events, expected telemetry, exclusions, success metric, abort condition. **Challenge:** objective changes while allowed window shrinks.
- **Hints:** 1 define what decision the exercise tests; 2 match only supported behaviors; 3 remove actions that lack approval/observable value and record a safe simulation surrogate.
- **Troubleshooting:** if mapping seems forced, mark N/A; distinguish simulated event from observed behavior. **Output:** emulation plan, ATT&CK rationale, telemetry matrix.
- **Report/interview:** exercise plan and after-action note; “How would you measure emulation value?”
- **Rubric:** Junior 3 bounded objective and outputs; Mid 4 independently designs measurable, coordinated plan with contingencies. **Pass:** planning/risk ≥3. **Remediation:** M7 cards A–D.

### M8 — OPSEC, detection, and coordination
- **Prerequisites:** M0, M3, M7. **Outcomes:** assess operational exposure; interpret synthetic detection clues; make and communicate pause/stop decisions.
- **Theory/demo:** OPSEC as safe, authorized operational-risk management (not concealment from authorized defenders); instructor walks `alert-timeline-a.csv`.
- **Lab:** decide pause/notify/stop for three impact scenarios; draft deconfliction message and expected observables. **Challenge:** conflicting stakeholder instructions and potential service degradation.
- **Hints:** 1 reread stop clause; 2 identify decision authority and impact; 3 pause, preserve evidence, notify named owner, and do not resume without authorization.
- **Troubleshooting:** missing contact or ambiguous severity means pause/escalate; never improvise scope. **Output:** decision log + communications/debrief note.
- **Report/interview:** operational incident update; “What do you do after unexpected detection?”
- **Rubric:** Junior 3 escalates appropriately; Mid 4 balances objectives and risk with documented change control and defender coordination. **Pass:** safety/decision ≥3. **Remediation:** M8 scenarios A–D.

### M9 — Optional cloud identity
- **Prerequisites:** M3/M4 concepts; no cloud account. **Outcomes:** interpret synthetic principal-role-resource-action and audit data; distinguish granted permission from observed use; recommend least privilege.
- **Theory/demo:** generic identity/federation boundaries; instructor walks `cloud-graph-a.json` (provider-neutral). **Lab:** annotate excessive permission candidates from static graph/log CSV. **Challenge:** role is cross-account and audit record incomplete.
- **Hints:** 1 separate subject/action/resource; 2 compare policy grant with event; 3 missing event cannot prove no use; qualify risk and request owner validation.
- **Troubleshooting:** provider vocabulary differs; use generic schema and mark vendor-specific unknowns. **Output:** risk memo or reasoned “not role relevant” alternative.
- **Report/interview:** least-privilege memo; “What can be concluded without tenant access?”
- **Rubric:** Junior 3 accurately separates policy and activity; Mid 4 assesses trust, blast radius, audit limits and feasible remediation. **Pass:** analysis/scope ≥3 if selected; optional N/A does not block base gate. **Remediation:** M9 cards A–C.

### M10 — Evidence, reporting, and communication
- **Prerequisites:** M0; practiced throughout. **Outcomes:** preserve source references; separate facts/inferences; calibrate confidence/impact; write for technical and executive audiences; debrief.
- **Theory/demo:** evidence ledger and finding anatomy; instructor converts `finding-packet-a/` into report. **Lab:** build finding with reproduction conditions, evidence IDs, limitations, remediation and retest criteria. **Challenge:** reviewer disputes severity and one evidence item is withdrawn.
- **Hints:** 1 list claim/evidence pairs; 2 remove claims without support; 3 downgrade confidence and state what additional evidence would change it.
- **Troubleshooting:** conflicting timestamps/source quality; preserve both and explain resolution limits. **Output:** Markdown finding, executive summary, evidence ledger, oral debrief outline.
- **Report/interview:** report is the exercise; “Defend your confidence and explain remediation.”
- **Rubric:** Junior 3 reproducible and clear; Mid 4 synthesizes campaign impact and resolves challenge transparently. **Pass:** evidence/report/comms ≥3. **Remediation:** M10 cards A–E.

### M11 — Integrated capstone and interview
- **Prerequisites:** M0–M10, with M9 optional. **Outcomes:** plan bounded work; investigate synthetic multi-domain evidence independently; prioritize risk; adapt to change; report and debrief.
- **Theory/demo:** instructor models only the planning approach on a separate sample; capstone packet remains unseen. **Lab:** staged fictional brief plus network/host/AD/web artifacts; learner submits choices and justification. **Challenge:** new evidence, scope change, alert, and time constraint delivered in sequence.
- **Hints:** 1 restate objective/scope; 2 identify evidence that changes priority; 3 pause on scope ambiguity, document change request, and update plan before proceeding.
- **Troubleshooting:** contradictory evidence: preserve both, rank reliability, state uncertainty; missing artifact: do not invent. **Output:** plan, hypothesis register, evidence ledger, finding/report, ATT&CK appendix, debrief.
- **Report/interview:** capstone panel with technical and scenario follow-ups. **Rubric:** Junior 3 scoped, evidence-led, supervised plan; Mid 4 independent judgment, change control, coordination, mentoring-quality rationale. **Pass:** all safety-critical dimensions ≥3; role-specific gate in diagnostic. **Remediation:** link failed dimension to M0–M10 and repeat fresh capstone variant.

## Packet safety and reproducibility contract

Applies to every packet in M0–M11 (12 complete packet specifications). Packet IDs use `module-case-variant`; files are UTF-8 JSON/CSV/Markdown or tiny sanitized text excerpts with a manifest (`id`, schema, size, synthetic provenance, license, checksum, expected answer key, rubric links).

- **Scope:** synthetic fictional organization and reserved example identities only; no public IPs, real accounts, real credentials, or learner/client data. Packet interpretation is the default activity.
- **Preconditions:** browser and bundled course content only. No admin privileges, host command, external network, dependency, cloud account, or lab installation required.
- **Isolation:** platform renders inert text/data and accepts notes. It does not parse artifacts as executable content, launch tools, send traffic, or connect to localhost. Optional manual WebGoat is outside platform control and must already be installed, bound to learner-confirmed local-only access, disconnected from external networks, and used only with its own training data.
- **Expected observations:** packet manifest supplies a rationale-based answer key, acceptable alternatives, unknowns, and evidence references. It does not present unsupported conclusions as ground truth.
- **Stop conditions:** stop when scope is ambiguous, a real identifier/secret appears, content asks for a live target, a manual lab is not isolated, or learner sees unexpected impact. Preserve notes, do not proceed, and mark escalation.
- **Cleanup:** synthetic packet state is immutable; learner can discard attempt notes or retain them locally. For optional manual app, follow that app’s own shutdown/cleanup guide; platform gives no commands and cannot verify cleanup.
- **No-download alternative:** every packet ships with the course as small text data; no PCAP binary or VM required. Where packet analysis is taught, use a precomputed flow summary by default and an optional tiny sanitized PCAP only when separately licensed, explicitly opted in, and size-labeled.

### Packet inventory and lab-spec count

| Packet | Content | Daily uses |
|---|---|---|
| M0-case | Fictional scope brief JSON, ROE clauses, clarification worksheet | 1, 13, 71, 75 |
| M1-case | DNS/TLS timeline JSON and flow CSV | 2, 3, 15, 78 |
| M2-case | Static Linux host JSON and auth CSV | 4, 16, 79 |
| M3-case | Sanitized synthetic Windows event JSON with Sysmon 15.22-style field labels | 5, 17, 24, 50, 79 |
| M4-case | Synthetic AD nodes/edges/ACL CSV, stale-membership and deny variants | 6, 7, 18, 22–24, 27–28, 80 |
| M5-case | Saved HTTP request/response text, fictional API schema and role/object matrix | 8–9, 19, 29–35, 81 |
| M6-case | Small JSON/CSV logs, malformed/duplicate/time-offset variants | 10, 20, 36–40, 83 |
| M7-case | Objective cards, static event cards, mapping worksheet | 11–12, 43–49, 71, 87 |
| M8-case | Fictional alerts, ROE constraints, contact roles, timestamped events | 13, 25, 47–48, 51–56, 74, 88 |
| M9-case | Provider-neutral principal/role/resource graph and audit CSV | 11, 57–63, 82 |
| M10-case | Evidence packet, finding template, reviewer comments, reporting rubric | 14, 26, 35, 41–42, 63–70, 84, 89–90 |
| M11-case | Multi-domain fictional engagement brief with staged synthetic artifacts and change cards | 13–14, 71–90 |

Each packet is a specification for future authored content, not an assertion that binary/data files already exist. Before implementation, author the sample input and answer key, run human review for ambiguity and safety, and record license/source metadata.
