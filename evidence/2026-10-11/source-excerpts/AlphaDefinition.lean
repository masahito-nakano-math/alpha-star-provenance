module

public import EuclideanBoundaryLength
public import MeasureNormalization
public import PositiveKernel
public import BoundaryIdentification

/-!
# The original geometric objective and its supremum

All regions are the actual bounded-component fills of finite simple cyclic
chains. Kernels use segment visibility. Area is coordinate Lebesgue measure,
proved equal to standard volume. Perimeter is literal Euclidean Hausdorff H¹
of the Complex coordinate image, not the default sup-norm product metric.

The carrier asks only for positive area of the actual region. This is an
ordinary nondegeneracy condition, not a desired inequality or a hypothesis
about the kernel, the objective, or an extremizer. The universal positive-area
and Jordan-correspondence theorems for all simple chains remain separate.

`alphaStar` is a real `sSup`, with no boundedness built into the carrier and no
assertion here that the conditionally complete supremum laws apply. A finite
upper bound must still be proved before it can serve as a least upper bound.
-/

@[expose] public section
set_option Elab.async false
noncomputable section
open Set MeasureTheory PolygonFoundations
open scoped ENNReal

namespace OriginalAlpha

abbrev Plane := ℝ × ℝ
abbrev Chain := SimpleCyclicChain Plane

/-- Literal Euclidean H¹, using the proved Euclidean coordinate realization. -/
def euclideanH1 (s : Set Plane) : ℝ≥0∞ := μH[1] (euclideanCoordinates '' s)

/-- Real-valued perimeter. Finiteness is proved for stored chain boundaries;
finiteness of a general hull frontier is a separate theorem. -/
def perimeter (s : Set Plane) : ℝ := (euclideanH1 s).toReal

/-- Actual area, with no polygon-area formula used as its definition. -/
def regionArea (p : Chain) : ℝ := (TriangleArea.coordinateLebesgue p.region).toReal

/-- Actual segment-visibility kernel area, including the zero-area case. -/
def kernelArea (p : Chain) : ℝ :=
  (TriangleArea.coordinateLebesgue (visibilityKernel p.region)).toReal

def hullPerimeter (p : Chain) : ℝ := perimeter (frontier (convexHull ℝ p.region))

/-- The literal original ratio, extended by Lean's real division convention
when a denominator has not yet been shown positive. -/
def chainPhi (p : Chain) : ℝ :=
  kernelArea p / regionArea p * (perimeter p.boundary / hullPerimeter p)

