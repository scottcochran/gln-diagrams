"""T6 — One proof traced: `base_change_induction_strong_artin` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T6"
THEOREM = "base_change_induction_strong_artin"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1792136, "library": 237498, "project": 1554638, "references": 183875024}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (13, 3), "proof": (37, 9)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (6, 6)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.base_change_induction_strong_artin", "MainClauses.ArithmeticGeometry.transfers_holds",
 "Collection.Top.langlandsGroup", "Collection.Top.transfers", "ReciprocityAllWeights.transfers",
 "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636813), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386356),
 ("ArtinSoluble.L.middleAt", 46405), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636813), ("RankTwoForms.geometry", 79218),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("RamanujanBound.Main.ramanujan", 21083),
 ("MainClauses.ArithmeticGeometry.DescentOverNumberFields.result", 13165),
 ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("GeneralLinearForms.MainStatements₂.theorem_and_complements_of_transfers", 12584),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 59, "widest": 14, "widest_count": 135212, "tree_depth": 35, "no_gate": 317662}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (10, 22, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 65746,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81059,
 "ForMathlib": 8468,
 "Functoriality": 276414,
 "GaussianModel": 487375,
 "Motives": 1195,
 "PadicHodgeTheory": 4029,
 "Reciprocity": 214493,
 "Results": 7472,
 "several": 143,
 "unplaced": 22480}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
