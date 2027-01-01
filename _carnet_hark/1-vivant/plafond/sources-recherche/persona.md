Page image: https://arxiv.org/abs/2609.30492v1/Design_Framework.png

Breaking Homogeneity: Diversifying Persona Sets for Creative LLM Outputs

 arXiv:2609.30492v1 [cs.CL] 24 Sep 2026

# Breaking Homogeneity: Diversifying Persona Sets for Creative LLM Outputs

 Sang Bin Moon Affiliation: School of Electrical and Computer Engineering Affiliation: Purdue University Affiliation: West Lafayette, IN 47909, USA Email: moon182@purdue.edu Nicole Cho Daniel Borrajo & Sumitra Ganesh Affiliation: J.P. Morgan AI Research Affiliation: New York, NY 10172, USA Affiliation: {nicole.cho, daniel.borrajo, Email: sumitra.ganesh}@jpmorgan.com Abolfazl Hashemi Affiliation: School of Electrical and Computer Engineering Affiliation: Purdue University Affiliation: West Lafayette, IN 47909, USA Email: abolfazl@purdue.edu 

###### Abstract

Language models often produce homogeneous responses to open-ended tasks; such homogeneity can spawn groupthink—the convergence of ideas toward a singular and potentially suboptimal decision. We formulate persona diversification as a set-level conditioning problem and study two orthogonal design choices: selecting versus generating personas, and space-filling versus frontier-seeking diversity. We instantiate this design space with four methods spanning coverage and dispersion subset selections, uniform-coverage sampling, and evolutionary persona generation. Evaluations on the Alternative Uses Task (AUT), Infinity-Chat, and Divergent Association Task (DAT) show the benefits of the proposed methods across tasks and creativity objectives. On AUT, evolutionary persona generation increases response diversity by 78.8%, originality by 26.1%, flexibility by 49.5%, and holistic creativity by 13.9% over task-only prompting, while maintaining 98.5% validity; on Infinity-Chat, it nearly doubles persona-induced response separation relative to random personas. Moreover, evolutionary personas compose with creativity-optimized prompting, further increasing its response diversity by 18.6% and creativity by 6.3%. These results establish persona-set geometry as a task-agnostic mechanism for eliciting divergent LLM outputs, and support persona diversification as a reusable complement to prompt optimization.

## 1 Introduction

Homogeneity in Large Language Model (LLM) outputs, specifically those that pertain to a narrow subset of WEIRD (Western, Educated, Industrialized, Rich, and Democratic) responses, severely limits the potential of LLMs (Anthis et al., 2025) and engenders a problematic artificial hivemind (Jiang et al., 2026). This homogeneity is known to be spawned by the RLHF fine-tuning pipeline endemic to frontier models (Kirk et al., 2024; West & Potts, 2025); such homogeneity not only stifles creativity but also creates systematic risks of groupthink. For example, relying on LLMs for investment recommendations can engender similar or identical advice across independent teams - which results in compounded risk (IMF, 2024; BIS, 2024).

Conditioning a language model on a persona, defined as the societal, biological, and personal traits of the human user, has been presented as a potential lever for steering behavior and eliciting distinct perspectives (Choi & Li, 2024; Ge et al., 2024). However, empirically measuring the impact of diverse personas on the model’s creative ability to generate divergent solutions for the same task is relatively understudied (Paglieri et al., 2026). We observe three gaps in current research: first, the limited breadth of evolutionary methods that truly make a set of personas diverse; second, the underexplored notions of what actually makes a set of personas diverse and a set of outputs creative; and third, the understudied realm of whether a set of diverse personas can trigger the model’s divergent trajectories to generate more creative outputs.

In this work, we utilize persona as an explicit, optimizable variable and hypothesize that a set of truly diverse personas can successfully trigger the alternative, divergent trajectories embedded within the model that would otherwise remain inactivated. Moreover, we hypothesize that divergent gains compound when a set of personas is explicitly diversified, ensuring that the induced responses spread across many regions at once, for the same task. Thus, our focus is threefold: what makes a set of personas diverse, how can we induce that diversity with guarantees on the resulting persona-side spread, and does the spread ultimately improve creativity?

Figure 1: Persona diversification design space. Two principles of diversity (columns) are each instantiated at two levels of control (rows). The space-filling principle is implemented by Coverage and UC-MCMC, whereas the frontier-seeking principle is instantiated by Dispersion and evolutionary TextGrad. Three algorithms have formal guarantees for persona-space objectives and sampling targets, while evolutionary generation is empirical.

To answer these questions, we organize persona diversification along two axes (Figure 1): selection from a fixed candidate pool versus generation beyond it, and space-filling coverage versus frontier-seeking separation. Crossing these two axes yields four methods: Coverage and Dispersion for selection, and Uniform-Coverage MCMC (UC-MCMC) and evolutionary TextGrad for generation (Yuksekgonul et al., 2025). Coverage and Dispersion achieve global optima for their population objectives, UC-MCMC converges asymptotically to an equal-cell target over reachable cells, and evolutionary generation is evaluated empirically.

Our central finding is that the performance gains are driven by the specific structural geometry of the persona sets, not merely the presence of a conditioning variable. Across the benchmarks, greater persona-set dispersion is positively associated with greater response dispersion. By quantifying this displacement against the model’s unconditioned output, we demonstrate the specific advantage a persona-conditioned query provides over a standard task-only prompt: namely, increased creativity and a meaningful departure from the model’s narrow default behavior.

Our diversification objectives depend on persona geometry rather than downstream task performance, allowing the same persona sets to be reused across tasks. Persona conditioning supplements prompt engineering and can be combined with advanced prompting and reasoning scaffolds.

##### Contributions.

- $\blacktriangleright$

A design space for inducing persona diversity that crosses two levels of control (selection vs. generation) with two diversity principles (space-filling vs. frontier), unifying four methods under one framework (Figure 1). The construction is task-agnostic and compatible with prompt optimization and reasoning scaffolds.
- $\blacktriangleright$

On the selection axis, exact algorithms for both principles, maximal-covering location Coverage and max–min Dispersion, with global-optimality guarantees.
- $\blacktriangleright$

On the generation axis, two complementary methods: a Metropolis-within-Gibbs sampler with provable asymptotic convergence to an equal-cell mixture over reachable semantic cells, and an evolutionary TextGrad procedure that searches for isolated, low-density personas.
- $\blacktriangleright$

Empirical evidence that persona diversification can improve response creativity across three benchmarks, including comparisons with task-only, random-persona and prompt engineering baselines.

Figure 2: Persona conditioning diversifies Alternative Uses Task responses. Left: Example uses for a tin can under task-only prompting (top) and persona conditioning (bottom), illustrating a broader range of ideas. Right: Mahalanobis-whitened PCA projection of response embeddings across persona conditions, with convex hulls showing their semantic spread.

## 2 Problem Formulation

While a single persona provides pointwise conditioning, it cannot dictate the structure of a broader collection of viewpoints. To address this set-level challenge, we define the persona diversification problem. The objective is to design a collection of persona-conditioned queries that hold the task prompt and base response model constant, isolating the persona set as the sole optimization variable. We formulate this shared problem and its underlying semantic geometry below.

### 2.1 The Set-Level Conditioning Problem

Let $\mathcal{T}$ be the text-string space and $\Omega\subseteq\mathcal{T}$ be the specialized persona-string space. A persona is defined as a short, natural-language description $p\in\Omega$, and a persona condition is a set $\mathcal{S}$ of fixed cardinality $|\mathcal{S}|=k$. For a task prompt $x\sim\mathcal{D}$ and a frozen downstream response model $G_{\theta_{\mathrm{R}}}$, the model generates a response conditioned on $p$ as

$y_{p}\sim G_{\theta_{\mathrm{R}}}(\,\cdot\mid x,p),\qquad p\in\mathcal{S},$

(1)

where $p=\varnothing$ denotes the persona-free reference baseline. Holding $x$ and $G_{\theta_{\mathrm{R}}}$ fixed, the downstream goal is for the induced response collection $\{y_{p}:p\in\mathcal{S}\}$ to span a broader, more creative range of valid, useful outputs than task-only prompting or an unoptimized persona set.

Crucially, our optimization variable and evaluation target are deliberately distinct. Our algorithms construct persona sets based entirely on frozen persona-space geometry, whereas creativity is evaluated strictly on the induced response-space outputs. We do not assume that persona-space distance monotonically transfers to response-space distance, novelty, or quality. Consequently, the guarantees we provide apply solely to the persona-space; whether this persona diversification reliably translates to improved response creativity remains an empirical hypothesis evaluated in Section 4.

### 2.2 Semantic Geometry

Let $\mathcal{P}=\{p_{i}\}_{i=1}^{N_{\mathcal{P}}}\subseteq\Omega$ denote a generic finite candidate population, with $[N_{\mathcal{P}}]=\{1,\ldots,N_{\mathcal{P}}\}$. Selection operates on the baseline population $\mathcal{P}_{0}$, while generation expands it into $\mathcal{P}_{T}$ before downstream selection. Let $\phi:\mathcal{T}\to\mathbb{R}^{d}$ denote the full, unit-normalized output of a frozen text encoder, which supports Matryoshka Representation Learning (MRL) (Kusupati et al., 2022). For Mahalanobis distance, we use the prefix $\widetilde{\phi}(p)=\phi(p)_{1:d_{\mathrm{M}}}$ without renormalizing after truncation.

This encoder induces persona-space dissimilarities $d_{m}^{\mathrm{P}}$, indexed by $m\in\{\mathrm{cos},2,\mathrm{Mah}\}$, as

$\displaystyle d_{\mathrm{cos}}^{\mathrm{P}}(p,p^{\prime})$

$\displaystyle=1-\frac{\phi(p)^{\top}\phi(p^{\prime})}{\|\phi(p)\|_{2}\|\phi(p^{\prime})\|_{2}},$

(2)

$\displaystyle d_{2}^{\mathrm{P}}(p,p^{\prime})$

$\displaystyle=\|\phi(p)-\phi(p^{\prime})\|_{2},$

(3)

$\displaystyle d_{\mathrm{Mah}}^{\mathrm{P}}(p,p^{\prime})$

$\displaystyle=\sqrt{(\widetilde{\phi}(p)-\widetilde{\phi}(p^{\prime}))^{\top}\widehat{\Sigma}_{\mathrm{P}}^{-1}(\widetilde{\phi}(p)-\widetilde{\phi}(p^{\prime}))}.$

(4)

Here, $\widehat{\Sigma}_{\mathrm{P}}$ is the sample covariance of the truncated embeddings $\{\widetilde{\phi}(p):p\in\mathcal{P}_{0}\}$, regularized by adding $\varepsilon I_{d_{\mathrm{M}}}$, with $\varepsilon=10^{-6}$ and $d_{\mathrm{M}}=128$.

Both finite-pool selectors rely on the pairwise dissimilarity matrix and its realized spectrum

$\displaystyle D^{\mathrm{P}}_{m,ij}$

$\displaystyle=d_{m}^{\mathrm{P}}(p_{i},p_{j}),$

$\displaystyle\mathbf{D}_{m}^{\mathrm{P}}$

$\displaystyle=\bigl(D^{\mathrm{P}}_{m,ij}\bigr)_{i,j=1}^{N_{\mathcal{P}}},$

(5)

$\displaystyle\Lambda_{m}(\mathcal{P})$

$\displaystyle=\{D^{\mathrm{P}}_{m,ij}:i,j\in[N_{\mathcal{P}}]\},$

$\displaystyle L_{m}$

$\displaystyle=|\Lambda_{m}(\mathcal{P})|,$

(6)

Let $r$ denote a unique dissimilarity value (or radius) drawn from this spectrum. The $L_{m}$ distinct values of $\Lambda_{m}(\mathcal{P})$, including $0$, are sorted in ascending order such that $r_{m,(1)}<\cdots<r_{m,(L_{m})}$.

## 3 Diversification Algorithms

Building on the semantic geometry established in Section 2, this section structures our algorithms as a progression in both control and exploratory reach. We begin with Selection operators (Section 3.2) that enforce space-filling and frontier diversity within a fixed candidate population. To break the performance ceiling imposed by this finite pool, we escalate to open-ended Generation methods (Sections 3.3 and 3.4), actively expanding the persona support through a space-filling MCMC sampler and a frontier-seeking evolutionary TextGrad search. To maintain narrative flow, all formal proofs and extended mathematical formulations are deferred to Appendix B and C.

### 3.1 Diversification Design Space

Our framework is organized along two independent axes, as illustrated in Figure 1. Selection extracts a subset $\mathcal{S}\subseteq\mathcal{P}$ of size $k$ from a frozen candidate pool $\mathcal{P}$, whereas generation expands the baseline pool $\mathcal{P}_{0}$ with new valid personas before applying a downstream selection protocol to obtain the final $k$-persona condition. We analyze generation and downstream selection separately because guarantees for the generation process do not automatically transfer to the selected subset.

### 3.2 Diverse Persona Selection: Coverage and Dispersion

To extract a $k$-sized subset $\mathcal{S}$ from a finite candidate pool $\mathcal{P}$, we operationalize the space-filling and frontier principles via two exact selection algorithms. For the space-filling principle, we formulate selection as thresholded coverage. A persona $p_{i}$ is considered covered if its distance to the nearest selected exemplar in $\mathcal{S}$ is at most a radius $r$. The fraction of the population covered evaluates to

