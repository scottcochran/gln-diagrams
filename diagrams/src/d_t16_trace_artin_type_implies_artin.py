"""T16 — One proof traced: `artin_type_implies_artin` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T16"
THEOREM = "artin_type_implies_artin"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1791703, "library": 237470, "project": 1554233, "references": 183850062}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (10, 3), "proof": (37, 30)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (5, 3)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.artin_type_implies_artin", "MainClauses.ArithmeticGeometry.artin_correspondence_holds",
 "Collection.Top.langlandsGroup", "Collection.Top.transfers", "ReciprocityAllWeights.transfers",
 "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636826), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386396),
 ("ArtinSoluble.L.middleAt", 46406), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636826), ("MainClauses.ArithmeticGeometry.DescentOverNumberFields.result", 90925),
 ("RankTwoForms.geometry", 79218), ("FormsAsCovers.Summit.Main.pieces", 31820),
 ("RamanujanBound.Main.ramanujan", 21068), ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942), ("FormsAsCovers.Summit.Main.far", 10267)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 60, "widest": 14, "widest_count": 132986, "tree_depth": 35, "no_gate": 300192}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (10, 22, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 65746,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81059,
 "ForMathlib": 8468,
 "Functoriality": 276412,
 "GaussianModel": 487375,
 "Motives": 1195,
 "PadicHodgeTheory": 4032,
 "Reciprocity": 214764,
 "Results": 6795,
 "several": 143,
 "unplaced": 22480}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
