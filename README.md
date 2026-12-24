# CertaShift

**Verify the intended effects of changes to data and computational workflows.**

CertaShift is an early-stage open-source investigation into semantic change assurance. The initial goal is a GitHub pull-request gate for a deliberately small SQL subset. A change contract describes what may change and what must stay invariant; formal proofs, counterexamples and runtime checks provide distinct kinds of evidence.

> Status: foundation / pre-alpha. The repository contains an illustrative Rust decision model, a small standalone Lean theorem, and synthetic SQL fixtures. It does **not** yet parse SQL contracts, prove arbitrary transformations, certify deployments, or provide a production-ready gate. No benchmark results or commercial validation are claimed.

## Why

A pipeline can run successfully while producing incorrect business results. If a change should deduct a ¥1,000 approved refund from ¥10,000, the expected output is ¥9,000. A duplicate join could produce ¥8,000 while schema and pipeline monitoring still pass. The goal is to make the approved intent and evidence explicit before deployment.

```mermaid
flowchart LR
  A[Old and proposed SQL + change contract] --> B[Typed relational IR]
  B --> C[Obligation planner]
  C --> D[Lean proofs]
  C --> E[SMT counterexamples]
  C --> F[Runtime checks]
  D --> G[Evidence manifest]
  E --> G
  F --> G
  G --> H[Allow / Review / Block]
```

The diagram is the proposed target architecture, not implemented functionality.

## Repository map

| Path | Purpose |
| --- | --- |
| `crates/core/` | Initial evidence state and fail-closed decision model |
| `crates/cli/` | Minimal CLI; demonstration only |
| `proofs/` | Standalone mathematical model and theorem |
| `contracts/` | Draft contract design |
| `examples/refunds/` | Synthetic examples: original, safe and faulty SQL |
| `benchmarks/` | Planned reproducible benchmark protocol |
| `docs/` | Wiki-style versioned architecture, development, governance and design decisions |
| `website/` | Static GitHub Pages showcase, diagrams, engineering register and documentation navigation |
| `.github/` | PR CI, manual container publishing, issue/PR templates |

## Try the foundation

Prerequisites: Rust pinned by `rust-toolchain.toml`, Lean via [elan](https://github.com/leanprover/elan) and Python 3.11+.

```sh
cargo test --workspace --locked
cargo run --locked -p certashift-cli -- --help
cargo run --locked -p certashift-cli -- demo    # intended exit 2: unresolved/review
lake build
python3 scripts/check_fixtures.py
python3 scripts/check_site.py
```

Docker (local build; no registry image is claimed to exist):

```sh
docker build -t certashift:dev .
docker run --rm certashift:dev --help
```

The demonstration never auto-approves an actual change.

## Start here

- [Engineering handbook](docs/index.md) and [GitHub setup register](docs/github-setup.md).
- [Website runbook](docs/pages.md): the free branded address is [certashift.github.io](https://certashift.github.io/) (initial full deployment tracked in [#29](https://github.com/AmirHosseinAlikhahMishamandani/certashift/issues/29)); [original Pages site](https://amirhosseinalikhahmishamandani.github.io/certashift/) remains the fallback.

- [Engineering backlog](https://github.com/AmirHosseinAlikhahMishamandani/certashift/issues) and [maintainer roadmap board](https://github.com/users/AmirHosseinAlikhahMishamandani/projects/1) (board access may be restricted).
- [Technical direction and trust boundary](docs/architecture.md)
- [Roadmap and acceptance gates](docs/roadmap.md)
- [How to develop and release](docs/development.md)
- [Benchmark protocol](benchmarks/README.md)
- [Contribution guide](CONTRIBUTING.md), [security reporting](SECURITY.md), [license](LICENSE)
- [Atlas acknowledgement and reuse procedure](docs/provenance.md)

The project is independent of [Bijux Atlas](https://github.com/bijux/bijux-atlas). Its reproducible release and integrity concepts inspired this initiative. This foundation does not include copied Atlas implementation code. Any later reuse requires explicit provenance and license review. See [NOTICE](NOTICE).

CertaShift is a working project name. No affiliation, endorsement, formal certification or trademark clearance is implied.
