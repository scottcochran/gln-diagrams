"""T3 — One proof traced: `words` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T3"
THEOREM = "words"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1794039, "library": 237427, "project": 1556612, "references": 184136244}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (25, 3), "proof": (56, 6)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (13, 7)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.words", "MainClauses.ArithmeticGeometry.cusp_form_definitions_comparison_holds",
 "Collection.Top.transfers", "ReciprocityAllWeights.transfers", "ReciprocityAllWeights.exact",
 "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636175), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386392),
 ("ArtinSoluble.L.middleAt", 46404), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636175), ("RankTwoForms.geometry", 79202),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("MainClauses.ArithmeticGeometry.Field.inputs", 21906),
 ("RamanujanBound.Main.ramanujan", 21083), ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("MainClauses.ArithmeticGeometry.existence", 11153),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 59, "widest": 13, "widest_count": 147079, "tree_depth": 35, "no_gate": 317258}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (8, 20, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 65742,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81042,
 "ForMathlib": 8468,
 "Functoriality": 278781,
 "GaussianModel": 487377,
 "Motives": 1195,
 "PadicHodgeTheory": 4117,
 "Reciprocity": 215917,
 "Results": 5538,
 "several": 143,
 "unplaced": 22528}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
