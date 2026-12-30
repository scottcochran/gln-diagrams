"""T50 — A statement interpreted: `Points.main`, each declaration beside a reading.

The gate is stated in 60 declarations, which T41 quotes. Here each is set beside what it says in ordinary
mathematical words. The setting is one the repository builds for itself, so many readings say the form of a
line and name what they cannot place. The readings (`READING`) and the cards (`SUMMARY`) are this poster's own;
the build checks only that each reading is still tied to the text it reads (`interpreting.py`)."""
import types

import interpreting

ID, SLUG = "T50", "meant-points"
GATE = "GaussianFoundations.Points.main"

# What the files say: the declarations quoted, their lines, those read on another poster, the readings; and
# for the gate and each declaration read here its file, line, lines and sha256[:12]. A change means: re-read.
COUNTS = (60, 309, 0, 127)
READ_IN = {}
STATEMENTS = {'GaussianFoundations.Points.main': ('GaussianModel/RationalPoints/Main.lean', 10, 1, 'd2216eac0bf1'),
 'GaussianFoundations.Points.HardExampleExists': ('GaussianModel/RationalPoints/Statement/Examples.lean',
                                                  10,
                                                  1,
                                                  '660587d28fd2'),
 'GaussianFoundations.Points.IsExample': ('GaussianModel/RationalPoints/Statement/Examples.lean',
                                          5,
                                          2,
                                          '3ee4f2248bb9'),
 'GaussianFoundations.Integers.Theta.field': ('GaussianModel/Foundations/Statement/Codes.lean',
                                              42,
                                              1,
                                              '6653e61aaa76'),
 'GaussianFoundations.Integers.fieldOf': ('GaussianModel/Foundations/Statement/Codes.lean',
                                          13,
                                          1,
                                          'fb7edf1f8c91'),
 'GaussianFoundations.Galois.SubField.instCompleteLattice': ('GaussianModel/Foundations/Galois/Field.lean',
                                                             75,
                                                             9,
                                                             'bc628c52ab1b'),
 'GaussianFoundations.Class.instCompleteLattice': ('GaussianModel/Foundations/Classes/GeneratedClasses.lean',
                                                   20,
                                                   9,
                                                   '51f71c861290'),
 'GaussianFoundations.Mat': ('GaussianModel/Foundations/LinearAlgebra/Basic.lean', 7, 2, 'e78c3534f8b0'),
 'GaussianFoundations.Site': ('GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean',
                              8,
                              1,
                              '9e271133f0a7'),
 'GaussianFoundations.Integers.constants': ('GaussianModel/Foundations/Statement/Codes.lean',
                                            11,
                                            1,
                                            'e4322cb1d485'),
 'GaussianFoundations.Class.Closed': ('GaussianModel/Foundations/LinearAlgebra/Homomorphisms.lean',
                                      42,
                                      1,
                                      '92daf7b46439'),
 'GaussianFoundations.Ranked.rank_bot': ('GaussianModel/Foundations/LinearAlgebra/Rank.lean',
                                         18,
                                         1,
                                         '28f20e1061c3'),
 'GaussianFoundations.RankLattice': ('GaussianModel/Foundations/LinearAlgebra/Lattice.lean',
                                     6,
                                     5,
                                     'e84f2866219e'),
 'GaussianFoundations.RankLattice.metric': ('GaussianModel/Foundations/LinearAlgebra/Lattice.lean',
                                            63,
                                            7,
                                            '3f674bdc1cfd'),
 'GaussianFoundations.exc': ('GaussianModel/Foundations/LinearAlgebra/Lattice.lean', 23, 1, '3d7fb7468eba'),
 'GaussianFoundations.Emb': ('GaussianModel/Foundations/LinearAlgebra/Homomorphisms.lean',
                             159,
                             2,
                             '32cbfc90af57'),
 'GaussianFoundations.Hom': ('GaussianModel/Foundations/LinearAlgebra/Homomorphisms.lean',
                             108,
                             3,
                             '0141a4d1db5b'),
 'GaussianFoundations.Lax': ('GaussianModel/Foundations/LinearAlgebra/Homomorphisms.lean',
                             52,
                             5,
                             '754fa7f6c07b'),
 'GaussianFoundations.Neutral': ('GaussianModel/Foundations/Slopes/Height.lean', 161, 6, '02e3a42f466a'),
 'GaussianFoundations.Lin.Sub.comap': ('GaussianModel/Foundations/LinearAlgebra/Basic.lean',
                                       106,
                                       1,
                                       '55e83ac0222c'),
 'GaussianFoundations.Mat.app': ('GaussianModel/Foundations/LinearAlgebra/Basic.lean', 12, 4, '74f3fa4945d9'),
 'GaussianFoundations.Lin.Sub.map': ('GaussianModel/Foundations/LinearAlgebra/Basic.lean',
                                     104,
                                     1,
                                     '992b2c1d3136'),
 'GaussianFoundations.Galois.SubField.single': ('GaussianModel/Foundations/Galois/Field.lean',
                                                94,
                                                1,
                                                '62b99870c925'),
 'GaussianFoundations.Integers.Above': ('GaussianModel/Foundations/Statement/Codes.lean',
                                        44,
                                        5,
                                        '4203f817a257'),
 'GaussianFoundations.Sited': ('GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean',
                               13,
                               5,
                               '6a653df05fbf'),
 'GaussianFoundations.Tensor': ('GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean',
                                30,
                                2,
                                'da73f710904d'),
 'GaussianFoundations.Galois.SubField': ('GaussianModel/Foundations/Galois/Field.lean',
                                         51,
                                         3,
                                         '0869bbbfb3a9'),
 'GaussianFoundations.Points.PointsAreZeros': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                               152,
                                               4,
                                               'c2d4f295e8e8'),
 'GaussianFoundations.Points.H1.PairsSpan': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                             122,
                                             1,
                                             '490ca17d7c32'),
 'GaussianFoundations.Points.rational': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                         13,
                                         1,
                                         'd5f9350a5344'),
 'GaussianFoundations.Degrees': ('GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean',
                                 46,
                                 19,
                                 '0055646ecaf5'),
 'GaussianFoundations.Points.Point.Over': ('GaussianModel/RationalPoints/Statement/Points.lean',
                                           87,
                                           3,
                                           '99b877c11197'),
 'GaussianFoundations.Class': ('GaussianModel/Foundations/LinearAlgebra/Homomorphisms.lean',
                               8,
                               6,
                               '9e45731968bf'),
 'GaussianFoundations.Ranked': ('GaussianModel/Foundations/LinearAlgebra/Rank.lean', 8, 5, '9f7a2d14bb56'),
 'GaussianFoundations.Points.Point.HasCoords': ('GaussianModel/RationalPoints/Statement/Points.lean',
                                                76,
                                                1,
                                                '2a68e15c2299'),
 'GaussianFoundations.Points.M': ('GaussianModel/RationalPoints/Statement/Points.lean',
                                  22,
                                  1,
                                  'abc7683a127d'),
 'GaussianFoundations.Points.curve': ('GaussianModel/RationalPoints/Statement/Points.lean',
                                      20,
                                      1,
                                      'aff6b7b92f10'),
 'GaussianFoundations.Points.line': ('GaussianModel/RationalPoints/Statement/Points.lean',
                                     33,
                                     1,
                                     'c94348d0e8ca'),
 'GaussianFoundations.Points.coord': ('GaussianModel/RationalPoints/Statement/Points.lean',
                                      29,
                                      3,
                                      'd7dfc9a0f57c'),
 'GaussianFoundations.Lin.Sub': ('GaussianModel/Foundations/LinearAlgebra/Basic.lean', 79, 3, 'e7f749ece62b'),
 'GaussianFoundations.Points.Point': ('GaussianModel/RationalPoints/Statement/Points.lean',
                                      43,
                                      10,
                                      'b33662d21ab0'),
 'GaussianFoundations.Points.H1.RationalPointsDuality': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                                         132,
                                                         9,
                                                         'ec585d47ffd1'),
 'GaussianFoundations.Points.H1.TheoremB': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                            126,
                                            5,
                                            'f77c08a2126d'),
 'GaussianFoundations.Points.H1': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                   15,
                                   12,
                                   '0ac999ddb3ce'),
 'GaussianFoundations.Points.RationalPointsTheorem': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                                      28,
                                                      10,
                                                      'f8f574ac1080'),
 'GaussianFoundations.Points.ScalarsExist': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                             149,
                                             2,
                                             '8107365d0d16'),
 'GaussianFoundations.Flow.Lie': ('GaussianModel/Foundations/Flow/Defs.lean', 95, 1, 'afddc3236d2b'),
 'GaussianFoundations.Integers.Cover': ('GaussianModel/Foundations/Statement/Codes.lean',
                                        50,
                                        3,
                                        '2a90ad0229f9'),
 'GaussianFoundations.Points.Scalars': ('GaussianModel/RationalPoints/Statement/Points.lean',
                                        17,
                                        2,
                                        '16385d201b28'),
 'GaussianFoundations.Places': ('GaussianModel/Foundations/Places/Defs.lean', 105, 30, '66c89866588b'),
 'GaussianFoundations.Integers.Large': ('GaussianModel/Foundations/LargeExtensions/Defs.lean',
                                        16,
                                        6,
                                        '87ad6581e6cd'),
 'GaussianFoundations.Integers.Theta': ('GaussianModel/Foundations/Statement/Codes.lean',
                                        33,
                                        8,
                                        '5f312a77e100'),
 'GaussianFoundations.Sheaves': ('GaussianModel/Foundations/Sheaves/Defs.lean', 67, 17, 'e6081c60e2e1'),
 'GaussianFoundations.World': ('GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean',
                               97,
                               9,
                               'a4644a059d61'),
 'GaussianFoundations.Flow': ('GaussianModel/Foundations/Flow/Defs.lean', 7, 16, '5a7c449cd89b'),
 'GaussianFoundations.Lin': ('GaussianModel/Foundations/LinearAlgebra/Basic.lean', 68, 8, '84539b753391'),
 'GaussianFoundations.Points.Ground': ('GaussianModel/RationalPoints/Statement/Points.lean',
                                       10,
                                       4,
                                       '75256027e38c'),
 'GaussianFoundations.Points.ZerosArePoints': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                               157,
                                               4,
                                               'ebefc223a934'),
 'GaussianFoundations.Points.H1.ZerosArePoints₂': ('GaussianModel/RationalPoints/Statement/Theorems.lean',
                                                   142,
                                                   4,
                                                   '5cd24d468e29'),
 'GaussianFoundations.Points.Hard': ('GaussianModel/RationalPoints/Statement/HardConstants.lean',
                                     29,
                                     1,
                                     '9e484fab638d'),
 'GaussianFoundations.Points.HardFlag': ('GaussianModel/RationalPoints/Statement/HardConstants.lean',
                                         9,
                                         19,
                                         'aa0085655c92')}

