# Architecture

## Phase 1 boundary

This repository is a foundation only. It contains no operational agent loop, target interaction, scanning, exploitation, or security-tool integration.

## Modules

- `agents/`: future task planning and orchestration.
- `models/`: future model-provider interfaces and adapters; credentials belong in environment variables or a secret manager.
- `tools/`: future narrowly scoped capabilities, each requiring explicit policy checks.
- `integrations/`: future external service adapters, disabled by default.
- `policies/`: authorization, scope, and action approval rules; policy checks should fail closed.
- `logging/`: structured event recording and secret redaction.
- `main.py`: future application entry point.

## Control flow (intended)

A future request should be validated against configured authorization and scope before planning or dispatch. Any action should be checked by policy, recorded, and denied when authorization or scope is missing or ambiguous. Tool execution should require an explicit safe configuration and must not silently expand scope.

## Configuration

Examples live in `config/*.example.yaml`. Local active settings are ignored by Git. Do not store secrets in configuration files. `authorized_targets.example.yaml` is intentionally empty.
