# Proposed benchmark protocol

No measured results yet. Build 100 independently reviewed, synthetic labelled scenarios: 40 allowed, 40 unsafe, 20 deliberately unresolved. Retain a held-out subset and a human-reviewed oracle. Mutation families: join cardinality, aggregation, NULL/filter semantics, schema and contract changes, idempotence/release policy.

Compare on identical cases: conventional unit/integration tests, data diff, formal-only and combined assurance. Measure false accepts, false denies, review/timeout fraction, proof time, test latency, peak memory and reproducibility. Report hardware, toolchains, seeds, case definitions, failure attribution and limitations. Use 1K, 100K and 1M rows locally, reserving 10M and concurrency for justified scale tests. Run repeated measurements. Do not fabricate benchmark data.

Proposed gate: zero unsafe approvals of 40, at least 32 of 40 safe accepted, all 20 unresolved reviewed; p95 small PR latency <=120 s on named runner, accepted evidence reproducible. These are pilot acceptance thresholds, not a safety guarantee.
