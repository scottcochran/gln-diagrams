"""T49 — A statement interpreted: `Ring.monodromy`, each declaration beside a reading.

The gate is stated in 57 declarations, which T40 quotes. Here each is set beside what it says in ordinary
mathematical words. The readings (`READING`) and the cards (`SUMMARY`) are this poster's own; the build checks
only that each reading is still tied to the text it reads (`interpreting.py`)."""
import types

import interpreting

ID, SLUG = "T49", "meant-monodromy"
GATE = "MainClauses.ArithmeticGeometry.Ring.monodromy"

# What the files say: the declarations quoted, their lines, those read on another poster, the readings; and
# for the gate and each declaration read here its file, line, lines and sha256[:12]. A change means: re-read.
COUNTS = (57, 154, 0, 78)
READ_IN = {}
STATEMENTS = {'MainClauses.ArithmeticGeometry.Ring.monodromy': ('Results/Clauses/PadicHodgeTheory/PeriodRings/MonodromyTheorem.lean',
                                                   189,
                                                   1,
                                                   '4e325b2b0aec'),
 'MainClauses.ArithmeticGeometry.Ring.St_monodromy': ('Results/Clauses/PadicHodgeTheory/PeriodRings/Steps.lean',
                                                      46,
                                                      3,
                                                      'ecbf4f3d250c'),
 'PadicHodge.σS': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                   164,
                   3,
                   'dd72061737be'),
 'PadicHodge.σB': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                   152,
                   1,
                   '3c823f4105f7'),
 'PadicHodge.extB': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                     73,
                     11,
                     'a058490aa043'),
 'PadicHodge.extA': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                     65,
                     2,
                     '6bfcc77499bf'),
 'PadicHodge.Good.mem': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                         57,
                         7,
                         '0b7dd732cb59'),
 'PadicHodge.padicCompletionMap₂': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                                    40,
                                    2,
                                    '4707501674f0'),
 'PadicHodge.good_σ': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                       88,
                       9,
                       '077c46e84108'),
 'PadicHodge.Good': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                     53,
                     3,
                     '795738e57de0'),
 'PadicHodge.logT': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                     160,
                     1,
                     'f5e0ce4e9975'),
 'PadicHodge.IsLog': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                      155,
                      5,
                      'c719fa8845d3'),
 'PadicHodge.kummerCocycle₃': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                               163,
                               1,
                               'a9d3a3abb11e'),
 'PadicHodge.σF': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                   146,
                   1,
                   '37d35d725acc'),
 'PadicHodge.σP': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                   144,
                   2,
                   'ef9d878048f4'),
 'PadicHodge.σO': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                   76,
                   4,
                   'd492c80bb69b'),
 'PadicHodge.σC': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                   57,
                   2,
                   'a13f7ef0bcf1'),
 'PadicHodge.pb': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                   162,
                   1,
                   '00332fa16055'),
 'PadicHodge.instAlgebraPadicIntAinf': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                                        135,
                                        1,
                                        'caf55e748993'),
 'PadicHodge.zpW': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                    133,
                    2,
                    'f9fd579455e6'),
 'PadicHodge.Ainf': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                     131,
                     1,
                     '3c5e9a89866d'),
 'PadicHodge.Fl': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                   130,
                   1,
                   '3bcef4d71128'),
 'PadicHodge.σD': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                   205,
                   13,
                   'a564f226b909'),
 'PadicHodge.instIsLocalizationBdRpDeRhamSubmonoidBdR': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                                         202,
                                                         2,
                                                         '3f078c8579f4'),
 'PadicHodge.σDp': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                    190,
                    1,
                    '8d59410f8b1c'),
 'PadicHodge.ker_σ': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                      172,
                      12,
                      '61afd2f13fd2'),
 'PadicHodge.extP': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                     46,
                     3,
                     '1725a5ed2c4c'),
 'PadicHodge.σA': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                   147,
                   1,
                   'ce95dc559557'),
 'PadicHodge.compMap': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                        26,
                        2,
                        '03c6df63d2ac'),
 'PadicHodge.factorPow_comp_completionLevel': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                                               16,
                                               9,
                                               '4544c63a003f'),
 'PadicHodge.compLev': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                        12,
                        3,
                        '694167f6b290'),
 'PadicHodge.deRhamSubmonoid': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                200,
                                2,
                                'c6d22e99be04'),
 'PadicHodge.kerP': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                     17,
                     1,
                     '88760e7fb154'),
 'PadicHodge.Bst': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                    35,
                    1,
                    '8fa52b200ff7'),
 'PadicHodge.Bcris': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                      28,
                      1,
                      '4131845646d9'),
 'PadicHodge.muMon': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                      27,
                      1,
                      'f6b5568b9bab'),
 'PadicHodge.muSet': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                      26,
                      1,
                      'fc0d89dd952c'),
 'PadicHodge.tm': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                   149,
                   1,
                   '479ecd45006d'),
 'PadicHodge.Acris': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                      21,
                      1,
                      '8462a2b720d1'),
 'PadicHodge.Acris0': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                       20,
                       1,
                       'c95e3d71757b'),
 'PadicHodge.dividedPowerGenerators': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                       18,
                                       2,
                                       '8e9f9202262d'),
 'PadicHodge.θ': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                  132,
                  1,
                  '319d50828d8d'),
 'PadicHodge.PadicCompletionRing₂': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                                     39,
                                     1,
                                     '58f3e15266e1'),
 'PadicHodge.instAlgebraPadicIntBdR': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                       42,
                                       2,
                                       '3e085f6684dd'),
 'PadicHodge.instAlgebraAinfPBdRp': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                     37,
                                     2,
                                     '0cfd606368e4'),
 'PadicHodge.instAlgebraBdRpBdR': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                   41,
                                   1,
                                   '538e56fc111e'),
 'PadicHodge.BdRPlus': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                        36,
                        1,
                        '25f0afcae100'),
 'PadicHodge.AinfP': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                      10,
                      1,
                      '2bbfa5083eff'),
 'PadicHodge.instCommRingBdR': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                40,
                                1,
                                '7ad0668806a0'),
 'MainClauses.ArithmeticGeometry.Ring.HasBasis': ('Results/Clauses/PadicHodgeTheory/PeriodRings/Steps.lean',
                                                  15,
                                                  2,
                                                  '22516c8d712d'),
 'PadicHodge.coeffTensorMap': ('Functoriality/SmallRank/PadicHodgeTheory/PotentialDiagonalisability/BreuilKisinCrystallineLattices.lean',
                               32,
                               3,
                               '2022db4f5a19'),
 'PadicHodge.BdR': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                    39,
                    1,
                    '6e26f922e263'),
 'PadicHodge.PadicComplexIntegers₃': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                                      47,
                                      1,
                                      '6b6452f75c21'),
 'MainClauses.ArithmeticGeometry.Ring.IsRep': ('Results/Clauses/PadicHodgeTheory/PeriodRings/Defs.lean',
                                               100,
                                               4,
                                               'd3c62c006e52'),
 'PadicHodge.PadicCoeffField': ('Functoriality/SmallRank/PadicHodgeTheory/PotentialDiagonalisability/BreuilKisinCrystallineLattices.lean',
                                10,
                                1,
                                'fd4a1ecca3d4'),
 'PadicHodge.Qp': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                   45,
                   1,
                   '78392b576f66'),
 'PadicHodge.Γ': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                  46,
                  1,
                  '2d2d91053791'),
 'MainClauses.ArithmeticGeometry.Ring.St_words': ('Results/Clauses/PadicHodgeTheory/PeriodRings/Steps.lean',
                                                  29,
                                                  9,
                                                  '377d278a26a1')}

