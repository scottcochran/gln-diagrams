"""T47 — A statement interpreted: `ramanujan_conjecture_arthur_form`, each declaration beside a reading.

The gate is stated in 31 declarations, which T37 quotes. Here each is set beside what it says in ordinary
mathematical words. The readings (`READING`) and the cards (`SUMMARY`) are this poster's own; the build checks
only that each reading is still tied to the text it reads (`interpreting.py`)."""
import types

import interpreting

ID, SLUG = "T47", "meant-arthur"
GATE = "ArthurParameters.ramanujan_conjecture_arthur_form"

# What the files say: the declarations quoted, their lines, those read on another poster, the readings; and
# for the gate and each declaration read here its file, line, lines and sha256[:12]. A change means: re-read.
COUNTS = (31, 101, 0, 61)
READ_IN = {}
STATEMENTS = {'ArthurParameters.ramanujan_conjecture_arthur_form': ('GaussianModel/ArthurParameters/Main.lean',
                                                       9,
                                                       1,
                                                       'feed5fb70d68'),
 'ArthurParameters.ArthurRamanujanSplitReductive': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                                    83,
                                                    2,
                                                    '9c7d30ce5fe6'),
 'ArthurParameters.Split.Arthur': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                   75,
                                   5,
                                   '9b6c11d505c8'),
 'ArthurParameters.Split.InSpectrum': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                       69,
                                       5,
                                       '5ce4fab0b9a3'),
 'ArthurParameters.Split.place': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                  45,
                                  4,
                                  '43aed2bfc326'),
 'ArthurParameters.Split.IsPlaneWave': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                        64,
                                        4,
                                        'e7f8ba40009a'),
 'ArthurParameters.Split.IsUnipotent': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                        34,
                                        1,
                                        '7d4b11687deb'),
 'ArthurParameters.Split.hecke': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                  61,
                                  2,
                                  '57ee5f1f5f11'),
 'ArthurParameters.Split.Space': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                  54,
                                  1,
                                  '620711c24cea'),
 'ArthurParameters.Split.integral': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                     58,
                                     2,
                                     'e6b75bf0b840'),
 'ArthurParameters.Split.rational': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                     51,
                                     1,
                                     'bdcca9592d1a'),
 'ArthurParameters.Split.points': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                   32,
                                   1,
                                   '3b02c0a7c2b4'),
 'ArthurParameters.Split.torus': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                  29,
                                  1,
                                  '36b1a1e373c8'),
 'ArthurParameters.Chevalley.Arthur': ('GaussianModel/ArthurParameters/Statement.lean',
                                       77,
                                       4,
                                       '04074c8b2805'),
 'ArthurParameters.Chevalley.InSpectrum': ('GaussianModel/ArthurParameters/Statement.lean',
                                           59,
                                           5,
                                           '0f20eb842115'),
 'ArthurParameters.Chevalley.place': ('GaussianModel/ArthurParameters/Statement.lean', 37, 3, '8766e9873b7b'),
 'ArthurParameters.matrixAt': ('GaussianModel/ArthurParameters/Statement.lean', 18, 7, '93d3d5a9cb3c'),
 'ArthurParameters.adeleAt': ('GaussianModel/ArthurParameters/Statement.lean', 12, 5, 'de4b5e4c3961'),
 'ArthurParameters.Chevalley.IsPlaneWave': ('GaussianModel/ArthurParameters/Statement.lean',
                                            55,
                                            3,
                                            '79be04ed9e02'),
 'ArthurParameters.Chevalley.IsUnipotent': ('GaussianModel/ArthurParameters/Statement/Group.lean',
                                            39,
                                            2,
                                            '248ae19cb853'),
 'ArthurParameters.Chevalley.cochar': ('GaussianModel/ArthurParameters/Statement/Group.lean',
                                       36,
                                       2,
                                       'fd9d311ececd'),
 'ArthurParameters.Chevalley.hecke': ('GaussianModel/ArthurParameters/Statement.lean', 52, 2, '57ee5f1f5f11'),
 'ArthurParameters.Chevalley.Space': ('GaussianModel/ArthurParameters/Statement.lean', 45, 1, '620711c24cea'),
 'ArthurParameters.Chevalley.integral': ('GaussianModel/ArthurParameters/Statement.lean',
                                         49,
                                         2,
                                         'e6b75bf0b840'),
 'ArthurParameters.Chevalley.rational': ('GaussianModel/ArthurParameters/Statement.lean',
                                         42,
                                         1,
                                         'bdcca9592d1a'),
 'ArthurParameters.Chevalley.points': ('GaussianModel/ArthurParameters/Statement/Group.lean',
                                       34,
                                       1,
                                       '1397f728d389'),
 'ArthurParameters.Chevalley.exp': ('GaussianModel/ArthurParameters/Statement/Group.lean',
                                    28,
                                    2,
                                    '3f3f856c90e5'),
 'ArthurParameters.HasArthurForm': ('GaussianModel/ArthurParameters/Statement.lean', 67, 6, '85d74221c700'),
 'ArthurParameters.Split': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                            15,
                            10,
                            '4e1c787fea54'),
 'ArthurParameters.Chevalley': ('GaussianModel/ArthurParameters/Statement/Group.lean',
                                15,
                                10,
                                '6041eb62c139'),
 'ArthurParameters.Datum': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 11, 3, '380804d5a2dd'),
 'ArthurParameters.Cartan': ('GaussianModel/ArthurParameters/Statement/Group.lean', 9, 3, '82358d66e59f')}

