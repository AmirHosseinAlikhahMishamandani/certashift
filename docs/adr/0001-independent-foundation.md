# ADR 0001: Independent foundation

Status: proposed in setup PR.

Context: Atlas has relevant release integrity practices but is specialized for genomics. Starting in its fork would retain unrelated history, workflows and domain assumptions.

Decision: independent public Apache-2.0 repository. Provide explicit credit and an upstream snapshot; review and selectively reuse code only after provenance and dependency-license review. Use Rust orchestration, Lean as an independent proof checker, and synthetic data. CI and GitHub issues first. No cloud service.

Consequences: clean scope and release pipeline; no GitHub fork relationship. Contributions require independent review; one maintainer alone cannot merge their own work. A second trusted reviewer must be added by the owner when agreed. The approach is an engineering hypothesis, not a validated proof system.