SUMMARY = [
    ("In a paragraph: the poster's reading", "amber", [
        "Fix a prime `p`. `Γ p` is the group of automorphisms of an algebraic closure of the p-adic numbers. "
        "A representation is a map ρ from `Γ p` to invertible matrices over that closure which, on the "
        "subgroup fixing a finite extension `K` of the p-adic numbers, is multiplicative and continuous.",
        "A ring `B` with an action σ of `Γ p` gives a condition, `HasBasis σ K ρ`: there is an invertible "
        "matrix `W` with entries in the closure tensored with `B` such that ρ(g)·σ(g)(W) = W for every `g` "
        "fixing `K`. The poster reads this as: ρ is `B`-admissible over `K`.",
        "Three rings are built from the Witt vectors of the tilt of the integers of ℂ_p: `Bcris`, `Bst` "
        "(polynomials in one variable over `Bcris`) and `BdR`, each with its action of `Γ p`.",
        "**The statement**, which the gate proves from one hypothesis, `St_words p` (third card): a "
        "representation that is `BdR`-admissible over `K` is `Bst`-admissible over some finite extension `L` "
        "of `K` that `Γ p` carries into itself. De Rham implies potentially semistable.",
    ]),
    ("Beside the theorem it is named for: the poster's reading", "blue", [
        "The p-adic monodromy theorem, as it is usually told: every de Rham representation of the Galois "
        "group of a p-adic field is potentially semistable. This sentence is the poster's, from no source read "
        "at build time.",
        "**The text has that shape.** `σD` is the Galois action on the de Rham period ring, `σS` the one on "
        "the semistable period ring, and `L` the finite extension over which the representation becomes "
        "semistable.",
        "**Where the text is specific.** The coefficients of ρ are the whole algebraic closure, not a finite "
        "extension. The semistable ring is a polynomial ring over `Bcris` whose variable each `g` moves by adding "
        "the logarithm of a Kummer cocycle; its Frobenius and monodromy operator play no part in the "
        "condition. `Bcris` is `Acris` with the elements [e] − 1 inverted, for `e` in the tilt lifting 1. "
        "`L` is asked to be stable under `Γ p`, and ρ is not asked again to be a representation over `L`.",
        "**What is not said here.** That these rings are the period rings of the literature, or that "
        "admissibility in this form is the usual one. Those are mathematical judgements the poster does not "
        "make.",
    ]),
    ("What the poster did not read", "grey", [
        "The gate has a hypothesis, `St_words p`: a bundle of equalities and equivalences between this file's"
        " spellings and words declared elsewhere (`Deg`, `Crys`, `SSt`, `DeR`, `IsRepL`, "
        "`IsWeilDeligneRepOf`, `algClosureTensorMap`, `PadicHodge.act`). Through that hypothesis the gate's "
        "statement speaks of those words; they are not among the 57 and only their names are read.",
        "The library's own definitions are read by their names: `WittVector`, `PreTilt`, `fontaineTheta`, "
        "`BDeRhamPlus`, `BDeRham`, `AdicCompletion`, `Localization`, `PadicAlgCl`.",
        "Some of the 57 are theorems or carry proofs in their lines. Each proof is named as a proof and not "
        "followed.",
    ]),
]

