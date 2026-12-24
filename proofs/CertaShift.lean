namespace CertaShift

set_option warningAsError true

structure Transaction where
  amount : Int
  refund : Int
  approved : Bool

def netAmount (t : Transaction) : Int :=
  if t.approved then t.amount - t.refund else t.amount

theorem unapproved_preserves_amount
    (t : Transaction) (h : t.approved = false) :
    netAmount t = t.amount := by
  simp [netAmount, h]

theorem approved_deducts_once
    (t : Transaction) (h : t.approved = true) :
    netAmount t = t.amount - t.refund := by
  simp [netAmount, h]

#print axioms unapproved_preserves_amount
#print axioms approved_deducts_once

end CertaShift
