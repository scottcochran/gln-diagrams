"""T19 — One proof traced: `section_conjecture_theorem` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T19"
THEOREM = "section_conjecture_theorem"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 2244514, "library": 244396, "project": 2000118, "references": 233993551}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (63, 36), "proof": (120, 38)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (57, 20)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.section_conjecture_theorem", "MainClauses.AnabelianReciprocity.Tower.deRhamCriterion",
 "MainClauses.ArithmeticGeometry.Field.abelianVarieties",
 "MainClauses.ArithmeticGeometry.AbelianModularity.result", "Collection.Top.abelianVarieties",
 "Collection.Top.transfers", "ReciprocityAllWeights.transfers", "ReciprocityAllWeights.exact",
 "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 633894), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 385348),
 ("ArtinSoluble.L.middleAt", 46236), ("ArtinSoluble.L.Multivectors.exists_local", 9628),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9370),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 633894), ("RankTwoForms.geometry", 79109),
 ("FormsAsCovers.Summit.Main.pieces", 31796), ("MainClauses.AnabelianReciprocity.ProP.Dyadic.inputs", 30133),
 ("ThetaHeightTheory.gaussAll", 27574), ("ProPGrothendieck.MarkedExtensions₂.L.weightsOnCurve_holds", 26456),
 ("AbelianMotives.ClassicalResults₂.MainTheorems₄.abelian_main_theorem_ell_two", 21725),
 ("RamanujanBound.Main.ramanujan", 20994)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 50, "widest": 15, "widest_count": 156575, "tree_depth": 32, "no_gate": 395990}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (8, 22, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 69954,
 "AbelianVarieties": 37302,
 "AlgebraicGeometry": 55359,
 "AnabelianGeometry": 312251,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81066,
 "ForMathlib": 8533,
 "Functoriality": 276413,
 "GaussianModel": 487464,
 "Motives": 24719,
 "PadicHodgeTheory": 4029,
 "Reciprocity": 214528,
 "Results": 8785,
 "ZilberPink": 10157,
 "several": 189,
 "unplaced": 24027}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
