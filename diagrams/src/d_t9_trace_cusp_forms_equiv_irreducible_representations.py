"""T9 — One proof traced: `cusp_forms_equiv_irreducible_representations` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T9"
THEOREM = "cusp_forms_equiv_irreducible_representations"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1781017, "library": 237303, "project": 1543714, "references": 183066665}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (38, 21), "proof": (89, 69)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (25, 5)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.cusp_forms_equiv_irreducible_representations", "Collection.Top.transfers",
 "ReciprocityAllWeights.transfers", "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636807), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386445),
 ("ArtinSoluble.L.middleAt", 46408), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636807), ("RankTwoForms.geometry", 79218),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("RamanujanBound.Main.ramanujan", 21083),
 ("FormsAsCovers.Summit.Main.exists_choices_le", 12881), ("SectionsAndComplements.Close.Gr.uniqueness", 11009),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942), ("FormsAsCovers.Summit.Main.far", 10267)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 60, "widest": 12, "widest_count": 146314, "tree_depth": 35, "no_gate": 317547}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (9, 20, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 388,
 "AlgebraicGeometry": 55297,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81203,
 "ForMathlib": 8469,
 "Functoriality": 276434,
 "GaussianModel": 487379,
 "Motives": 1195,
 "PadicHodgeTheory": 4027,
 "Reciprocity": 214534,
 "Results": 6825,
 "several": 124,
 "unplaced": 22462}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