READING = {
    "MainClauses.ArithmeticGeometry.Ring.monodromy": [
        (1, 1, ["[Fact p.Prime]", "(w : St_words p)", "St_monodromy p"],
         "For a prime `p`: given `St_words p`, the proposition `St_monodromy p` holds. The hypothesis is a "
         "bundle of equivalences between spellings; the conclusion is the statement read below."),
    ],
    "MainClauses.ArithmeticGeometry.Ring.St_monodromy": [
        (1, 2, ["(K : PadicCoeffField p)", "(ρ : Γ p → GL (Fin n) (Qp p))", "IsRep K ρ", "HasBasis σD K ρ"],
         "For every size `n`, every field `K` between the p-adic numbers and their algebraic closure, and "
         "every map ρ from `Γ p` to invertible `n` by `n` matrices over the closure: if ρ is a representation "
         "over `K` and has a basis over `BdR` for the action `σD`,"),
        (3, 3, ["∃ L : PadicCoeffField p", "K ≤ L", "FiniteDimensional ℚ_[p] L", "g a ∈ L", "HasBasis σS L ρ"],
         "then there is a field `L` containing `K`, of finite degree over the p-adic numbers and carried into "
         "itself by every element of `Γ p`, over which ρ has a basis over `Bst` for the action `σS`."),
    ],
    "PadicHodge.σS": [
        (1, 1, ["(g : Γ p) : Bst p →ₐ[ℤ_[p]] Bst p"],
         "The action of `g` on `Bst`, the polynomials in one variable over `Bcris`:"),
        (2, 3, ["(σB g)", "Polynomial.X + Polynomial.C", "logT (kummerCocycle₃ g)"],
         "`g` acts on the coefficients by `σB g` and sends the variable X to X plus the logarithm of the "
         "Kummer cocycle of `g`. The last words of the line are the proof that everything commutes."),
    ],
    "PadicHodge.σB": [
        (1, 1, ["Bcris p →ₐ[ℤ_[p]] Bcris p", "extB (good_σ g)"],
         "The action of `g` on `Bcris`: the extension to `Bcris` of its action on `Ainf`, which `good_σ` "
         "says can be extended."),
    ],
    "PadicHodge.extB": [
        (1, 2, ["(h : Good f)", "Bcris p →ₐ[ℤ_[p]] Bcris p", "IsLocalization.map", "(extA h)"],
         "A good endomorphism `f` of `Ainf` extends to `Bcris`: the map of localisations induced by its "
         "extension to `Acris`."),
        (3, 11, ["h.mu y hy", "commutes' a"],
         "The proofs that the extension carries the inverted elements to inverted elements and fixes the "
         "p-adic integers. Not read."),
    ],
    "PadicHodge.extA": [
        (1, 2, ["Acris p →+* Acris p", "padicCompletionMap₂ p", "(extP f).restrict"],
         "A good endomorphism `f` of `Ainf` extends to `Acris`: its extension to `Ainf` with `p` inverted, "
         "restricted to the subalgebra `Acris0`, then completed p-adically."),
    ],
    "PadicHodge.Good.mem": [
        (1, 1, ["∀ y ∈ Acris0 p, extP f y ∈ Acris0 p"],
         "A theorem: the extension of a good `f` carries the subalgebra `Acris0` into itself."),
        (2, 7, ["Algebra.adjoin_induction", "h.pd x hx"],
         "Its proof, by induction on how an element is built from the generators. Not read."),
    ],
    "PadicHodge.padicCompletionMap₂": [
        (1, 2, ["(f : R →+* S)", "PadicCompletionRing₂ p R →+* PadicCompletionRing₂ p S", "compMap"],
         "A homomorphism of commutative rings induces a homomorphism of their p-adic completions."),
    ],
    "PadicHodge.good_σ": [
        (1, 1, ["Good (σA g)"],
         "A theorem: the action of `g` on `Ainf` is good."),
        (2, 9, ["pd := by", "mu := by"],
         "Its proof, one part for each field of `Good`. Not read."),
    ],
    "PadicHodge.Good": [
        (1, 1, ["(f : Ainf p →ₐ[ℤ_[p]] Ainf p) : Prop"],
         "An endomorphism `f` of `Ainf` is good when:"),
        (2, 2, ["∀ y ∈ dividedPowerGenerators p, extP f y ∈ Acris0 p"],
         "its extension carries every divided-power generator into `Acris0`,"),
        (3, 3, ["∀ y ∈ muSet p, f y ∈ muSet p"],
         "and it carries the set `muSet` into itself."),
    ],
    "PadicHodge.logT": [
        (1, 1, ["(e : Fl p) : Acris p", "Classical.epsilon (IsLog e)"],
         "The logarithm of the Teichmüller lift of `e`, in `Acris`: some element that `IsLog e` holds of, "
         "chosen by the axiom of choice. If none exists it is an arbitrary element; the text does not say "
         "one exists."),
    ],
    "PadicHodge.IsLog": [
        (1, 2, ["(e : Fl p) (y : Acris p)", "∀ k : ℕ, ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ s : Acris0 p"],
         "`y` is a logarithm of [e]: for every `k` and every large enough `N` there is an element `s` of "
         "`Acris0` with"),
        (3, 4, ["(N ! : AinfP p) * s", "(-1) ^ n", "(tm e - 1) ^ (n + 1)"],
         "N!·s equal to N! times the first `N` terms of the series Σ (−1)^n·([e] − 1)^(n+1)/(n + 1), written "
         "without the division,"),
        (5, 5, ["AdicCompletion.evalₐ", "Ideal.Quotient.mk _ s"],
         "and `y` equal to `s` modulo p^k. So `y` is the p-adic limit of the partial sums of log [e]."),
    ],
    "PadicHodge.kummerCocycle₃": [
        (1, 1, ["σF g (pb p) = e * pb p"],
         "The Kummer cocycle of `g`: some `e` in the tilt with g(b) = e·b, where b is the element `pb`, chosen by the "
         "axiom of choice."),
    ],
    "PadicHodge.σF": [
        (1, 1, ["Fl p →+* Fl p", "Perfection.map p (σP g)"],
         "The action of `g` on the tilt: the map of perfections induced by its action modulo `p`."),
    ],
    "PadicHodge.σP": [
        (1, 2, ["ModP (PadicComplexIntegers₃ p) p", "Ideal.quotientMap _ (σO g)"],
         "The action of `g` on the integers of ℂ_p modulo `p`."),
    ],
    "PadicHodge.σO": [
        (1, 2, ["PadicComplexIntegers₃ p →+* PadicComplexIntegers₃ p", "(σC g).restrict"],
         "The action of `g` on the integers of ℂ_p: its action on ℂ_p, restricted."),
        (3, 4, ["norm_σC"],
         "The proof that the action keeps the norm at most 1. Not read."),
    ],
    "PadicHodge.σC": [
        (1, 2, ["ℂ_[p] →+* ℂ_[p]", "UniformSpace.Completion.mapRingHom", "(isometry_gal g).continuous"],
         "The action of `g` on ℂ_p: the extension by continuity of `g` from the algebraic closure to its "
         "completion, `g` being an isometry."),
    ],
    "PadicHodge.pb": [
        (1, 1, ["Classical.epsilon fun x => x.untilt = p"],
         "An element of the tilt whose untilt is `p`, chosen by the axiom of choice: the element usually "
         "written p-flat."),
    ],
    "PadicHodge.instAlgebraPadicIntAinf": [
        (1, 1, ["Algebra ℤ_[p] (Ainf p)", "(zpW p (Fl p)).toAlgebra"],
         "`Ainf` is an algebra over the p-adic integers, through `zpW`."),
    ],
    "PadicHodge.zpW": [
        (1, 2, ["[CharP R p]", "ℤ_[p] →+* WittVector p R", "WittVector.fromPadicInt p"],
         "For a ring `R` of characteristic `p`, the homomorphism from the p-adic integers to the Witt vectors "
         "of `R`: the p-adic integers are the Witt vectors of the integers modulo `p`, which map to `R`."),
    ],
    "PadicHodge.Ainf": [
        (1, 1, ["WittVector p (Fl p)"],
         "`Ainf`: the Witt vectors of the tilt."),
    ],
    "PadicHodge.Fl": [
        (1, 1, ["PreTilt (PadicComplexIntegers₃ p) p"],
         "The tilt of the integers of ℂ_p, in the library's sense: the inverse limit of that ring modulo `p` "
         "under the `p`-th power map."),
    ],
    "PadicHodge.σD": [
        (1, 2, ["BdR p →ₐ[ℤ_[p]] BdR p", "IsLocalization.map", "(σDp g)"],
         "The action of `g` on `BdR`: the map of localisations induced by its action `σDp` on `BdRPlus`."),
        (3, 13, ["gen_σ g a ha", "commutes' a"],
         "The proofs that the action carries generators of the kernel to generators and fixes the p-adic "
         "integers. Not read."),
    ],
    "PadicHodge.instIsLocalizationBdRpDeRhamSubmonoidBdR": [
        (1, 2, ["IsLocalization (deRhamSubmonoid p) (BdR p)"],
         "`BdR` is the localisation of `BdRPlus` at `deRhamSubmonoid`: said by unfolding the library's "
         "definition."),
    ],
    "PadicHodge.σDp": [
        (1, 1, ["BdRPlus p →+* BdRPlus p", "compMap _ _ (extP (σA g)) (ker_σ g)"],
         "The action of `g` on `BdRPlus`: the map of completions induced by its action on `Ainf` with `p` "
         "inverted, which `ker_σ` says respects the ideal completed at."),
    ],
    "PadicHodge.ker_σ": [
        (1, 1, ["kerP p ≤ (kerP p).comap (extP (σA g))"],
         "A theorem: the action of `g` carries the kernel of θ into itself."),
        (2, 12, ["fontaineThetaInvertP", "IsLocalization.ringHom_ext"],
         "Its proof. Not read."),
    ],
    "PadicHodge.extP": [
        (1, 3, ["AinfP p →+* AinfP p", "Submonoid.powers (p : Ainf p)"],
         "An endomorphism of `Ainf` extends to `Ainf` with `p` inverted; the last words are the proof that "
         "powers of `p` go to powers of `p`."),
    ],
    "PadicHodge.σA": [
        (1, 1, ["Ainf p →ₐ[ℤ_[p]] Ainf p", "WittVector.map (σF g)"],
         "The action of `g` on `Ainf`: the map of Witt vectors induced by its action on the tilt."),
    ],
    "PadicHodge.compMap": [
        (1, 2, ["AdicCompletion I R →+* AdicCompletion J S", "AdicCompletion.liftRingHom"],
         "For a homomorphism `f` from `R` to `S` carrying the ideal `I` into `J` (variables of the file), the "
         "induced homomorphism from the `I`-adic completion of `R` to the `J`-adic completion of `S`."),
    ],
    "PadicHodge.factorPow_comp_completionLevel": [
        (1, 2, ["(hle : m ≤ n)", "compLev I J f h n", "compLev I J f h m"],
         "A theorem: the maps `compLev` at two levels agree after reducing from the higher level to the "
         "lower."),
        (3, 9, ["AdicCompletion.induction_on"],
         "Its proof. Not read."),
    ],
    "PadicHodge.compLev": [
        (1, 3, ["AdicCompletion I R →+* S ⧸ J ^ n", "Ideal.quotientMap (J ^ n) f"],
         "The level `n` of the map of completions: from the `I`-adic completion of `R` to `S` modulo the "
         "`n`-th power of `J`, through `R` modulo the `n`-th power of `I`."),
    ],
    "PadicHodge.deRhamSubmonoid": [
        (1, 2, ["Submonoid (BdRPlus p)", "{a | kerP p = span {a}}"],
         "The multiplicative set inverted to make `BdR`: generated by the images in `BdRPlus` of every "
         "element that alone generates the kernel of θ."),
    ],
    "PadicHodge.kerP": [
        (1, 1, ["Ideal (AinfP p)", "RingHom.ker (fontaineThetaInvertP"],
         "The kernel of Fontaine's map θ on `Ainf` with `p` inverted."),
    ],
    "PadicHodge.Bst": [
        (1, 1, ["Polynomial (Bcris p)"],
         "`Bst`: the polynomials in one variable over `Bcris`."),
    ],
    "PadicHodge.Bcris": [
        (1, 1, ["Localization (muMon p)"],
         "`Bcris`: `Acris` with the elements of `muMon` inverted."),
    ],
    "PadicHodge.muMon": [
        (1, 1, ["Submonoid (Acris p)", "Submonoid.closure (muSet p)"],
         "The multiplicative set generated by `muSet`, carried into `Acris`."),
    ],
    "PadicHodge.muSet": [
        (1, 1, ["e.untilt = 1 ∧ e ≠ 1 ∧ y = tm e - 1"],
         "The elements [e] − 1 of `Ainf`, for `e` in the tilt with untilt 1 and `e` not 1: `e` is a "
         "compatible system of p-power roots of unity, not all trivial."),
    ],
    "PadicHodge.tm": [
        (1, 1, ["WittVector.teichmuller p x"],
         "The Teichmüller lift of an element of the tilt, written [x]."),
    ],
    "PadicHodge.Acris": [
        (1, 1, ["PadicCompletionRing₂ p (Acris0 p)"],
         "`Acris`: the p-adic completion of `Acris0`."),
    ],
    "PadicHodge.Acris0": [
        (1, 1, ["Subalgebra (Ainf p) (AinfP p)", "Algebra.adjoin _ (dividedPowerGenerators p)"],
         "The subalgebra of `Ainf` with `p` inverted generated over `Ainf` by the divided-power generators."),
    ],
    "PadicHodge.dividedPowerGenerators": [
        (1, 2, ["θ p x = 0", "(n ! : AinfP p) * y = algebraMap _ _ x ^ n"],
         "The elements `y` with n!·y = x^n for some `x` in the kernel of θ and some `n`: the divided powers "
         "x^n/n! of elements of the kernel."),
    ],
    "PadicHodge.θ": [
        (1, 1, ["Ainf p →+* PadicComplexIntegers₃ p", "WittVector.fontaineTheta"],
         "Fontaine's map θ from `Ainf` to the integers of ℂ_p, the library's."),
    ],
    "PadicHodge.PadicCompletionRing₂": [
        (1, 1, ["AdicCompletion (span {(p : R)}) R"],
         "The p-adic completion of a commutative ring `R`: its completion at the ideal generated by `p`."),
    ],
    "PadicHodge.instAlgebraPadicIntBdR": [
        (1, 2, ["Algebra ℤ_[p] (BdR p)", "algebraMap ℤ_[p] (AinfP p)"],
         "`BdR` is an algebra over the p-adic integers, through `Ainf` with `p` inverted and `BdRPlus`."),
    ],
    "PadicHodge.instAlgebraAinfPBdRp": [
        (1, 2, ["Algebra (AinfP p) (BdRPlus p)", "AdicCompletion (kerP p) (AinfP p)"],
         "`BdRPlus` is an algebra over `Ainf` with `p` inverted, being its completion at the kernel of θ: said "
         "by unfolding the library's definition."),
    ],
    "PadicHodge.instAlgebraBdRpBdR": [
        (1, 1, ["Algebra (BdRPlus p) (BdR p)"],
         "`BdR` is an algebra over `BdRPlus`, being a localisation of it."),
    ],
    "PadicHodge.BdRPlus": [
        (1, 1, ["BDeRhamPlus (PadicComplexIntegers₃ p) p"],
         "`BdRPlus`: the library's ring B_dR⁺ of the integers of ℂ_p."),
    ],
    "PadicHodge.AinfP": [
        (1, 1, ["Localization.Away (p : Ainf p)"],
         "`Ainf` with `p` inverted."),
    ],
    "PadicHodge.instCommRingBdR": [
        (1, 1, ["CommRing (BdR p)"],
         "`BdR` is a commutative ring, being a localisation."),
    ],
    "MainClauses.ArithmeticGeometry.Ring.HasBasis": [
        (1, 1, ["(σ : Γ p → B →ₐ[ℤ_[p]] B)", "(K : PadicCoeffField p)", "(ρ : Γ p → GL (Fin n) (Qp p))"],
         "For a ring `B` over the p-adic integers on which each `g` of `Γ p` acts by σ(g), a field `K` and a "
         "map ρ:"),
        (2, 2, ["∃ W : GL (Fin n) (Qp p ⊗[ℤ_[p]] B)", "∀ g ∈ K.fixingSubgroup",
                "W.val.map (coeffTensorMap (Qp p) (σ g)) = W.val"],
         "there is an invertible matrix `W` over the algebraic closure tensored with `B` such that, for every "
         "`g` fixing `K`, ρ(g) times `W` with σ(g) applied to its entries is `W` again. The columns of `W` are "
         "a basis fixed by the twisted action."),
    ],
    "PadicHodge.coeffTensorMap": [
        (1, 3, ["(f : B →ₐ[ℤ_[p]] B')", "A ⊗[ℤ_[p]] B →ₐ[A] A ⊗[ℤ_[p]] B'", "Algebra.TensorProduct.map"],
         "A homomorphism `f` from `B` to `B'` applied to the second factor of a tensor product with `A`: the "
         "identity tensor `f`."),
    ],
    "PadicHodge.BdR": [
        (1, 1, ["BDeRham (PadicComplexIntegers₃ p) p"],
         "`BdR`: the library's ring B_dR of the integers of ℂ_p."),
    ],
    "PadicHodge.PadicComplexIntegers₃": [
        (1, 1, ["𝓞_ℂ_[p]"],
         "The ring of integers of ℂ_p, the completion of the algebraic closure of the p-adic numbers."),
    ],
    "MainClauses.ArithmeticGeometry.Ring.IsRep": [
        (1, 2, ["structure IsRep : Prop", "FiniteDimensional ℚ_[p] K"],
         "ρ is a representation over `K` (both variables of the file): `K` has finite degree over the p-adic "
         "numbers,"),
        (3, 3, ["ρ (a * b) = ρ a * ρ b"],
         "ρ is multiplicative on the subgroup fixing `K`,"),
        (4, 4, ["ContinuousOn (fun g => (ρ g).val) K.fixingSubgroup"],
         "and ρ is continuous on that subgroup. Nothing is asked of ρ outside it."),
    ],
    "PadicHodge.PadicCoeffField": [
        (1, 1, ["IntermediateField ℚ_[p] (Qp p)"],
         "A field between the p-adic numbers and their algebraic closure."),
    ],
    "PadicHodge.Qp": [
        (1, 1, ["PadicAlgCl p"],
         "The library's algebraic closure of the p-adic numbers. Despite the name it is the closure, not the "
         "p-adic numbers."),
    ],
    "PadicHodge.Γ": [
        (1, 1, ["PadicAlgCl p ≃ₐ[ℚ_[p]] PadicAlgCl p"],
         "The automorphisms of the algebraic closure fixing the p-adic numbers: the absolute Galois group."),
    ],
    "MainClauses.ArithmeticGeometry.Ring.St_words": [
        (1, 1, ["structure St_words : Prop"],
         "The hypothesis of the gate. A bundle of statements, each saying that a word used elsewhere means "
         "what this file spells out:"),
        (2, 5, ["Deg g a b ↔ HasDegree g a b", "algClosureTensorMap f = coeffTensorMap (Qp p) f",
                "PadicHodge.act σ ρ g W"],
         "`Deg` is `HasDegree`; the map `algClosureTensorMap` is `coeffTensorMap`; and the twisted action "
         "`PadicHodge.act` is ρ(g) times `W` with σ(g) applied, the product in `HasBasis`."),
        (6, 6, ["IsRepL K.fixingSubgroup ρ ↔ IsRep K ρ"],
         "`IsRepL` on the subgroup fixing `K` is `IsRep K`."),
        (7, 8, ["Crys K.fixingSubgroup ρ ↔ IsRep K ρ ∧ HasBasis σB K ρ", "SSt K.fixingSubgroup ρ",
                "DeR K.fixingSubgroup ρ"],
         "`Crys`, `SSt` and `DeR` are: a representation over `K` with a basis over `Bcris`, over `Bst`, over "
         "`BdR`. These are the words crystalline, semistable and de Rham."),
        (9, 9, ["PadicHodge.IsWeilDeligneRepOf", "IsWeilDeligneBasis K ρ r N"],
         "`IsWeilDeligneRepOf` is a representation over `K` with `IsWeilDeligneBasis`. The words on the left "
         "of these equivalences are declared outside the 57 and are not read."),
    ],
}


def build():
    return interpreting.build(types.SimpleNamespace(
        ID=ID, GATE=GATE, COUNTS=COUNTS, READ_IN=READ_IN, STATEMENTS=STATEMENTS, SUMMARY=SUMMARY, READING=READING))
