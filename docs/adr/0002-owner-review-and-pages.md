# ADR 0002: Temporary solo-owner review exception and docs-as-code

Status: accepted configuration, website implementation in foundation PR. Date: 2026-12-24.

Context: the owner may develop alone for an extended period, so a rule requiring independent approval for every PR would deadlock development. A blanket branch bypass would undermine the original protection goal. A standalone editable wiki can diverge from reviewed architecture and code.

Decision: separate branch governance into two active rulesets. The first requires a PR, up-to-date CI gate, review conversation resolution, squash-only linear history, no deletion or force push, and no bypass. The second enforces independent approval (one reviewer, stale review invalidation and latest push approval) with a pull-request-only exception for the exact repository owner account. No write role, app or other account has that exception. Remove it when a second trusted maintainer joins. The owner should self-review the change and document risks, without claiming independent approval.

Documentation lives in the protected repository. GitHub Pages publishes a static site from main, with validated navigation and accessible diagrams, a transparent setup register and links to the canonical docs. Pages deployment credentials are isolated from PR CI. Domain ownership and DNS are out of scope until confirmed.

Consequences: solo development can proceed through audited PRs with required green checks. Independent review is temporarily absent for owner-merged PRs; that is a deliberate risk trade-off, not a security guarantee. The website presents an early research initiative, not an operational certification service. No paid service or domain purchase.
