---
name: adelvis-ecc-risk-review
description: Review GymRat2025 tickets for domain correctness, security, regression and release evidence before implementation or PR closure.
---
# GymRat2025 — ECC risk review
Read AGENTS.md and existing router first; they remain authoritative. Original procedure inspired by [ECC pinned reference](https://github.com/affaan-m/ECC/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53) (MIT, Affaan Mustafa). Use installed ECC verification-loop/security-review selectively if available; never blindly run examples or install hooks.

## Route by risk
One writer; independent read-only reviewer for material changes. Domain: Legacy web tree; distinguish it from FitAI Pro Android 2.6 archive. Do not fabricate recovered Android source, merge projects or copy AGPL code/assets without review.
QA: Validate actual web tree; do not claim APK build, emulator or device QA without canonical source and evidence.
Record ticket, base/head, real commands, failures, acceptance criteria, diff and residual risk.

## MCP policy
GitHub this repo only, read by default; writes only authorized branch/PR. Browser local synthetic fixtures; official Android documentation and design tools read-only where authorized. No production, secrets, health/user data, deployments or new connections. Existing policies take precedence.

## Exit
Exact-SHA CI and negative cases; report VERIFIED/INFERRED/NOT VERIFIED/BLOCKED/OUT OF SCOPE. No bypass or unapproved merge. If plugin not loaded mark NOT VERIFIED.