SUMMARY = [
    ("In a paragraph: the poster's reading", "amber", [
        "A group is given here by hand. Take a finite Cartan matrix `C`, a lattice of weights on a finite set "
        "`n`, and integer matrices `e i`, `f i` that shift weights by the simple roots, satisfy the relation "
        "[e_i, f_j] = δ_ij·h_i and have integral divided powers. The group over a ring `R` is the subgroup of "
        "GL_n(R) generated by the exponentials exp(c·e_i) and exp(c·f_i). The split version adds a torus of its "
        "own rank through a root datum.",
        "For a number field `E` the adelic points act on their quotient by the rational points. A family `g` of "
        "nonzero complex numbers is **in the spectrum** at a finite place `v` when there are an invariant "
        "measure on that quotient and functions of L² norm 1, fixed by the integral points at `v`, that are "
        "eigenfunctions of every Hecke operator at `v` up to any ε, with the eigenvalues of the plane wave of "
        "parameters `g`.",
        "**The statement:** for a Chevalley group every such `g` has Arthur form: g_i = u_i·(√q)^(d_i), where"
        " q is the norm of `v`, each u_i has absolute value 1, and the integers d_i are the weights of an "
        "sl₂-triple in the complex Lie algebra of the dual type, a triple fixed by an automorphism that "
        "scales the generators by the u_i. For a split group the form is asked of the products of the g_k to "
        "the powers of the `i`-th coroot, not of `g` itself, and a first clause comes before it: the product "
        "of the g_k to the powers μ_k has absolute value 1 for every `μ` orthogonal to the roots.",
    ]),
    ("Beside the conjecture it is named for: the poster's reading", "blue", [
        "The Ramanujan conjecture in Arthur's form, as it is usually told: the Satake parameter of an unramified "
        "local component of a representation occurring in L² of an adelic quotient is a unitary element times "
        "the image of diag(√q, 1/√q) under a homomorphism of SL₂ into the dual group; when that homomorphism is "
        "trivial the component is tempered. This sentence is the poster's, from no source read at build time.",
        "**The text has that shape.** The automorphism `s` is the unitary element, the triple `h`, `e`, `f` is "
        "the SL₂, the transposed Cartan matrix `C.Aᵀ` is the dual type, and the exponents `d i` are how `h` "
        "pairs with the simple roots.",
        "**Where the text is specific.** \"Occurring in L²\" is approximate Hecke eigenfunctions for any "
        "invariant probability measure on the quotient (any σ-finite one in the split case). Only parameters "
        "seen by vectors fixed by the integral points are covered. The group is the one generated by root "
        "subgroups in a given faithful representation.",
        "**What is not said here.** That the text is the conjecture as a specialist would state it. This "
        "poster lays the two side by side and no more.",
    ]),
    ("What the poster did not read", "grey", [
        "The library's own definitions are read by their names: `IsFiniteCartan`, `LieAlgebra.Basis` and its "
        "fields `A`, `e`, `f`, `HeightOneSpectrum`, the adele ring `𝔸[E]`, `eLpNorm`, `SMulInvariantMeasure`. "
        "Their sources are not read by any poster (`PLAN.md`).",
        "The second statement about the same groups, `generic_tempered_of_iwahori_fixed`, is read on `T48`; "
        "it shares 20 of these declarations.",
        "`T37` quotes the same text without readings and says what the library's part is made of.",
    ]),
]

