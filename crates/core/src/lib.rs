//! An illustrative policy over already-classified obligations.
//! This module does not validate evidence or establish any proof.

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum EvidenceState {
    Proven,
    Refuted,
    Tested,
    Unresolved,
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum Decision {
    Allow,
    Review,
    Block,
}

/// Refutation takes priority. Tests alone cannot discharge a proof obligation.
/// The caller must independently validate all evidence and required obligations.
/// An empty obligation set is not sufficient for approval.
pub fn decide(states: &[EvidenceState]) -> Decision {
    if states.contains(&EvidenceState::Refuted) {
        Decision::Block
    } else if !states.is_empty() && states.iter().all(|s| *s == EvidenceState::Proven) {
        Decision::Allow
    } else {
        Decision::Review
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn all_proven_can_allow() {
        assert_eq!(decide(&[EvidenceState::Proven]), Decision::Allow);
    }

    #[test]
    fn refutation_wins() {
        assert_eq!(
            decide(&[EvidenceState::Proven, EvidenceState::Refuted]),
            Decision::Block
        );
    }

    #[test]
    fn missing_or_empirical_evidence_requires_review() {
        for states in [
            vec![],
            vec![EvidenceState::Tested],
            vec![EvidenceState::Unresolved],
            vec![EvidenceState::Proven, EvidenceState::Tested],
        ] {
            assert_eq!(decide(&states), Decision::Review);
        }
    }
}
