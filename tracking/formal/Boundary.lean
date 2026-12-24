import Std
/- Exact rational comparison on a shared positive scale. No empirical calibration.
   Here x is the local measurement, c the local cutoff. -/
namespace ENT
theorem scale_preserves_entry (x c k : Int) (hk : 0 < k) :
    c ≤ x ↔ c * k ≤ x * k := by
  constructor
  · intro h
    exact Int.mul_le_mul_of_nonneg_right h (Int.le_of_lt hk)
  · intro h
    by_cases h' : c ≤ x
    · exact h'
    · have hx : x < c := by omega
      have bad := Int.mul_lt_mul_of_pos_right hx hk
      omega

theorem equality_is_exposure (x : Int) : x ≤ x := by omega

theorem signed_gap (x c : Int) : c ≤ x ↔ 0 ≤ x - c := by omega

-- Attainment does not logically guarantee the independent outcome.
theorem exposure_alone_is_insufficient :
    ¬ (∀ (x c : Int) (outcome : Prop), c ≤ x → outcome) := by
  intro h
  exact h 1 1 False (by decide)
end ENT
