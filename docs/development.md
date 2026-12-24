# Development and release

## Governance

The default branch is main. An active ruleset requires a PR, at least one independent approving review (new commits dismiss stale approvals), review-thread resolution and approval of the latest push by someone other than its pusher. No bypass actors. Force pushes and deletion blocked. Squash-only linear history. The repository owner can change settings, so protect account access and audit rule changes.

The setup PR is deliberately not merged by its author. Add a second trusted maintainer only after explicit agreement about rights and contribution review. The active ruleset requires GitHub Actions' `CI gate` check to succeed with the target branch up to date. No approval bypass to bootstrap. Grant write access only to trusted maintainers; collaborators work on feature branches and independently review PRs. The private GitHub Projects board requires separate access.

## Local commands

```sh
cargo fmt --all -- --check
cargo clippy --workspace --all-targets --locked -- -D warnings
cargo test --workspace --locked
lake build
lake env lean proofs/CertaShift.lean
python3 scripts/check_fixtures.py
docker build -t certashift:dev .
docker run --rm certashift:dev --version
```

CI runs on all PRs to main and pushes to main, with read-only token, pinned checkout/action revisions and cancellation of superseded runs. The gate depends on every check and fails if any check fails/skips. PR jobs do not receive package write permissions and never publish. No deployments or paid infrastructure.

The separate manual GHCR workflow is restricted to main and must be deliberately dispatched. It rebuilds and smoke-tests an amd64 CLI-only image, then pushes a commit-SHA tag using scoped `GITHUB_TOKEN`. It does not make an official release, deploy infrastructure, or include Lean tooling. Package visibility may require owner action after first publication. No image has been published at setup; treat immutable digest as identity rather than mutable tags.

Future releases must verify version/commit provenance, add platform support (arm64), SBOM, vulnerability scanning, signature/attestation, and test the image on supported platforms before advertising adoption. Docker pulls are distribution signals, not unique users.

Use Dependabot review for tool/action/dependency updates; do not auto-merge. Docker base tags are explicit but mutable; pin verified image digests and update policy before public releases.

Repository security settings include private vulnerability reporting, dependency graph, Dependabot alerts and security updates, and secret push protection. Automated fixes still require normal PR review and CI.
