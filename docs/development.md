# Development and release

## Governance

The default branch is main. Two active rulesets apply. The mandatory rule requires a PR, an up-to-date successful GitHub Actions `CI gate`, discussion resolution, squash-only linear history, no force push or deletion, with **no bypass actors**. The separate peer-review rule requires one independent approval, dismisses stale reviews and requires approval of the latest reviewable push. Only the exact repository owner account has a temporary pull-request-only exception to that second rule.

Owner workflow: inspect the full PR diff and checklist, confirm checks and branch state, resolve discussions, then squash merge through GitHub using the review-rule exception if necessary. No direct push, no CI bypass and no self-approval claim. The owner can change settings, so protect account access and audit rule changes. When another trusted maintainer joins, remove the owner bypass actor from the peer-review ruleset. Access to the private GitHub Projects board is separate. See [ADR 0002](adr/0002-owner-review-and-pages.md) and [setup register](github-setup.md).

Every PR must reference an existing open CertaShift issue using `Closes #N` or `Refs #N` on a separate line for each issue. The mandatory CI gate includes a read-only linked-work-item check. PR body edits trigger validation; dependency bots also need tickets. No ticket, no merge.

## Local commands

```sh
cargo fmt --all -- --check
cargo clippy --workspace --all-targets --locked -- -D warnings
cargo test --workspace --locked
lake build
lake env lean proofs/CertaShift.lean
python3 scripts/check_fixtures.py
python3 scripts/check_site.py
python3 scripts/test_pr_ticket.py
node --test scripts/test_site_demo.cjs
docker build -t certashift:dev .
docker run --rm certashift:dev --version
```

CI runs on all PRs to main and pushes to main, with read-only token, pinned checkout/action revisions and cancellation of superseded runs. The gate depends on every check and fails if any check fails/skips. PR jobs do not receive package or Pages write permissions and never publish. A separate GitHub Pages workflow deploys only the validated static website from main. No production verifier deployment or paid infrastructure.

The separate manual GHCR workflow is restricted to main and must be deliberately dispatched. It rebuilds and smoke-tests an amd64 CLI-only image, then pushes a commit-SHA tag using scoped `GITHUB_TOKEN`. It does not make an official release, deploy infrastructure, or include Lean tooling. Package visibility may require owner action after first publication. No image has been published at setup; treat immutable digest as identity rather than mutable tags.

Future releases must verify version/commit provenance, add platform support (arm64), SBOM, vulnerability scanning, signature/attestation, and test the image on supported platforms before advertising adoption. Docker pulls are distribution signals, not unique users.

Use Dependabot review for tool/action/dependency updates; do not auto-merge. Docker base tags are explicit but mutable; pin verified image digests and update policy before public releases.

Repository security settings include private vulnerability reporting, dependency graph, Dependabot alerts and security updates, and secret push protection. Automated fixes still require normal PR and CI.

See [Pages runbook](pages.md) for site preview and publishing rules.