SUMMARY = [
    ("In a paragraph: the poster's reading", "amber", [
        "The statement lives in a setting the repository defines itself. A `Lin` is an abelian group `M` with "
        "a chosen family of subgroups of its finite powers, closed under intersection and under images and "
        "preimages by integer matrices: a linear algebra given only by its subobjects. A `World` adds a "
        "real-valued rank, an action of the permutations of a set of sites, tensor products, and heights and "
        "degrees. `Sheaves`, `Places`, `Large`, a curve `Θ` of subobjects and a group `Z` acting on a cover of "
        "it are further structure.",
        "Over such a world, and a field `k` acting on `M`, a **point** of the elliptic curve y² = x³ − x is "
        "an assignment of subobjects to families of subspaces over the curve, compatible with products, "
        "images and kernels. The rational points have a Hilbert space `H1`: their classes span a dense "
        "subspace of it, the inner product gives a height, and `Z` acts on it unitarily.",
        "**The statement** has three parts. `PointsAreZeros`: scalars exist, and in every such setting whose "
        "flow is `Lie` the rational points form what the text calls the rational points theorem, and every "
        "`H1` has `PairsSpan`, `RationalPointsDuality` and `TheoremB`, in which the multiplicity `eigen s` is"
        " at most the order of vanishing of the completed Riemann zeta function at `s`. `ZerosArePoints`: "
        "when moreover `k` has characteristic 0 and the world is `Hard`, it is equal to it. "
        "`HardExampleExists`: a hard example exists.",
    ]),
    ("What the poster can and cannot say", "blue", [
        "**What it can say.** What each line asks, in the words of the line. Which lines are axioms of the "
        "setting (the fields of the classes `World`, `Degrees`, `Sheaves`, `Places`), which are data, and which "
        "are the conclusions.",
        "**What it cannot say.** What the setting is a model of. The names suggest arithmetic: sites, places, "
        "primes, heights, divisors, bundles, a flow. The text of these 60 declarations does not say what "
        "they stand for, and the poster does not guess.",
        "**Where the zeta function enters.** In two lines only: the field `zeta` of `TheoremB` and of "
        "`ZerosArePoints₂`, which compare `h.eigen s` with `analyticOrderNatAt completedRiemannZeta s`. "
        "`eigen` is declared outside the 60 and is read by its name.",
        "**What is not said here.** That the statement implies anything about the zeros of the zeta function "
        "outside this setting. That would need the setting to be read, and an example of it understood.",
    ]),
    ("What the poster did not read", "grey", [
        "The fields of a structure may use names that are not needed to state the gate, and those are not "
        "among the 60. Here they are many: `On`, `IsGraph`, `IsBundle`, `IsSum`, `IsTurn`, `canonical`, "
        "`tateHeightQuotient`, `HasOrder`, `mult`, `part`, `eigen`, `IsCup`, `Sharp`, `Irrep`, `CurveOf`, "
        "`Acts`, `distAt`, `Ext`, `HasSwaps`, `KeepsSlopes`, `Flag` and its operations, `Sheaf`, `Place`, "
        "`law`, `tail`, `hid`, `Smith`, `Moves`, `Complete`, `Invariant`. Each is read as a name.",
        "The parents `Smith`, `Moves`, `Complete` and `Invariant` carry further axioms that are not quoted.",
        "`T41` quotes the same text without readings; `T51` reads `AbelianMotives.shtukas`, which shares 11 "
        "of these declarations.",
    ]),
]