READING = {
    "ArthurParameters.ramanujan_conjecture_arthur_form": [
        (1, 1, ["ramanujan_conjecture_arthur_form : ArthurRamanujanSplitReductive"],
         "The gate asserts one proposition, `ArthurRamanujanSplitReductive`, with no hypotheses."),
    ],
    "ArthurParameters.ArthurRamanujanSplitReductive": [
        (1, 1, ["(ι n : Type)", "(C : Cartan ι)"],
         "For every finite set `ι` (the simple roots), every finite set `n` (a basis of the representation the "
         "group is written in) and every finite Cartan matrix `C` on `ι`:"),
        (2, 2, ["∀ G : Chevalley C n, G.Arthur", "(D : Datum C κ) (G : Split D n), G.Arthur"],
         "every Chevalley group `G` of type `C` on `n` satisfies `G.Arthur`; and for every finite set `κ` and "
         "every root datum `D` of type `C` and rank `κ`, every split group `G` with that datum satisfies "
         "`G.Arthur`."),
    ],
    "ArthurParameters.Split.Arthur": [
        (1, 2, ["[NumberField E]", "(v : HeightOneSpectrum (𝓞 E))", "(g : κ → ℂˣ)", "G.InSpectrum v g"],
         "The property of a split group `G`: for every number field `E`, every finite place `v` of `E` and "
         "every family `g` of nonzero complex numbers, one for each coordinate of the torus, that is in the "
         "spectrum at `v`, two things hold."),
        (3, 3, ["D.root i ⬝ᵥ μ = 0", "‖∏ k, (g k : ℂ) ^ μ k‖ = 1"],
         "First: for every integer vector `μ` orthogonal to every root, the product of the g_k^(μ_k) has "
         "absolute value 1. The part of the parameter the roots do not see is unitary."),
        (4, 5, ["[LieAlgebra ℂ L]", "(b : LieAlgebra.Basis ι H)", "b.A = C.Aᵀ", "HasArthurForm b v.asIdeal.absNorm",
                "∏ k, g k ^ D.coroot i k"],
         "Second: for every finite-dimensional complex Lie algebra `L` with a subalgebra `H` and a basis `b` in "
         "the library's sense whose Cartan matrix is the transpose of `C` (the dual type), the numbers "
         "∏_k g_k^(coroot i k), one for each simple root `i`, have Arthur form with q the norm of `v`."),
    ],
    "ArthurParameters.Split.InSpectrum": [
        (1, 2, ["(m : Measure (G.Space E))", "SigmaFinite m", "SMulInvariantMeasure (G.points 𝔸[E])",
                "G.IsPlaneWave v g f"],
         "`g` is in the spectrum at `v`: there are a measure `m` on the adelic quotient, σ-finite and invariant "
         "under the adelic points, and a function `f` on the local group that is the plane wave of parameters "
         "`g`, such that"),
        (3, 4, ["∀ S : Finset", "∀ ε > 0", "eLpNorm ψ 2 m = 1", "∀ k ∈ G.integral v"],
         "for every finite set `S` of elements of the local group and every ε there is a measurable function ψ "
         "on the quotient, of L² norm 1 and unchanged by the integral points at `v`,"),
        (5, 5, ["G.hecke v x", "G.hecke v x f * ψ ω", "< ε"],
         "that every Hecke operator indexed by `x` in `S` sends to within ε, in L² norm, of ψ times the number "
         "the same operator gives on `f` at the identity coset. ψ is an eigenfunction up to ε, with the "
         "eigenvalues of the plane wave."),
    ],
    "ArthurParameters.Split.place": [
        (1, 1, ["G.points (v.adicCompletion E) →* G.points 𝔸[E]"],
         "The homomorphism from the group over the completion at `v` into the group over the adeles."),
        (2, 4, ["matrixAt v", "codRestrict"],
         "It is `matrixAt v` on matrices, restricted; the rest of these lines is the proof that a generator "
         "of the local group goes to a generator of the adelic one. The proof is not read."),
    ],
    "ArthurParameters.Split.IsPlaneWave": [
        (1, 1, ["(g : κ → ℂˣ)", "(f : G.points (v.adicCompletion E) → ℂ)"],
         "A condition on a complex function `f` on the local group, for parameters `g`."),
        (2, 2, ["∃ ρ : ι → ℝ", "∑ i, ρ i * C.A i j = 1"],
         "There are real numbers ρ_i with Σ_i ρ_i·C_ij = 1 for every `j`: a vector that pairs to 1 with each "
         "column of the Cartan matrix, in the role of the half-sum of positive roots."),
        (3, 4, ["G.IsUnipotent u", "Valued.v ϖ.1 = WithZero.exp (-1 : ℤ)", "u * G.torus (ϖ ^ μ ·) * k.1",
                "(v.asIdeal.absNorm : ℝ)"],
         "Whenever x = u·t·k with `u` unipotent, `t` the torus element with coordinates ϖ^(μ_k) for a "
         "uniformiser ϖ and integers μ, and `k` integral, then f(x) is ∏ g_i^(μ_i) divided by the norm of `v` "
         "to the power Σ_i ρ_i·⟨root i, μ⟩. So `f` is fixed on the left by unipotents, on the right by the "
         "integral points, and is a character twisted by ρ on the torus."),
    ],
    "ArthurParameters.Split.IsUnipotent": [
        (1, 1, ["g ∈ G.points R", "AddSubsemigroup.closure (Set.range D.root)"],
         "`g` is in the group, and wherever `g − 1` has a nonzero entry at (a, b) the difference of the "
         "weights of `a` and `b` is a sum of one or more roots of the datum. The poster reads: upper "
         "unipotent for the order the roots give."),
    ],
    "ArthurParameters.Split.hecke": [
        (1, 2, ["∑ᶠ y ∈ MulAction.orbit (G.integral v)", "f y.out"],
         "The Hecke operator of `x` applied to `f`, as a number: the sum of `f` over one representative of "
         "each coset of the integral subgroup in the orbit of the coset of `x` under that subgroup. A sum "
         "over the single cosets in a double coset."),
    ],
    "ArthurParameters.Split.Space": [
        (1, 1, ["G.points 𝔸[E] ⧸ G.rational E"],
         "The adelic points modulo the rational points."),
    ],
    "ArthurParameters.Split.integral": [
        (1, 2, ["v.adicCompletionIntegers E", "subgroupOf"],
         "The integral points at `v`: the group over the ring of integers of the completion, carried into "
         "the group over the completion."),
    ],
    "ArthurParameters.Split.rational": [
        (1, 1, ["(G.points E).map", "algebraMap E 𝔸[E]"],
         "The rational points: the group over `E`, carried into the group over the adeles of `E`."),
    ],
    "ArthurParameters.Split.points": [
        (1, 1, ["Subgroup (GL n R)", "Set.range G.torus", "exp (G.e i) c", "exp (G.f i) c"],
         "The group over a ring `R`: the subgroup of GL_n(R) generated by the torus and by the exponentials "
         "exp(c·e_i) and exp(c·f_i), for every `i` and every `c` in `R`."),
    ],
    "ArthurParameters.Split.torus": [
        (1, 1, ["(z : κ → Rˣ)", "∏ k, z k ^ G.wt a k"],
         "The torus element with coordinates `z`: the diagonal matrix whose entry at `a` is the product of "
         "the z_k to the powers the weight of `a` gives."),
    ],
    "ArthurParameters.Chevalley.Arthur": [
        (1, 2, ["[NumberField E]", "(g : ι → ℂˣ)", "G.InSpectrum v g"],
         "The property of a Chevalley group `G`: for every number field `E`, finite place `v` and family `g` "
         "of nonzero complex numbers, one for each simple root, that is in the spectrum at `v`,"),
        (3, 4, ["b.A = C.Aᵀ", "HasArthurForm b v.asIdeal.absNorm g"],
         "and every finite-dimensional complex Lie algebra `L` with a subalgebra `H` and a basis `b` whose "
         "Cartan matrix is the transpose of `C`: `g` has Arthur form with q the norm of `v`."),
    ],
    "ArthurParameters.Chevalley.InSpectrum": [
        (1, 2, ["IsProbabilityMeasure m", "SMulInvariantMeasure (G.points 𝔸[E])", "G.IsPlaneWave v g f"],
         "As for the split group, with one change: the invariant measure `m` on the adelic quotient is a "
         "probability measure. `f` is the plane wave of parameters `g`, and"),
        (3, 5, ["∀ S : Finset", "eLpNorm φ 2 m = 1", "G.hecke v x f * φ ω", "< ε"],
         "for every finite set `S` and every ε there is a measurable φ of L² norm 1, unchanged by the integral "
         "points at `v`, that each Hecke operator of `S` sends to within ε of φ times its value on `f`."),
    ],
    "ArthurParameters.Chevalley.place": [
        (1, 1, ["G.points (v.adicCompletion E) →* G.points 𝔸[E]"],
         "The homomorphism from the group over the completion at `v` into the group over the adeles."),
        (2, 3, ["matrixAt v", "matrixAt_exp v"],
         "It is `matrixAt v` restricted, with the proof that an exponential goes to an exponential. The proof "
         "is not read."),
    ],
    "ArthurParameters.matrixAt": [
        (1, 2, ["GL n (v.adicCompletion E) →* GL n 𝔸[E]", "1 + (h - 1).map (adeleAt v)"],
         "From invertible matrices over the completion at `v` to invertible matrices over the adeles: `h` "
         "goes to the matrix that is `h` at `v` and the identity at every other place, written as 1 plus "
         "`h − 1` placed at `v`."),
        (3, 7, ["map_one'", "map_mul'", "noncomm_ring"],
         "The proofs that this respects 1 and products. Not read."),
    ],
    "ArthurParameters.adeleAt": [
        (1, 2, ["v.adicCompletion E →ₙ+* 𝔸[E]", "RestrictedProduct.single"],
         "From the completion at `v` to the adeles, additive and multiplicative but not sending 1 to 1: `x` "
         "goes to the adele that is `x` at `v` and 0 at every other place, the infinite ones included."),
        (3, 5, ["map_zero'", "map_add'", "map_mul'"],
         "The proofs that this respects 0, sums and products. Not read."),
    ],
    "ArthurParameters.Chevalley.IsPlaneWave": [
        (1, 1, ["(g : ι → ℂˣ)", "(f : G.points (v.adicCompletion E) → ℂ)"],
         "A condition on a complex function `f` on the local group, for parameters `g`."),
        (2, 3, ["G.IsUnipotent u", "u * G.cochar μ ϖ * k.1", "∏ i, (g i / v.asIdeal.absNorm : ℂ) ^ μ i"],
         "Whenever x = u·μ(ϖ)·k with `u` unipotent, μ a cocharacter given by integers μ_i, ϖ a uniformiser "
         "and `k` integral, then f(x) = ∏ (g_i / Nv)^(μ_i), with Nv the norm of `v`."),
    ],
    "ArthurParameters.Chevalley.IsUnipotent": [
        (1, 2, ["g ∈ G.points R", "AddSubsemigroup.closure (Set.range fun i => C.A i)"],
         "`g` is in the group, and wherever `g − 1` has a nonzero entry at (a, b) the difference of the "
         "weights of `a` and `b` is a sum of one or more rows of the Cartan matrix, which are the simple "
         "roots in these coordinates."),
    ],
    "ArthurParameters.Chevalley.cochar": [
        (1, 2, ["(μ : ι → ℤ) (z : Rˣ)", "z ^ (G.wt a ⬝ᵥ μ)"],
         "The cocharacter μ at `z`: the diagonal matrix whose entry at `a` is `z` to the power the weight of "
         "`a` pairs with μ."),
    ],
    "ArthurParameters.Chevalley.hecke": [
        (1, 2, ["∑ᶠ y ∈ MulAction.orbit (G.integral v)", "f y.out"],
         "The Hecke operator of `x` applied to `f`, as for the split group: the sum of `f` over the single "
         "cosets of the integral subgroup in the double coset of `x`."),
    ],
    "ArthurParameters.Chevalley.Space": [
        (1, 1, ["G.points 𝔸[E] ⧸ G.rational E"],
         "The adelic points modulo the rational points."),
    ],
    "ArthurParameters.Chevalley.integral": [
        (1, 2, ["v.adicCompletionIntegers E", "subgroupOf"],
         "The integral points at `v`: the group over the ring of integers of the completion, inside the "
         "group over the completion."),
    ],
    "ArthurParameters.Chevalley.rational": [
        (1, 1, ["(G.points E).map", "algebraMap E 𝔸[E]"],
         "The rational points: the group over `E`, inside the group over the adeles."),
    ],
    "ArthurParameters.Chevalley.points": [
        (1, 1, ["Subgroup (GL n R)", "exp (G.e i) c", "exp (G.f i) c"],
         "The group over a ring `R`: the subgroup of GL_n(R) generated by the exponentials exp(c·e_i) and "
         "exp(c·f_i). There is no torus among the generators."),
    ],
    "ArthurParameters.Chevalley.exp": [
        (1, 2, ["(X : Matrix n n ℤ) (c : R)", "Finset.range (Fintype.card n)", "(x / k ! : ℤ)"],
         "The exponential of c·X for an integer matrix `X`: the sum over `k` below the size of `n` of c^k "
         "times X^k with every entry divided by k! as an integer. It is the usual series when the entries "
         "of X^k are divisible by k!, which the fields `dvd_e` and `dvd_f` say, and X^k vanishes from the "
         "size of `n` on for a nilpotent `X`; the text does not say `X` is nilpotent here."),
    ],
    "ArthurParameters.HasArthurForm": [
        (1, 1, ["(b : LieAlgebra.Basis ι H)", "(q : ℕ)", "(g : ι → ℂˣ)"],
         "A condition on nonzero complex numbers `g`, one for each simple root, a natural number `q`, and a "
         "complex Lie algebra `L` with a subalgebra `H` and a basis `b` in the library's sense."),
        (2, 2, ["(s : L ≃ₗ⁅ℂ⁆ L)", "(u : ι → ℂ)", "(d : ι → ℤ)", "(h e f : L)"],
         "There are an automorphism `s` of the Lie algebra, complex numbers u_i, integers d_i and three "
         "elements `h`, `e`, `f` of `L` such that:"),
        (3, 3, ["‖u i‖ = 1", "s (b.e i) = u i • b.e i", "(u i)⁻¹ • b.f i"],
         "each u_i has absolute value 1, and `s` multiplies the generator e_i by u_i and f_i by its inverse: "
         "`s` is a unitary element of the torus acting on the Lie algebra;"),
        (4, 4, ["h ∈ H", "⁅h, b.e i⁆ = d i • b.e i"],
         "`h` lies in `H` and acts on e_i by the integer d_i;"),
        (5, 5, ["⁅h, e⁆ = 2 • e", "⁅e, f⁆ = h", "s e = e ∧ s f = f"],
         "`h`, `e`, `f` satisfy the relations of sl₂, and `s` fixes `e` and `f`;"),
        (6, 6, ["g i = u i * (√q : ℝ) ^ d i"],
         "and g_i = u_i·(√q)^(d_i) for every `i`."),
    ],
    "ArthurParameters.Split": [
        (1, 1, ["structure Split (D : Datum C κ) (n : Type)"],
         "A split group with root datum `D`, written on the finite set `n`. Its data:"),
        (2, 3, ["wt : n → κ → ℤ", "Submodule.span ℤ (Set.range wt) = ⊤"],
         "a weight in ℤ^κ for each element of `n`, the weights together spanning ℤ^κ;"),
        (4, 6, ["(e f : ι → Matrix n n ℤ)", "wt a = wt b + D.root i", "wt a = wt b - D.root i"],
         "integer matrices e_i and f_i for each simple root: an entry of e_i is nonzero only where it raises "
         "the weight by the root `i`, an entry of f_i only where it lowers it by that root;"),
        (7, 7, ["e i * f j - f j * e i", "diagonal (wt · ⬝ᵥ D.coroot i)"],
         "the commutator of e_i and f_j is zero for `i` and `j` different, and for `i` equal to `j` is the "
         "diagonal matrix of the pairings of the weights with the coroot `i`;"),
        (8, 9, ["(k ! : ℤ) ∣ (e i ^ k) a b", "(k ! : ℤ) ∣ (f i ^ k) a b"],
         "every entry of the `k`-th power of e_i and of f_i is divisible by k!: the divided powers are "
         "integral;"),
        (10, 10, ["B.PosDef", "(e i)ᵀ * B = B * f i"],
         "and there is a positive definite integer matrix `B` for which the transpose of e_i is f_i."),
    ],
    "ArthurParameters.Chevalley": [
        (1, 1, ["structure Chevalley (C : Cartan ι) (n : Type)"],
         "A Chevalley group of type `C`, written on the finite set `n`. Its data:"),
        (2, 3, ["wt : n → ι → ℤ", "Submodule.span ℤ (Set.range wt) = ⊤"],
         "a weight in ℤ^ι for each element of `n`, one coordinate for each simple root, the weights together "
         "spanning ℤ^ι;"),
        (4, 6, ["(e f : ι → Matrix n n ℤ)", "wt a = wt b + C.A i", "wt a = wt b - C.A i"],
         "integer matrices e_i and f_i: an entry of e_i is nonzero only where it raises the weight by the "
         "row `i` of the Cartan matrix, an entry of f_i only where it lowers it by that row;"),
        (7, 7, ["e i * f j - f j * e i", "diagonal (wt · i)"],
         "the commutator of e_i and f_j is zero for `i` and `j` different, and for `i` equal to `j` is the "
         "diagonal matrix of the `i`-th coordinates of the weights;"),
        (8, 9, ["(k ! : ℤ) ∣ (e i ^ k) a b", "(k ! : ℤ) ∣ (f i ^ k) a b"],
         "the divided powers of e_i and f_i are integral;"),
        (10, 10, ["B.PosDef", "(e i)ᵀ * B = B * f i"],
         "and there is a positive definite integer matrix `B` for which the transpose of e_i is f_i."),
    ],
    "ArthurParameters.Datum": [
        (1, 3, ["(root coroot : ι → κ → ℤ)", "root i ⬝ᵥ coroot j = C.A i j"],
         "A root datum of type `C` and rank `κ`: a root and a coroot in ℤ^κ for each `i`, with the pairing of "
         "the root `i` and the coroot `j` equal to the entry C_ij."),
    ],
    "ArthurParameters.Cartan": [
        (1, 3, ["A : Matrix ι ι ℤ", "A.IsFiniteCartan"],
         "A Cartan matrix on `ι`: an integer matrix `A` that the library's `IsFiniteCartan` holds of. The "
         "poster reads that name as: a Cartan matrix of finite type."),
    ],
}


def build():
    return interpreting.build(types.SimpleNamespace(
        ID=ID, GATE=GATE, COUNTS=COUNTS, READ_IN=READ_IN, STATEMENTS=STATEMENTS, SUMMARY=SUMMARY, READING=READING))
