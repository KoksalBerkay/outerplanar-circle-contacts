import Init
namespace BalancedCircle

-- If natural numerators have a common denominator and each edge
-- loses at most B, the whole chain loses at most B^k.
theorem compare_along_chain (B : Nat) (w : Nat → Nat)
    (step : ∀ i, w i ≤ B * w (i + 1)) (k : Nat) :
    w 0 ≤ B^k * w k := by
  induction k with
  | zero => simp
  | succ k ih =>
    calc
      w 0 ≤ B^k * w k := ih
      _ ≤ B^k * (B * w (k+1)) := Nat.mul_le_mul_left _ (step k)
      _ = B^(k+1) * w (k+1) := by rw [Nat.pow_succ, Nat.mul_assoc]

theorem ring_constant : 7 * 4^5 ≤ (2 : Nat)^13 := by decide
theorem squared_ring_constant : ((2 : Nat)^13)^2 = 2^26 := by decide
theorem block_growth_margin : 4+4+4 < (16 : Nat) := by decide
theorem normalized_center : 3 * 9^2 < 4 * (8 : Nat)^2 := by decide
theorem radius_exponent : 3 + 26 * (3+1) = (107 : Nat) := by decide
theorem clearance_exponent : 4 + 4 * (107+3) = (444 : Nat) := by decide

-- Count the inner vertices in blocks: (m-r) doubles and the rest singles.
theorem block_partition_size (m r : Nat) (h : r ≤ m) (hr : m-r ≤ r) :
    2*(m-r) + (r-(m-r)) = m := by
  calc
    2*(m-r) + (r-(m-r)) = (m-r) + ((r-(m-r))+(m-r)) := by
      change (1+1)*(m-r) + (r-(m-r)) = _
      simp only [Nat.add_mul, Nat.one_mul]
      rw [Nat.add_assoc, Nat.add_comm (m-r) (r-(m-r))]
    _ = (m-r) + r := by rw [Nat.sub_add_cancel hr]
    _ = m := Nat.sub_add_cancel h

def nextSize (m : Nat) : Nat := max 3 ((m+1)/2)
def splitCheck (m : Nat) : Bool :=
  let r := nextSize m
  let doubles := m-r
  decide (3 ≤ r ∧ r < m ∧ doubles ≤ r ∧ 2*doubles + (r-doubles) = m)

theorem sample_shells : ((List.range 128).map (fun n => n+4)).all splitCheck = true := by decide

#print axioms compare_along_chain
#print axioms ring_constant
#print axioms squared_ring_constant
#print axioms block_growth_margin
#print axioms normalized_center
#print axioms radius_exponent
#print axioms clearance_exponent
#print axioms block_partition_size
#print axioms sample_shells
end BalancedCircle
