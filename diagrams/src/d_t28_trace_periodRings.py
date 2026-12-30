"""T28 — One proof traced: `periodRings` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T28"
THEOREM = "periodRings"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 68723, "library": 62787, "project": 5936, "references": 2954647}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (2, 1), "proof": (4, 1)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (2, 2)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.periodRings", "MainClauses.ArithmeticGeometry.Ring.functors",
 "MainClauses.ArithmeticGeometry.Ring.monodromy"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("MainClauses.ArithmeticGeometry.Ring.monodromy", 7203),
 ("MainClauses.ArithmeticGeometry.Ring.Monodromy.nonempty_frame", 3620),
 ("MainClauses.ArithmeticGeometry.Ring.Monodromy.exists_fixes", 3403),
 ("ReciprocityAllWeights.EtaleCohomologyOfVarieties.DeRhamComparison.BergerDeRhamPotSemistable.exists_isPeriods",
  3323),
 ("FontaineMazurTheory.Local.Periods.Range.exists_semistable", 2430), ("PeriodRingTheory.plus_split", 1050),
 ("PeriodRingTheory.exists_split", 1045), ("PeriodRingTheory.exists_approx", 856),
 ("PeriodRingTheory.exists_eigen_lim", 663), ("PeriodRingTheory.exists_eigen", 660),
 ("PeriodRingTheory.exists_eigenbasis", 495), ("PiLp.pseudoEmetricAux", 232),
 ("PiLp.pseudoEmetricAux._proof_2", 222), ("ENNReal.Lp_add_le", 219), ("NNReal.Lp_add_le", 204)]
# the largest gates whose nearest gate is the theorem
GATES = [('MainClauses.ArithmeticGeometry.Ring.monodromy', 7203),
 ('MainClauses.ArithmeticGeometry.Ring.functors', 1848), ('MainClauses.ArithmeticGeometry.Ring.base', 1054),
 ('IsRegularLocalRing.instOfIsLocalRingOfIsDomainOfIsPrincipalIdealRing', 555), ('PadicHodge.trans', 425),
 ('FiniteDimensional.proper', 407), ('Cardinal.exists_infinite_fiber', 370),
 ("Module.Flat.iff_rTensor_injective'", 319)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 36, "widest": 7, "widest_count": 8134, "tree_depth": 30, "no_gate": 24795}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (4, 11, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"ForMathlib": 8,
 "Functoriality": 1868,
 "PadicHodgeTheory": 1783,
 "Reciprocity": 532,
 "Results": 871,
 "unplaced": 874}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
