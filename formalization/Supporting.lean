import Std
namespace ShortNormality
/-- After clearing a common denominator d, the deficit on a proper
incidence set is smaller than d. The integer coordinate must round up. -/
theorem round_coordinate (s b d loss : Nat) (h : loss < d)
    (hw : s*d ≤ b*d + loss) : s ≤ b := by
  apply Classical.byContradiction
  intro hn
  have hlt : b+1 ≤ s := by omega
  have hstep : (b+1)*d ≤ s*d := Nat.mul_le_mul_right d hlt
  rw [Nat.add_mul, Nat.one_mul] at hstep
  omega
#print axioms round_coordinate
end ShortNormality