$F_{\mathrm{cov},m}(\mathcal{S};\mathcal{P},r)=\frac{1}{N_{\mathcal{P}}}\sum_{i=1}^{N_{\mathcal{P}}}\mathbbm{1}\Bigl\{\min_{p_{j}\in\mathcal{S}}d^{\mathrm{P}}_{m}(p_{i},p_{j})\leq r\Bigr\}.$

(7)

To avoid metric-specific scaling from manually tuning $r$, we adaptively calibrate the smallest radius $r^{\star}_{m}$ at which some subset successfully covers the target of $n_{\mathrm{cov}}=\lceil c_{\mathrm{cov}}N_{\mathcal{P}}\rceil$ personas, written as

$r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}})=\min\Bigl\{r\geq 0:\max_{\begin{subarray}{c}\mathcal{S}\subseteq\mathcal{P}\\
|\mathcal{S}|=k\end{subarray}}N_{\mathcal{P}}\,F_{\mathrm{cov},m}(\mathcal{S};\mathcal{P},r)\geq n_{\mathrm{cov}}\Bigr\}.$

The algorithm lexicographically attains this minimal radius, then breaks ties among radius-optimal subsets by maximizing the covered count at the threshold.

Since $F_{\mathrm{cov},m}$ changes only at the discrete values of the pairwise spectrum $\Lambda_{m}(\mathcal{P})$, finding $r^{\star}$ reduces to an exact discrete search over the sorted distances. For a target coverage count $n_{\mathrm{cov}}$, the greedy solution $G_{m}(r)\geq n_{\mathrm{cov}}$ certifies feasibility of a trial radius $r$ and establishes the upper bound $r^{\star}\leq r$. By searching over the sorted distances, the upper bound becomes tighter. At the same time, the classical submodular guarantee bounds the optimal covered count from above as $n_{\mathrm{opt}}\leq\lfloor G_{m}(r)/(1-1/e)\rfloor$ (Nemhauser et al., 1978). If $n_{\mathrm{cov}}>\lfloor G_{m}(r)/(1-1/e)\rfloor$, the radius is certified infeasible, establishing the lower bound $r^{\star}>r$. These certificates narrow the bracket on $r^{\star}$, efficiently reducing the number of exact-solver calls. This iterative algorithm (Algorithm 1) solves both the smallest feasible radius $r^{\star}$ and the maximum coverage at $r^{\star}$.

###### Theorem 1 (Exact Calibrated Coverage).

In exact mode, provided every radius feasibility probe is certified, the adaptive search algorithm (Algorithm 1) terminates and returns a globally minimal radius $r^{\star}=r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}})$, together with a subset $\mathcal{S}^{\star}_{\mathrm{acov},m}(\mathcal{P};c_{\mathrm{cov}})$ of cardinality $k$ satisfying the maximum coverage at $r^{\star}$. For every $\mathcal{S}\subseteq\mathcal{P}$ with $|\mathcal{S}|=k$ and $1\leq k\leq N_{\mathcal{P}}$,

$F_{\mathrm{cov},m}\!\left(\mathcal{S}^{\star}_{\mathrm{acov},m}(\mathcal{P};c_{\mathrm{cov}});\mathcal{P},r^{\star}\right)\geq F_{\mathrm{cov},m}(\mathcal{S};\mathcal{P},r^{\star}).$

In particular, its covered count at $r^{\star}$ is at least $n_{\mathrm{cov}}$.

The full Integer Linear Program formulation, algorithmic pseudocode, and supporting lemmas and proofs are deferred to Appendix B.1.

On the other hand, the frontier principle prioritizes structural separation. The discrete max–min $p$-dispersion problem (Erkut, 1990) maximizes the minimum dispersion (the smallest pairwise dissimilarity within a subset) over all size-$k$ subsets of the candidate pool. For $|\mathcal{S}|\geq 2$, the minimum dispersion objective is defined as

$F_{\mathrm{disp},m}(\mathcal{S}):=\min_{\begin{subarray}{c}p,p^{\prime}\in\mathcal{S}\\
p\neq p^{\prime}\end{subarray}}d_{m}^{\mathrm{P}}(p,p^{\prime}).$

(8)

Since finding a max–min diverse subset is generally NP-hard, our exact method again exploits the discrete topology of the solution space. Note that the optimal dispersion value must equal exactly one of the pairwise distances in the sorted spectrum $\Lambda_{m}(\mathcal{P})$, so we leverage the threshold-graph equivalence between max–min diversity and clique feasibility (Della Croce et al., 2009). The algorithm builds a graph by inserting edges in descending order of pairwise dissimilarity, transforming the optimization into a series of Boolean structural checks. After a new edge $\{p_{a},p_{b}\}$ is added, the algorithm searches for a $(k-2)$-clique in their mutual neighborhood. If found, combining it with the endpoints yields a complete size-$k$ clique; if not, the algorithm checks for the next pair. Since the algorithm searches the descending discrete distance spectrum sequentially, the subset returned upon the first clique completion is guaranteed to be optimal.

###### Theorem 2 (Exact Max–Min Dispersion).

For a finite candidate pool $\mathcal{P}$, $2\leq k\leq|\mathcal{P}|$, and fixed symmetric nonnegative dissimilarities $d_{m}^{\mathrm{P}}$, the incremental-clique algorithm (Algorithm 2) terminates and returns a size-$k$ subset $\mathcal{S}^{\star}_{\mathrm{disp},m}(\mathcal{P})$ satisfying

$F_{\mathrm{disp},m}(\mathcal{S}^{\star}_{\mathrm{disp},m}(\mathcal{P}))=\max_{\begin{subarray}{c}\mathcal{S}\subseteq\mathcal{P}\\
|\mathcal{S}|=k\end{subarray}}F_{\mathrm{disp},m}(\mathcal{S}).$

### 3.3 Uniform-Coverage MCMC Persona Generation

To break the diversity ceiling imposed by a finite baseline pool $\mathcal{P}_{0}$, we transition to generation beyond $\mathcal{P}_{0}$. Uniform-Coverage MCMC (UC-MCMC) applies the space-filling principle directly to the generation process by targeting equal probability mass across reachable cells of a fixed partition of equal-area directional cells. Within each cell, a frozen Large Language Model acts as the base law, ensuring the sampled personas remain linguistically plausible and structurally valid while the MCMC framework enforces the geometric uniformity.

Since the total number of reachable cells is unknown in advance, UC-MCMC employs a hindsight-spawning random scan that maintains a dynamically growing population of parallel Markov chains, with one chain for each discovered cell. Each iteration selects an active cell uniformly at random and proposes a new persona using the frozen LLM. If the generated persona lands in the currently selected cell, it undergoes a standard Metropolis–Hastings (MH) correction to preserve the within-cell target law. If the proposed persona lands in a previously empty, undiscovered cell, it serves as a hindsight seed that activates the new cell and initializes a new parallel chain.

##### Theoretical Guarantee.

By consolidating the cell-kernel reversibility and eventual discovery properties, we establish three formal guarantees for the emitted sequence.

###### Theorem 3 (Anytime Cell Uniformity and Target Convergence).

Fix a deterministic validity rule $\operatorname{val}$, a base generation law $b$, and a cell map $c:\Omega\to[M]$ assigning each persona to one of $M$ cells. The encoder, whitening transform, and partition defining $c$ are frozen. Assuming $b(p)>0$ for every valid persona, we define the valid state space and base mass of cell $j$ as

$\Omega_{j}=\{p\in\Omega:\operatorname{val}(p)=1,\ c(p)=j\},\qquad B_{j}=b(\Omega_{j}).$

Let $\mathcal{R}=\{j:B_{j}>0\}$ be the set of reachable cells and $\pi_{j}=b(\,\cdot\mid\Omega_{j})$ their within-cell target laws. Suppose Algorithm 3 is run from a fixed, nonempty active set $\mathcal{I}_{0}\subseteq\mathcal{R}$. With all proposal kernels and mixture weights frozen, the global proposal draws independently from $b$ with a fixed probability $\omega_{0}>0$. Let $\mathcal{I}_{t-1}\subseteq\mathcal{R}$ denote the active set after iteration $t$, $P_{t}^{\mathrm{emit}}$ the emitted persona, and $\mathcal{F}_{t-1}$ the complete history prior to iteration $t$. The following properties hold.

- $\blacktriangleright$

Exact Anytime Cell Uniformity. For every $t\geq 1$ and $j\in[M]$, the spatial allocation of the emitted persona is strictly uniform over the currently active set

$\Pr\!\left(c(P_{t}^{\mathrm{emit}})=j\mid\mathcal{F}_{t-1}\right)=\frac{\mathbbm{1}\{j\in\mathcal{I}_{t-1}\}}{|\mathcal{I}_{t-1}|}.$
- $\blacktriangleright$

Finite-Time Discovery. For every $T\geq 1$, the probability that the active set has not yet expanded to cover the entire reachable set is bounded by

$\Pr(\mathcal{I}_{T}\neq\mathcal{R})\leq\sum_{j\in\mathcal{R}\setminus\mathcal{I}_{0}}(1-\omega_{0}B_{j})^{T}.$

Consequently, all reachable cells are discovered in finite time almost surely.
- $\blacktriangleright$

Asymptotic Convergence. As $t\to\infty$, the law of the emitted persona converges in total variation to the equal-cell mixture

$\left\|\mathcal{L}(P_{t}^{\mathrm{emit}})-\Pi_{\mathcal{R}}\right\|_{\mathrm{TV}}\longrightarrow 0,\qquad\Pi_{\mathcal{R}}=\frac{1}{|\mathcal{R}|}\sum_{j\in\mathcal{R}}\pi_{j}.$

### 3.4 Evolutionary TextGrad Persona Generation

To actively push personas toward the extreme, unexplored regions of the semantic space, we formulate generation as an evolutionary constrained optimization problem. Unlike UC-MCMC’s distributional target, this is an empirical search that iteratively expands the population $\mathcal{P}_{t}$ toward valid, low-density semantic frontiers. We evaluate each persona across two geometric axes: Isolation (gap to its nearest neighbor) and Sparsity (unnormalized von Mises-Fisher kernel-density score).

Since personas are discrete text rather than continuous vectors, we employ TextGrad (Yuksekgonul et al., 2025) to guide offspring generation with natural-language feedback derived from the geometric fitness scores. At each iteration, the algorithm executes three phases:

1. 1.

Parent Selection. A tournament selects elite incumbents as parents that maximize isolation or minimize density.
2. 2.

Mutation and Admission. The frozen LLM mutates the parents using the textual gradient on the composite fitness function. Then the offspring is admitted according to the same fitness function and thresholds after the validity checks.
3. 3.

Sibling Deduplication. Admitted offspring in the same iteration are mutually deduplicated to remove near-duplicate siblings.

 Population 

 Final Subset 

Category

 Principle (method) 

 Cell- Cov. 

Hull

 Cov. @ $r_{0}^{\star}$ 

Disp.

Reference

 PersonaMem (Random) 

$62.3\%$

$4.45$

$0.589$

$13.67$

Select

 Space filling (Coverage) 

$62.3\%$

$4.45$

$0.901$

$10.52$

 Frontier (Dispersion) 

$62.3\%$

$4.45$

$0.005$

$20.98$

Generate

 Space filling (MCMC) 

$\mathbf{96.5\%}$

$6.53$

$\mathbf{0.905}$

$7.91$

 Frontier (Evolution) 

$76.8\%$

$\mathbf{9.47}$

$0.002$

$\mathbf{24.42}$

 

Table 1: Persona geometry across persona diversification methods. Population metrics evaluate the candidate pool: cell coverage, which is the occupancy of a fixed $1{,}024$-cell grid, and Mahalanobis hull extent. Subset metrics evaluate the extracted personas used for response generation: Cov.@$r_{0}^{\star}$, which is the coverage objective (eq. 7) with $r_{0}^{\star}$ defined as eq. 15 ($c=0.9$ of reference population $\mathcal{P}_{0}$), and dispersion, which is the minimum pairwise Mahalanobis distance. Selection methods share the fixed base pool, while generation methods expand it.

 

Figure 3: 2D projection of persona embeddings illustrating evolutionary frontier generation. The baseline pool (grey) is densely clustered in the center (blue shading), while evolved offspring (orange) populate low-density regions. The downstream selector extracts a $k=5$ subset (large outlined dots).

## 4 Evaluation

We evaluate our framework on the Alternative Uses Task (AUT), Infinity-Chat (IC), and the Divergent Association Task (DAT). Responses are generated by Gemma-4-31B-it, with semantic embeddings provided by EmbeddingGemma and automated judgments by Qwen3.6-27B. To evaluate transfer without task-specific persona optimization, we hold each task-agnostic persona set fixed across benchmarks.

Original task-only prompts are denoted as Alternative-Use on AUT and Baseline Task on IC and DAT. For persona conditioning, Random samples uniformly from the PersonaMem-v2 (Jiang et al., 2025) pool (itself a random subset of PersonaHub (Ge et al., 2024)), while Coverage and Dispersion optimize selections from that pool. MCMC and Evolution expand the candidate pool before applying Coverage and Dispersion selectors, respectively. Prompt baselines include Creativity-enhanced (Góes et al., 2023) on AUT, Creative (Schapiro et al., 2026) on DAT, and reasoning scaffold of DMAD (Diverse Multi-Agent Debate) (Liu et al., 2025). More prompt baselines are compared in Appendix E, but three top-performing baselines are reproduced in Section 4. Combined conditions add the selected personas with the corresponding prompt or reasoning scaffold.

