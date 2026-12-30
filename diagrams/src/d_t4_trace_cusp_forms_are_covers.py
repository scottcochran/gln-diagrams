"""T4 — One proof traced: `cusp_forms_are_covers` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T4"
THEOREM = "cusp_forms_are_covers"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1769771, "library": 236812, "project": 1532959, "references": 181846020}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (4, 8), "proof": (34, 51)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (5, 2)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.cusp_forms_are_covers", "Collection.Top.transfers", "ReciprocityAllWeights.transfers",
 "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 637697), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386874),
 ("ArtinSoluble.L.middleAt", 46421), ("ArtinSoluble.L.Multivectors.exists_local", 9651),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9393),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 637697), ("RankTwoForms.geometry", 79244),
 ("MainClauses.ArithmeticGeometry.CoverRepresentations.CoverEveryPlace.result", 70730),
 ("FormsAsCovers.Summit.Main.pieces", 31825), ("RamanujanBound.Main.ramanujan", 21084),
 ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10952), ("FormsAsCovers.Summit.Main.far", 10267)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 62, "widest": 13, "widest_count": 153027, "tree_depth": 36, "no_gate": 297692}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (9, 20, 76)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbelianVarieties": 44,
 "AlgebraicGeometry": 55297,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81088,
 "ForMathlib": 6269,
 "Functoriality": 276303,
 "GaussianModel": 484521,
 "Motives": 1195,
 "PadicHodgeTheory": 4027,
 "Reciprocity": 214119,
 "Results": 2247,
 "several": 124,
 "unplaced": 22383}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
