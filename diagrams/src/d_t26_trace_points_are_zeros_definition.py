"""T26 — One proof traced: `points_are_zeros_definition` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T26"
THEOREM = "points_are_zeros_definition"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 166683, "library": 110757, "project": 55926, "references": 9585396}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (4, 1), "proof": (6, 4)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (2, 2)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.points_are_zeros_definition", "GaussianFoundations.Points.main"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("GaussianFoundations.Points.main", 125981), ("GaussianFoundations.Points.zerosArePoints", 19868),
 ("GaussianFoundations.Points.Construction.zerosAreIsotropic", 18595),
 ("GaussianFoundations.Points.Construction.theorem12_4", 18593),
 ("GaussianFoundations.Points.Construction.hasSource_of_scene", 3814),
 ("GaussianFoundations.Points.Construction.hasSource_of_link", 1940),
 ("GaussianFoundations.Points.Construction.Flat.Stages.Triple.identities", 1616),
 ("GaussianFoundations.Points.Construction.Poincare.Pair.Bell.identities", 458),
 ("GaussianFoundations.Points.Construction.Poincare.Pair.exists_isDensity", 237),
 ("GaussianFoundations.Points.Construction.Poincare.exists_density", 230),
 ("GaussianFoundations.Points.Construction.Poincare.exists_bounded_density", 229)]
# the largest gates whose nearest gate is the theorem
GATES = [("GaussianFoundations.Points.main", 125981), ("Algebra.WeaklyEtale.instOfEtale", 796),
 ("IsRegularLocalRing.instOfIsLocalRingOfIsDomainOfIsPrincipalIdealRing", 404),
 ("GaussianFoundations.Points.instAddCommGroupM", 352),
 ("Module.Flat.rTensor_preserves_injective_linearMap", 285),
 ("GaussianFoundations.Points.IsForm.nullstellensatz", 205), ("Algebra.IsFiniteSplit.instEtale", 137),
 ("Polynomial.normalizedGcdMonoid", 129)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 32, "widest": 9, "widest_count": 20262, "tree_depth": 26, "no_gate": 21245}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (6, 13, 76)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"GaussianModel": 55361, "Results": 3, "several": 3, "unplaced": 559}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