Before filtering for validity, each condition generates 25 uses per AUT object, 50 responses per IC query, and 35 ten-noun lists for the DAT. We assess response diversity and creativity alongside validity and utility to identify tradeoffs. We employ a suite of metrics spanning human-derived categorical clustering, LLM-as-a-judge ratings, and semantic embedding metrics. Full prompts, additional baselines and controls, metric definitions, and results are provided in Appendix D– G.

##### RQ1: What persona geometries do the two diversity principles produce at the selection and generation levels?

As detailed in Table 1, the framework effectively operationalizes its underlying principles, highlighting a fundamental tension between representation and separation. To contextualize these structural gains, we benchmark against Random as a standard, geometrically blind persona-conditioning pipeline. At the selection level, Coverage covers $90.1\%$ of the baseline population, whereas Dispersion increases minimum pairwise distance by $53.5\%$ over Random ($13.67\to 20.98$). At the generation level, our methods break the fixed pool’s structural boundaries. MCMC expands the population’s cell coverage from $62.3\%$ to $96.5\%$, and its Coverage-selected subset covers $90.5\%$ of the population at $r^{\star}$. In contrast, Evolution more than doubles the pool’s Mahalanobis hull extent from $4.45$ to $9.47$. Figure 3 visualizes this expansion, where the baseline pool remains densely clustered in the center and the evolved offspring deliberately push outward to establish a novel, low-density semantic boundary. Applying Dispersion to this expanded pool yields the highest minimum pairwise distance of $24.42$, a $78.6\%$ increase over Random.

Pool expansion alone can increase the metrics in Table 1 including, coverage, hull extend and dispersion. RQ1 therefore emphasizes the contrastic geometries achieves by two principles: MCMC achives greater cell coverage, whereas Evolution yields greater hull extent despite smaller pool than MCMC. These geometric gains do not guarantee improved response creativity. Therefore, RQ2–RQ4 evaluate whether persona sets optimized without downstream task induce more diverse and creative responses.

##### RQ2: How does persona-set dispersion relate to downstream response diversity?

As shown in Figure 4, across 14 configurations per benchmark, greater realized persona-set separation positively correlates with greater mean response dispersion on AUT ($r=.40$, descriptive 90% CI $[-.19,.78]$), and Infinity-Chat ($r=.55$, $[.12,.81]$). Despite the variance, intervention-aligned comparisons reveal a robust directional trend: all six matched Coverage$\rightarrow$ Dispersion escalations increased task-averaged response dispersion across all 12 contrasts. Additional analyses using Vendi score and convex-hull, showing even stronger correlations between persona-set dispersion and response diversity, appear in Appendix E.2.

Figure 4: Persona set and response dispersion on AUT (left) and Infinity-Chat (right). Every points represent different configurations. Arrows connect six matched Coverage$\rightarrow$ Dispersion contrasts while holding candidate-pool and distance metric fixed. Dashed lines show the linear fits and annotations report configuration-level Pearson correlations and 90% confidence intervals.

##### RQ3a: Do diversified task-agnostic personas improve meaningful creativity, and at what cost?

Yes. Task-agnostic diversification yields substantial creativity gains with minimal trade-offs. As shown in the top half of Table 2, Random persona conditioning improves diversity by $8.7\%$ ($1.42\to 1.54$), originality by $10.2\%$ ($10.79\to 11.89$) and creativity by $8.9\%$ ($2.72\to 2.96)$ while sacrificing virtually no utility or validity. Our Dispersion selector further improves diversity, originality and flexibility, while our evolutionarily generated personas achieve the highest values across all four target metrics among the standard-prompt conditions. Relative to Alternative-Use, Evolution improves diversity by $78.8\%$ ($1.42\to 2.53$), originality by $26.1\%$ ($10.79\to 13.61$), flexibility by $49.5\%$ ($.288\to.431$) and creativity score by $13.9\%$ ($2.72\to 3.10$). Compared to Random, Evolution yields relative improvements ranging from $4.7\%$ in creativity up to $\mathbf{64.3\%}$ in diversity. The cost of these leaps is modest: utility is reduced by just $0.22$ ($-5.1\%$) from the original task (Alternative-Use), while still producing valid responses $98.5\%$ of the time.

##### RQ3b: Do the creativity gains compose with prompt engineering?

Yes. Persona diversification composes with, rather than competes against, advanced prompt engineering. As demonstrated in the bottom half of Table 2, applying our evolutionarily generated personas to the creativity-optimized prompt of Góes et al. (2023) amplifies its effects, yielding improvements of $+18.6\%$ in diversity, $+2.9\%$ in originality, $+15.3\%$ in flexibility, and $+6.3\%$ in creativity, all while maintaining utility ($3.38$) and improving validity ($.968\to.979$). It also shows competitive results against advanced reasoning frameworks, including DMAD (Liu et al., 2025), a state-of-the-art baseline that diversifies reasoning paths rather than personas. Because the personas are generated without optimizing downstream task performance, they are particularly valuable for everyday, zero-shot user queries where elaborate prompt engineering is impractical.

Table 2: Response creativity evaluation on AUT. Diversity is the hull extent in a 5-D PCA projection of Mahalanobis-whitened response embeddings, Originality is the mean Mahalanobis distance to the common-use reference set, Flexibility is the number of distinct categories per valid use, and Creativity is the rank-normalized holistic score (Góes et al., 2023) from an independent LLM judge. Subscripts give 95% confidence-interval half-widths across five random seeds. Utility (Stevenson et al., 2022) and validity are controls and are not bolded. Bold = best results within each group.

Variant

Diversity

Originality

Flexibility

Creativity

Utility

Validity

Alternative-Use

$1.42_{\pm 0.09}$

$10.79_{\pm 0.32}$

$.288_{\pm.022}$

$2.72_{\pm 0.09}$

$4.30_{\pm 0.05}$

$.984_{\pm.014}$

Random

$1.54_{\pm 0.12}$

$11.89_{\pm 0.48}$

$.331_{\pm.024}$

$2.96_{\pm 0.04}$

$4.28_{\pm 0.02}$

$.993_{\pm.006}$

Dispersion (selection)

$1.96_{\pm 0.17}$

$12.00_{\pm 0.28}$

$.357_{\pm.048}$

$2.92_{\pm 0.04}$

$4.23_{\pm 0.09}$

$.986_{\pm.010}$

Evolution (generation)

$\mathbf{2.53}_{\pm 0.20}$

$\mathbf{13.61}_{\pm 0.17}$

$\mathbf{.431}_{\pm.045}$

$\mathbf{3.10}_{\pm 0.03}$

$4.08_{\pm 0.06}$

$.985_{\pm.012}$

Creativity-enhanced

$5.15_{\pm 0.16}$

$17.15_{\pm 0.40}$

$.503_{\pm.056}$

$3.19_{\pm 0.09}$

$3.38_{\pm 0.07}$

$.968_{\pm.011}$

DMAD

$2.79_{\pm 0.22}$

$13.90_{\pm 0.49}$

$.372_{\pm.025}$

$2.89_{\pm 0.07}$

$4.17_{\pm 0.11}$

$.977_{\pm.009}$

Evolution + creativity

$\mathbf{6.11}_{\pm 0.22}$

$\mathbf{17.65}_{\pm 0.14}$

$\mathbf{.580}_{\pm.046}$

$\mathbf{3.39}_{\pm 0.07}$

$3.38_{\pm 0.16}$

$.979_{\pm.020}$

##### RQ4: Do the task-agnostic gains transfer across tasks and compose with prompt engineering?

Yes. Task-agnostic persona diversification transfers robustly across both open-ended and constrained task formats. On Infinity-Chat, Dispersion improves upon Random in all three diversity measures, while Evolution extends these gains further (Table 3). Relative to standard task prompt, Evolution reduces homogeneity ($0.946\to 0.798$) and more than doubles flexibility ($1.39\to 2.81$). Its between-persona separation gain also rises from $0.068$ of Random to $0.126$, indicating significantly more distinct responses across personas relative to variation within a single persona. Similarly, DAT exhibits the same ordering of escalation across the task-only Baseline Task, Random, Dispersion and Evolution conditions for both divergence and flexibility. On DAT, task-agnostic Evolution also exceeds Creative on these measures. Crucially, despite improved creativity, Evolution maintains near-perfect validity on both benchmarks ($99.2\%$ on Infinity-Chat and $99.6\%$ on DAT), proving that task adherence is not sacrificed. Furthermore, these task-agnostic gains compose seamlessly with advanced reasoning scaffolds. Adding Evolution personas to DMAD further reduces Infinity-Chat homogeneity ($0.929\to 0.900$) and raises both Infinity-Chat flexibility ($1.56\to 1.81$) and DAT score ($90.62\to 90.93$), while maintaining validity at $100\%$ and $99.7\%$, respectively, demonstrating the robust compositional benefits.

Table 3: Response creativity evaluation on Infinity-Chat (IC) and DAT. Homogeneity is mean pairwise cosine similarity, Separation is mean between-persona distance minus mean within-persona distance, Flexibility is the Vendi score, measuring effective diversity under the embedding similarity kernel, and Divergence is the DAT semantic score. Subscripts give 95% confidence-interval half-widths across five random seeds. Bold = best results within each group. Control (validity) and undefined combinations (–) are not bolded.

Infinity-Chat

DAT

Variant

Homog. $\downarrow$

Sep. $\uparrow$

Flex. $\uparrow$

Val.

Div. $\uparrow$

Flex. $\uparrow$

Val.

Baseline Task

$0.946_{\pm 0.002}$

–

$1.39_{\pm 0.02}$

$.950_{\pm.015}$

$89.13_{\pm 0.49}$

$1.79_{\pm 0.01}$

$.996_{\pm.005}$

Random

$0.864_{\pm 0.005}$

$0.068_{\pm 0.003}$

$2.17_{\pm 0.05}$

$1.000_{\pm.000}$

$89.15_{\pm 1.24}$

$1.83_{\pm 0.04}$

$.993_{\pm.011}$

Dispersion (selection)

$0.840_{\pm 0.004}$

$0.085_{\pm 0.006}$

$2.40_{\pm 0.05}$

$.986_{\pm.007}$

$89.39_{\pm 0.26}$

$1.84_{\pm 0.01}$

$.995_{\pm.006}$

Evolution (generation)

$\mathbf{0.798}_{\pm 0.006}$

$\mathbf{0.126}_{\pm 0.006}$

$\mathbf{2.81}_{\pm 0.08}$

$.992_{\pm.005}$

$\mathbf{89.48}_{\pm 0.32}$

$\mathbf{1.85}_{\pm 0.01}$

$.996_{\pm.004}$

Creative

–

–

–

–

$86.05_{\pm 0.43}$

$1.69_{\pm 0.01}$

$.977_{\pm.010}$

DMAD

$0.929_{\pm 0.002}$

–

$1.56_{\pm 0.01}$

$1.000_{\pm.000}$

$90.62_{\pm 0.25}$

$1.89_{\pm 0.01}$

$.994_{\pm.006}$

Evolution + DMAD

$\mathbf{0.900}_{\pm 0.001}$

$0.021_{\pm 0.003}$

$\mathbf{1.81}_{\pm 0.01}$

$1.000_{\pm.000}$

$\mathbf{90.93}_{\pm 0.29}$

$1.89_{\pm 0.01}$

$.997_{\pm.008}$

## 5 Conclusion

This work framed persona-diversity induction as a set-level design problem, distinguishing space-filling from frontier-seeking diversity and selection from generation. The resulting framework provides principled ways to control persona-set geometry and shows that representational diversity and ideational diversity are not the same objective: the persona set that best represents a population need not be the one that elicits the widest range of ideas. More broadly, persona geometry offers a task-agnostic mechanism for shaping the range of LLM outputs, complementary to prompt optimization and inference-time scaffolding, and points toward systems that can deliberately control not only the quality of an answer, but the diversity of perspectives from which answers are generated.

### AI use statement

In this work, we used generative AI tools to help develop theoretical models or conceptual frameworks, formulate mathematical claims, provide critical ingredients for proving mathematical claims, assist in the writing of proofs, design or provide feedback on research methodology or experiments, implement methods, support qualitative and thematic data analysis, and interpret results. We have not used generative AI tools to propose or refine hypotheses and generate synthetic data sets, assist with translation, and clean and reformat dataset are not applicable to this work. Additionally, we used generative AI tools to create or modify scientific figures or images, create or edit software code, creation of artifacts, summarize or analyse existing literature, discover research topics or identify gaps, brainstorming, sourcing/searching for information, edit a research paper to improve readability, identify relevant literature, format references, and propose a title or keywords for a research paper. We have reviewed all AI-assisted work. We reviewed and tested AI-generated experiment code to run as intended, and all conversations with AI are verified before applied to the paper. We take responsibility for the final content of this work, including text, claims or artifacts produced with the aid of generative AI.

### Reproducibility Statement

