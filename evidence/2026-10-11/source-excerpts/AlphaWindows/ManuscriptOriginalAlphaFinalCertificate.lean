module
public import AlphaWindows.ManuscriptOriginalAlphaFinalEquality
public import ScalarNumericTarget
@[expose] public section
set_option Elab.async false
set_option autoImplicit false
noncomputable section
namespace AlphaWindows.ManuscriptOriginalAlphaFinalCertificate
open ManuscriptOriginalAlphaFinalEquality

theorem original_alphaStar_EXACT_AND_CERTIFIED :
    OriginalAlpha.alphaStar=ScalarIntegrals.scalarStationaryValue ∧
    (1061409622286/10^12:ℝ)<OriginalAlpha.alphaStar ∧
    OriginalAlpha.alphaStar<(1061409868499/10^12:ℝ) := by
  refine ⟨original_alphaStar_EQ_scalarStationaryValue,?_⟩
  rw [original_alphaStar_EQ_scalarStationaryValue]
  exact ScalarCertificate.Final.scalar_stationary_decimal_enclosure

/-- Exact rational rounding cell for the six-decimal display 1.061410.
The displayed rounded decimal is not substituted for the exact supremum. -/
theorem original_alphaStar_SIX_DECIMAL_CELL :
    (10614095/10000000:ℝ)<OriginalAlpha.alphaStar ∧
    OriginalAlpha.alphaStar<(10614105/10000000:ℝ) := by
  rw [original_alphaStar_EQ_scalarStationaryValue]
  exact ScalarCertificate.Final.scalar_stationary_six_decimal_cell

theorem EVERY_ORIGINAL_POLYGON_CERTIFIED_UPPER (p : OriginalAlpha.FiniteSimplePolygon) :
    OriginalAlpha.Phi p<(1061409868499/10^12:ℝ) :=
  (EVERY_ORIGINAL_FINITE_SIMPLE_POLYGON_SHARP_UPPER p).trans_lt
    ScalarCertificate.Final.scalar_stationary_decimal_enclosure.2

#print axioms original_alphaStar_EXACT_AND_CERTIFIED
#print axioms original_alphaStar_SIX_DECIMAL_CELL
#print axioms EVERY_ORIGINAL_POLYGON_CERTIFIED_UPPER
end AlphaWindows.ManuscriptOriginalAlphaFinalCertificate
