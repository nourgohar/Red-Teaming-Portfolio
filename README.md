# Nour Gohar — Red Team Practice Lab

**A local-first learning platform for practical, evidence-led Red Team development.**

Nour Gohar — Red Team Practice Lab is an interactive course platform for learners preparing for Junior and Mid-Level Red Team Operator responsibilities. It combines interview preparation with a longer learning journey, structured lessons, synthetic lab evidence, self-assessment, and locally stored learner work.

The repository name `RedTeam-Agent` reflects an earlier foundation phase. The current product is an educational platform, not an autonomous offensive agent.

## Goals and vision

- Refresh and assess existing knowledge without assuming unverified experience.
- Build sound operational judgment alongside technical knowledge.
- Practice with fictional, local learning materials and manual instructions for isolated, explicitly authorized labs.
- Help learners produce evidence-based notes, findings, and interview responses.
- Keep learning data on the learner's device and support offline use after application assets have been cached.

## Features

- Dashboard, initial diagnostic, 14-day interview sprint, 90-day journey, and curriculum explorer.
- Lesson, guided lab, independent challenge, knowledge assessment, and interview practice views.
- Junior and Mid-Level competency self-assessment, evidence notebook, notes, progress analytics, and settings.
- Local progress persistence through browser IndexedDB, with JSON export and validated import.
- Offline application asset caching through a service worker.
- Synthetic lesson and lab materials; the app does not execute host shell commands, launch security tools, or connect to targets.

Feature presence is based on the current application source. See [Current implementation status](#current-implementation-status) for validation boundaries.

## Architecture

```text
web/src/App.tsx                 React application and screen flows
web/src/content/course.ts       Canonical lessons, sprint, schedule, and synthetic packets
web/src/lib/store.ts            IndexedDB persistence and progress import/export
web/public/sw.js                Development service worker
web/scripts/build-sw.mjs        Production service worker generation
content/manifest.json           Canonical lesson and track references
content/shared/                 Shared glossary and methodology
content/answer-keys/            Separate, locally accessible answer keys
docs/                           Product, curriculum, safety, and source documentation
src/redteam_agent/              Preserved earlier Python scaffold; no operational agent
```

Lesson IDs are shared across the interview sprint and the longer path; the sprint does not maintain a duplicate lesson library. Application course content currently lives in `web/src/content/course.ts`. The `content/` directory provides the canonical manifest, shared references, and separated answer keys. The Python scaffold remains as historical foundation and is not the platform runtime.

## Technology stack

- React 19, TypeScript, and Vite 7
- Tailwind CSS 4 through the Vite plugin; custom CSS for the visual system
- Lucide React icons
- Browser IndexedDB and service workers; no server-side database
- Python standard-library health check for the preserved scaffold

The frontend dependency lockfile is `web/package-lock.json`. Kokonut UI components are not currently part of the declared frontend dependencies.

## Learning curriculum

The course covers diagnostic assessment, networking and enumeration concepts, Windows and Active Directory, Linux, web and API security, methodology, ATT&CK mapping, operational planning, OPSEC and detection awareness, optional cloud identity reasoning, reporting, and an integrated capstone. Practical activities use synthetic records and bounded manual exercises.

The 14-day sprint prioritizes interview preparation. The 90-day schedule references canonical lessons and includes extension or review assignments. The full educational structure, competency requirements, assessment approach, and sources are documented in [`docs/LEARNING_PATH_BLUEPRINT.md`](docs/LEARNING_PATH_BLUEPRINT.md), [`docs/PLATFORM_PRODUCT_SPEC.md`](docs/PLATFORM_PRODUCT_SPEC.md), and [`docs/RESOURCE_REGISTER.md`](docs/RESOURCE_REGISTER.md).

Learner details in the curriculum (including experience, tools, and hardware) are explicitly provisional and self-reported. They are not verified credentials or demonstrated competencies. Review whether these personal profile details should remain in a public repository before publication.

## Local installation

### Requirements

- Node.js 20.19+ or 22.12+
- npm
- A modern browser with IndexedDB and service worker support

No VM images, Docker images, or lab downloads are required. Frontend dependencies must be installed for a fresh checkout; this repository does not vendor them.

### Start the development server

From the repository root:

```sh
npm install --prefix web
npm run dev
```

Vite is configured to bind to `127.0.0.1:5173`. The helper script `scripts/launch-platform.sh` starts the development server after dependencies have been installed.

### Build and preview

```sh
npm run build
npm run preview
```

The preview server binds to loopback. Build artifacts are generated under `web/dist/` and are excluded from publication by `.gitignore`.

## Screenshots

Screenshots are not included yet. Add reviewed screenshots here before publication if desired. Ensure screenshots contain only synthetic learner data and no personal notes, exported progress, credentials, or real engagement information.

## Project roadmap

1. Review publication-sensitive learner profile details and complete maintainer/repository metadata.
2. Complete cross-browser, keyboard-accessibility, responsive, persistence, import/export, and offline acceptance testing.
3. Improve content authoring and validation so all lesson data is maintained consistently in the canonical structured library.
4. Expand and verify module-level practical packets, competency gates, and assessment rubrics.
5. Add reviewed screenshots and a public contribution/license policy if the project is intended for reuse.

This roadmap describes planned work, not existing functionality.

## Security and authorization policy

- Use practical work only in isolated local labs or environments explicitly authorized by their owner.
- Never treat reachability, a hostname, or course materials as authorization.
- The example authorized-target list is intentionally empty.
- The application does not execute arbitrary host commands, run offensive tools, or contact assessment targets.
- Do not put client evidence, credentials, or sensitive engagement data in course files, notes, screenshots, or exported learner data.
- Progress exports may contain personal notes and evidence entered by the learner. Store and share exports carefully.
- The platform has no cloud account, telemetry, analytics service, or external API dependency. Optional reference links require a learner to choose to open them.

See [`docs/authorized-use.md`](docs/authorized-use.md) for the project safety policy.

## Current implementation status

Implemented in the local repository:

- React/TypeScript/Vite application with the screens and local workflows listed above.
- Canonical lesson data, 14-day sprint, 90-day schedule, and synthetic lab packets.
- IndexedDB-based learner state and JSON import/export.
- Loopback Vite dev/preview configuration and service-worker asset caching.
- Python foundation files and a standard-library structure/configuration health check.

Validation recorded during development:

- TypeScript compilation and Vite production build passed.
- Course content validation passed, including lesson identifiers, required lesson fields, schedule continuity, and import validation cases.
- Manual browser checks covered primary navigation, diagnostic, 90-day schedule, opening a lesson, reload persistence, and progress export.

These checks do not establish complete browser compatibility or comprehensive accessibility, offline-first-install, or adversarial import-security coverage. No security tools or target systems are part of the platform validation. Repeat the checks on the current checkout before making a release claim.

## Repository layout

```text
config/                 Safe example configuration templates
content/                Course manifest, shared references, and separate answer keys
docs/                   Product, curriculum, safety, and resource documentation
scripts/                Local launch and scaffold health-check scripts
src/redteam_agent/      Preserved Python scaffold
tests/                  Course content validation
web/                    React + TypeScript local platform
reports/                Local report output location
```

## License

No public license file is currently present. `pyproject.toml` marks the package as Proprietary. Confirm the intended repository license before inviting reuse or accepting contributions; this README does not grant redistribution rights.