Sections 2 and 3 define the persona representations, diversification objectives, and algorithms. Appendices B and C provide detailed algorithmic procedures, the assumptions underlying the theoretical guarantees, and their proofs. Appendix D documents the benchmark data sources, baseline construction, generation and preprocessing protocols, evaluation metrics, annotation procedures, and LLM-judge validation. Appendix E provides the full experimental comparisons, with performance estimates and confidence intervals across five generation seeds. Extensive examples of representative personas and prompt templates for persona construction, response generation, and evaluation are provided in Appendices F and G, respectively.

## References

- Anthis et al. (2025) Jacy Reese Anthis, Ryan Liu, Sean M. Richardson, Austin C. Kozlowski, Bernard Koch, James Evans, Erik Brynjolfsson, and Michael Bernstein. Llm social simulations are a promising research method, 2025. URL https://arxiv.org/abs/2504.02234. 
- Atmakuru et al. (2024) Anirudh Atmakuru, Jatin Nainani, Rohith Siddhartha Reddy Bheemreddy, Anirudh Lakkaraju, Zonghai Yao, Hamed Zamani, and Haw-Shiuan Chang. Cs4: Measuring the creativity of large language models automatically by controlling the number of story-writing constraints, 2024. URL https://arxiv.org/abs/2410.04197. 
- Azuma (1967) Kazuoki Azuma. Weighted sums of certain dependent random variables. Tohoku Mathematical Journal, 19(3):357–367, 1967. doi: 10.2748/tmj/1178243286. URL https://doi.org/10.2748/tmj/1178243286. 
- BIS (2024) BIS. Artificial intelligence and the economy: Implications for central banks. Technical report, Bank for International Settlements, June 2024. URL https://www.bis.org/publ/arpdf/ar2024e3.htm. Chapter III of the BIS Annual Economic Report 2024. 
- Chakrabarty et al. (2024) Tuhin Chakrabarty, Philippe Laban, Divyansh Agarwal, Smaranda Muresan, and Chien-Sheng Wu. Art or artifice? large language models and the false promise of creativity. In Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems, pp. 1–34, 2024. URL https://arxiv.org/abs/2309.14556. 
- Charikar et al. (2001) Moses Charikar, Samir Khuller, David M. Mount, and Giri Narasimhan. Algorithms for facility location problems with outliers. In Proceedings of the Twelfth Annual ACM-SIAM Symposium on Discrete Algorithms (SODA), pp. 642–651, 2001. URL https://dl.acm.org/citation.cfm?id=365411.365555. 
- Chen & Ding (2023) Honghua Chen and Nai Ding. Probing the “creativity” of large language models: can models produce divergent semantic association? In Findings of the Association for Computational Linguistics: EMNLP 2023, pp. 12881–12888, 2023. URL https://arxiv.org/abs/2310.11158. 
- Choi & Li (2024) Hyeong Kyu Choi and Yixuan Li. PICLe: Eliciting diverse behaviors from large language models with persona in-context learning. In Proceedings of the 41st International Conference on Machine Learning, volume 235 of Proceedings of Machine Learning Research, pp. 8722–8739. PMLR, 2024. URL https://proceedings.mlr.press/v235/choi24e.html. 
- Dathathri et al. (2020) Sumanth Dathathri, Andrea Madotto, Janice Lan, Jane Hung, Eric Frank, Piero Molino, Jason Yosinski, and Rosanne Liu. Plug and play language models: A simple approach to controlled text generation, 2020. URL https://arxiv.org/abs/1912.02164. 
- Della Croce et al. (2009) Federico Della Croce, Andrea Grosso, and Marco Locatelli. A heuristic approach for the max–min diversity problem based on max-clique. Computers & Operations Research, 36(8):2429–2433, 2009. doi: 10.1016/j.cor.2008.09.007. URL https://doi.org/10.1016/j.cor.2008.09.007. 
- Erkut (1990) Erhan Erkut. The discrete p-dispersion problem. European Journal of Operational Research, 46(1):48–60, 1990. URL https://doi.org/10.1016/0377-2217(90)90297-O. 
- Feige (1998) Uriel Feige. A threshold of ln n for approximating set cover. Journal of the ACM (JACM), 45(4):634–652, 1998. URL https://doi.org/10.1145/285055.285059. 
- Fernando et al. (2023) Chrisantha Fernando, Dylan Banarse, Henryk Michalewski, Simon Osindero, and Tim Rocktäschel. Promptbreeder: Self-referential self-improvement via prompt evolution, 2023. URL https://arxiv.org/abs/2309.16797. 
- Fillmore (1968) Charles J. Fillmore. The Case for Case. In Emmon Bach and Robert T. Harms (eds.), Universals in Linguistic Theory, pp. 1–88. Holt, Rinehart and Winston, New York, NY, 1968. URL https://verbs.colorado.edu/~mpalmer/Ling7800/Fillmore.Case.pdf. 
- Friedman & Dieng (2023) Dan Friedman and Adji Bousso Dieng. The Vendi Score: A diversity evaluation metric for machine learning. Transactions on Machine Learning Research, 2023. URL https://openreview.net/forum?id=g97OHbQyk1. 
- Ge et al. (2024) Tao Ge, Xin Chan, Xiaoyang Wang, Dian Yu, Haitao Mi, and Dong Yu. Scaling synthetic data creation with 1,000,000,000 personas, 2024. URL https://arxiv.org/abs/2406.20094. 
- Gibson (1979) James J. Gibson. The Ecological Approach to Visual Perception. Houghton Mifflin, Boston, MA, 1979. URL https://openlibrary.org/books/OL21229791M/The_Ecological_approach_to_visual_perception. 
- Góes et al. (2023) Luis Fabricio Góes, Marco Volpe, Piotr Sawicki, Marek Grses, and Jacob Watson. Pushing gpt’s creativity to its limits: Alternative uses and torrance tests. International Conference on Computational Creativity, 2023. URL https://computationalcreativity.net/iccc23/papers/ICCC-2023_paper_90.pdf. 
- Guilford (1967) Joy Paul Guilford. The Nature of Human Intelligence. McGraw-Hill, New York, 1967. URL https://search.worldcat.org/title/The-nature-of-human-intelligence/oclc/204270. 
- Hastings (1970) W. K. Hastings. Monte carlo sampling methods using markov chains and their applications. Biometrika, 57(1):97–109, 1970. doi: 10.1093/biomet/57.1.97. URL https://doi.org/10.1093/biomet/57.1.97. 
- Hochbaum & Shmoys (1986) Dorit S. Hochbaum and David B. Shmoys. A unified approach to approximation algorithms for bottleneck problems. Journal of the ACM, 33(3):533–550, 1986. doi: 10.1145/5925.5933. URL https://doi.org/10.1145/5925.5933. 
- Hou et al. (2026) Zhaoyi Joey Hou, Bowei Alvin Zhang, Yining Lu, Bhiman Kumar Baghel, Anneliese Brei, Ximing Lu, Meng Jiang, Faeze Brahman, Snigdha Chaturvedi, Haw-Shiuan Chang, Daniel Khashabi, and Xiang Lorraine Li. Creativityprism: A holistic evaluation framework for large language model creativity, 2026. URL https://arxiv.org/abs/2510.20091. 
- Howard et al. (2021) Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, and Jasjeet Sekhon. Time-uniform, nonparametric, nonasymptotic confidence sequences. The Annals of Statistics, 49(2):1055–1080, 2021. doi: 10.1214/20-AOS1991. URL https://doi.org/10.1214/20-AOS1991. 
- IMF (2024) IMF. Advances in artificial intelligence: Implications for capital market activities. Technical report, International Monetary Fund, October 2024. URL https://www.imf.org/en/Publications/GFSR/Issues/2024/10/22/global-financial-stability-report-october-2024. Chapter 3 of the Global Financial Stability Report: Steadying the Course—Uncertainty, Artificial Intelligence, and Financial Stability. 
- Jiang et al. (2025) Bowen Jiang, Zhuoqun Hao, Young-Min Cho, Bryan Li, Yuan Yuan, Sihao Chen, Lyle Ungar, Camillo J. Taylor, and Dan Roth. Know me, respond to me: Benchmarking llms for dynamic user profiling and personalized responses at scale, 2025. URL https://arxiv.org/abs/2504.14225. 
- Jiang et al. (2026) Liwei Jiang, Yuanjun Chai, Margaret Li, Mickel Liu, Raymond Fok, Nouha Dziri, Yulia Tsvetkov, Maarten Sap, and Yejin Choi. Artificial hivemind: The open-ended homogeneity of language models (and beyond). Advances in Neural Information Processing Systems, 38, 2026. URL https://arxiv.org/abs/2510.22954. 
- Jin et al. (2025) Bojun Jin, Jianzhu Bao, Yufang Hou, Yang Sun, Yice Zhang, Huajie Wang, Bin Liang, and Ruifeng Xu. A multi-persona framework for argument quality assessment. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 12148–12170, 2025. URL https://aclanthology.org/2025.acl-long.593/. 
- Johnson et al. (2013) Alicia A. Johnson, Galin L. Jones, and Ronald C. Neath. Component-wise markov chain monte carlo: Uniform and geometric ergodicity under mixing and composition. Statistical Science, 28(3):360–375, 2013. doi: 10.1214/13-STS423. URL https://doi.org/10.1214/13-STS423. 
- Kirk et al. (2024) Robert Kirk, Ishita Mediratta, Christoforos Nalmpantis, Jelena Luketina, Eric Hambro, Edward Grefenstette, and Roberta Raileanu. Understanding the effects of rlhf on llm generalisation and diversity, 2024. URL https://arxiv.org/abs/2310.06452. 
- Kojima et al. (2022) Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yutaka Matsuo, and Yusuke Iwasawa. Large language models are zero-shot reasoners. Advances in neural information processing systems, 35:22199–22213, 2022. URL https://proceedings.neurips.cc/paper/2022/hash/8bb0d291acd4acf06ef112099c16f326-Abstract-Conference.html. 
- Kulesza & Taskar (2012) Alex Kulesza and Ben Taskar. Learning determinantal point processes, 2012. URL https://arxiv.org/abs/1202.3738. 
- Kusupati et al. (2022) Aditya Kusupati, Gantavya Bhatt, Aniket Rege, Matthew Wallingford, Aditya Sinha, Vivek Ramanujan, William Howard-Snyder, Kaifeng Chen, Sham Kakade, Prateek Jain, et al. Matryoshka representation learning. Advances in Neural Information Processing Systems, 35:30233–30249, 2022. URL https://proceedings.nips.cc/paper_files/paper/2022/hash/c32319f4868da7613d78af9993100e42-Abstract-Conference.html. 
- Leopardi (2006) Paul Leopardi. A partition of the unit sphere into regions of equal area and small diameter. Electronic Transactions on Numerical Analysis, 25:309–327, 2006. URL https://eudml.org/doc/129860. 
- Levin (1993) Beth Levin. English Verb Classes and Alternations: A Preliminary Investigation. University of Chicago Press, Chicago, IL, 1993. URL https://press.uchicago.edu/ucp/books/book/chicago/E/bo3684144.html. 
- Li et al. (2026) Leon Li, Haozhe Chen, Hongseok Namkoong, and Tianyi Peng. Llm generated persona is a promise with a catch. Advances in Neural Information Processing Systems, 38, 2026. URL https://arxiv.org/abs/2503.16527. 
- Liu et al. (2025) Yexiang Liu, Jie Cao, Zekun Li, Ran He, and Tieniu Tan. Breaking mental set to improve reasoning through diverse multi-agent debate. In The Thirteenth International Conference on Learning Representations, 2025. URL https://proceedings.iclr.cc/paper_files/paper/2025/hash/3de667dab3b3d812583abc0a786139a0-Abstract-Conference.html. 
- Lu et al. (2025) Ximing Lu, Melanie Sclar, Skyler Hallinan, Niloofar Mireshghallah, Jiacheng Liu, Seungju Han, Allyson Ettinger, Liwei Jiang, Khyathi Chandu, Nouha Dziri, et al. Ai as humanity’s salieri: Quantifying linguistic creativity of language models via systematic attribution of machine text against web text. In International Conference on Learning Representations, pp. 91005–91056, 2025. URL https://arxiv.org/abs/2410.04265. 
- Mengersen & Tweedie (1996) Kerrie L. Mengersen and Richard L. Tweedie. Rates of convergence of the hastings and metropolis algorithms. The Annals of Statistics, 24(1):101–121, 1996. doi: 10.1214/aos/1033066201. URL https://doi.org/10.1214/aos/1033066201. 
- Mouret & Clune (2015) Jean-Baptiste Mouret and Jeff Clune. Illuminating search spaces by mapping elites, 2015. URL https://arxiv.org/abs/1504.04909. 
- Nemhauser et al. (1978) George L Nemhauser, Laurence A Wolsey, and Marshall L Fisher. An analysis of approximations for maximizing submodular set functions—i. Mathematical programming, 14(1):265–294, 1978. ISSN 1436-4646. doi: 10.1007/BF01588971. URL https://doi.org/10.1007/BF01588971. 
- Nguyen & Dieng (2024) Quan Nguyen and Adji Bousso Dieng. Quality-weighted vendi scores and their application to diverse experimental design. In Proceedings of the 41st International Conference on Machine Learning, volume 235 of Proceedings of Machine Learning Research, pp. 37667–37682. PMLR, 2024. URL https://proceedings.mlr.press/v235/nguyen24d.html. 
- Norman (1988) Donald A. Norman. The Psychology of Everyday Things. Basic Books, New York, NY, 1988. URL https://openlibrary.org/books/OL2409159M/The_psychology_of_everyday_things. 
- Olson et al. (2021) Jay A Olson, Johnny Nahas, Denis Chmoulevitch, Simon J Cropper, and Margaret E Webb. Naming unrelated words predicts creativity. Proceedings of the National Academy of Sciences, 118(25):e2022340118, 2021. URL https://www.pnas.org/doi/10.1073/pnas.2022340118. 
- Paglieri et al. (2026) Davide Paglieri, Logan Cross, William A. Cunningham, Joel Z. Leibo, and Alexander Sasha Vezhnevets. Persona generators: Generating diverse synthetic personas for arbitrary contexts, 2026. URL https://arxiv.org/abs/2602.03545. 
- Pasarkar & Dieng (2024) Amey P Pasarkar and Adji Bousso Dieng. Cousins of the Vendi Score: A family of similarity-based diversity metrics for science and machine learning. In International Conference on Artificial Intelligence and Statistics (AISTATS), 2024. URL https://proceedings.mlr.press/v238/pasarkar24a.html. 
- Rabeyah et al. (2025) Abdullah Al Rabeyah, Fabrício Góes, Marco Volpe, and Talles Medeiros. Do llms agree on the creativity evaluation of alternative uses? International Conference on Computational Creativity, 2025. URL https://computationalcreativity.net/iccc25/papers/iccc25-rabeyah2025do.pdf. 
- Roberts & Rosenthal (2007) Gareth O. Roberts and Jeffrey S. Rosenthal. Coupling and ergodicity of adaptive Markov chain Monte Carlo algorithms. Journal of Applied Probability, 44(2):458–475, 2007. doi: 10.1239/jap/1183667414. URL https://doi.org/10.1239/jap/1183667414. 
- Rosenthal (1995) Jeffrey S. Rosenthal. Minorization conditions and convergence rates for markov chain monte carlo. Journal of the American Statistical Association, 90(430):558–566, 1995. doi: 10.1080/01621459.1995.10476548. URL https://doi.org/10.1080/01621459.1995.10476548. 
- Runco & Jaeger (2012) Mark A Runco and Garrett J Jaeger. The standard definition of creativity. Creativity Research Journal, 24(1):92–96, 2012. URL https://doi.org/10.1080/10400419.2012.650092. 
- Schapiro et al. (2026) Samuel Schapiro, Core Francisco Park, Felix Sosa, and Lav R Varshney. Creativityneuro: Steering language model weights to improve divergent thinking and reduce mode collapse. arXiv preprint arXiv:2607.01433, 2026. URL https://arxiv.org/abs/2607.01433. 
- Sorensen et al. (2024) Taylor Sorensen, Jared Moore, Jillian Fisher, Mitchell Gordon, Niloofar Mireshghallah, Christopher Michael Rytting, Andre Ye, Liwei Jiang, Ximing Lu, Nouha Dziri, Tim Althoff, and Yejin Choi. A roadmap to pluralistic alignment, 2024. URL https://arxiv.org/abs/2402.05070. 
- Sorensen et al. (2026) Taylor Sorensen, Benjamin Newman, Jared Moore, Chan Park, Jillian Fisher, Niloofar Mireshghallah, Liwei Jiang, and Yejin Choi. Spectrum tuning: Post-training for distributional coverage and in-context steerability, 2026. URL https://arxiv.org/abs/2510.06084. 
- Stevenson et al. (2022) Claire Stevenson, Iris Smal, Matthijs Baas, Raoul Grasman, and Han van der Maas. Putting gpt-3’s creativity to the (alternative uses) test. International Conference on Computational Creativity, 2022. URL https://computationalcreativity.net/iccc22/wp-content/uploads/2022/06/ICCC-2022_25S_Stevenson-et-al..pdf. 
- Su & Collier (2023) Yixuan Su and Nigel Collier. Contrastive search is what you need for neural text generation, 2023. URL https://arxiv.org/abs/2210.14140. 
- Tierney (1994) Luke Tierney. Markov chains for exploring posterior distributions. The Annals of Statistics, 22(4):1701–1762, 1994. doi: 10.1214/aos/1176325750. URL https://doi.org/10.1214/aos/1176325750. 
- Wei et al. (2015) Kai Wei, Rishabh Iyer, and Jeff Bilmes. Submodularity in data subset selection and active learning. In Proceedings of the 32nd International Conference on Machine Learning, volume 37 of Proceedings of Machine Learning Research, pp. 1954–1963. PMLR, 2015. URL https://proceedings.mlr.press/v37/wei15.html. 
- West & Potts (2025) Peter West and Christopher Potts. Base models beat aligned models at randomness and creativity, 2025. URL https://arxiv.org/abs/2505.00047. 
- Yuksekgonul et al. (2025) Mert Yuksekgonul, Federico Bianchi, Joseph Boen, Sheng Liu, Pan Lu, Zhi Huang, Carlos Guestrin, and James Zou. Optimizing generative ai by backpropagating language model feedback. Nature, 639:609–616, 2025. doi: 10.1038/s41586-025-08661-4. URL https://doi.org/10.1038/s41586-025-08661-4. 
- Zheng et al. (2024) Huaixiu Steven Zheng, Swaroop Mishra, Xinyun Chen, Heng-Tze Cheng, Ed H. Chi, Quoc V Le, and Denny Zhou. Take a step back: Evoking reasoning via abstraction in large language models. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=3bq3jsvcQ1. 

