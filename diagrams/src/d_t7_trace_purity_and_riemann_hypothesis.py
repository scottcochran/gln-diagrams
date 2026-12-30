"""T7 — One proof traced: `purity_and_riemann_hypothesis` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T7"
THEOREM = "purity_and_riemann_hypothesis"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1778592, "library": 237221, "project": 1541371, "references": 182760209}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (12, 15), "proof": (28, 18)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (6, 4)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.purity_and_riemann_hypothesis",
 "MainClauses.ArithmeticGeometry.galois_rep_definitions_comparison_holds", "Collection.Top.transfers",
 "ReciprocityAllWeights.transfers", "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636938), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386411),
 ("ArtinSoluble.L.middleAt", 46407), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636938), ("RankTwoForms.geometry", 79218),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("MainClauses.ArithmeticGeometry.Field.inputs", 21903),
 ("RamanujanBound.Main.ramanujan", 21083), ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942), ("FormsAsCovers.Summit.Main.far", 10267)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 61, "widest": 13, "widest_count": 147679, "tree_depth": 35, "no_gate": 316296}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (8, 20, 76)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 55297,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81042,
 "ForMathlib": 8468,
 "Functoriality": 276407,
 "GaussianModel": 487380,
 "Motives": 1195,
 "PadicHodgeTheory": 4027,
 "Reciprocity": 214500,
 "Results": 4708,
 "several": 124,
 "unplaced": 22459}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
