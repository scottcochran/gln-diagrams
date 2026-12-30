"""T29 — One proof traced: `arthurForm` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T29"
THEOREM = "arthurForm"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 201001, "library": 140981, "project": 60020, "references": 11237330}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (6, 37), "proof": (16, 46)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (4, 1)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.arthurForm", "ArthurParameters.ramanujan_conjecture_arthur_form"]
# the chain of gates, each with how many declarations it gates
CHAIN = [('ArthurParameters.ramanujan_conjecture_arthur_form', 123769), ('ArthurParameters.Cut.goodAveraging', 35653),
 ('ArthurParameters.Tower.nearFibres', 19682), ("ArthurParameters.Tower.nearFibres'", 19656),
 ('ArthurParameters.Tower.nearFibres_of', 16259), ('ArthurParameters.Tower.exists_near', 16257),
 ("ArthurParameters.Tower.matches'", 4319), ('ArthurParameters.Tower.Match.exists_parts', 2343),
 ('ArthurParameters.Tower.Match.exists_links', 1861),
 ('ArthurParameters.Tower.Match.Uniform.exists_linked', 1687),
 ('ArthurParameters.Tower.Match.Uniform.exists_cube', 1587),
 ('ArthurParameters.Tower.Match.Uniform.exists_line', 1566),
 ('ArthurParameters.Tower.Match.Uniform.exists_step', 1528),
 ('ArthurParameters.Tower.Match.Uniform.exists_matching', 1509),
 ('ArthurParameters.Tower.Match.Uniform.pigeonhole', 1495), ('RamanujanBound.Pigeon.related', 1406),
 ('RamanujanBound.Pigeon.related_equal', 1352), ('RamanujanBound.Pigeon.means_of_perms', 1345),
 ('RamanujanBound.Pigeon.theorem_5_1', 1323), ('RamanujanBound.Pigeon.hallData', 929),
 ('RamanujanBound.Pigeon.hallData_of_flag', 905), ('RamanujanBound.Pigeon.exists_stack', 583),
 ('GaussianFoundations.Galois.SubField.HasPackings.exists_isUniform', 516),
 ('GaussianFoundations.Galois.SubField.HasPackings.exists_label', 515)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArthurParameters.ramanujan_conjecture_arthur_form", 123769),
 ("SectionsAndComplements.Close.SplitReductiveGroups.result", 347),
 ("ArthurParameters.Cartan.Root.pairing_cases", 312),
 ("RCLike.uniqueNonUnitalContinuousFunctionalCalculus", 242), ("ApproximatesLinearOn.norm_fderiv_sub_le", 232),
 ("Complex.integral_boundary_rect_eq_zero_of_differentiable_on_off_countable", 230),
 ("intervalIntegral.sub_le_integral_of_hasDeriv_right_of_le", 205),
 ("ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints", 196)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 39, "widest": 9, "widest_count": 21242, "tree_depth": 36, "no_gate": 39005}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (4, 13, 77)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"GaussianModel": 58823, "Results": 267, "unplaced": 930}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