## Appendix A Related Works

##### Persona-conditioned and personalized language modeling.

Role prompting is a widely used interface for steering large language models, but recent work suggests that a persona can be treated as a more structured object than a generic expert role. PersonaHub scales persona-conditioned data synthesis to a billion synthetic personas, showing that persona descriptions can serve as reusable carriers of perspective and task variation (Ge et al., 2024). In parallel, work on personalized response generation has emphasized that user profiles are dynamic, sparse, and context-dependent: PersonaMem benchmarks LLMs on maintaining and using evolving user profiles over long interaction histories (Jiang et al., 2025). These efforts establish personas as useful conditioning variables, but they primarily focus on sampling, profiling, or evaluating personalization. Other work cautions that LLM-generated personas may encode systematic biases or brittle assumptions, especially when used for downstream simulation or evaluation (Li et al., 2026). In contrast, our work studies personas as optimizable latent controls: rather than relying on generic roles or fixed persona pools, we extract, adapt, select, and contrast personas to improve the novelty and diversity of model generations.

##### Diversity-aware generation and optimization.

A long line of work has studied diversity in generation and subset selection. Determinantal point processes provide a principled probabilistic model for selecting diverse subsets while balancing quality and diversity (Kulesza & Taskar, 2012). Submodular facility-location objectives similarly formalize coverage and redundancy reduction, with classical greedy algorithms providing approximation guarantees for monotone submodular maximization under cardinality constraints (Nemhauser et al., 1978). In evolutionary computation, quality-diversity methods such as MAP-Elites search for collections of high-performing but behaviorally distinct solutions, rather than optimizing a single best point (Mouret & Clune, 2015). Recent LLM work has brought related ideas into prompt and decoding optimization: Promptbreeder evolves task prompts through population-based self-improvement (Fernando et al., 2023), Plug-and-Play Language Models steer generation through gradient-based control without retraining the base model (Dathathri et al., 2020), and Contrastive Search improves open-ended generation by discouraging degeneration while preserving coherence (Su & Collier, 2023). Our approach builds on these ideas but changes the optimization target: we optimize persona populations rather than only prompts, logits, or samples, with the goal of producing useful creative diversity rather than only improving task accuracy or surface-level lexical variation.

##### Pluralism, coverage, and model homogeneity.

The motivation for optimizing persona diversity is closely related to recent concerns about output-space collapse. Work on pluralistic alignment argues that many tasks admit a spectrum of valid responses, and that alignment should preserve calibrated diversity rather than collapse toward a single normative answer (Sorensen et al., 2024). Spectrum Tuning further operationalizes this idea through distributional coverage and in-context steerability, showing that post-training can affect how well models cover diverse valid responses (Sorensen et al., 2026). Related evidence on artificial hiveminds suggests that LLMs can exhibit substantial homogeneity on open-ended tasks, even when many distinct responses would be reasonable (Jiang et al., 2026). These findings motivate our central hypothesis: increasing structured diversity in the persona or prompt space can increase diversity in the response space, provided that the personas remain task-relevant and high quality.

##### Creativity benchmarks and metrics.

Evaluating creativity in LLMs is challenging because novelty, usefulness, surprise, fluency, and diversity can diverge. Classic divergent-thinking paradigms such as the Alternative Uses Test have been adapted to evaluate whether LLMs can produce semantically distant but plausible uses for everyday objects (Stevenson et al., 2022), while the Divergent Association Task probes whether models can generate remote semantic associations (Chen & Ding, 2023). For creative writing, TTCW shows that LLM-generated stories often fall short of professional human writing under expert evaluation (Chakrabarty et al., 2024), and CS4 studies creativity under increasing numbers of story-writing constraints, highlighting trade-offs between originality, coherence, and instruction following (Atmakuru et al., 2024). Complementary metric work such as the Creativity Index quantifies linguistic novelty through attribution against web text (Lu et al., 2025), while CreativityPrism evaluates creativity holistically across tasks, domains, and metrics (Hou et al., 2026). These benchmarks motivate our evaluation design: to show that persona-conditioned generation improves creativity, it is not sufficient to produce stylistically different outputs; the outputs must be measurably more novel, diverse, coherent, and useful across multiple creativity settings.

## Appendix B Selection Algorithms and Proofs

### B.1 Adaptive Thresholded Coverage

#### B.1.1 Exact ILP formulation of the coverage objective

As outlined in Section 3.2, we formulate persona selection as a maximal-covering location problem rather than an additive maximum-similarity objective. While an additive model maximizes the summed similarity of every persona to its nearest exemplar (Wei et al., 2015), its marginal gain weights every demand point’s similarity improvement, allowing dense regions of the persona space to disproportionately dominate the objective. By contrast, under our thresholded coverage model, a candidate exemplar’s marginal gain is strictly the number of previously uncovered demand personas inside its radius-$r$ neighborhood; already-covered points contribute zero additional gain. (Under cosine dissimilarity, this effectively thresholds the cosine similarity at $\tau_{\mathrm{cov}}=1-r$, yielding a $\tau_{\mathrm{cov}}$-coverage model).

Recall the coverage objective for a selected subset $\mathcal{S}$ of cardinality $k$ at a fixed radius $r$: $F_{\mathrm{cov},m}(\mathcal{S};\mathcal{P},r)$ (equation 7). We adopt the convention $\min\varnothing=+\infty$, ensuring that no persona is covered by the empty set and $F_{\mathrm{cov},m}(\varnothing;\mathcal{P},r)=0$.

At a fixed radius $r$, the maximum-coverage persona-selection problem seeks a subset $\mathcal{S}^{\star}_{\mathrm{cov},m}(\mathcal{P};r)$ of cardinality $k$ that leaves as little of the candidate population uncovered as possible

$\mathcal{S}^{\star}_{\mathrm{cov},m}(\mathcal{P};r)\in\arg\max_{\begin{subarray}{c}\mathcal{S}\subseteq\mathcal{P}\\
|\mathcal{S}|=k\end{subarray}}F_{\mathrm{cov},m}(\mathcal{S};\mathcal{P},r).$

(9)

Because the inner $\min$ operator and the indicator function render this objective (equation 7) non-linear, we linearize it exactly. First, we define the coverage neighborhood of persona $p_{i}$, which always contains $i$ itself

$\mathcal{J}^{\mathrm{cov}}_{m}(i;r)=\bigl\{j\in[N_{\mathcal{P}}]:d_{m}^{\mathrm{P}}(p_{i},p_{j})\leq r\bigr\},$

(10)

We then introduce two sets of binary decision variables

- •

$\chi_{j}\in\{0,1\}$: selection indicator for exemplar $p_{j}$;
- •

$z_{i}^{\mathrm{cov}}\in\{0,1\}$: covered indicator for candidate persona $p_{i}$.

Writing $\bm{\chi}=(\chi_{1},\ldots,\chi_{N_{\mathcal{P}}})^{\top}$ and $\mathbf{z}^{\mathrm{cov}}=(z_{1}^{\mathrm{cov}},\ldots,z_{N_{\mathcal{P}}}^{\mathrm{cov}})^{\top}$, our goal is to select exactly $k$ exemplars to maximize the unnormalized covered count. Structuring the objective to be integer-valued allows us to pose the exact maximal covering location model as the following Integer Linear Program (ILP)

$\displaystyle\underset{\bm{\chi},\mathbf{z}^{\mathrm{cov}}}{\text{maximize}}\quad$

$\displaystyle\sum_{i=1}^{N_{\mathcal{P}}}z_{i}^{\mathrm{cov}}$

(11)

subject to

$\displaystyle z_{i}^{\mathrm{cov}}\leq\sum_{j\in\mathcal{J}^{\mathrm{cov}}_{m}(i;r)}\chi_{j}$

$\displaystyle\forall i\in[N_{\mathcal{P}}],$

(12)

$\displaystyle\sum_{j=1}^{N_{\mathcal{P}}}\chi_{j}=k,$

(13)

$\displaystyle\chi_{j}\in\{0,1\},\quad z_{i}^{\mathrm{cov}}\in\{0,1\}$

