# Architecture and trust boundaries

## Direction

Start with a strict SQL subset, one approved refund use case and a generic evidence model. Extend only after verification succeeds. Rust is the proposed orchestration/core language; Lean proves properties over a formal model. SMT solvers may search for counterexamples and DuckDB or equivalent adapters may perform empirical checks. Neither SMT nor DuckDB is integrated yet.

```mermaid
flowchart TD
  A[GitHub PR: baseline + candidate + contract] --> B[Parse supported SQL]
  B --> C[Normalized typed relational IR]
  C --> D[Plan affected obligations]
  D --> E[Lean kernel proof]
  D --> F[SMT counterexample]
  D --> G[Static and runtime checks]
  E --> H[Evidence manifest]
  F --> H
  G --> H
  H --> I[Policy decision + reason]
  I --> J[GitHub check]
  B -->|Unsupported or ambiguous| K[Unresolved / review]
```

## Component contracts

1. Contract parser validates version, source references, assumptions and obligations; rejects unknown fields or unjustified defaults.
2. Compiler maps the explicitly supported SQL dialect into a typed IR. Define bag semantics, NULL and arithmetic boundaries before proof. Translation soundness is a separate research problem.
3. Obligation planner identifies what may change and what must not. Empty or incomplete obligations are never approval.
4. Verification adapters record proofs, counterexamples, test outcomes, unsupported syntax and timeouts; no automatic proof claims from finite tests.
5. Evidence manifest binds baseline/candidate hashes, contract, tool versions, proof artifacts, assumptions, input snapshot and verdict. Validate before the decision.
6. Gate reports actionable results and never silently approves when required evidence is missing.

## Evidence states

| State | Meaning |
| --- | --- |
| Proven | A checked theorem over the supported model and explicit assumptions; correspondence and bindings still required |
| Refuted | A valid counterexample to an obligation (check model and actual fixture) |
| Tested | Empirical checks passed on specified inputs; not a proof |
| Unresolved | Timeout, unsupported semantics, missing evidence, ambiguity or invalid correspondence |

The initial Rust policy only combines already-classified states; it is not an evidence validator. A genuine refutation blocks; unresolved, test-only and empty obligations require review. Automatic allowance requires all mandatory formal obligations proven and runtime/release requirements satisfied by a validated manifest. Current code cannot produce trusted production evidence.

## Scope and exclusions

No production data, proprietary assets, hosted control plane, Kubernetes, paid LLM or cloud compute in the foundation. Later extensions need separate supported semantics and ADRs. Do not equate a theorem about a model with arbitrary SQL, data correctness, business intent, or compliance certification.