READING = {
    "GaussianFoundations.Points.main": [
        (1, 1, ["PointsAreZeros ∧ ZerosArePoints ∧ HardExampleExists"],
         "The gate asserts three propositions together, with no hypotheses: `PointsAreZeros`, "
         "`ZerosArePoints` and `HardExampleExists`."),
    ],
    "GaussianFoundations.Points.HardExampleExists": [
        (1, 1, ["∃ (L : Lin) (_ : World L), IsExample L ∧ Hard L"],
         "There is a `Lin` with the structure of a `World` that is an example and is hard."),
    ],
    "GaussianFoundations.Points.IsExample": [
        (1, 2, ["(_ : Sheaves L) (_ : Places L) (_ : Integers.Large L)", "(_ : CharZero k)", "(_ : Scalars k L)",
                "(Θ : Integers.Theta L) (Z : Flow) (N : Integers.Cover Θ Z)", "Z.Lie ∧ N.field = Θ.field"],
         "A world `L` is an example when all the structure the theorems ask for exists on it: sheaves, "
         "places, largeness, a ground field `k` of characteristic zero acting on `M` with scalars, a `Theta`, "
         "a flow `Z` and a cover `N`; with `Z` a Lie group in the sense below and the field of the cover "
         "equal to the field of `Θ`."),
    ],
    "GaussianFoundations.Integers.Theta.field": [
        (1, 1, ["fieldOf Θ.A"],
         "The field of `Θ`: the subfield generated by the subobjects `Θ.A t`."),
    ],
    "GaussianFoundations.Integers.fieldOf": [
        (1, 1, ["constants L ⊔ ⨆ z, .single (A z)"],
         "The subfield generated by a family of subobjects: the join of the constants and of the subfields "
         "generated by each member."),
    ],
    "GaussianFoundations.Galois.SubField.instCompleteLattice": [
        (1, 1, ["CompleteLattice (SubField L)"],
         "The subfields of `L` form a complete lattice."),
        (2, 9, ["completeLatticeOfInf", "F.toClass ⊓ F'.toClass", "Class.closed_top"],
         "Built from arbitrary meets: the meet of two subfields is the class of what lies in both, the top is "
         "everything. The rest is proof. Not read."),
    ],
    "GaussianFoundations.Class.instCompleteLattice": [
        (1, 1, ["CompleteLattice (Class L)"],
         "The classes of `L` form a complete lattice."),
        (2, 9, ["completeLatticeOfInf", "fun X => P X ∧ Q X", "fun _ => True"],
         "Built from arbitrary meets: the meet of two classes holds of what both hold of, the top holds of "
         "everything. The rest is proof. Not read."),
    ],
    "GaussianFoundations.Mat": [
        (1, 2, ["row : κ → ι →₀ ℤ"],
         "An integer matrix from `ι` to `κ`: for each element of `κ` a row of integers on `ι`, finitely many "
         "of them nonzero."),
    ],
    "GaussianFoundations.Site": [
        (1, 1, ["def Site : Type := ℝ"],
         "The set of sites is the set of real numbers. Only its permutations, its subsets and which of them "
         "are countable are used in what is quoted."),
    ],
    "GaussianFoundations.Integers.constants": [
        (1, 1, ["SubField L", "Neutral, closed_neutral"],
         "The constants: the class `Neutral` as a subfield, with the proofs that it is closed and stable "
         "under permutations of the sites."),
    ],
    "GaussianFoundations.Class.Closed": [
        (1, 1, ["IsClosed {X : L.Sub ι | P X}"],
         "A class is closed: for each finite `ι` the subobjects it holds of form a closed set, in the "
         "topology the rank gives."),
    ],
    "GaussianFoundations.Ranked.rank_bot": [
        (1, 1, ["rank (⊥ : L.Sub ι) = 0"],
         "A theorem: the zero subobject has rank 0. The rest of the line is its proof."),
    ],
    "GaussianFoundations.RankLattice": [
        (1, 2, ["class RankLattice", "rk : α → ℝ"],
         "A lattice with a least element and a real-valued rank `rk`,"),
        (3, 5, ["rk ⊥ = 0", "rk (a ⊔ b) + rk (a ⊓ b) = rk a + rk b", "StrictMono rk"],
         "which is 0 at the least element, satisfies rk(a ∨ b) + rk(a ∧ b) = rk(a) + rk(b), and is strictly "
         "increasing. The dimension function of a continuous geometry is of this kind."),
    ],
    "GaussianFoundations.RankLattice.metric": [
        (1, 2, ["MetricSpace α", "dist a b := exc a b + exc b a"],
         "A rank lattice is a metric space: the distance from `a` to `b` is the excess of `a` over `b` plus "
         "that of `b` over `a`."),
        (3, 7, ["dist_triangle", "eq_of_dist_eq_zero"],
         "The proofs of the axioms of a metric. Not read."),
    ],
    "GaussianFoundations.exc": [
        (1, 1, ["rk (a ⊔ b) - rk b"],
         "The excess of `a` over `b`: rk(a ∨ b) − rk(b), how much of `a` lies outside `b`."),
    ],
    "GaussianFoundations.Emb": [
        (1, 2, ["extends Hom L L'", "rk (toFun X) = rk X"],
         "An embedding of `L` in `L'`: a homomorphism that keeps the rank of every subobject."),
    ],
    "GaussianFoundations.Hom": [
        (1, 3, ["extends Lax L L'", "toFun (X.map f) = (toFun X).map f", "toFun (X.comap f) = (toFun X).comap f"],
         "A homomorphism from `L` to `L'`: a lax map that commutes with images and with preimages by integer "
         "matrices."),
    ],
    "GaussianFoundations.Lax": [
        (1, 2, ["structure Lax", "L.Sub ι → L'.Sub ι"],
         "A lax map from `L` to `L'`: for each finite `ι`, a map from the subobjects of the power `ι` of the "
         "one to those of the other,"),
        (3, 5, ["toFun (⊤ : L.Sub ι) = ⊤", "toFun (⊥ : L.Sub ι) = ⊥", "X ≤ Y.comap f → toFun X ≤ (toFun Y).comap f"],
         "sending the whole to the whole, zero to zero, and keeping every relation of the form: `X` lies in "
         "the preimage of `Y` by `f`."),
    ],
    "GaussianFoundations.Neutral": [
        (1, 2, ["def Neutral : Class L", "Mem X := Bdl X ∧ ht X = 0"],
         "The neutral class: the subobjects that are bundles of height 0."),
        (3, 6, ["Bdl.inf h.1 h'.1", "ht_map_le", "ht_comap_le"],
         "The proofs that it is a class: it contains the whole and is closed under intersections, images "
         "and preimages. Not read."),
    ],
    "GaussianFoundations.Lin.Sub.comap": [
        (1, 1, ["(f : Mat ι κ) (X : L.Sub κ) : L.Sub ι", "X.group.comap f.app"],
         "The preimage of a subobject by an integer matrix."),
    ],
    "GaussianFoundations.Mat.app": [
        (1, 2, ["(ι → M) →+ (κ → M)", "Finsupp.linearCombination ℤ x (f.row k)"],
         "An integer matrix applied to a vector of elements of an abelian group: each coordinate of the "
         "result is the integer combination its row gives."),
        (3, 4, ["map_zero'", "map_add'"],
         "The proofs that this is additive. Not read."),
    ],
    "GaussianFoundations.Lin.Sub.map": [
        (1, 1, ["(f : Mat ι κ) (X : L.Sub ι) : L.Sub κ", "X.group.map f.app"],
         "The image of a subobject by an integer matrix."),
    ],
    "GaussianFoundations.Galois.SubField.single": [
        (1, 1, ["sInf {F | F X}"],
         "The subfield generated by one subobject `X`: the meet of all subfields containing it."),
    ],
    "GaussianFoundations.Integers.Above": [
        (1, 3, ["structure Above (Θ : Theta L) (Z : Flow)", "field : SubField L", "act : Acts Z field"],
         "A field above `Θ` with an action of the flow `Z`: a subfield, an action of `Z` on it in the sense "
         "of `Acts`,"),
        (4, 5, ["Θ.field ≤ field", "act u (Θ.A t) = Θ.A (t + Z.pos u)"],
         "containing the field of `Θ`, on which `u` moves the curve `Θ.A` forward by the position of `u`."),
    ],
    "GaussianFoundations.Sited": [
        (1, 2, ["extends Ranked L", "perm : Equiv.Perm Site → Emb L L"],
         "A ranked `Lin` with sites: each permutation of the sites gives an embedding of `L` in itself,"),
        (3, 4, ["perm 1 X = X", "perm (g * h) X = perm g (perm h X)"],
         "the identity acting as the identity and products as composites, so the permutations act;"),
        (5, 5, ["S.Countable", "(∀ s ∈ S, g s = s) → perm g X = X"],
         "and every subobject is fixed by all permutations fixing some countable set of sites: it sits on "
         "countably many sites."),
    ],
    "GaussianFoundations.Tensor": [
        (1, 2, ["extends Sited L", "On S X → On Sᶜ Y → rk (X.tens Y) = rk X * rk Y"],
         "A sited `Lin` with tensor products: for `X` on a set of sites and `Y` on its complement, the rank of "
         "their tensor product is the product of their ranks."),
    ],
    "GaussianFoundations.Galois.SubField": [
        (1, 3, ["extends Class L", "toClass.Closed", "Mem X → Mem (perm g X)"],
         "A subfield of `L`: a class that is closed and is carried into itself by every permutation of the "
         "sites."),
    ],
    "GaussianFoundations.Points.PointsAreZeros": [
        (1, 1, ["ScalarsExist ∧"],
         "First, scalars exist. Then:"),
        (2, 3, ["[Field k] [Ground k]", "[World L] [Sheaves L] [Places L] [Large L]", "[Scalars k L]",
                "(N : Cover Θ Z)", "Z.Lie → RationalPointsTheorem k N"],
         "for every ground field `k`, every world `L` with sheaves and places that is large and has scalars "
         "from `k`, every `Θ`, flow `Z` and cover `N` with `Z` a Lie group: the rational points theorem holds "
         "for `k` and `N`,"),
        (4, 4, ["(h : H1 k N H)", "h.PairsSpan ∧ h.TheoremB ∧ h.RationalPointsDuality"],
         "and every `H1` structure `h` on a complex inner product space `H` has the three properties "
         "`PairsSpan`, `TheoremB` and `RationalPointsDuality`."),
    ],
    "GaussianFoundations.Points.H1.PairsSpan": [
        (1, 1, ["Dense (Submodule.span ℂ", "Commute x y ∧ y ^ 2 = x ^ 3 - x ∧ P.HasCoords x y"],
         "The classes of the rational points that have coordinates, a commuting pair of endomorphisms `x`, "
         "`y` with y² = x³ − x, span a dense subspace of `H`."),
    ],
    "GaussianFoundations.Points.rational": [
        (1, 1, ["{P | P.Over N.field.toClass}"],
         "The rational points: the points over the field of the cover `N`."),
    ],
    "GaussianFoundations.Degrees": [
        (1, 5, ["class Degrees", "divisors : Divisors", "Bdl : Class L", "L.Sub ι → ℝ",
                "(D : ι → divisors.group) (X : L.Sub ι) : ℝ"],
         "Degrees on a ranked `Lin`. The data: a group of divisors; a class `Bdl`, the bundles; a height `ht` "
         "of a subobject; and a volume `vol` of a subobject for a divisor at each coordinate."),
        (6, 10, ["Dense {X : L.Sub ι | Bdl X}", "IsClosed {X : L.Sub ι | Bdl X ∧ ht X ≤ c}", "0 ≤ ht X",
                 "ht (X.prod Y) = ht X + ht Y"],
         "Axioms of the height: the bundles are dense; the bundles of height at most `c` form a closed set; "
         "the height of a bundle is not negative, is 0 for the whole, and adds over products."),
        (11, 15, ["Continuous (vol D)", "vol (fun _ => 0) X = 0", "vol D X + rk X * divisors.degree E",
                  "vol (Sum.elim D E) (X.prod Y) = vol D X + vol E Y"],
         "Axioms of the volume: it is continuous, vanishes for the zero divisors and for the zero subobject, "
         "grows by rank times degree when a divisor is added at every coordinate, and adds over products."),
        (16, 17, ["ker (.fst - .snd)", "divisors.degree (D ⊓ E)"],
         "The volume of the diagonal of two copies of `M`, for divisors `D` and `E`, is the degree of their "
         "meet."),
        (18, 19, ["f.Integral D E", "vol D X - ht X ≤"],
         "For a matrix `f` integral from `D` to `E` and a bundle `X`: volume minus height of `X` is at most "
         "the sum of the same for the kernel of `f` in `X` and for the image. The poster reads this as an "
         "inequality of Riemann–Roch kind along an exact sequence; that is its guess."),
    ],
    "GaussianFoundations.Points.Point.Over": [
        (1, 3, ["(K : Class L)", "K (P E)", "Bdl (P line)"],
         "A point `P` is over a class `K`: every subobject it assigns lies in `K`, and the one it assigns to "
         "the family `line` is a bundle."),
    ],
    "GaussianFoundations.Class": [
        (1, 2, ["structure Class (L : Lin)", "L.Sub ι → Prop"],
         "A class of `L`: a property of subobjects, of every finite power,"),
        (3, 6, ["Mem (⊤ : L.Sub ι)", "Mem X → Mem Y → Mem (X ⊓ Y)", "Mem (X.map f)", "Mem (X.comap f)"],
         "that holds of the whole and is kept by intersections, by images and by preimages under integer "
         "matrices."),
    ],
    "GaussianFoundations.Ranked": [
        (1, 2, ["class Ranked (L : Lin)", "rank {ι : Type} : L.Sub ι → ℝ"],
         "A rank on `L`: a real number for every subobject,"),
        (3, 5, ["rank (⊤ : L.Sub Unit) = 1", "rank (X ⊓ ker f) + rank (X.map f) = rank X", "StrictMono"],
         "equal to 1 for `M` itself, additive along a matrix (the rank of the kernel in `X` plus the rank of "
         "the image is the rank of `X`), and strictly increasing."),
    ],
    "GaussianFoundations.Points.Point.HasCoords": [
        (1, 1, ["(x y : AddMonoid.End L.M)", "v = ![w, x w, x (x w), y w]"],
         "The point `P` has coordinates `x`, `y`, two endomorphisms of `M`: the subobject it assigns to "
         "`line` is the set of vectors (w, x w, x² w, y w)."),
    ],
    "GaussianFoundations.Points.M": [
        (1, 1, ["(curve k).Point"],
         "The points of the curve over `k`, the point at infinity included."),
    ],
    "GaussianFoundations.Points.curve": [
        (1, 1, ["WeierstrassCurve.Affine k", "⟨0, 0, 0, -1, 0⟩"],
         "The Weierstrass curve with coefficients 0, 0, 0, −1, 0: the elliptic curve y² = x³ − x."),
    ],
    "GaussianFoundations.Points.line": [
        (1, 1, ["Submodule k (Fin 4 → k)", "k ∙ coord p"],
         "For a point `p` of the curve, the line in `k`⁴ spanned by its coordinate vector."),
    ],
    "GaussianFoundations.Points.coord": [
        (1, 3, ["| .zero => ![0, 0, 1, 0]", "| .some x y _ => ![1, x, x ^ 2, y]"],
         "The coordinate vector of a point of the curve: (1, x, x², y) for the point (x, y), and (0, 0, 1, 0) "
         "for the point at infinity. An embedding of the curve in projective 3-space."),
    ],
    "GaussianFoundations.Lin.Sub": [
        (1, 3, ["group : AddSubgroup (ι → L.M)", "isSub : L.IsSub group"],
         "A subobject of the power `ι` of `L`: a subgroup of the vectors of elements of `M` indexed by `ι` "
         "that `L` counts as a subobject."),
    ],
    "GaussianFoundations.Points.Point": [
        (1, 2, ["structure Point (L : Lin) [Module k L.M]", "(E : M k → Submodule k (ι → k)) : L.Sub ι"],
         "A point with values in `L`: to every family `E` of subspaces of `k`^ι, one for each point of the "
         "curve, it assigns a subobject of the power `ι` of `L`,"),
        (3, 4, ["¬IsBundle E → pull E = ⊥", "pull (ι := Unit) (fun _ => ⊤) = ⊤"],
         "zero when the family is not a bundle, and the whole of `M` for the constant family `k`;"),
        (5, 6, ["IsBundle E → IsBundle F", "pull G = (pull E).prod (pull F)"],
         "the product of two bundles goes to the product of what they go to;"),
        (7, 8, ["(f : Matrix κ ι k)", "act f '' (pull E : Set (ι → L.M)) = pull F"],
         "when a matrix over `k` carries the bundle `E` onto `F` at every point of the curve, it carries what "
         "`E` goes to onto what `F` goes to;"),
        (9, 10, ["v ∈ E p ∧ act f v = 0", "x ∈ pull E ∧ act f x = 0"],
         "and likewise for kernels. The poster reads: an exact additive functor from bundles on the curve to "
         "`L`, said without categories. The fields speak of sums, images and kernels; none mentions a tensor "
         "product."),
    ],
    "GaussianFoundations.Points.H1.RationalPointsDuality": [
        (1, 3, ["structure RationalPointsDuality : Prop", "Nonempty (CurveOf k N)", "∃ P, h.Sharp P u"],
         "A property of an `H1` structure `h`: a `CurveOf k N` exists; every vector `u` has a sequence of "
         "points sharp for it (`Sharp` takes a sequence `P`, not one point);"),
        (4, 5, ["∃ ω ε, h.IsCup ω ε", "‖a‖ = 1 ∧ ω' = a • ω"],
         "a cup pairing ω with a sign ε exists, and two of them differ by a complex number of absolute "
         "value 1;"),
        (6, 6, ["ω (√(Z.exp z) • h.U z u) (√(Z.exp z) • h.U z v) = Z.exp z * ω u v"],
         "moving both arguments by an element `z` of the flow, each scaled by √exp(z), multiplies the "
         "pairing by exp(z);"),
        (7, 9, ["∃ J : H →ₗ⋆[ℂ] H", "ω u v = ⟪J u, v⟫_ℂ", "π.IsConjugate π'", "J (J u) = -u"],
         "and the pairing is ω(u, v) = ⟨J u, v⟩ for a conjugate-linear `J` of norm at most 1 commuting with "
         "the flow, which on the parts of a conjugate pair of irreducible representations with the "
         "multiplicity their order gives is an isometry with J² = −1, the sign ε being 1 when that "
         "multiplicity is positive."),
    ],
    "GaussianFoundations.Points.H1.TheoremB": [
        (1, 2, ["structure TheoremB : Prop", "Dense ((⨆ π, h.part π"],
         "A property of an `H1` structure `h`: the parts of `H` belonging to the irreducible representations "
         "π of the flow together span a dense subspace;"),
        (3, 4, ["∃! m, HasOrder N π m", "h.mult π ≤ m"],
         "each π has exactly one order `m` for the cover `N` (`HasOrder`: the order of vanishing at 1/2 − "
         "π.t·I of an L-function of the phases of Frobenius elements for the cover), and the multiplicity of π"
         " in `H` is at most it;"),
        (5, 5, ["h.eigen s ≤ analyticOrderNatAt completedRiemannZeta s"],
         "and for every `s` the number `h.eigen s` (the dimension of the span of the vectors that the scaled "
         "flow multiplies by the character of `s`) is at most the order of vanishing of the library's "
         "completed Riemann zeta function at `s`."),
    ],
    "GaussianFoundations.Points.H1": [
        (1, 3, ["structure H1", "CompleteSpace H", "cls : Point k L → H"],
         "An `H1` structure on an inner product space `H` (a variable of the file, with `k` and `N`): `H` is "
         "complete, and every point has a class in `H`;"),
        (4, 4, ["Dense (Submodule.span ℂ (cls '' rational k N)"],
         "the classes of the rational points span a dense subspace;"),
        (5, 6, ["P.IsSum Q R", "R.canonical = P.canonical + Q.canonical + 2 * (⟪cls P, cls Q⟫_ℂ).re",
                "cls R = cls P + cls Q"],
         "when `R` is the sum of the rational points `P` and `Q`, its class is the sum of their classes and "
         "its canonical height is the sum of theirs plus twice the real part of their inner product: the "
         "inner product is the height pairing;"),
        (7, 8, ["P.IsTurn Q → cls Q = I • cls P", "Q line = perm g (P line) → cls Q = cls P"],
         "a turn of a point multiplies its class by the complex number i, and a permutation of the sites "
         "does not change it;"),
        (9, 11, ["U : Z → H ≃ₗᵢ[ℂ] H", "U (z * z') v = U z' (U z v)", "Continuous fun z => U z v"],
         "the flow acts on `H` by linear isometries, continuously;"),
        (12, 12, ["Q line = N.act z (P line)", "cls Q = √(Z.exp z) • U z (cls P)"],
         "and moving a rational point by `z` through the cover moves its class by `U z`, scaled by "
         "√exp(z)."),
    ],
    "GaussianFoundations.Points.RationalPointsTheorem": [
        (1, 2, ["structure RationalPointsTheorem : Prop", "P line = Q line → P = Q"],
         "The rational points theorem for `k` and the cover `N`. A point is determined by what it assigns "
         "to `line`;"),
        (3, 4, ["Commute x y → y ^ 2 = x ^ 3 - x → IsGraph X x → IsGraph Y y", "∃ P ∈ rational k N, P.HasCoords x y"],
         "commuting endomorphisms `x`, `y` with y² = x³ − x whose graphs are bundles in the field of the "
         "cover are the coordinates of a rational point;"),
        (5, 6, ["Indep (P line) (Q line) → ∃! R, R ∈ rational k N ∧ P.IsSum Q R", "P.IsTurn Q"],
         "two independent rational points have exactly one rational sum, and a rational point has a "
         "rational turn;"),
        (7, 8, ["Q line = perm g (P line)", "Q line = N.act z (P line)"],
         "the rational points are carried to rational points by permutations of the sites and by the "
         "flow;"),
        (9, 9, ["Tendsto P.tateHeightQuotient atTop (𝓝 P.canonical)"],
         "the Tate height quotients of a rational point converge to its canonical height;"),
        (10, 10, ["Nonempty (H1 k N H)"],
         "and an `H1` structure exists on some complex inner product space."),
    ],
    "GaussianFoundations.Points.ScalarsExist": [
        (1, 2, ["[World L] [Large L]", "Nonempty (Integers.Theta L)", "∃ x : L.M, 2 • x ≠ 0",
                "(_ : Module k L.M), Scalars k L"],
         "Every large world that has a `Theta` and an element `x` with 2x not 0 has a ground field `k` acting "
         "on `M` with scalars."),
    ],
    "GaussianFoundations.Flow.Lie": [
        (1, 1, ["∃ V ∈ 𝓝 (1 : Z), ∀ S : Subgroup Z, (S : Set Z) ⊆ V → S = ⊥"],
         "The flow has no small subgroups: some neighbourhood of the identity contains no subgroup but the "
         "trivial one. For a locally compact group that is the condition to be a Lie group."),
    ],
    "GaussianFoundations.Integers.Cover": [
        (1, 1, ["extends Above Θ Z"],
         "A cover of `Θ` with the flow `Z`: a field above `Θ` with an action of `Z`, such that"),
        (2, 2, ["Z.pos g = 0", "field X → act g X = X) → g = 1"],
         "an element of position 0 that fixes every member of the field is the identity,"),
        (3, 3, ["(∀ g, Z.pos g = 0 → act g X = X) → Θ.field X"],
         "and a member of the field fixed by every element of position 0 lies in the field of `Θ`. The "
         "poster reads: a Galois extension of the field of `Θ` whose group is the elements of position 0."),
    ],
    "GaussianFoundations.Points.Scalars": [
        (1, 2, ["IsGraph G (a • ·) ∧ Neutral G ∧ On ∅ G"],
         "`L` has scalars from `k`: for every `a` in `k` the graph of multiplication by `a` on `M` is a "
         "subobject, is neutral, and is on the empty set of sites."),
    ],
    "GaussianFoundations.Places": [
        (1, 1, ["class Places (L : Lin) [World L] [Sheaves L] extends Smith L"],
         "Places on a world with sheaves, on top of the class `Smith`, which is not quoted. Its fields are "
         "axioms about names `Smith` and others give: the law and the tail of a sheaf at a place, the hidden "
         "length `hid`."),
        (2, 7, ["law (F ⊠ G) v = law F v ∗ law G v", "tail F v a * tail G v a",
                "tail G v a + (tail F v a - tail G v a) * tail I v a"],
         "For sheaves that are apart: the law of a product is the convolution of the laws; the tail of a join "
         "of the two sides is the product of the tails; and the tail of a join with an ideal sheaf is an "
         "interpolation between two tails."),
        (8, 11, ["tail (sorted I m k) v a = 1 - binTail (1 - s) m k",
                 "(Measure.pi fun i : Fin m => law (I i) v).map (wordOrder k)"],
         "For `m` separate ideal sheaves: when they have one common tail, the tail of the `k`-th of them "
         "sorted is a binomial tail; and the law of the `k`-th word is the law of the least sum of `k` of `m` "
         "independent draws, one from each law."),
        (12, 15, ["hid (F ⊔ I.pow ι) = sheafCorank I * hid F + sheafCorank F * hid I",
                  "hid (sorted I m k) ≤", "hid (words I m k) = hid (sorted I m k)"],
         "Three statements about the hidden length: of a join with a power of an ideal sheaf, a bound for "
         "the sorted sheaves, and that words and sorted sheaves have the same."),
        (16, 20, ["order : L.Div → L.Place → ℝ", "0 ≤ order V v", "Integrable (order V)",
                  "∫ v, order V v = ddeg V"],
         "The order of a divisor at a place: a real number, not negative, measurable and integrable in the "
         "place, whose integral over the places is the degree of the divisor when the divisor is not "
         "negative."),
        (21, 25, ["order (V + V') v = order V v + order V' v", "min (order V v) (order V' v)",
                  "order (c • V) v = c * order V v", ".dirac (ENNReal.ofReal (order V v))",
                  "lenMod (order V) F = len F ((ideal V).pow ι)"],
         "For divisors that are not negative, and a scalar that is not negative: at almost every place the "
         "order is additive, takes meets to minima and respects scaling; the law of the ideal sheaf of a "
         "divisor is the point mass at its order; and a length modulo the order is a length against the ideal "
         "sheaf."),
        (26, 30, ["fibre : L.Place → Fibre L", "rk ((fibre v).image F)", "Nat.card ι - tail F v 0",
                  "{e | e.1 < e.2}"],
         "Each place has a fibre. The rank of the image of a sheaf in the fibre is continuous in the place "
         "and almost everywhere is the size of `ι` minus the tail at 0; a last axiom gives the tail of a meet "
         "with a preimage as a probability that one draw is below another."),
    ],
    "GaussianFoundations.Integers.Large": [
        (1, 2, ["class Integers.Large", "(Neutral : Class L).HasSwaps"],
         "A world is large when its neutral class has swaps,"),
        (3, 6, ["(φ : Ext L L')", "φ.KeepsSlopes", "∃ (P : Lin) (_ : World P) (i : Ext P L') (j : Ext P L)",
                "i Z = φ (X n) ∧ j Z = X n"],
         "and for every extension φ of `L` to a world `L'` that keeps slopes and has swaps, and countably many "
         "subobjects and divisors of `L` and subobjects of `L'`, there is a world `P` extending to both, "
         "keeping slopes, that contains copies of all of them matching through φ. The poster reads: `L` "
         "already contains a copy of any countable part of an extension of itself."),
    ],
    "GaussianFoundations.Integers.Theta": [
        (1, 3, ["structure Theta (L : Lin) [World L]", "primes : PrimeDivisors L Nat.Primes", "A : ℝ → L.Sub Unit"],
         "A `Theta` on a world: a prime divisor for each prime number, and a curve `A` of subobjects of `M` "
         "indexed by the real numbers,"),
        (4, 5, ["UniformContinuous A", "Bdl (A t) ∧ ht (A t) ≤ C * Real.exp t"],
         "uniformly continuous, each `A t` a bundle of height at most a constant times e^t,"),
        (6, 7, ["∀ᶠ p : Nat.Primes in cofinite", "A (t + j * Real.log p)", "≤ C * h"],
         "such that, with one `C`, for every h > 0, for all but finitely many primes `p` (which ones may "
         "depend on `h`), every `t` and every j ≥ 1, `A` at t + j·log p is within C·h of `A` at `t` in a "
         "distance taken at a multiple, h·e^t·log p, of the divisor of `p`: moving by log p changes the curve "
         "little near `p`,"),
        (8, 8, ["∃ s t, A s ≠ A t"],
         "and the curve is not constant."),
    ],
    "GaussianFoundations.Sheaves": [
        (1, 2, ["class Sheaves (L : Lin) [World L] extends Moves L", "L.Sheaf ι → L.Sheaf κ → L.Sheaf (ι × κ)"],
         "Sheaves on a world, on top of the class `Moves`, which is not quoted: a product of a sheaf on `ι` "
         "and a sheaf on `κ`, a sheaf on the product of the index sets."),
        (3, 9, ["¬Apart F G → product F G = ⊥", "Equiv.prodComm κ ι", "Equiv.prodAssoc ι κ μ",
                "move g (product F G) = product (move g F) (move g G)"],
         "The product is zero unless the two sheaves are apart, is commutative and associative up to "
         "reindexing, and commutes with the moves."),
        (10, 13, ["sat (product F G) = (sat F).tens (sat G)",
                  "height (product F G) = rk (sat G) * height F + rk (sat F) * height G",
                  "product F G ≤ product F' G"],
         "For sheaves that are apart: the saturation of a product is the tensor product of the saturations, "
         "the height of a product is the Leibniz combination of the heights weighted by ranks, and the "
         "product is increasing in its first argument."),
        (14, 17, ["product (F.map f) G = (product F G).map (f.left κ)",
                  "product (sheaf X) G = (sheaf X).tens G", "(ideal (V + V')).pow (Unit × Unit)"],
         "For sheaves that are apart, the product commutes with images by matrices and agrees with the tensor "
         "product when the first is the sheaf of a subobject; for two divisors that are not negative it takes "
         "their ideal sheaves to the power `Unit × Unit` of the ideal sheaf of their sum."),
    ],
    "GaussianFoundations.World": [
        (1, 1, ["class World (L : Lin) extends Tensor L, Complete L, Degrees L, Invariant L"],
         "A world: a `Lin` with tensor products, completeness, degrees and invariance (the second and fourth "
         "are not quoted), and three more axioms."),
        (2, 2, ["∃ Φ : L.Sub (ι ⊕ Unit), IsPacking Φ ∧ Bdl Φ ∧ ht Φ = 0"],
         "For every finite nonempty `ι` there is a packing, the graph of a bijection from the power `ι` of "
         "some subobject `Q` of `M` onto `M`, that is a bundle of height 0."),
        (3, 4, ["On S X → On Sᶜ Y → Bdl X → Bdl Y",
                "deg (fun p => D p.1 + E p.2) (X.tens Y) = rk Y * deg D X + rk X * deg E Y"],
         "For bundles on complementary sets of sites, the degree of the tensor product is rank times degree "
         "plus rank times degree."),
        (5, 9, ["X' ≤ X → Y' ≤ Y", "deg F (X'.tens Y ⊔ X.tens Y')", "SlopesLe F (X'.tens Y ⊔ X.tens Y') (X.tens Y) (a + b)"],
         "For sub-bundles X' of X and Y' of Y on complementary sites: the degree of the join of the two "
         "mixed tensor products is given by inclusion and exclusion, and bounds `a` and `b` on the slopes of "
         "the two quotients give the bound a + b on the slopes of the quotient of the tensor product. The "
         "poster reads: slopes add under tensor product."),
    ],
    "GaussianFoundations.Flow": [
        (1, 7, ["structure Flow : Type 1", "[group : Group carrier]", "[proper : ProperSpace carrier]",
                "[left : IsIsometricSMul carrier carrier]"],
         "A flow: a group with a metric in which closed balls are compact and for which left and right "
         "translations are isometries,"),
        (8, 11, ["pos : carrier → ℝ", "pos (z * z') = pos z + pos z'", "|pos z - pos z'| ≤ dist z z'",
                 "IsCompact {z | pos z = 0}"],
         "with a position: a homomorphism to the real numbers that does not increase distances and has a "
         "compact kernel,"),
        (12, 16, ["real : ℝ → carrier", "pos (real t) = t", "real t * z = z * real t",
                  "dist (real s) (real t) = |s - t|"],
         "and a copy of the real numbers in it: a homomorphism `real` that the position inverts, with central "
         "image, and isometric. So the group is a compact group extended by a central line."),
    ],
    "GaussianFoundations.Lin": [
        (1, 4, ["structure Lin", "M : Type", "[group : AddCommGroup M]", "IsSub : ∀ {ι : Type}, AddSubgroup (ι → M) → Prop"],
         "A `Lin`: an abelian group `M` and, for every index set `ι`, a property `IsSub` of subgroups of the "
         "vectors of elements of `M` indexed by `ι`: which subgroups are subobjects."),
        (5, 8, ["IsSub (⊤ : AddSubgroup (ι → M))", "IsSub X → IsSub Y → IsSub (X ⊓ Y)", "IsSub (X.map f.app)",
                "IsSub (X.comap f.app)"],
         "For finite index sets, the whole is a subobject and subobjects are kept by intersections and by "
         "images and preimages under integer matrices."),
    ],
    "GaussianFoundations.Points.Ground": [
        (1, 4, ["class Ground extends IsAlgClosed k", "i ^ 2 = -1", "(2 : k) ≠ 0"],
         "A ground field: algebraically closed, with a chosen square root `i` of −1, and 2 not 0."),
    ],
    "GaussianFoundations.Points.ZerosArePoints": [
        (1, 3, ["[CharZero k]", "[World L] [Sheaves L] [Places L] [Large L]", "Z.Lie → Hard L"],
         "For every ground field `k` of characteristic zero, every world `L` with the same structure as in "
         "`PointsAreZeros`, every `Θ`, `Z` and cover `N` with `Z` a Lie group, if `L` is hard,"),
        (4, 4, ["(h : H1 k N H), h.ZerosArePoints₂"],
         "then every `H1` structure has the property `ZerosArePoints₂`."),
    ],
    "GaussianFoundations.Points.H1.ZerosArePoints₂": [
        (1, 2, ["structure ZerosArePoints₂ : Prop", "HasOrder N π m → h.mult π = m"],
         "A property of an `H1` structure `h`: the multiplicity of each irreducible representation π of the "
         "flow in `H` is equal to its order, where `TheoremB` said at most;"),
        (3, 3, ["h.eigen s = analyticOrderNatAt completedRiemannZeta s"],
         "for every `s` the number `h.eigen s` (the dimension of the span of the vectors that the scaled flow "
         "multiplies by the character of `s`) is equal to the order of vanishing of the completed Riemann zeta"
         " function at `s`;"),
        (4, 4, ["∃ J : H ≃ₗᵢ⋆[ℂ] H", "∀ u, J (J u) = -u"],
         "and a cup pairing is ω(u, v) = ⟨J u, v⟩ for a conjugate-linear isometry `J` of all of `H` with "
         "J² = −1: a quaternionic structure."),
    ],
    "GaussianFoundations.Points.Hard": [
        (1, 1, ["∃ C > 0, ∀ᶠ n in atTop, Nonempty (HardFlag L C n)"],
         "The world is hard: for some positive constant `C` and every large enough `n` there is a hard flag "
         "for `C` and `n`."),
    ],
    "GaussianFoundations.Points.HardFlag": [
        (1, 3, ["structure HardFlag (C : ℝ) (n : ℕ)", "R : ℕ", "le : n ≤ R"],
         "A hard flag for a constant `C` and a number `n`. Its data: a number `R` at least `n`;"),
        (4, 9, ["H : Perm (Fin R) → L.Sub Unit", "Neutral (H π)", "∑ π, rk (H π) = 1", "∑ π, proj π x = x"],
         "a neutral subobject of `M` for each permutation of `R` things, their ranks adding to 1, with "
         "projections of `M` onto them that add to the identity: a splitting of `M` into pieces indexed by "
         "the permutations;"),
        (10, 13, ["F : Flag (L.Sub Unit)", "Neutral (F u)", "F.IsFinite", "F.LawSupportedIn (.Icc 0 1)"],
         "a flag of neutral subobjects of `M`, finite, with its law on the interval from 0 to 1;"),
        (14, 15, ["Flag.d2 A B / √(2 ^ R) ≤ C / √n"],
         "a bound of size C/√n on a distance between two flags built from `F` on the 2^R Boolean words;"),
        (16, 16, ["F (u - C / √R)"],
         "a sum of the projections with one value of the permutation fixed moves the flag down by at most "
         "C/√R;"),
        (17, 19, ["Finset.sup {π | u ≤ f π} H", "gaussianReal 0 1", "√n / C ≤"],
         "and a lower bound √n/C on a Gaussian average of a pairing of `F` with the flags that a random "
         "function of the permutations cuts out. The poster can say the form of these three inequalities "
         "and not what they are for."),
    ],
}


def build():
    return interpreting.build(types.SimpleNamespace(
        ID=ID, GATE=GATE, COUNTS=COUNTS, READ_IN=READ_IN, STATEMENTS=STATEMENTS, SUMMARY=SUMMARY, READING=READING))