$\displaystyle\forall i,j\in[N_{\mathcal{P}}].$

(14)

Dividing the optimum of this solver objective by $N_{\mathcal{P}}$ perfectly recovers $F_{\mathrm{cov},m}$ (equation 7).

###### Remark 1 (Model Size).

This program requires only $2N_{\mathcal{P}}$ binary variables and $N_{\mathcal{P}}+1$ constraints. This is highly efficient compared to the $N_{\mathcal{P}}^{2}$ continuous assignment variables and $N_{\mathcal{P}}^{2}$ linking constraints required by the strong $k$-median formulation of the additive objective. Furthermore, the dissimilarities enter the coverage constraint (equation 12) only through the Boolean level sets $\mathcal{J}^{\mathrm{cov}}_{m}(i;r)$ (equation 10), meaning no similarity normalization, frozen reference scale, or integer rescaling of distances is needed to pose the model.

#### B.1.2 Formulation properties

The thresholded coverage objective avoids the complex scale bookkeeping required by additive formulations. Its key structural properties stem from the fact that the optimization depends on the dissimilarity metric strictly through its Boolean level sets.

###### Theorem 4 (Ordinal Invariance).

Let $g:\mathbb{R}_{\geq 0}\rightarrow\mathbb{R}_{\geq 0}$ be strictly increasing function with $g(0)=0$. Replacing the dissimilarity metric $d_{m}^{\mathrm{P}}$ with $g\circ d_{m}^{\mathrm{P}}$ and the radius $r$ by $g(r)$ leaves every coverage neighborhood $\mathcal{J}^{\mathrm{cov}}_{m}(i;r)$ (equation 10) unchanged. Consequently, the feasible set, the objective function, and the optimizers of the ILP formulation (equation 11–equation 14) remain strictly identical.

###### Proof.

The program depends on the dissimilarity metric solely through the sets $\mathcal{J}^{\mathrm{cov}}_{m}(i;r)$. Because $g$ is strictly increasing, the inequality $d_{m}^{\mathrm{P}}(p_{i},p_{j})\leq r$ holds if and only if $g(d_{m}^{\mathrm{P}}(p_{i},p_{j}))\leq g(r)$. Therefore, every level set, and the entire optimization program by extension, is perfectly preserved. ∎

In practice, this means that formulating the cosine variant as a similarity threshold $\tau_{\mathrm{cov}}$ or as a distance radius $r=1-\tau_{\mathrm{cov}}$ selects the exact same personas. No frozen reference scale is required to ensure the objective is non-negative or strictly comparable across different candidate populations.

###### Theorem 5 (Integrality of Relaxed Coverage Indicators).

If only the covered indicators are relaxed to continuous bounds $z_{i}^{\mathrm{cov}}\in[0,1]$, then for any fixed, feasible binary selection vector $\bm{\chi}\in\{0,1\}^{N_{\mathcal{P}}}$, the relaxed program is maximized by

$(z_{i}^{\mathrm{cov}})^{\star}=\min\Bigl\{1,\sum_{j\in\mathcal{J}^{\mathrm{cov}}_{m}(i;r)}\chi_{j}\Bigr\}\in\{0,1\}.$

Thus, this relaxation is exact: integrality is inherently guaranteed for the covered-indicator block whenever $\bm{\chi}$ is binary. (Note: This does not assert integrality of the full LP relaxation where $\bm{\chi}$ is also relaxed.)

###### Proof.

The objective is non-decreasing in each $z_{i}^{\mathrm{cov}}$, and distinct rows are coupled only through $\bm{\chi}$. Therefore, the solver independently raises each $z_{i}^{\mathrm{cov}}$ to the largest value permitted by the coverage constraint (equation 12) and the upper bound $z_{i}^{\mathrm{cov}}\leq 1$. That value is the minimum of $1$ and a non-negative integer, which is inherently binary. ∎

###### Remark 2 (Demand Aggregation).

Personas sharing identical coverage neighborhoods at radius $r$ can be merged into a single demand row with an integer weight without altering the optimum. While near-duplicate personas may share their neighborhoods and can thus be aggregated, spatial proximity alone does not guarantee identical neighborhood rows.

###### Lemma 1 (Monotone Submodularity).

The unnormalized covered count $\mathcal{S}\mapsto N_{\mathcal{P}}\,F_{\mathrm{cov},m}(\mathcal{S};\mathcal{P},r)$ is normalized, monotone, and submodular. Therefore, a standard greedy algorithm attains at least a $(1-1/e)$ fraction of the optimal covered count (Nemhauser et al., 1978).

The covered count evaluates to $\bigl|\bigcup_{p_{j}\in\mathcal{S}}\{i\in[N_{\mathcal{P}}]:j\in\mathcal{J}^{\mathrm{cov}}_{m}(i;r)\}\bigr|$, which is the cardinality of a union of finite sets indexed by the selected exemplars. This constitutes a classical coverage function, and all coverage functions are normalized, monotone, and submodular. ∎

As previewed in Section 3.2, we utilize Lemma 1 not as an approximation guarantee (since our final selection algorithm below is exact), but as the mathematical engine for the cheap, one-sided greedy certificates that keep the exact solver out of most of the vast majority of the radius search space.

#### B.1.3 Adaptive radius calibration

As outlined in Section 3.2, manually fixing the radius $r$ would reintroduce exactly the dissimilarity-specific scaling that Theorem 4 explicitly eliminates. We therefore calibrate it from a scale-free parameter: a target coverage level $c_{\mathrm{cov}}\in(0,1]$, mapping to an absolute covered-count target $n_{\mathrm{cov}}=\lceil c_{\mathrm{cov}}N_{\mathcal{P}}\rceil$.

The calibrated radius is defined as the smallest possible radius at which some size-$k$ subset successfully meets the target

$r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}})=\min\Bigl\{r\geq 0:\max_{\begin{subarray}{c}\mathcal{S}\subseteq\mathcal{P}\\
|\mathcal{S}|=k\end{subarray}}N_{\mathcal{P}}\,F_{\mathrm{cov},m}(\mathcal{S};\mathcal{P},r)\geq n_{\mathrm{cov}}\Bigr\},$

(15)

In a metric space, this formulation specialized to the discrete generalized $k$-center-with-outliers objective (Charikar et al., 2001), accommodating $N_{\mathcal{P}}-n_{\mathrm{cov}}$ outliers. (Note: Our exact finite search operates strictly on pairwise dissimilarities and does not assume a triangle inequality.) The final selection algorithm is lexicographic: it first discovers the minimal radius $r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}})$ (equation 15), and then break ties among radius-optimal subsets by maximizing the covered count (equation 11) at that exact radius. We denote this calibrated selector by

$\mathcal{S}^{\star}_{\mathrm{acov},m}(\mathcal{P};c_{\mathrm{cov}})\in\arg\max_{\begin{subarray}{c}\mathcal{S}\subseteq\mathcal{P}\\
|\mathcal{S}|=k\end{subarray}}F_{\mathrm{cov},m}\!\left(\mathcal{S};\mathcal{P},r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}})\right).$

(16)

###### Lemma 2 (Finite Candidate Radii).

For the finite pairwise spectrum $\Lambda_{m}(\mathcal{P})$ defined in equation 6, every fixed subset $\mathcal{S}$ has a covered count that is non-decreasing in $r$ and constant between consecutive values of $\Lambda_{m}(\mathcal{P})$. Consequently, the same holds for its maximum over all size-$k$ subsets. The feasible set of the adaptive radius objective (equation 15) is therefore the half-line $[r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}}),\infty)$, and the exact minimum $r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}})\in\Lambda_{m}(\mathcal{P})$.

###### Proof.

As $r$ grows, the indicator function in the coverage objective (equation 7) can change only when $r$ crosses a realized dissimilarity in the matrix, as the coverage events $\{\min_{p_{j}\in\mathcal{S}}d_{m}^{\mathrm{P}}(p_{i},p_{j})\leq r\}$ are nested in $r$. Hence, every covered count is a non-decreasing step function whose jumps lie exactly in $\Lambda_{m}(\mathcal{P})$. Since the pointwise maximum over the finitely many size-$k$ subsets is also a step function with jumps in $\Lambda_{m}(\mathcal{P})$, the smallest feasible radius is inherently attained at a jump point. ∎

By Lemma 2, calibration reduces to an exact discrete search over the sorted distinct values of $\Lambda_{m}(\mathcal{P})$ (Hochbaum & Shmoys, 1986). To avoid invoking the computationally heavy ILP solver for every probe, we evaluate the monotone decision problem of whether $k$ exemplars can cover at least $n_{\mathrm{cov}}$ personas at radius $r$, using a standard size-$k$ greedy maximum-coverage construction. Let $G_{m}(r)$ denote the covered count returned by this greedy heuristic. Three certificate mechanisms resolve the vast majority of search probes instantly:

1. 1.

Greedy feasibility certificate. If $G_{m}(r)\geq n_{\mathrm{cov}}$, the probed radius is immediately certified as feasible.
2. 2.

Greedy infeasibility certificate. By the monotone submodularity established in Lemma 1, the optimal covered count is strictly bounded above by $\lfloor G_{m}(r)/(1-1/e)\rfloor$. If this proven upper bound falls below $n_{\mathrm{cov}}$, the probed radius is mathematically certified as infeasible.
3. 3.

Certificate tightening. Any feasible selection $\mathcal{S}$ remains feasible down to its own minimal radius (the $n_{\mathrm{cov}}$-th smallest nearest-exemplar dissimilarity under $\mathcal{S}$). This allows the feasible bracket to jump far below the initially probed radius in a single computational step.

Probes falling into the narrow residual window are resolved via bounded optimization. The exact ILP solver attempts to maximize the covered count but is instructed to terminate early the moment an incumbent reaches $n_{\mathrm{cov}}$ (a feasibility certificate) or its proven upper bound drops below $n_{\mathrm{cov}}$ (an infeasibility certificate that remains mathematically valid even if cut off by a time limit, because the objective is strictly integer-valued). By monotonicity, the search terminates as soon as it certifies that the immediate candidate predecessor of $r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}})$ is infeasible, whenever such a predecessor exists. That final certificate may come from the greedy upper bound or the exact solver; no lower-candidate certificate is needed when the optimum is $r_{m,(1)}$, the absolute minimum dissimilarity in the spectrum.

#### B.1.4 Exact algorithm

Maximum coverage is NP-hard (Feige, 1998) when the selection budget is part of the input, and exact optimization can be computationally expensive in the worst-case. However, our compact ILP formulation (equation 11–equation 14) is highly tractable in practice. To resolve the exact probes during discrete search, the formulation is warm-started with the greedy incumbent and evaluated by an exact integer or constraint solver (e.g., CP-SAT).

We accept a final solution as exact only when it achieves certified optimal status. Because the unnormalized covered count is integral, an incumbent solution is automatically certified as optimal once its proven mathematical upper bound drops less than one unit above it.

Algorithm 1 Exact Adaptive Thresholded-Coverage Selection

 1: Input: Candidate population $\mathcal{P}$ of size $N_{\mathcal{P}}$, dissimilarity index $m$, target size $k$, target coverage $c_{\mathrm{cov}}$ 

 2: Embed each $p_{i}\in\mathcal{P}$ $\triangleright$ $\mathcal{O}(N_{\mathcal{P}})$ encoder calls 

 3: Compute $D^{\mathrm{P}}_{m,ij}\leftarrow d_{m}^{\mathrm{P}}(p_{i},p_{j})$ and $\mathbf{D}_{m}^{\mathrm{P}}\leftarrow(D^{\mathrm{P}}_{m,ij})_{i,j=1}^{N_{\mathcal{P}}}$ $\triangleright$ $\mathcal{O}(N_{\mathcal{P}}^{2})$ pair evaluations 

 4: $n_{\mathrm{cov}}\leftarrow\lceil c_{\mathrm{cov}}N_{\mathcal{P}}\rceil$ $\triangleright$ $\mathcal{O}(1)$ 

 5: Form $\Lambda_{m}(\mathcal{P})$ and sort it as $r_{m,(1)}<\cdots<r_{m,(L_{m})}$ $\triangleright$ naively $\mathcal{O}(N_{\mathcal{P}}^{2}\log N_{\mathcal{P}})$ 

 6: $\ell_{\mathrm{hi}}\leftarrow L_{m}$ with any size-$k$ witness feasible at $r_{m,(L_{m})}$; $\ell_{\mathrm{lo}}\leftarrow 0$ $\triangleright$ $0$ is a sentinel, never a radius index 

 7: Apply greedy certificates and witness tightening to the bracket, preserving feasible $\ell_{\mathrm{hi}}$ and either $\ell_{\mathrm{lo}}=0$ or certified-infeasible $\ell_{\mathrm{lo}}$ 

 8: while $\ell_{\mathrm{lo}}<\ell_{\mathrm{hi}}-1$ do 

 9: Probe $\ell\leftarrow\ell_{\mathrm{hi}}-1$ at radius $r_{m,(\ell)}$: greedy certificates, else the bounded-optimization oracle 

 10: if feasible, with witness cover $\mathcal{S}$ then 

 11: $\ell_{\mathrm{hi}}\leftarrow$ index of the minimal radius of $\mathcal{S}$ $\triangleright$ certificate tightening 

 12: else 

 13: $\ell_{\mathrm{lo}}\leftarrow\ell$ $\triangleright$ certified infeasible 

 14: end if 

 15: end while 

 16: $r^{\star}\leftarrow r_{m,(\ell_{\mathrm{hi}})}$ 

 17: Solve equation 11–equation 14 at $r=r^{\star}$ to certified optimality, warm-started with the incumbent cover 

 18: Output: Globally optimal coverage subset $\mathcal{S}^{\star}_{\mathrm{acov},m}(\mathcal{P};c_{\mathrm{cov}})$ and calibrated radius $r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}})=r^{\star}$ 