/-- Finite, genuinely simple, positive-area polygon data. No upper bound,
positive kernel, hull presentation, or target conclusion is a field. -/
abbrev FiniteSimplePolygon := {p : Chain // 0 < TriangleArea.coordinateLebesgue p.region}

def Phi (p : FiniteSimplePolygon) : ℝ := chainPhi p.val

def alphaValues : Set ℝ := Set.range Phi

/-- The original optimization target. Its least-upper-bound interpretation
requires separate nonemptiness and boundedness results. -/
def alphaStar : ℝ := sSup alphaValues

theorem area_normalization :
    TriangleArea.coordinateLebesgue = (volume : Measure Plane) :=
  TriangleArea.coordinateLebesgue_eq_volume

theorem regionArea_eq_volume (p : Chain) : regionArea p = (volume p.region).toReal := by
  rw [regionArea, area_normalization]

theorem kernelArea_eq_volume (p : Chain) :
    kernelArea p = (volume (visibilityKernel p.region)).toReal := by
  rw [kernelArea, area_normalization]

theorem region_measure_ne_top (p : Chain) :
    TriangleArea.coordinateLebesgue p.region ≠ ∞ := by
  rw [area_normalization]
  exact p.isCompact_region.measure_ne_top

theorem kernel_measure_ne_top (p : Chain) :
    TriangleArea.coordinateLebesgue (visibilityKernel p.region) ≠ ∞ :=
  ne_top_of_le_ne_top (region_measure_ne_top p)
    (measure_mono (visibilityKernel_subset p.region))

theorem regionArea_nonneg (p : Chain) : 0 ≤ regionArea p := ENNReal.toReal_nonneg

theorem kernelArea_nonneg (p : Chain) : 0 ≤ kernelArea p := ENNReal.toReal_nonneg

theorem regionArea_pos (p : FiniteSimplePolygon) : 0 < regionArea p.val :=
  ENNReal.toReal_pos p.property.ne' (region_measure_ne_top p.val)

theorem perimeter_nonneg (s : Set Plane) : 0 ≤ perimeter s := ENNReal.toReal_nonneg

theorem perimeter_boundary_eq (p : Chain) : perimeter p.boundary = p.euclideanPerimeter :=
  p.euclideanBoundaryLength_eq_euclideanPerimeter

theorem euclideanH1_boundary_ne_top (p : Chain) : euclideanH1 p.boundary ≠ ∞ :=
  p.hausdorffMeasure_euclideanBoundary_ne_top

/-- Even without positive kernel, the actual region frontier has finite
Euclidean H¹ because it is contained in the finite chain boundary. -/
theorem euclideanH1_frontier_region_ne_top (p : Chain) :
    euclideanH1 (frontier p.region) ≠ ∞ :=
  ne_top_of_le_ne_top (euclideanH1_boundary_ne_top p)
    (measure_mono (Set.image_mono p.frontier_region_subset_boundary))

theorem perimeter_boundary_pos (p : Chain) : 0 < perimeter p.boundary := by
  rw [perimeter_boundary_eq]
  exact p.euclideanPerimeter_pos

theorem chainPhi_nonneg (p : Chain) : 0 ≤ chainPhi p :=
  mul_nonneg (div_nonneg (kernelArea_nonneg p) (regionArea_nonneg p))
    (div_nonneg (perimeter_nonneg _) (perimeter_nonneg _))

theorem Phi_nonneg (p : FiniteSimplePolygon) : 0 ≤ Phi p := chainPhi_nonneg p.val

theorem chainPhi_eq_zero_of_kernelArea_eq_zero (p : Chain) (hz : kernelArea p = 0) :
    chainPhi p = 0 := by simp [chainPhi, hz]

theorem chainPhi_eq_zero_of_kernel_measure_zero (p : Chain)
    (hz : TriangleArea.coordinateLebesgue (visibilityKernel p.region) = 0) :
    chainPhi p = 0 := by simp [chainPhi, kernelArea, hz]

theorem Phi_eq_zero_of_kernel_measure_zero (p : FiniteSimplePolygon)
    (hz : TriangleArea.coordinateLebesgue (visibilityKernel p.val.region) = 0) :
    Phi p = 0 := chainPhi_eq_zero_of_kernel_measure_zero p.val hz

/-- Positive genuine kernel area recovers the actual frontier; this is proved,
not assumed in the optimization carrier. -/
theorem frontier_region_eq_boundary_of_kernel_measure_pos (p : Chain)
    (hpos : 0 < TriangleArea.coordinateLebesgue (visibilityKernel p.region)) :
    frontier p.region = p.boundary := by
  obtain ⟨c, r, hr, hb⟩ := PositiveKernel.exists_ball_subset_visibilityKernel_region p hpos
  exact p.frontier_region_eq_boundary_of_kernel_ball hr hb

/-- The stored-boundary objective agrees with the region-frontier objective
for every chain. In the zero-kernel case both sides vanish. -/
theorem chainPhi_eq_frontier_ratio (p : Chain) :
    chainPhi p = kernelArea p / regionArea p *
      (perimeter (frontier p.region) / perimeter (frontier (convexHull ℝ p.region))) := by
  by_cases hz : TriangleArea.coordinateLebesgue (visibilityKernel p.region) = 0
  · simp [chainPhi, kernelArea, hz]
  · rw [frontier_region_eq_boundary_of_kernel_measure_pos p (pos_iff_ne_zero.mpr hz)]
    rfl

/-- Any proved hull-boundary presentation supplies the same denominator. -/
theorem hullPerimeter_eq_of_boundary_presentation (p q : Chain)
    (hq : q.boundary = frontier (convexHull ℝ p.region)) :
    hullPerimeter p = q.euclideanPerimeter := by
  rw [hullPerimeter, ← hq, perimeter_boundary_eq]

theorem hullPerimeter_pos_of_boundary_presentation (p q : Chain)
    (hq : q.boundary = frontier (convexHull ℝ p.region)) : 0 < hullPerimeter p := by
  rw [hullPerimeter_eq_of_boundary_presentation p q hq]
  exact q.euclideanPerimeter_pos

theorem chainPhi_eq_perimeter_ratio_of_boundary_presentation (p q : Chain)
    (hq : q.boundary = frontier (convexHull ℝ p.region)) :
    chainPhi p = kernelArea p / regionArea p * (p.euclideanPerimeter / q.euclideanPerimeter) := by
  rw [chainPhi, perimeter_boundary_eq, hullPerimeter_eq_of_boundary_presentation p q hq]

/-- The objective depends only on the geometric boundary, rather than its
cyclic index, orientation, or permitted collinear subdivision. -/
theorem chainPhi_eq_of_boundary_eq (p q : Chain) (h : p.boundary = q.boundary) :
    chainPhi p = chainPhi q := by
  have hr : p.region = q.region := boundedComplementFill_congr h
  simp only [chainPhi, kernelArea, regionArea, hullPerimeter, hr, h]

theorem alphaValues_membership (x : ℝ) :
    x ∈ alphaValues ↔ ∃ p : FiniteSimplePolygon, Phi p = x := Iff.rfl

theorem alphaStar_definition : alphaStar = sSup (Set.range Phi) := rfl

#print axioms euclideanH1
#print axioms Phi
#print axioms alphaStar
#print axioms area_normalization
#print axioms region_measure_ne_top
#print axioms kernel_measure_ne_top
#print axioms regionArea_pos
#print axioms perimeter_boundary_eq
#print axioms euclideanH1_boundary_ne_top
#print axioms euclideanH1_frontier_region_ne_top
#print axioms perimeter_boundary_pos
#print axioms Phi_nonneg
#print axioms Phi_eq_zero_of_kernel_measure_zero
#print axioms frontier_region_eq_boundary_of_kernel_measure_pos
#print axioms chainPhi_eq_frontier_ratio
#print axioms hullPerimeter_eq_of_boundary_presentation
#print axioms hullPerimeter_pos_of_boundary_presentation
#print axioms chainPhi_eq_perimeter_ratio_of_boundary_presentation
#print axioms chainPhi_eq_of_boundary_eq
#print axioms alphaValues_membership
#print axioms alphaStar_definition

end OriginalAlpha
