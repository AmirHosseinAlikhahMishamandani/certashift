# GitHub setup register

Snapshot: **2026-12-24 (JST)**. Distinguish live repository settings from planned deployment. Foundation PR #1 has merged (commit `79d85bda4904`); the original Pages site is deployed. The branded site is live, with provenance recorded in its source manifest. Branded rollout is tracked in [#29](https://github.com/AmirHosseinAlikhahMishamandani/certashift/issues/29). See the [repository](https://github.com/AmirHosseinAlikhahMishamandani/certashift) and [initial pull request](https://github.com/AmirHosseinAlikhahMishamandani/certashift/pull/1) for current state.

| Area | What | Why | State at setup |
| --- | --- | --- | --- |
| Repository | Independent public Apache-2.0 repository; credit Bijux Atlas through NOTICE and pinned upstream provenance; no Atlas implementation copied | Open adoption with clean scope and traceability | Configured; provenance merged |
| Main branch | [Mandatory PR and CI ruleset](https://github.com/AmirHosseinAlikhahMishamandani/certashift/rules/30399849): no bypass; require up-to-date CI gate, resolve discussions, squash merge, block force pushes/deletion | Protect integrated code even during solo development | Active |
| Peer review | [Separate review ruleset](https://github.com/AmirHosseinAlikhahMishamandani/certashift/rules/30401442): one independent approval; stale approvals dismissed, latest push reviewed; exact owner account has PR-only exception | Owner can merge own PR after CI until a second trusted maintainer is available; others must get approval | Active, temporary exception |
| Work planning | 19 initial scoped issues, showcase #21, required ticket #22, owner exception #23 first deployment verification #24 and branded Pages #29; private GitHub Projects board, auto-add open issues | Make work small, reviewable, and traceable | Configured |
| CI | Rust format/lint/tests, Lean build and placeholder guard, deterministic SQL fixtures, Docker smoke check, website static/JS checks and responsive Chromium/WebKit regression, linked work item checks, aggregate gate | Reject failure, skipped checks or missing evidence from the build process | Foundation and final main CI passed |
| Security | Secret push protection, dependency graph, Dependabot alerts and security update PRs, private vulnerability reporting | Reduce secret and supply-chain risk; enable confidential feedback | Enabled |
| Distribution | Container build and smoke test, explicit main-only manual GHCR workflow; no image published | Reproducible access without paying for a control plane | Merged |
| Docs | README, contribution/security policies, ADR, architecture, benchmark, setup and Pages runbook | Preserve context; require PR review of documentation | Merged |
| Pages | Actions source enabled; workflow deploys static pages only from main after validation | Public showcase without servers or custom domain purchase | Original Pages and branded deployment passed; viewport browser test evidence tracked in #24 |
| Branded Pages | [Organization](https://github.com/certashift) and [publisher repository](https://github.com/certashift/certashift.github.io); [publisher PR #2](https://github.com/certashift/certashift.github.io/pull/2) validated the canonical site and linked issue | Free brand-root URL; reviewed source, no duplicate site or production server | Live; publisher PR #2 merged and deployment succeeded (run 51596352449) |
| Collaborators | Owner manages invitations; private board access is separate | Least privilege; enable peer review when team grows | No collaborator access granted by this setup task |
| Cost | Local and public GitHub CI first; no cloud experiment or domain purchase | Protect zero-budget constraint | No paid infrastructure started |

The CI policy requires every PR to have at least one open same-repository work item, with explicit `Closes #N` or `Refs #N` lines. Future changes, bot dependency updates and documentation must use a ticket. The website source is linked to #21; rules change #23, ticket enforcement #22 live deployment #24, and branded publication #29.

## Workflow

```mermaid
flowchart LR
  A[Issue: acceptance criteria] --> B[Feature branch]
  B --> C[Pull request]
  C --> D[Mandatory CI gate]
  C --> E[Peer review or exact owner PR-only exception]
  D --> F[Squash merge to main]
  E --> F
  F --> G[Validate static site]
  G --> H[Original GitHub Pages fallback]
  F --> J[Organization publisher reads reviewed main]
  J --> K[Validate and publish branded site]
  F --> I[Manual GHCR workflow only if authorized]
  C -. failed check .-> B
```

Owner-only exception affects the peer-review ruleset **only**. Never add the owner, apps, or collaborator roles to the mandatory PR/CI ruleset bypass list. Resolve open threads and ensure the base branch and checks are current before merging. Review your own diff and complete the PR checklist when a second reviewer is unavailable. GitHub does not count self-approval as independent approval.

When another maintainer is ready, remove the exact owner user from the peer-review ruleset bypass list; preserve required approval and the no-bypass mandatory ruleset. Audit both rulesets after changes. Do not treat the exception as independent review.

## Links

- [Issues](https://github.com/AmirHosseinAlikhahMishamandani/certashift/issues)
- [Maintainer board](https://github.com/users/AmirHosseinAlikhahMishamandani/projects/1/views/1) (private; separate access)
- [CI runs](https://github.com/AmirHosseinAlikhahMishamandani/certashift/actions)
- [Pages settings](https://github.com/AmirHosseinAlikhahMishamandani/certashift/settings/pages)
- [Website implementation issue #21](https://github.com/AmirHosseinAlikhahMishamandani/certashift/issues/21); [first deployment verification #24](https://github.com/AmirHosseinAlikhahMishamandani/certashift/issues/24) remains open until deployment acceptance is complete.
- [Branded rollout #29](https://github.com/AmirHosseinAlikhahMishamandani/certashift/issues/29); [publisher issue #1](https://github.com/certashift/certashift.github.io/issues/1); [publisher PR #2](https://github.com/certashift/certashift.github.io/pull/2).
