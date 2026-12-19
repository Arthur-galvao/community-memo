---
titulo: "P = NP via Hopf S³ e compactness (Nielsen & Semita) — VERIFICAÇÃO"
autor: "@QualiaQuanta"
rede: X
data: 2026-12-09
area: matematica-e-ciencia
url: https://x.com/QualiaQuanta/status/2130524414672339132
veredito: refutado
tags: [post, rede/x, area/matematica-e-ciencia, veredito/refutado, relevancia/alta]
---
# P = NP via Hopf S³ e compactness (Nielsen & Semita) — VERIFICAÇÃO

**@QualiaQuanta** · 2026-12-09 · [post original](https://x.com/QualiaQuanta/status/2130524414672339132) · ❤ 244 · 🔖 200

## Resumo
Nielsen & Semita reivindicam prova completa de P = NP codificando 3-CNF satisfatível em S³ (fibras de Hopf), usando Niven + Peter–Weyl para cobrir pontos de fronteira e compactness para obter estágio uniforme de Levin. Verificação completa abaixo: o passo central (NoBoundaryEscape) é equivalente à conclusão e não é certificado pelo Lean.

## Avaliação
- **Veredito:** refutado — Advertência: preprint não revisado por pares; Lean paramétrico prova apenas NoBoundaryEscape ⇒ P = NP, e o próprio arquivo admite que a geometria (`haar_contraction`) não foi certificada. Críticas nomeadas no fio identificam θ→0 em pontos-limite e o contraexemplo (0,1]⊂[0,1].
- **Relevância:** alta
- **Próximo passo:** Não usar como evidência de P=NP. Opcional: ler §7 Step 10 e o Thm 5.4 para ver a equivalência NoBoundaryEscape ⇔ UniformCollapse.

## Verificação — P = NP (análise completa)

### Alegação exata
- **Claim:** prova completa de **P = NP** (não P≠NP, não lower bound parcial): por Cook–Levin basta SAT ∈ P; codifica 3-CNF satisfatível em S³ via fibração de Hopf U(1)↪S³→CP¹ (incidência cláusula-variável → base S², Levin time-rank → setor de carga/fibra); estágios de Levin viram abertos aninhados Ũ_k sobre o fecho compacto F ⊆ S³; holonomia irracional (Niven: cos = 1/3, 2/3 ∉ {0,±1/2,±1} ⇒ α/π ∉ ℚ) + Peter–Weyl ⇒ operador de Haar T_x|H≥1 = 0, |λ(x)| = 0 < 1; daí cada ponto de fronteira estaria coberto por algum Ũ_k (NoBoundaryEscape); compactness + nesting ⇒ 1 estágio K ⇒ runtime K(n+1)^K polinomial ⇒ SAT ∈ P ⇒ P = NP.
- **Fonte primária:** preprint **“P = NP in Logic: No Escape from Boundaries on Compact Spaces”**, Jenny Lorraine Nielsen & Lu Semita, dez/2026 — [PhilPapers NIEPND](https://philpapers.org/rec/NIEPND) / [PhilArchive NIENEF](https://philarchive.org/archive/NIENEF) / [GitHub (tex/pdf/lean)](https://github.com/startigerjln/P-vs-NP-where-P-NP---Nielsen-with-work-from-Semita). **Não é arXiv; não é peer-reviewed.**

### Por que não é uma prova (evidência específica a esta alegação)
1. **O Lean prova só a implicação condicional, não a geometria.** O próprio arquivo Lean admite (§13): “The kernel did NOT certify the geometric claim that `haar_contraction` … holds for 3-SAT on S³”, e `StandardTM_compact_discharge` recebe como **parâmetros** `h_cl` (Cook–Levin), `h_br` (ponte de Levin), `E/C/H/S` e `haar : ∀ x∈F fronteira, eigMod x < 1`. H_cl/C/H são estruturas *postuladas* (SATEncoding/HopfCharge/ContractionSpectrum), não instâncias construídas e verificadas: `charge_in_stage` e `contraction_gives_charge` são campos da estrutura — i.e., a ponte “contração espectral ⇒ pertencer a um estágio de runtime” entra como hipótese assumida, exatamente o passo disputado.
2. **NoBoundaryEscape ≡ conclusão por construção do próprio paper.** Thm 5.4 do preprint: ¬UniformCollapse ⇒ ∃ ponto de fronteira escapando todos os Ũ_k; e NoBoundaryEscape ⇒ UniformCollapse. Ou seja, estabelecer NoBoundaryEscape é equivalente a provar o bound uniforme — não um lema geométrico independente. O passo que faltava era justamente esse.
3. **Step 10 / fronteira falha (críticas nomeadas no fio do post):** com ι(φ)=(e^{iθ}w₁,e^{iθ}w₂), θ=(π/2)·2⁻ʳ: se r(φ)→∞ ao longo de sequência, o ponto limite tem θ=0 e **não está em nenhum Ũ_k** (Kika Hotta @vienna_cat55) — a cadeia de holonomia em L²(S¹) nunca computa θ(x). Contraexemplo elementar (@ariesyuangga): aberto denso (0,1] em [0,1] não cobre o ponto limite 0; compactness só extrai subcobertura finita *depois* que todo ponto está coberto. Johny (@johny698538): “all the difficulty sits in one premise… equivalent to the conclusion”. Cameron Emery: “Lean formalization only checks the trivial implication (NoBoundaryEscape ⇒ P = NP)… would equally ‘prove’ all satisfiable 3-CNF formulas have bounded length” — teste de troca de rank (@jared_codling): trocar Levin rank por nº de cláusulas faz o mesmo maquinário “provar” um bound uniforme sem conteúdo de complexidade.
4. **Sem endosso:** nenhuma verificação independente por especialista em complexidade foi localizada até 2026-12-09.

### Veredito desta nota
`refutado` no sentido operacional “**não é prova aceita; o passo central é assumido/equivalente à conclusão e o Lean não certifica a geometria**” — confiança **alta (≈90%)** de que não é resolução válida de P vs NP. Não afirma ter provado P≠NP. Vale como caso de estudo (Lean paramétrico que parece provar teorema aberto; como não cair no mesmo padrão ao avaliar claims de labs/papers).

## Texto original
> We prove P = NP.
>
> By Cook–Levin completeness, it suffices to show SAT ∈ P. By Levin's universal search, every satisfiable 3-CNF formula φ belongs to some polynomial-time budget stage U_k. The question is whether a single stage K works for all formulas simultaneously — the quantifier reversal ∀φ ∃k → ∃K ∀φ.
>
> We encode the satisfiable 3-CNF formulas into the compact 3-sphere S³ via the Hopf charge bundle U(1) ↪ S³ → CP¹, mapping clause-variable incidence to position and Levin time-rank to charge sector. The closure F of the encoded image is a compact subset of S³, and the Levin budget stages lift to a nested family of open sets {Ũ_k} covering F.
>
> The stabilizer of each base point in S² under the U(2)-action is a compact torus Stab(π(x)) ≅ U(1) × U(1). At each boundary point x ∈ F not in the encoded image, the holonomy produces a boundary representation ρ_x with no nonzero invariant vectors on H_{≥1} (the clause-variable density forces irrational holonomy angle α/π ∉ ℚ, by Niven's theorem). The Haar averaging operator T_x = ∫G ρ_x(g) dμ(g) projects onto this trivial invariant subspace (Peter–Weyl), giving T_x|{H_{≥1}} = 0 and |λ(x)| = 0 < 1. By the Archimedean property, the vanishing eigenvalue modulus places x into every finite charge sector, hence into the open cover ⋃_k Ũ_k. Combined with Levin exhaustiveness for image points, every point of F lies in some open stage.
> Compactness of F ⊆ S³ extracts a finite subcover. Nesting collapses the finite subcover to a single stage Ũ_K. This gives ∀φ, φ ∈ U_K — the uniform polynomial bound. Stage K yields runtime K(n+1)^K, which is polynomially bounded. Therefore SAT ∈ P, and by Cook–Levin, P = NP.
> The proof is accompanied by a Lean 4 + Mathlib formalization (50 theorems, zero sorry, zero custom axioms). The main theorem StandardTM_compact_discharge has return type PEqNP StandardTMModel — the Lean type that IS P = NP — with an explicit polynomial bound K(n+1)^K. Its parameters fall into three categories: (a) Cook–Levin completeness (1971) and Levin's universal search bridge (1973) — standard complexity-theoretic results requiring Turing machine simulation formalization; (b) the geometric encoding structures (SATEncoding, CompactClosure, HopfCharge, ContractionSpectrum) — constructed in §7 from the Hopf charge bundle; (c) the boundary contraction hypothesis |λ(x)| < 1 — discharged in §7 from published theorems. The Lean kernel certifies the complete deductive chain: given these premises, P = NP follows. All 50 theorems depend only on propext, Classical.choice, Quot.sound.
> Kernel-checked in the Lean file: Niven's theorem (niven_theorem, proved from scratch via scaled Chebyshev polynomials and the rational root theorem); the holonomy chain (sat3_holonomy_contraction: rational cosines outside {0, ±1/2, ±1} → Niven → irrational α/π → Peter–Weyl → T_x = 0 → eigMod = 0 < 1); the concrete cosine values 1/3 and 2/3 from clause-variable incidence verified as outside the Niven set; and anti-circularity controls certifying that the reduction is non-vacuous (the control cover on ℕ provably does not collapse). Semita's Certificate Absence theorem (zero axioms) establishes that the kernel's non-certification of a proposition neither proves nor refutes it; the parametric form is the only honest form for a machine-checked proof of an open conjecture.

---
Mapa: [Matemática, prova formal e ciência](../../Mapas/matematica-e-ciencia.md) · [Início](../../README.md)
