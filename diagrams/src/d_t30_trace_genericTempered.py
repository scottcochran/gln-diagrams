"""T30 — One proof traced: `genericTempered` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T30"
THEOREM = "genericTempered"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 200818, "library": 140318, "project": 60500, "references": 11314375}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (1, 0), "proof": (1, 0)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (1, 1)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.genericTempered", "ArthurParameters.generic_tempered_of_iwahori_fixed"]
# the chain of gates, each with how many declarations it gates
CHAIN = [('ArthurParameters.generic_tempered_of_iwahori_fixed', 157715), ('ArthurParameters.Cut.goodAveraging', 35480),
 ('ArthurParameters.Tower.nearFibres', 19575), ("ArthurParameters.Tower.nearFibres'", 19549),
 ('ArthurParameters.Tower.nearFibres_of', 16161), ('ArthurParameters.Tower.exists_near', 16159),
 ("ArthurParameters.Tower.matches'", 4224), ('ArthurParameters.Tower.Match.exists_parts', 2248),
 ('ArthurParameters.Tower.Match.exists_links', 1766),
 ('ArthurParameters.Tower.Match.Uniform.exists_linked', 1592),
 ('ArthurParameters.Tower.Match.Uniform.exists_cube', 1492),
 ('ArthurParameters.Tower.Match.Uniform.exists_line', 1471),
 ('ArthurParameters.Tower.Match.Uniform.exists_step', 1433),
 ('ArthurParameters.Tower.Match.Uniform.exists_matching', 1414),
 ('ArthurParameters.Tower.Match.Uniform.pigeonhole', 1400), ('RamanujanBound.Pigeon.related', 1311),
 ('RamanujanBound.Pigeon.related_equal', 1258), ('RamanujanBound.Pigeon.means_of_perms', 1251),
 ('RamanujanBound.Pigeon.theorem_5_1', 1229), ('RamanujanBound.Pigeon.hallData', 835),
 ('RamanujanBound.Pigeon.hallData_of_flag', 811), ('RamanujanBound.Pigeon.exists_stack', 583),
 ('GaussianFoundations.Galois.SubField.HasPackings.exists_isUniform', 516),
 ('GaussianFoundations.Galois.SubField.HasPackings.exists_label', 515)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArthurParameters.generic_tempered_of_iwahori_fixed", 157715), ("Cardinal.exists_infinite_fiber", 190),
 ("NumberField.InfinitePlace.Completion.instNormedField", 101), ("Lean.Data.AC.Context.eq_of_norm", 91),
 ("Matrix.instIsStablyFiniteRingOfCommSemiring", 84), ("UniformSpace.pseudoMetricSpace", 78),
 ("LinearMap.exists_monic_and_natDegree_eq_and_coeff_mem_pow_and_aeval_eq_zero", 67), ("Nat.card_zpowers", 65)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 44, "widest": 9, "widest_count": 18633, "tree_depth": 38, "no_gate": 24901}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (5, 14, 76)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"GaussianModel": 59478, "Results": 1, "unplaced": 1021}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
