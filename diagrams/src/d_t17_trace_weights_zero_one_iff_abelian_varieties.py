"""T17 — One proof traced: `weights_zero_one_iff_abelian_varieties` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T17"
THEOREM = "weights_zero_one_iff_abelian_varieties"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1873972, "library": 238747, "project": 1635225, "references": 191857307}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (15, 15), "proof": (33, 22)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (8, 4)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.weights_zero_one_iff_abelian_varieties", "MainClauses.ArithmeticGeometry.AbelianModularity.result",
 "Collection.Top.abelianVarieties", "Collection.Top.transfers", "ReciprocityAllWeights.transfers",
 "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636311), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386212),
 ("ArtinSoluble.L.middleAt", 46395), ("ArtinSoluble.L.Multivectors.exists_local", 9642),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9384),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636311),
 ("AbelianMotives.ClassicalResults₂.MainTheorems₄.abelian_main_theorem_ell_two", 89749),
 ("RankTwoForms.geometry", 79190), ("FormsAsCovers.Summit.Main.pieces", 31806),
 ("RamanujanBound.Main.ramanujan", 21031),
 ("GeneralLinearForms.MainStatements₂.theorem_and_complements_of_transfers", 14743),
 ("FormsAsCovers.Summit.Main.exists_choices_le", 12843),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10936)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 51, "widest": 14, "widest_count": 142681, "tree_depth": 35, "no_gate": 320620}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (9, 21, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 65438,
 "AbelianVarieties": 1437,
 "AlgebraicGeometry": 55308,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81044,
 "ForMathlib": 8495,
 "Functoriality": 276407,
 "GaussianModel": 487464,
 "Motives": 24862,
 "PadicHodgeTheory": 4027,
 "Reciprocity": 214516,
 "Results": 6534,
 "ZilberPink": 1344,
 "several": 168,
 "unplaced": 22839}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