###### Remark 3 (Probe Schedule and Time Limits).

Any probe schedule that terminates with the tight bracket $\ell_{\mathrm{lo}}=\ell_{\mathrm{hi}}-1$ mathematically certifies the same minimal radius. Alternative schedules can change both the number and difficulty of radius decisions. For example, sequential probing can require $O(L_{m})$ decisions, whereas binary search requires $O(\log L_{m})$ certified decisions. If a bounded-optimization probe is cut off by an imposed solver time limit and is therefore conservatively treated as infeasible, the returned selection is still a valid optimal cover at the returned radius. However, that radius acts only as an upper bound on the true minimal radius $r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}})$. The exact optimality guarantee established in Theorem 1 applies only when every decisive infeasibility result is formally certified.

#### B.1.5 Optimality guarantee

###### Proof.

The proof of global optimality relies on three sequential guarantees:

Termination. The discrete distance spectrum $\Lambda_{m}(\mathcal{P})$ is finite. Since every iteration of the while-loop in Algorithm 1 must either strictly lower the upper bound $\ell_{\mathrm{hi}}$ by at least one index or raise the lower bound $\ell_{\mathrm{lo}}$ to $\ell_{\mathrm{hi}}-1$, the search space strictly shrinks at every step. Therefore, the algorithm is guaranteed to terminate in finite time.

Radius optimality. Two invariants are maintained throughout the execution of the search loop. First, the radius $r_{m,(\ell_{\mathrm{hi}})}$ is always feasible, guaranteed by a stored size-$k$ witness cover. (Certificate tightening preserves this invariant because any cover is naturally feasible down to its own internal minimal radius by construction.) Second, either $\ell_{\mathrm{lo}}=0$ (acting as the initialized sentinel) or $r_{m,(\ell_{\mathrm{lo}})}$ is certified infeasible. This refutation is valid whether it comes from the greedy certificate (validated by the submodularity established in Lemma 1) or from the exact solver (whose proven bound acts as a strict upper bound on the true integral optimum.)

Upon termination, the bracket perfectly tightens. Either $\ell_{\mathrm{hi}}=1$, meaning the smallest candidate radius is in the spectrum is feasible, or $\ell_{\mathrm{lo}}=\ell_{\mathrm{hi}}-1\geq 1$, meaning the immediate predecessor to the upper bound is infeasible. By monotonicity and the discrete step-function property established in Lemma 2, this guarantees that the returned radius is the global minimum

$r^{\star}=r_{m,(\ell_{\mathrm{hi}})}=r^{\star}_{m}(\mathcal{P};c_{\mathrm{cov}}).$

Coverage optimality at $r^{\star}$. The final step of the algorithm executes a bounded optimization over the finite set of selection vectors $\bm{\chi}\in\{0,1\}^{N_{\mathcal{P}}}$ subject to the exact cardinality constraint $\sum_{j}\chi_{j}=k$. The ILP solver evaluates this space and yields a feasible incumbent cover alongside a proven upper bound on the maximum possible covered count. Achieving a certified optimal status guarantees that these two values are equal. Furthermore, because the unnormalized covered count is integer-valued, proving an absolute gap of less than one is sufficient to rule out the existence of a better feasible selection. ∎

### B.2 Max–Min Dispersion Persona Selection

#### B.2.1 Structural properties and thresholded equivalence

Unlike greedy heuristics, the exact incremental-clique method relies on the discrete topology of the solution space rather than the continous geometric properties of the embedding space.

###### Assumption 1 (Pairwise dissimilarity).

The chosen dissimilarity function $d_{m}^{\mathrm{P}}(\cdot,\cdot)$ is symmetric and non-negative. However, a triangle inequality is not required for the exact clique reduction to hold.

The theoretical guarantee of this exact search is grounded in the finite, discrete nature of the candidate pool:

###### Lemma 3 (Bottleneck Distance, (Erkut, 1990)).

Because the candidate population $\mathcal{P}$ is finite, the optimal value $F_{\mathrm{disp},m}(\mathcal{S}^{\star}_{\mathrm{disp},m}(\mathcal{P}))$ equals the weight of at least one edge in the complete pairwise-dissimilarity graph on constructed on $\mathcal{P}$.

#### B.2.2 Exact incremental-clique algorithm

Algorithm 2 Exact Incremental-Clique Max–Min Dispersion

 1: Input: Candidate population $\mathcal{P}$, target size $k$, persona dissimilarity $d_{m}^{\mathrm{P}}$ 

 2: Compute the distinct pairwise-dissimilarity levels $\Lambda_{m}(\mathcal{P})$ and order them as $r_{m,(1)}<\cdots<r_{m,(L_{m})}$. 

 3: Initialize $\mathcal{G}=(\mathcal{P},\mathcal{E})$ with $\mathcal{E}\leftarrow\emptyset$ 

 4: for $\ell=L_{m},L_{m}-1,\ldots,1$ do 

 5: $\mathcal{E}_{\ell}\leftarrow\{\{p_{a},p_{b}\}:a<b,\ d_{m}^{\mathrm{P}}(p_{a},p_{b})=r_{m,(\ell)}\}$ 

 6: for each edge $\{p_{a},p_{b}\}\in\mathcal{E}_{\ell}$ do 

 7: $\mathcal{E}\leftarrow\mathcal{E}\cup\{\{p_{a},p_{b}\}\}$ 

 8: $\mathcal{N}_{a,b}\leftarrow\{p_{c}\in\mathcal{P}:\{p_{a},p_{c}\}\in\mathcal{E}\land\{p_{b},p_{c}\}\in\mathcal{E}\}$ 

 9: if $|\mathcal{N}_{a,b}|\geq k-2$ then 

 10: Test whether $\mathcal{G}[\mathcal{N}_{a,b}]$ contains a $(k-2)$-clique 

 11: if a $(k-2)$-clique $\mathcal{Q}$ exists then 

 12: Return $\mathcal{S}^{\star}_{\mathrm{disp},m}(\mathcal{P})\leftarrow\mathcal{Q}\cup\{p_{a},p_{b}\}$ 

 13: end if 

 14: end if 

 15: end for 

 16: end for 

#### B.2.3 Optimality guarantee

###### Proof.

Let $\delta^{\star}$ denote the optimal max–min dispersion. By Lemma 3 (the bottleneck lemma), $\delta^{\star}=r_{m,(\ell^{\star})}$ for some threshold in the sorted distance spectrum. After all edges at threshold $r_{m,(\ell)}$ have been inserted, Algorithm 2 has effectively constructed the threshold graph

$\mathcal{G}_{\ell}=\bigl(\mathcal{P},\{\{p,p^{\prime}\}:p\neq p^{\prime},\ d_{m}^{\mathrm{P}}(p,p^{\prime})\geq r_{m,(\ell)}\}\bigr).$

A size-$k$ subset has a minimum internal dispersion of at least $r_{m,(\ell)}$ if and only if it forms a full $k$-clique in $\mathcal{G}_{\ell}$. The algorithm processes thresholds from largest to smallest and returns as soon as the first $k$-clique is completed. If a subset with a strictly larger dispersion existed, its corresponding clique would have been fully connected at an earlier (larger) threshold and the algorithm would have already terminated. Hence the returned clique inherently possesses the bottleneck distance $r_{m,(\ell^{\star})}=\delta^{\star}$, proving it is globally optimal. ∎

###### Remark 4 (Computational Efficiency via Sparsity).

Although finding a size-$k$ clique is NP-hard in general, the threshold graphs evaluated during the earliest stages of the algorithm (the largest distances) are sparse. For our experiment setting of $k=5$, each local feasibility test reduces to triangle detection in the mutual neighborhood $\mathcal{N}_{a,b}$. A direct implementation has a coarse polynomial bound of $O(N_{\mathcal{P}}^{5})$, while this sparsity reduce actual search costs.

## Appendix C Generation Algorithms and Proofs

### C.1 Uniform-Coverage MCMC Persona Generation

We propose Uniform-Coverage MCMC (UC-MCMC), a persona-generation sampler whose operational target assigns equal probability mass to the reachable cells of a fixed, finite-resolution partition of semantic directions. Within each cell, a frozen language model supplies a reference base law favoring linguistically plausible personas; valid proposals that land in previously unoccupied cells act to expand the active target in hindsight. The construction successfully pursues coverage through its sampling law, rather than by first generating a pool and then retrospectively equalizing its cell counts.

##### State Space and Validity.

We specialize $\Omega$ to the countable persona state space of canonically serialized, EOS-terminated persona token sequences up to a fixed maximum length. A nonterminating generation is represented by a failure symbol $\bot\notin\Omega$. Let $\operatorname{val}:\Omega\rightarrow\{0,1\}$ be a fixed validity function. This function may incorporate a cached LLM judgment, provided that the model, prompt, decoding rule, and cache are frozen so that $\operatorname{val}(p)$ is deterministic. We extend this function with the convention $\operatorname{val}(\bot)=0$.

##### Semantic Geometry and Cell Partitions.

Let $\widetilde{\phi}$ be the MRL-truncated text embedding, whose restriction to the persona state space maps $\Omega$ to $\mathbb{R}^{d}_{\mathrm{M}}$. We freeze a center $\widehat{\mu}$ and a nonsingular whitening map $W$ (computed using only the baseline population or a separate pilot sample). The semantic direction of a persona is defined as its normalized projection

$\mathbf{z}_{W}(p)=\frac{W\{\widetilde{\phi}(p)-\widehat{\mu}\}}{\left\|W\{\widetilde{\phi}(p)-\widehat{\mu}\}\right\|_{2}}\in\mathbb{S}^{d_{\mathrm{M}}-1}.$

(17)

We assume the denominator is nonzero for every valid persona. We then partition the sphere $\mathbb{S}^{d_{\mathrm{M}}-1}$ into $M$ measurable, equal-area cells $\mathcal{C}_{1},\ldots,\mathcal{C}_{M}$, with deterministic tie-breaking on cell boundaries. (Equal-area, small-diameter sphere partitions can be constructed using, for example, the recursive zonal method of Leopardi (2006).) We define the cell-assignment function $c(p)=j$ when $\mathbf{z}_{W}(p)\in\mathcal{C}_{j}$, allowing use to formally define the valid persona set within cell $j$ as

$\Omega_{j}=\{p\in\Omega:\operatorname{val}(p)=1,\ c(p)=j\}.$

(18)

Note that equal area is required for the geometric interpretation formalized below, but the underlying MCMC validity results require only a fixed measurable partition.

##### Base Law and Cell-Conditioned Targets.

Let $G_{\theta_{\mathrm{P}}}$ be the frozen persona-generation model and let $x_{\mathrm{gen}}$ be its fully serialized, fixed prompt. For persona $p$, let $w_{1:L(p)}$ be its exact output token sequence, excluding terminal EOS. We define the base probability mass of $p$ as

$b(p)=\left\{\prod_{\ell=1}^{L(p)}G_{\theta_{\mathrm{P}}}(w_{\ell}\mid x_{\mathrm{gen}},w_{<\ell})\right\}G_{\theta_{\mathrm{P}}}(\mathrm{EOS}\mid x_{\mathrm{gen}},w_{\leq L(p)}).$

(19)

Every generation outcome outside $\Omega$ is mapped to the failure symbol $\bot$ without resampling. Thus, we set

$b(\bot)=1-\sum_{p\in\Omega}b(p)$

as the probability law on $\Omega_{\bot}:=\Omega\cup\{\bot\}$, while $\bot$ carries zero target weight because $\operatorname{val}(\bot)=0$. We assume $b(p)>0$ for every valid persona, which naturally holds for raw softmax sampling when all canonical output tokens remain in support.

In our primary configuration, the global independence proposal is exactly this completion law

$q_{0}(p^{\prime}\mid p)=q_{0}(p^{\prime})=b(p^{\prime}).$

(20)

The base mass of cell $j$, accounting for validity, is therefore

$B_{j}=\sum_{p\in\Omega}b(p)\operatorname{val}(p)\mathbbm{1}\{c(p)=j\},\qquad\mathcal{R}=\{j:B_{j}>0\},$

(21)

where $\mathcal{R}$ is defined as the set of reachable cells. For any $j\in\mathcal{R}$, the within-cell target distribution is defined as

$\pi_{j}(p)=\frac{b(p)\operatorname{val}(p)\mathbbm{1}\{c(p)=j\}}{B_{j}}.$

(22)

For an active-cell index set $\mathcal{I}\subseteq\mathcal{R}$, the target distribution of a single emitted persona is the equal-cell mixture

$\Pi_{\mathcal{I}}=\frac{1}{|\mathcal{I}|}\sum_{j\in\mathcal{I}}\pi_{j},\qquad\Pi_{\mathcal{I}}(\Omega_{j})=\frac{1}{|\mathcal{I}|}\quad(j\in\mathcal{I}).$

(23)

