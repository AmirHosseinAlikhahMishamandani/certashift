# Change contracts (design draft)

The initial contract is a declaration of permitted behavioral differences, not executable code. A contract must identify:

- Version, old and new source revision and supported SQL dialect.
- Input schema, key/grain assumptions, NULL, bag semantics and decimal policy.
- Intended change obligations and invariants that must remain unchanged.
- Which obligations require formal proof, and which require empirical checks.
- Policy for missing evidence, timeouts and unsupported syntax.

See `examples/refunds/` for a synthetic fixture. A schema and strict, rejecting parser are backlog items. Do not claim that a YAML or JSON document is already machine-verifiable.
