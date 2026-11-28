# Installation and setup

## Current status

Phase 1 provides packaging metadata and an empty-dependency Python package scaffold. No dependencies were installed. There is no operational CLI yet.

## Requirements

- Python 3.11 or newer
- A virtual environment for future development
- A reviewed dependency and provider choice before implementation

## Local setup (when implementation begins)

Create and activate a virtual environment, then install this project in editable mode after reviewing dependency requirements. Those commands are intentionally not run as part of Phase 1. Copy `.env.example` to `.env` only if local environment values are needed; keep `.env` private and untracked.

Before any assessment capability is implemented, define authorization evidence, scope boundaries, approval controls, data handling, and audit retention.

## Red Team Field School platform

The local educational application is under `web/`. From the repository root, install its declared frontend dependencies in a fresh checkout with `cd web && npm install`, then use `npm run dev` from the root (or `scripts/launch-platform.sh`). The server binds to `127.0.0.1:5173`. Use `npm run build` for a production bundle and `npm run preview` to preview it locally. Learner progress stays in browser IndexedDB; no cloud or runtime API is used. These are platform instructions; the preceding Python scaffold notes remain as historical setup context.
