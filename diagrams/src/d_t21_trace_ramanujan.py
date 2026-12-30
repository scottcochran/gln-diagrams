"""T21 — One proof traced: `ramanujan` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T21"
THEOREM = "ramanujan"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1796314, "library": 237502, "project": 1558812, "references": 184385609}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (12, 20), "proof": (1, 0)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (1, 1)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.ramanujan", "Results.ramanujan_selberg"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("Results.ramanujan_selberg", 1749020), ("ArtinAllFields.EF.heads", 636193),
 ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386382), ("ArtinSoluble.L.middleAt", 46405),
 ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("Results.ramanujan_selberg", 1749020), ("Lean.Data.AC.Context.eq_of_norm", 91),
 ("Matrix.instIsStablyFiniteRingOfCommSemiring", 60),
 ("LinearMap.exists_monic_and_natDegree_eq_and_coeff_mem_pow_and_aeval_eq_zero", 58),
 ("Lean.Omega.tidy_sat", 52), ("NumberField.InfinitePlace.Completion.instNormedField", 51),
 ("panicWithPosWithDecl", 50), ("OrderTopology.t5Space", 50)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 60, "widest": 15, "widest_count": 140594, "tree_depth": 38, "no_gate": 30081}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (11, 23, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 65746,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81092,
 "ForMathlib": 8468,
 "Functoriality": 278872,
 "GaussianModel": 487378,
 "Motives": 1195,
 "PadicHodgeTheory": 4029,
 "Reciprocity": 214492,
 "Results": 9116,
 "several": 143,
 "unplaced": 22517}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