In contrast, the joint target distribution for the full population containing exactly one chain per cell is the product measure

$\Gamma_{\mathcal{I}}=\bigotimes_{j\in\mathcal{I}}\pi_{j}.$

(24)

###### Remark 5 (Distributional Distinctions).

The distinction between $\pi_{j}$, $\Pi_{\mathcal{I}}$, and $\Gamma_{\mathcal{I}}$ is critical: $\pi_{j}$ is a localized within-cell persona law, $\Pi_{\mathcal{I}}$ is the desired marginal law of a single randomly emitted persona, and $\Gamma_{\mathcal{I}}$ is the stationary joint law of the entire population of parallel cell chains. The unknown masses $B_{j}$ never need to be estimated, as they cancel from all within-cell Metropolis–Hastings ratios, while the parallel cell chains and the uniform scheduler inherently supply the equal mixture weights required by equation 23.

##### Resolution-Limited Directional Uniformity.

The following lemma formalizes the finite-resolution connection to true directional uniformity across the continuous semantic sphere.

###### Lemma 4 (Wasserstein Bound on Uniformity).

Let $\sigma_{\mathcal{I}}$ be the normalized spherical surface measure on $\mathcal{C}_{\mathcal{I}}=\bigcup_{j\in\mathcal{I}}\mathcal{C}_{j}$, let $\nu_{\mathcal{I}}=(\mathbf{z}_{W})_{\#}\Pi_{\mathcal{I}}$ be the pushforward of $\Pi_{\mathcal{I}}$ to the sphere, and let $\Delta_{j}$ be the geodesic diameter of cell $\mathcal{C}_{j}$. For every Wasserstein order $q_{\mathrm{W}}\geq 1$

$W_{q_{\mathrm{W}}}(\nu_{\mathcal{I}},\sigma_{\mathcal{I}})\leq\left(\frac{1}{|\mathcal{I}|}\sum_{j\in\mathcal{I}}\Delta_{j}^{q_{\mathrm{W}}}\right)^{1/q_{\mathrm{W}}}\leq\max_{j\in\mathcal{I}}\Delta_{j}.$

(25)

###### Proof.

Since both measures assign a probability mass $1/|\mathcal{I}|$ to every individual cell $\mathcal{C}_{j}$, we can couple their conditional distributions separately within each respective cell. The physical geodesic distance between any two points coupled inside $\mathcal{C}_{j}$ is naturally bounded by its diameter $\Delta_{j}$. ∎

Lemma 4 connects equal cell masses to directional uniformity when cell diameters are small. Our implementation uses ten orthonormal sign cuts in 128 dimensions, to the shown bound does not provide a nontrivial approximation guarantee to uniform surface measure. Rather, the operational guarantee is equal allocation across reachable cells.

##### Component Kernels and Acceptance Probabilities

In addition to the global independence proposal $q_{0}$, let $q_{1},\ldots,q_{L_{q}}$ be a set of fixed, exactly evaluable local-edit or block proposals. At each step, the algorithm first draws a proposal type $\ell$ with a fixed probability $\omega_{\ell}>0$, such that $\sum_{\ell=0}^{L_{q}}\omega_{\ell}=1$, and then applies a component-specific Metropolis–Hastings (MH) correction.

For a chain assigned to an active cell $j$, the acceptance probability for transitioning from an incumbent persona $p$ to a proposed persona $p^{\prime}$ is

$\alpha_{j,\ell}(p,p^{\prime})=\mathbbm{1}\{p^{\prime}\in\Omega_{j}\}\min\left\{1,\,\frac{b(p^{\prime})q_{\ell}(p\mid p^{\prime})}{b(p)q_{\ell}(p^{\prime}\mid p)}\right\}.$

(26)

A zero reverse probability implies a zero acceptance probability. Importantly, if the proposal type or edited block is selected with a state-dependent probability, that probability must be explicitly included in the forward–reverse ratio. Equation equation 26 describes a random mixture of separately corrected kernels; it does not represent the acceptance ratio for a single marginalized mixture proposal.

Let $K_{j,\ell}$ denote the resulting accept–reject kernel for proposal $\ell$, which includes the self-transition upon rejection, and define the full mixture kernel as

$K_{j}=\sum_{\ell=0}^{L_{q}}\omega_{\ell}K_{j,\ell}.$

(27)

###### Theorem 6 (Cell-Kernel Correctness and Matched Refresh).

For every reachable cell $j$, each component kernel $K_{j,\ell}$ is reversible with respect to $\pi_{j}$; hence the mixture $K_{j}$ leaves $\pi_{j}$ invariant. Moreover, under the matched global proposal ($q_{0}=b$), for every $p\in\Omega_{j}$, proposal value $p^{\prime}\in\Omega_{\bot}$, and measurable subset $E\subseteq\Omega_{j}$

$\displaystyle\alpha_{j,0}(p,p^{\prime})$

$\displaystyle=\mathbbm{1}\{p^{\prime}\in\Omega_{j}\},$

(28)

$\displaystyle K_{j,0}(p,E)$

$\displaystyle=B_{j}\pi_{j}(E)+(1-B_{j})\delta_{p}(E),$

(29)

$\displaystyle K_{j}(p,E)$

$\displaystyle\geq\omega_{0}B_{j}\pi_{j}(E).$

(30)

where $\delta_{p}$ denotes the Dirac probability measure at $p$. Consequently, for every arbitrary initialization law $\zeta$ supported on $\Omega_{j}$ and every integer $n\geq 0$

$\left\|\zeta K_{j}^{n}-\pi_{j}\right\|_{\mathrm{TV}}\leq(1-\omega_{0}B_{j})^{n}.$

(31)

###### Proof.

For any two valid same-cell states $p,p^{\prime}\in\Omega_{j}$, the two directional probability flows between them under kernel $\ell$ equal

$\min\{\pi_{j}(p)q_{\ell}(p^{\prime}\mid p),\pi_{j}(p^{\prime})q_{\ell}(p\mid p^{\prime})\}.$

Since this flow is perfectly symmetric, detailed balance is satisfied by the standard Metropolis–Hastings argument (Hastings, 1970; Tierney, 1994).

When evaluating the global proposal ($q_{0}=b$), the proposal probabilities and base-weight terms cancel out for any valid same-cell move. A global proposal therefore hits $\Omega_{j}$ with total probability $B_{j}$ and, conditional on successfully doing so, is distributed according to law $\pi_{j}$, yielding the independent refresh kernel $K_{j,0}$ (equation 29). Because $K_{j,0}$ is drawn with probability $\omega_{0}$, the fixed mixture satisfies the minorization condition (equation 30). Finally, the resulting total-variation convergence bound follows from the classical Doeblin coupling argument (Mengersen & Tweedie, 1996; Rosenthal, 1995). ∎

###### Remark 6 (Global Cancellation and Strict Density Requirements).

The cancellation that occurs for global proposals is mathematically beneficial, not degenerate: a same-cell hit results in an exact, independent refresh from the target $\pi_{j}$. (The overall global acceptance rate may still appear small, because invalid and foreign-cell proposals remain as source-chain self-transitions.)

However, for this exactness to hold, the forward and reverse proposal probabilities must describe the actual sampling law, including the EOS token and any block-selection probabilities. Therefore, the primary LLM implementation must sample raw categorical probabilities without top-$k_{\mathrm{dec}}$, top-$p_{\mathrm{dec}}$, retry-until-valid, or unaccounted many-to-one text normalization. If perfectly reversible local-edit blocks cannot be specified for free-form prose, the local component should be implemented exclusively as full-persona global MH proposal, ensuring the population-level random scan in equation 32 remains valid.

#### C.1.3 The Hindsight-Spawning Population Algorithm.

Let $\mathcal{P}_{0}$ be the baseline persona population. We initialize the active-cell index set as the set of valid cells discovered in the baseline

$\mathcal{I}_{0}=\{c(p):p\in\mathcal{P}_{0},\ \operatorname{val}(p)=1\}.$

For each $j\in\mathcal{I}_{0}$, we choose one arbitrary valid seed $P^{(j)}\in\Omega_{j}$, assuming its base weight $b(P^{(j)})>0$. This seed may instead be drawn uniformly from the baseline personas residing in that cell; its specific initialization law does not affect the anytime cell-level guarantees established below.

Algorithm 3 Uniform-Coverage MCMC Persona Generation

 1: Baseline population $\mathcal{P}_{0}$; frozen evaluation components $(\operatorname{val},\mathbf{z}_{W},c,b)$; proposals $\{q_{\ell}\}_{\ell=0}^{L_{q}}$ and their probabilities $\{\omega_{\ell}\}_{\ell=0}^{L_{q}}$; total iterations $T_{\mathrm{M}}$ 

 2: Initialize $\mathcal{I}_{0}$ and one starting state $P^{(j)}\in\Omega_{j}$ for every $j\in\mathcal{I}_{0}$ 

 3: for $t=1,\ldots,T_{\mathrm{M}}$ do 

 4: Draw a target cell $J_{t}\mid\mathcal{F}_{t-1}\sim\operatorname{Uniform}(\mathcal{I}_{t-1})$ 

 5: Draw a proposal type $H_{t}\sim\operatorname{Categorical}(\omega_{0},\ldots,\omega_{L_{q}})$ 

 6: Set $p\leftarrow P^{(J_{t})}$ and draw a candidate $P^{\prime}_{t}\sim q_{H_{t}}(\cdot\mid p)$ 

 7: Set $\mathcal{I}_{t}\leftarrow\mathcal{I}_{t-1}$ and leave the source chain $P^{(J_{t})}$ unchanged by default 

 8: if $\operatorname{val}(P^{\prime}_{t})=1$ then 

 9: $j^{\prime}\leftarrow c(P^{\prime}_{t})$ 

 10: if $j^{\prime}=J_{t}$ then 

 11: Draw $U_{t}\sim\operatorname{Uniform}(0,1)$ 

 12: if $U_{t}\leq\alpha_{J_{t},H_{t}}(p,P^{\prime}_{t})$ then 

 13: $P^{(J_{t})}\leftarrow P^{\prime}_{t}$ 

 14: end if 

 15: else if $j^{\prime}\notin\mathcal{I}_{t-1}$ then 

 16: Spawn a new chain $P^{(j^{\prime})}\leftarrow P^{\prime}_{t}$ and expand the active set $\mathcal{I}_{t}\leftarrow\mathcal{I}_{t-1}\cup\{j^{\prime}\}$ $\triangleright$ hindsight seed; not an accepted source move 

 17: end if 

 18: end if 

 19: Emit the post-transition source state $P_{t}^{\mathrm{emit}}\leftarrow P^{(J_{t})}$ 

 20: end for 

 21: MCMC trace $(P_{1}^{\mathrm{emit}},\ldots,P_{T_{\mathrm{M}}}^{\mathrm{emit}})$, final active population, and a separately labeled discovery archive 

##### Hindsight Mechanics and Rejection.

A valid foreign-cell proposal is automatically rejected by the source chain because its source-cell target probability is zero. If its destination cell was previously inactive, however, it serves as a valid initialization for a new chain. This seed is not emitted immediately, nor is it recorded as an accepted MCMC transition for the source chain. A global hindsight seed entering a new cell $j^{\prime}$ is distributed exactly according to $\pi_{j^{\prime}}$; a seed produced by a local-edit proposal, however, may have an arbitrary initialization law $\zeta_{j^{\prime}}$ supported on $\Omega_{j^{\prime}}$.

Crucially, a proposal entering an already active foreign cell must not be submitted directly to the destination cell’s MH test, because the proposal was generated conditional on the source-chain’s state rather than the destination-chain’s state. Such cross-cell discoveries are instead retained in the separately labeled discovery archive. Finally, every scheduled proposal attempt advances the selected chain by one local MCMC iteration, even upon rejection. After a rejection, the emitted sample is the repeated current state, not the rejected candidate. (Discarding repeats or running until a fixed number of acceptances would improperly produce an accepted-state jump chain, violating the target measure.

##### Fixed-Active-Set MCMC Interpretation.

For a temporarily fixed active-cell set $\mathcal{I}$ and a joint population state $\mathbf{p}=(p_{j})_{j\in\mathcal{I}}$, we can define the full random-scan kernel as

$\mathsf{K}_{\mathcal{I}}(\mathbf{p},d\mathbf{p}^{\prime})=\frac{1}{|\mathcal{I}|}\sum_{j\in\mathcal{I}}K_{j}(p_{j},dp^{\prime}_{j})\delta_{\mathbf{p}_{-j}}(d\mathbf{p}^{\prime}_{-j}).$

(32)

Because each localized $K_{j}$ preserves $\pi_{j}$, the global kernel $\mathsf{K}_{\mathcal{I}}$ preserves the product target $\Gamma_{\mathcal{I}}$ in equation 24. This maps to a standard random-scan, component-wise MCMC construction (Johnson et al., 2013): selecting a cell acts as the Gibbs coordinate step, and $K_{j}$ acts as the within-coordinate MH update. At stationarity, emitting the selected coordinate yields the exact marginal law $\Pi_{\mathcal{I}}$.

Hindsight spawning increases the number of active chains. With frozen components, however, the augmented process consisting of the active set $\mathcal{I}_{t}$ and its chain states is time-homogeneous on the disjoint union of population spaces. Before complete discovery, it is not the fixed-dimension random-scan chain associated with a fixed active-set produ

...[6568 lines truncated]