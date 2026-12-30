"""T25 — One proof traced: `eigenvalueOneQuarter` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T25"
THEOREM = "eigenvalueOneQuarter"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1797407, "library": 237553, "project": 1559854, "references": 184516528}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (18, 3), "proof": (20, 4)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (2, 2)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.eigenvalueOneQuarter", "Results.eigenvalue_one_quarter_implies_artin",
 "MainClauses.ArithmeticGeometry.newforms", "Collection.Top.transfers", "ReciprocityAllWeights.transfers",
 "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636143), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386369),
 ("ArtinSoluble.L.middleAt", 46405), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636143), ("RankTwoForms.geometry", 79217),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("RamanujanBound.Main.ramanujan", 21068),
 ("MainClauses.ArithmeticGeometry.DescentOverNumberFields.result", 20191),
 ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("GeneralLinearForms.MainStatements₂.theorem_and_complements_of_transfers", 11690),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 61, "widest": 14, "widest_count": 145881, "tree_depth": 35, "no_gate": 319001}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (9, 21, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 65746,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81140,
 "ForMathlib": 8468,
 "Functoriality": 278872,
 "GaussianModel": 487378,
 "Motives": 1195,
 "PadicHodgeTheory": 4032,
 "Reciprocity": 214840,
 "Results": 9758,
 "several": 143,
 "unplaced": 22518}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
