module
public import AlphaWindows.ManuscriptSignedBudgetMouthGapElimination
public import AlphaWindows.ManuscriptOriginalAlphaAttainedBudgetReduction
public import ProfileCanonicalRealization
@[expose] public section
set_option Elab.async false
set_option autoImplicit false
noncomputable section
open Filter
open scoped Topology
namespace AlphaWindows.ManuscriptOriginalAlphaFinalEquality
open ManuscriptSignedBudgetMouthGapElimination ManuscriptOriginalAlphaAttainedBudgetReduction
  ManuscriptFiniteGapMouthAttainment

/-- The actual finite-mouth approximants of the SAME original-alpha witness
are bounded by the proved finite signed-mouth theorem. Passing to their actual
limit supplies the formerly missing global upper bound. No external hypothesis. -/
theorem original_alphaStar_LE_scalarStationaryValue :
    OriginalAlpha.alphaStar≤ScalarIntegrals.scalarStationaryValue := by
  obtain ⟨P,hval,hinput,N,S,Q,b,G,H,hdata,hlim⟩ :=
    original_alpha_HAS_DOMINATING_ATTAINED_budget_maximizers
  apply le_of_tendsto hlim
  exact Eventually.of_forall (fun n => EVERY_FINITE_SIGNED_GAP_VALUE_LE_SCALAR (S n) (G n) (hdata n).1)

/-- Exact equality for OriginalAlpha.alphaStar, defined as sSup of the literal
Euclidean perimeter/area objective on the original finite simple polygon carrier. -/
theorem original_alphaStar_EQ_scalarStationaryValue :
    OriginalAlpha.alphaStar=ScalarIntegrals.scalarStationaryValue :=
  le_antisymm original_alphaStar_LE_scalarStationaryValue ProfileGeometry.scalarStationaryValue_le_alphaStar

theorem EVERY_ORIGINAL_FINITE_SIMPLE_POLYGON_SHARP_UPPER (p : OriginalAlpha.FiniteSimplePolygon) :
    OriginalAlpha.Phi p≤ScalarIntegrals.scalarStationaryValue :=
  (OriginalAlpha.Phi_le_alphaStar p).trans_eq original_alphaStar_EQ_scalarStationaryValue

theorem ORIGINAL_POLYGONS_APPROACH_SHARP_VALUE {e : ℝ} (he : 0<e) :
    ∃p : OriginalAlpha.FiniteSimplePolygon,ScalarIntegrals.scalarStationaryValue-e<OriginalAlpha.Phi p := by
  have h := ProfileGeometry.original_polygon_approximates_profile
    (ScalarReconstruction.reconstructedProfile ScalarIntegrals.scalarStationaryS ScalarIntegrals.scalarStationaryS_spec.1) he
  rw [ScalarReconstruction.AdmissibleProfile.reconstructed_objective,ScalarReconstruction.stationary_profileObjective_eq] at h
  exact h

#print axioms original_alphaStar_LE_scalarStationaryValue
#print axioms original_alphaStar_EQ_scalarStationaryValue
#print axioms EVERY_ORIGINAL_FINITE_SIMPLE_POLYGON_SHARP_UPPER
#print axioms ORIGINAL_POLYGONS_APPROACH_SHARP_VALUE
end AlphaWindows.ManuscriptOriginalAlphaFinalEquality
