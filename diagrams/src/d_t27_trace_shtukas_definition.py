"""T27 — One proof traced: `shtukas_definition` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T27"
THEOREM = "shtukas_definition"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 226619, "library": 128253, "project": 98366, "references": 14239066}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (35, 23), "proof": (40, 25)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (8, 1)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.shtukas_definition", "AbelianMotives.shtukas"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("AbelianMotives.shtukas", 147430), ("AbelianMotives.base_exists", 55429),
 ("AbelianMotives.BaseExistence₄.exists_zoned_saturated_hasCurve_spread", 18674),
 ("AbelianMotives.BaseExistence₄.spread_of_periods", 18322),
 ("AbelianMotives.BaseExistence₄.ord_eq_base", 18319), ("FormsAsCovers.Graph.Base.isSteady_prime", 18266),
 ("FormsAsCovers.Graph.Base.exists_zeros_prime", 18231), ("FormsAsCovers.Graph.Base.exists_imitation", 17334),
 ("FormsAsCovers.Graph.Base.frequently_nearAt", 17207), ("Grand.Sht.exists_units", 5971),
 ("Grand.hasFarUnits", 5963), ("Grand.Stage.exists_lens", 3959), ("Grand.Stage.exists_first", 3197),
 ("Grand.FarHeight.hasCross", 1741), ("Grand.Twisted.hasLang", 831), ("Grand.Twisted.hasLang_of", 830),
 ("Grand.Twisted.Setting.isCross", 220)]
# the largest gates whose nearest gate is the theorem
GATES = [("AbelianMotives.shtukas", 147430), ("GaussianFoundations.Places.instPlaces", 1301),
 ("Module.Flat.rTensor_preserves_injective_linearMap", 276), ("GaussianFoundations.Boxes.instGraphBoxes", 252),
 ("GaussianFoundations.Fibres.inst", 213), ("GaussianFoundations.World.sheaves", 211),
 ("IsRegularLocalRing.instOfIsLocalRingOfIsDomainOfIsPrincipalIdealRing", 207),
 ("GaussianFoundations.Rules.Compose.instComposes", 196)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 37, "widest": 8, "widest_count": 20348, "tree_depth": 29, "no_gate": 41619}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (4, 14, 76)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"GaussianModel": 88005, "Motives": 9209, "Results": 1, "several": 1, "unplaced": 1150}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
