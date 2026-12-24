# Contributing

1. Find or open an issue with a small deliverable and acceptance criteria.
2. Discuss scope and assumptions before coding; use an ADR for architectural changes.
3. Branch from current main (e.g. `feat/contract-parser`, `fix/evidence-policy`).
4. Keep changes small. Add positive, negative and regression tests; never use real customer data.
5. Run the checks in [development](docs/development.md). Explain assumptions and any unresolved cases.
6. Open a pull request against main, and link at least one existing open issue using `Closes #N` or `Refs #N` on its own line. CI checks that the references identify open issues in this repository; all PRs, including Dependabot, need a work item. Do not commit directly to main.
7. Wait for CI and resolution of all review threads. Independent maintainer approval is required except for the temporary owner-only PR exception described in [development](docs/development.md). New commits require fresh review for non-exempt merges. Squash merge only; delete the feature branch after merge. All documentation and website edits follow the same workflow.

By intentionally submitting a contribution you offer it under Apache-2.0's contribution terms, subject to existing rights. Only contribute material you have permission to share. Do not submit employer code, confidential information, credentials, protected datasets or copied third-party content without review. Record any copied file's source, revision, original notices and modifications in docs/provenance.md.

Be respectful, constructive, and specific. No harassment, discriminatory conduct or threats. Report security-sensitive findings privately according to SECURITY.md. Maintainers may remove abusive content or restrict participation.
