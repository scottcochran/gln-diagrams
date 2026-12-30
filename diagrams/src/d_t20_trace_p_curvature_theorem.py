"""T20 — One proof traced: `p_curvature_theorem` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T20"
THEOREM = "p_curvature_theorem"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 218462, "library": 145025, "project": 73437, "references": 12585996}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (12, 1), "proof": (24, 2)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (12, 9)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.p_curvature_theorem", "PCurvatureTheory.grothendieck"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("PCurvatureTheory.grothendieck", 148155), ("PCurvatureTheory.Units.grothendieck", 135256),
 ("PCurvatureTheory.Hull.theoremK", 86033), ("PCurvatureTheory.Hull.wordsOne", 23102),
 ("PCurvatureTheory.Hull.Infinity.Graded.near", 23019),
 ("PCurvatureTheory.Hull.Infinity.Graded.of_descends", 22429),
 ("PCurvatureTheory.Hull.Infinity.Graded.deep", 22391),
 ("PCurvatureTheory.Hull.Infinity.exists_typical", 22338), ("QuaternionForms.Disc.exists_obeys", 3516),
 ("QuaternionForms.Position.exists_calculus", 2581), ("QuaternionForms.Walls.IsMeasureOn.map", 301)]
# the largest gates whose nearest gate is the theorem
GATES = [("PCurvatureTheory.grothendieck", 148155), ("GrothendieckKatz.grothendieck", 5721),
 ("GrothendieckKatz.isFrame_of_basis", 998), ("GrothendieckKatz.coordinateForm_of_line", 801),
 ("SheafOfModules.unit", 296), ("AlgebraicGeometry.Scheme.Modules.pullback._proof_1", 275),
 ("Module.Flat.rTensor_preserves_injective_linearMap", 274),
 ("CategoryTheory.Functor.op_comp_isSheaf_of_types", 263)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 37, "widest": 10, "widest_count": 22741, "tree_depth": 27, "no_gate": 31412}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (5, 15, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"GaussianModel": 59903, "PCurvature": 12544, "Results": 1, "several": 1, "unplaced": 988}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
