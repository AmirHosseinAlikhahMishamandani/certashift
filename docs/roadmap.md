# Roadmap — proposed, not committed schedule

| Phase | Work | Exit criteria |
| --- | --- | --- |
| Foundation (weeks 1–2) | Scope, license/provenance, PR governance, CI, example and tooling | Reviewed setup PR; runnable local checks; acknowledged scope and limitations |
| Local vertical slice (weeks 3–5) | Typed contract, bounded SQL IR, proof of one invariant, counterexample, manifest, PR report | Safely classify the original/safe/faulty examples; unsupported cases stay unresolved |
| Local benchmark (weeks 6–8) | 100 independently reviewed cases, mutation and differential checks; baseline comparisons | 0/40 unsafe auto-approved, >=32/40 safe accepted, 20/20 intentionally unresolved escalated; reproducibility and latency gates |
| External validation (weeks 9–12) | Public reproducible demo, feedback, optional scale trial | Evidence of a real need; only then consider paid infrastructure |

All target counts are hypotheses. Zero cash by default. No credit, cloud, paid service, release publication or expenditure without explicit maintainer approval. A first optional cloud experiment is subject to a separate costed plan (illustrative ceiling $10), then larger plans if justified. Use local and standard public GitHub-hosted CI first. See benchmark protocol.

Track work as GitHub Issues and Projects. Use the roadmap as the phase reference, not duplicated completion tracking. Priorities: P0 blocks foundation/vertical slice; P1 follows local proof; P2 only after evidence.
