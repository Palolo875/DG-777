Page image: https://arxiv.org/abs/2605.12684v1/teaser.png

Visual Aesthetic Benchmark: Can Frontier Models Judge Beauty?

 License: CC BY-NC-ND 4.0 

 arXiv:2605.12684v1 [cs.CV] 12 May 2026

# Visual Aesthetic Benchmark: Can Frontier Models Judge Beauty?

 Yichen Feng Yuetai Li Chunjiang Liu Yuanyuan Chen Fengqing Jiang Yue Huang Hang Hua Zhengqing Yuan Kaiyuan Zheng Luyao Niu Bhaskar Ramasubramanian Basel Alomair Xiangliang Zhang Misha Sra Zichen Chen Radha Poovendran Zhangchen Xu 

###### Abstract

Multimodal large language models (MLLMs) are now routinely deployed for visual understanding, generation, and curation. A substantial fraction of these applications require an explicit aesthetic judgment. Most existing solutions reduce this judgment to predicting a scalar score for a single image. We first ask whether such scores faithfully capture comparative preference: in a controlled study with eight expert annotators, score-derived rankings align poorly with the same annotators’ direct comparisons, while direct ranking yields substantially higher inter-annotator agreement on best- and worst-image labels. Motivated by this finding, we introduce the Visual Aesthetic Benchmark (VAB), which casts aesthetic evaluation as comparative selection over candidate sets with matched subject matter. VAB contains 400 tasks and 1,195 images across fine art, photography, and illustration, with labels derived from the consensus of 10 independent expert judges per task. Evaluating 20 frontier MLLMs and six dedicated visual-quality reward models, we find that the strongest system identifies both the best and the worst image correctly across three random permutations of the candidate order in only 26.5% of tasks, far below the 68.9% achieved by human experts. Fine-tuning a 35B-parameter model on 2,000 expert examples brings its accuracy close to that of a 397B-parameter open-weight model, suggesting that the comparative signal in VAB is transferable. Together, these results expose a clear and measurable gap between current multimodal models and expert aesthetic judgment, and VAB provides the first set-based, expert-grounded testbed on which that gap can be tracked and closed.

 Code BakeLab/Visual-Aesthetic-Benchmark Dataset BakeLab/Visual-Aesthetic-Benchmark Website vab.bakelab.ai

Figure 1: Overview of the VAB benchmark. VAB spans three visual domains — fine art, photography, and illustration — covering 24 topics across 400 evaluation tasks and 1,195 images. Each task presents a set of candidate images sharing a common subject.

## 1 Introduction

Multimodal large language models (MLLMs) have become critical to a widening range of visual tasks such as image generation and curation (Liu et al., 2023, Team et al., 2023, Wang et al., 2024). Many of these applications require aesthetic judgment, asking models to compare visual works and identify differences in execution quality across composition, color harmony, technical execution, and cultural convention. This makes aesthetic judgment a demanding test of higher-order multimodal reasoning that is often omitted by existing visual benchmarks (Yu et al., 2023, Yue et al., 2024).

Existing image-aesthetics datasets and methods typically reduce aesthetic judgment to a mapping from an image to a scalar score (Murray et al., 2012, Kong et al., 2016, He et al., 2022, Lee and Kim, 2019, Hosu et al., 2019, Yi et al., 2023, He et al., 2023), an approach that we argue is poorly suited to the underlying decision being studied. Preference order is inferred from independent scores rather than measured through direct comparison; crowd-averaged labels mix expertise, taste, and annotation noise, so the aesthetic signal is difficult to isolate; and because images in such datasets often depict different subjects, a model can shortcut its way to high accuracy by exploiting content preferences instead of discriminating execution quality.

We first ask whether scoring faithfully captures comparative preference . Eight expert annotators evaluate the same images under both independent absolute scoring and direct comparative ranking, and the two protocols disagree. Comparative ranking yields 42 percentage points higher inter-annotator agreement on best-image selection than score-derived rankings (Talebi and Milanfar, 2018, Ma et al., 2017, Wu et al., 2023, Zhou et al., 2024a). The two protocols therefore elicit different preference signals from the same annotators, and direct comparison captures the underlying judgment more faithfully than the pointwise scoring used in most existing pipelines.

Building on this finding, we introduce the Visual Aesthetic Benchmark (VAB), which formulates aesthetic judgment as a comparative selection problem over candidate sets with matched subject matter. VAB contains 400 tasks and 1,195 images across fine art, photography, and illustration, covering 24 topics (Figure 1). Each task presents two to six images sharing a common subject, and the model selects the best image and, under the stricter setting, also the worst image. Three design choices distinguish VAB from prior aesthetic benchmarks. Matched subject matter within each task isolates differences in execution from differences in content; each ground-truth label is the consensus of 10 independent expert judges, filtered through a dual-threshold criterion to remove ambiguous cases; and every task is evaluated under three independent random permutations of the candidate order. We report ap@1, the average accuracy across the three evaluations, and pass^3, which credits a task only when the model is correct in all three.

We benchmark 20 frontier MLLMs and six dedicated visual-quality reward models on VAB. The strongest system, Claude Sonnet 4.6, reaches 26.5% on TB-1 pass^3, 42.4 points below the human baseline of 68.9%. Models are also highly sensitive to candidate order, retaining only 34–65% of their ap@1 accuracy when required to be correct across all three permutations, and they degrade much faster than humans as the candidate set grows: a $7.1\times$ drop from two-image to four-or-more-image tasks, against only $2.0\times$ for human experts. The contributions of this paper are as follows.

- •

A controlled human study with eight expert annotators establishes that direct comparative ranking is substantially more reliable than independent scoring for subjective aesthetic annotation, and motivates the design of the benchmark.
- •

VAB is, to our knowledge, the first set-based, expert-grounded, multi-domain aesthetic benchmark with permutation-robust evaluation, covering 400 tasks and 1,195 images across fine art, photography, and illustration.
- •

A systematic evaluation of 20 frontier MLLMs and six dedicated reward models exposes a persistent 42.4-point gap to human experts on TB-1 pass^3 together with severe positional instability across permutations of the candidate order.
- •

Fine-tuning on 2,000 expert examples brings a 35B-parameter model close to a 397B-parameter open-weight model, indicating that expert comparative judgments transfer effectively through lightweight adaptation.

## 2 Human Annotation Study: Ranking vs. Scoring

Existing aesthetic benchmarks rely on Scoring to collect ground truth labels (Murray et al., 2012, Kong et al., 2016, He et al., 2022, Cao et al., 2025). We conduct a controlled human study to explore the following research question regarding the annotation process:

Which protocol yields a more scientifically sound signal for data annotation?

- •

Scoring: expert annotates each image independently on an absolute aesthetic scale.
- •

Ranking: expert compares images and annotates their relative order.

##### Setup and Metrics.

Eight expert annotators evaluate the same images under two protocols: (1) scoring assigns each image an independent score $s_{i,a}\in[0,10]$; (2) ranking orders images directly within groups of size $n\in\{2,3,4,5\}$. We construct 119 homogeneous-content tasks, in which all candidates share the same underlying content, and 107 heterogeneous-content tasks formed by regrouping images across source groups while preserving topic consistency. We compare the two protocols along three dimensions:

- •

Fidelity (Kendall’s $\tau$ (Kendall, 1938)): we compute $\tau=(C-D)/\tbinom{n}{2}$, where $C$ and $D$ are the numbers of concordant and discordant pairs between an annotator’s score-derived ranking $\sigma_{a}^{\text{score}}$ and the same annotator’s direct comparison. A low $\tau$ means the two protocols elicit different preference orderings from the same person. We additionally report the top-1 self-consistency (SC) rate: the fraction of annotator–task pairs for which $\sigma_{a}^{\text{score}}$ and the direct comparison select the same top image.
- •

Reproducibility ($\mathrm{acc}_{\text{best/worst}}$): $\mathrm{acc}_{\text{best}}$ is the proportion of tasks where a single image receives $\geq 5$ of 8 best-image votes; $\mathrm{acc}_{\text{worst}}$ and $\mathrm{acc}_{\text{best\&worst}}$ are defined analogously. Higher accuracy means the protocol produces ground truth labels that different experts can independently reproduce.
- •

Distinguishability (top-1 entropy (Shannon, 1948)): we measure $H=-\sum_{i}p_{i}\log_{2}p_{i}$, where $p_{i}$ is the fraction of annotators selecting image $i$ as best. Lower entropy means annotators concentrate on a single top choice rather than spreading votes.

Full protocol details, notations, formal definitions, and statistical tests are in Appendix F.

##### Scoring does not faithfully preserve preference order.

Table 1 shows that score-derived rankings often diverge from the direct comparisons given by the same annotator. The mean Kendall’s $\tau$ is 0.188 for homogeneous-content and 0.351 for heterogeneous-content tasks; the top-1 self-consistency rates are 45.5% and 52.0%, respectively. In other words, nearly half of the numeric score annotations fail to recover the order that the same annotator expresses under direct comparison.

Table 1: We report within-annotator agreement between expert’s score-derived rankings $\sigma_{a}^{\text{score}}$ and direct comparison from 8 annotators, measured by Kendall’s $\tau$ ($\uparrow$) and top-1 self-consistency rate (SC rate, $\uparrow$), defined as the fraction of annotator–task pairs where the score-derived top-1 matches the direct comparison top-1. The results show that nearly 50% of the numeric score annotations do not reliably preserve the order that the annotator would express in direct comparison. 

(a) Results on homogeneous-content tasks.

| $n$ | $N$ tasks | Mean $\tau$ | Std. $\tau$ | SC rate |
| --- | --- | --- | --- | --- |
| 2 | 28 | 0.098 | 0.511 | 54.9% |
| 3 | 38 | 0.274 | 0.328 | 49.7% |
| 4 | 35 | 0.126 | 0.243 | 34.3% |
| 5 | 18 | 0.267 | 0.243 | 43.6% |
| All | 119 | 0.188 | 0.354 | 45.5% |

(b) Results on heterogeneous-content tasks.

| $n$ | $N$ tasks | Mean $\tau$ | Std. $\tau$ | SC rate |
| --- | --- | --- | --- | --- |
| 2 | 19 | 0.342 | 0.427 | 67.1% |
| 3 | 37 | 0.286 | 0.300 | 48.0% |
| 4 | 34 | 0.441 | 0.172 | 51.1% |
| 5 | 17 | 0.324 | 0.256 | 45.6% |
| All | 107 | 0.351 | 0.291 | 52.0% |

##### Ranking yields more reproducible labels.

Table 2 shows that ranking yields substantially higher inter-annotator agreement on best and worst labels. On homogeneous-content tasks, ranking improves $\mathrm{acc}_{\text{best}}$ by 42.0 points, $\mathrm{acc}_{\text{worst}}$ by 37.0 points, and $\mathrm{acc}_{\text{best\&worst}}$ by 51.3 points (all $p<0.001$, McNemar test (McNemar, 1947)); the same pattern holds for heterogeneous-content tasks. Independent experts can therefore reproduce best/worst labels far more reliably under ranking than under scoring.

Table 2: We report inter-annotator consistency on best and worst decisions for 8 annotators, where a majority requires agreement from at least 5 of 8. Each row shows task-level accuracy $\mathrm{acc}$ ($\uparrow$), improvement $\Delta$, and the exact two-sided McNemar $p$-value ($\downarrow$) (McNemar, 1947, Fagerland et al., 2013). The Significance level is marked as ${}^{**}p<0.001$. Results show that ranking is more likely to yield annotation labels that independent experts can reproduce. 

 Homogeneous-content ($N=119$) Heterogeneous-content ($N=107$) Metric Scoring Ranking $\Delta$ $p$ Scoring Ranking $\Delta$ $p$ $\mathrm{acc}_{\text{best}}$ 52.9% 95.0% $+$ 42.0% $<$ 0.001<sup>∗∗</sup> 65.4% 94.4% $+$ 29.0% $<$ 0.001<sup>∗∗</sup> $\mathrm{acc}_{\text{worst}}$ 55.5% 92.4% $+$ 37.0% $<$ 0.001<sup>∗∗</sup> 69.2% 93.5% $+$ 24.3% $<$ 0.001<sup>∗∗</sup> $\mathrm{acc}_{\text{best\&worst}}$ 39.5% 90.8% $+$ 51.3% $<$ 0.001<sup>∗∗</sup> 49.5% 90.7% $+$ 41.1% $<$ 0.001<sup>∗∗</sup> 

##### Ranking makes the top choice stand out more clearly.

Table 3 measures how concentrated their top-choice preference is within each task. It shows that ranking produces lower entropy over top-1 selections (Shannon, 1948) (0.729 vs. 1.213) and a much higher rate of unanimous choices (10.1% vs. 0.8%; Wilcoxon $p=1.7\times 10^{-15}$ (Wilcoxon, 1945)). More generally, ranking concentrates votes on a single preferred image rather than spreading them across several plausible winners.

Table 3: We report top-choice concentration in the homogeneous-content setting (119 tasks, 8 annotators), measured by entropy $H$ (Shannon, 1948) and the rate of unanimous tasks ($H=0$). The 95% confidence intervals use a normal approximation for mean $H$ and a Wilson interval (Wilson, 1927) for the unanimous-task rate. A Wilcoxon signed-rank test (Wilcoxon, 1945) yields that the difference is statistically significant ($p=1.7\times 10^{-15}$).

| Metric | Scoring | Ranking |
| --- | --- | --- |
| Mean $H$ ($\downarrow$) [95% CI] | $1.213\ [1.137,\ 1.289]$ | $0.729\ [0.665,\ 0.793]$ |
| Unanimous rate ($\uparrow$) | $0.8\%\ [0.1\%,\ 4.6\%]$ | $10.1\%\ [5.9\%,\ 16.8\%]$ |

##### Interpretation.

Our findings align with conclusions from two complementary disciplines. Aesthetically, modern aesthetics favors a relational view of beauty (Goldman, 1995, Levinson, 2005): people judge preference more reliably when alternatives are juxtaposed than when items are assessed in isolation. Cognitively, comparative judgment is a more primitive operation than absolute evaluation (Thurstone, 1927). Absolute scoring requires maintaining an internal reference scale and converting qualitative impressions into numbers, imposing heavier cognitive load and greater instability (Stewart et al., 2005, Parducci, 1965).

We therefore adopt ranking as the annotation protocol for VAB. Extended discussion is provided in Appendix F.2.

## 3 The VAB Benchmark

Building on the findings of Section 2, we construct the Visual Aesthetic Benchmark (VAB) to test whether frontier multimodal models can make expert-aligned aesthetic judgments under a ranking-based protocol. In contrast with prior evaluations that aggregate scalar ratings from crowd annotators (Murray et al., 2012, Kong et al., 2016, He et al., 2022), VAB casts aesthetic evaluation as comparative selection over candidate sets with matched subject matter: each task asks the model to identify the best image and, in the stricter setting, also the worst. The remainder of this section describes the task layout, the data construction pipeline, and the ground-truth formation procedure.

### 3.1 Overview

Figure 2: Detailed distribution of VAB.

Task formulation. Each benchmark task presents a candidate set of images with matched subject matter, so performance depends on differences in execution rather than differences in depicted content. VAB contains 400 released tasks and 1,195 images across fine art, photography, and illustration, covering 24 topics with candidate set sizes from 2 to 6 images. We consider two settings: in Top-1, the model selects the best image in the set; in TB-1, it identifies both the best and the worst image. Figure 1 provides a visual overview, Figure 2 summarizes the released domain and topic distribution, and Appendix B.1 reports detailed benchmark statistics.

Evaluation protocol. Labels are derived from direct comparative judgments by independent experts rather than post hoc aggregation of absolute scores. Each task is evaluated three times, each under an independent random permutation of the candidate order. We report ap@1, the average accuracy across the three evaluations, and pass^3, which counts a task as correct only if the model is correct in all three. Representative topic-level examples are collected in Appendix I.

### 3.2 Data Construction

Figure 3: Overview of the VAB data construction pipeline. Images are organized into candidate sets with matched subject matter and varying aesthetic execution, then passed through expert review and consensus filtering before entering the benchmark.

Because VAB is annotated through direct ranking over candidate sets, data construction is organized around matched image groups rather than standalone images: in every domain, the members of a set share subject matter but vary in execution quality. Figure 3 summarizes the pipeline; Appendix B.2 reports the full raw-pool statistics, and Appendix B.3 contains the domain-level construction details.

Fine Art. We commissioned 426 painting sets comprising 1,142 images. Each set is built from constrained artist prompts that preserve subject matter while allowing variation in composition, value structure, color handling, and finish. All works were commissioned specifically for VAB.

Photography. We constructed 670 photography sets comprising 1,809 images. Each set originates from a single source photograph, many provided directly by professional photographers, and is expanded through two pipelines: an expert-edit pipeline based on professional retouching tools, which can produce either original/improved pairs or larger multi-expert sets, and a scalable agent-edit pipeline that generates improved and degraded variants. The agent-edit prompt sequence and runtime pipeline are recorded in Appendix H.1.

Illustration. We constructed 271 illustration sets comprising 908 images. These sets are formed either by prompt-based generation with text-to-image models or by rendering CC0 3D assets under controlled viewpoint and presentation changes, producing multiple images with matched subject matter but varying execution. Prompt templates are in Appendix H.2.

All collected sets are deduplicated and reviewed for semantic consistency before annotation.

### 3.3 Expert Annotation and Ground Truth

Following Section 2, VAB uses ranking-based expert consensus for ground truth.

Review setup. Creation and evaluation are strictly separated. In the raw pre-filter pool, each collected candidate set is reviewed by 10 independent expert judges drawn from a pool of more than 100 evaluators, yielding over 13,000 assessments and more than 300 hours of review. Judges remain blind to artist identity throughout annotation. Rubrics and interface examples are in Appendix C. Additional topic-level examples are in Appendix I.

Annotation protocol. Each task presents $k$ candidate images side by side. Judges first assess each image against the domain-specific rubric and then make a comparative selection over the full set. For $k=2$, a judge selects the best image. For $k\geq 3$, a judge selects both the best and the worst image, with distinct choices required. Every task receives exactly 10 judgments. A representative annotation example is shown in Figure 4.

Figure 4: Example of a single VAB annotation task, illustrating the candidate set presented to expert judges and the resulting consensus decision. The consensus threshold is determined through statistical confidence; see Appendix D for details.

Consensus filter. A task is retained only if expert votes are sufficiently concentrated. For $k=2$, the best-image votes must meet the threshold; for $k\geq 3$, the best-image and worst-image votes must both meet it, so satisfying only one is insufficient. The thresholds are chosen by statistical confidence under a uniform-random null, and the exact derivation and threshold table are provided in Appendix D.

## 4 Experiments

### 4.1 Setup

Evaluation scope. We evaluate 20 MLLMs and six reward models on VAB. Unless otherwise noted, each model is evaluated under its default inference configuration.

We compare all systems against two baselines. The Human Expert baseline is obtained from a fresh round of annotation in which 10 expert judges evaluate each released task under the benchmark interface, and we report their average accuracy against the released labels. The Random Guess baseline is computed analytically for each task size $k$.

##### MLLMs.

Our MLLM evaluation covers 20 closed-source and open-weight models spanning the Claude family (Anthropic, 2026a, Anthropic, 2025a, Anthropic, 2026b, Anthropic, 2025b, Anthropic, 2026c), the Gemini family (Google DeepMind, 2025a, Google DeepMind, 2025c, Google DeepMind, 2026), GPT and o-series models (OpenAI, 2025a, OpenAI, 2025e, OpenAI, 2025c, OpenAI, 2025b, OpenAI, 2025d, OpenAI, 2025f), and additional systems from Doubao, Grok, GLM, Kimi, and Qwen (ByteDance Seed, 2026, xAI, 2025, Z.ai, 2025, Team et al., 2026, Bai et al., 2023, Qwen Team, 2026). For each task, the model selects either the best image (Top-1) or both the best and worst images (TB-1). We evaluate each task three times under independent random permutations of candidate order and report ap@1 and pass^3 as defined in Section 3. Prompts are provided in Appendix H.3.

##### Reward Models.

We additionally evaluate six reward models: ArtiMuse (Cao et al., 2025), PEAS-aes and PEAS-ava (Yun and Choo, 2024), Q-Align (Wu et al., 2023), Q-Instruct (Wu et al., 2024), and RealQA-ava (Li et al., 2025). Unlike MLLMs, these models assign scalar scores to images independently rather than selecting directly from a set. We therefore follow each model’s official scoring interface, score each image three times, average the scores, and then rank images within each task. The main text reports Top-1 and TB-1; model-specific scoring interfaces and full result tables, including Bot-1 and topic-level breakdowns, are deferred to Appendix H.4, Appendix E.2, and Appendix E.4.

### 4.2 Results

Tables 4 and 5 summarize the main results; Appendices E.1– E.4 provide the full tables, topic-level breakdowns, and auxiliary metrics.

#### 4.2.1 Results for Multimodal Large Language Models

Table 4: Main VAB results for 20 frontier MLLMs. We report Top-1 and TB-1 accuracy under both ap@1 and pass^3 (%). Best result in each column is shown in bold.

| | Overall | | | | Fine Art | | | | Illustration | | | | Photography | | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | Top-1 | | TB-1 | | Top-1 | | TB-1 | | Top-1 | | TB-1 | | Top-1 | | TB-1 | |
| Model | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 |
| Random Guess | 37.2 | 6.6 | 27.5 | 5.3 | 41.0 | 8.9 | 36.0 | 8.5 | 31.5 | 4.4 | 19.2 | 3.3 | 36.8 | 5.6 | 23.7 | 3.1 |
| Human Expert | 77.7 | | 68.9 | | 80.4 | | 74.7 | | 70.3 | | 54.4 | | 79.9 | | 72.4 | |
| Closed-Source Models | | | | | | | | | | | | | | | | |
| Claude-Haiku-4.5 | 43.3 | 18.8 | 32.8 | 12.5 | 44.7 | 19.9 | 40.4 | 19.3 | 32.7 | 13.0 | 18.7 | 5.0 | 49.4 | 21.6 | 34.3 | 10.1 |
| Claude-Sonnet-4.5 | 47.2 | 24.2 | 35.7 | 14.5 | 44.5 | 20.5 | 40.2 | 19.3 | 37.3 | 17.0 | 20.7 | 8.0 | 57.6 | 33.8 | 41.2 | 13.7 |
| Claude-Sonnet-4.6 | 54.8 | 40.2 | 40.6 | 26.5 | 48.4 | 37.3 | 44.7 | 34.2 | 45.3 | 30.0 | 29.3 | 19.0 | 68.8 | 51.1 | 43.9 | 23.0 |
| Claude-Opus-4.5 | 51.2 | 34.2 | 39.3 | 20.2 | 45.3 | 28.0 | 40.4 | 24.2 | 40.0 | 27.0 | 25.3 | 14.0 | 65.9 | 46.8 | 48.2 | 20.1 |
| Claude-Opus-4.6 | 53.0 | 35.5 | 38.8 | 20.0 | 48.7 | 27.3 | 43.3 | 23.6 | 42.3 | 31.0 | 25.0 | 17.0 | 65.7 | 48.2 | 43.6 | 18.0 |
| Doubao-Seed-2.0-Pro | 51.3 | 33.2 | 42.8 | 23.5 | 55.9 | 39.8 | 49.9 | 32.9 | 39.3 | 18.0 | 25.0 | 6.0 | 54.7 | 36.7 | 47.5 | 25.2 |
| Gemini-3-Flash | 52.8 | 28.0 | 40.7 | 15.8 | 51.8 | 23.0 | 46.8 | 20.5 | 46.0 | 22.0 | 26.0 | 8.0 | 58.8 | 38.1 | 44.1 | 15.8 |
| Gemini-3-Pro | 55.4 | 35.0 | 40.0 | 22.0 | 52.0 | 32.9 | 46.6 | 29.8 | 47.3 | 28.0 | 28.7 | 14.0 | 65.2 | 42.4 | 40.5 | 18.7 |
| Gemini-3.1-Pro | 54.8 | 35.0 | 41.8 | 22.2 | 51.8 | 31.1 | 45.1 | 26.1 | 49.7 | 32.0 | 28.3 | 13.0 | 62.1 | 41.7 | 47.5 | 24.5 |
| GPT-4.1 | 49.3 | 29.5 | 39.8 | 21.2 | 47.2 | 28.0 | 43.1 | 25.5 | 43.0 | 24.0 | 27.7 | 15.0 | 56.4 | 35.3 | 44.8 | 20.9 |
| GPT-5 | 51.0 | 32.2 | 40.0 | 21.8 | 49.9 | 30.4 | 42.7 | 25.5 | 36.7 | 19.0 | 20.3 | 9.0 | 62.6 | 43.9 | 51.1 | 26.6 |
| GPT-5.1 | 52.3 | 29.5 | 40.2 | 20.0 | 49.9 | 30.4 | 44.5 | 29.8 | 45.7 | 25.0 | 26.7 | 11.0 | 60.0 | 31.7 | 44.8 | 15.1 |
| GPT-5.1-Codex | 50.2 | 31.8 | 39.2 | 22.0 | 47.4 | 29.8 | 42.0 | 27.3 | 41.3 | 22.0 | 24.3 | 15.0 | 60.0 | 41.0 | 46.8 | 20.9 |
| GPT-5.2 | 46.3 | 24.0 | 37.4 | 15.5 | 40.8 | 18.0 | 35.4 | 14.9 | 33.7 | 13.0 | 21.3 | 8.0 | 61.9 | 38.8 | 51.3 | 21.6 |
| Grok-4.1-Fast | 44.6 | 15.5 | 35.2 | 12.5 | 44.5 | 18.0 | 39.5 | 17.4 | 36.3 | 15.0 | 25.0 | 11.0 | 50.6 | 12.9 | 37.4 | 7.9 |
| o4-mini | 48.2 | 25.0 | 39.8 | 21.5 | 44.7 | 23.6 | 41.0 | 23.0 | 38.0 | 16.0 | 20.7 | 7.0 | 59.5 | 33.1 | 52.3 | 30.2 |
| Open-Weight Models | | | | | | | | | | | | | | | | |
| GLM-4.6V | 43.0 | 17.5 | 34.1 | 11.5 | 42.7 | 18.0 | 39.3 | 18.6 | 43.3 | 19.0 | 27.0 | 8.0 | 43.2 | 15.8 | 33.1 | 5.8 |
| Kimi-K2.5 | 49.4 | 26.8 | 36.8 | 15.0 | 43.5 | 19.9 | 38.5 | 18.0 | 43.0 | 21.0 | 29.0 | 14.0 | 60.9 | 38.8 | 40.5 | 12.2 |
| Qwen3-VL-235B-A22B | 44.9 | 20.5 | 35.2 | 14.0 | 42.4 | 22.4 | 36.9 | 19.3 | 38.3 | 12.0 | 25.7 | 8.0 | 52.5 | 24.5 | 40.0 | 12.2 |
| Qwen3.5-397B-A17B | 50.1 | 29.8 | 38.9 | 17.2 | 42.7 | 21.1 | 37.3 | 17.4 | 44.3 | 24.0 | 26.0 | 8.0 | 62.8 | 43.9 | 50.1 | 23.7 |

Gap to experts. Current frontier models remain far below expert performance. On the strictest metric, TB-1 pass^3, Claude Sonnet 4.6 attains 26.5%, against 68.9% for human experts; even under the more lenient TB-1 ap@1, the strongest model, Doubao Seed 2.0 Pro, reaches 42.8%, still 26.1 points short of the expert baseline.

Progress across families. Improvements are uneven across model families. Claude Sonnet 4.6 nearly doubles its predecessor on TB-1 pass^3 (14.5% $\rightarrow$ 26.5%), whereas the GPT-5 series regresses from 21.8% (GPT-5) to 20.0% (GPT-5.1) and 15.5% (GPT-5.2). A clear closed/open gap persists under the stricter metric: the strongest open-weight system, Qwen3.5-397B-A17B, reaches 17.2% on TB-1 pass^3, compared with 26.5% for Claude Sonnet 4.6.

Domain difficulty and stability. Accuracy varies strongly across domains and across repeated evaluations. Illustration is the most difficult domain, where Claude Sonnet 4.6 attains only 19.0% on TB-1 pass^3, while photography is comparatively more tractable, with o4-mini reaching 30.2%. The large ap@1-to-pass^3 gap—for example, GLM-4.6V drops from 34.1% to 11.5% on TB-1—indicates that sensitivity to candidate order and response instability remain major failure modes.

#### 4.2.2 Results for Reward Models

Table 5: Main reward-model results on VAB. We report overall and domain-level Top-1 and TB-1 accuracy (%). Best non-baseline result in each column is shown in bold.

| | Overall | | Fine Art | | Illustration | | Photography | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Model | Top-1 | TB-1 | Top-1 | TB-1 | Top-1 | TB-1 | Top-1 | TB-1 |
| Random Guess | 37.2 | 27.5 | 41.0 | 36.0 | 31.5 | 19.2 | 36.8 | 23.7 |
| Human Expert | 77.7 | 68.9 | 80.4 | 74.7 | 70.3 | 54.4 | 79.9 | 72.4 |
| ArtiMuse (Cao et al., 2025) | 44.2 | 34.8 | 50.9 | 46.0 | 37.0 | 20.0 | 41.7 | 32.4 |
| PEAS-aes (Yun and Choo, 2024) | 48.5 | 37.8 | 49.7 | 44.1 | 34.0 | 22.0 | 57.6 | 41.7 |
| PEAS-ava (Yun and Choo, 2024) | 49.0 | 37.0 | 50.9 | 44.1 | 25.0 | 13.0 | 64.0 | 46.0 |
| Q-Align (Wu et al., 2023) | 52.2 | 38.2 | 52.2 | 44.7 | 31.0 | 16.0 | 67.6 | 46.8 |
| Q-Instruct (Wu et al., 2024) | 38.5 | 31.2 | 37.9 | 34.2 | 32.0 | 21.0 | 43.9 | 35.2 |
| RealQA-ava (Li et al., 2025) | 44.2 | 30.2 | 40.4 | 36.6 | 33.0 | 15.0 | 56.8 | 33.8 |

Overall performance. Reward models also remain well below human experts, although some are competitive with MLLMs on Top-1. Q-Align is the strongest overall, reaching 52.2% on Top-1 and 38.2% on TB-1, against 77.7% and 68.9% for the human baseline.

Domain trends and asymmetric failure modes. Domain trends broadly mirror the MLLM results. Appendix E.2 additionally reveals an asymmetry between best and worst predictions: Q-Instruct reaches 51.5% on overall Bot-1 and 77.0% on photography Bot-1, despite considerably weaker Top-1 scores of 38.5% overall and 43.9% in photography. This pattern suggests that detecting aesthetic failure is in some cases easier than identifying the strongest image in a set.

Comparison with MLLMs. The best reward-model Top-1 result , 52.2%, is numerically close to the best MLLM Top-1 ap@1 result , 55.4%, but the comparison is not strictly like-for-like: MLLMs make a single comparative decision over a candidate set, whereas reward models score images independently and are then ranked within the set.

### 4.3 Ablations and Additional Analysis

Temperature ablation. For models with an exposed temperature parameter, greedy decoding improves Top-1 pass^3 by 1.1 points on average and TB-1 pass^3 by 2.3 points. Decoding stochasticity therefore contributes noise, but it does not explain the main performance gap; full model-by-model results are reported in Appendix E.5.

Candidate set size. Performance degrades sharply as the candidate set grows. Under TB-1 pass^3, the best model falls from 47.3% on two-image tasks to 6.7% on four-image tasks, while human experts decline from 87.1% to 43.6%. Larger candidate sets therefore amplify both comparative difficulty and instability; the full breakdown is reported in Appendix E.6.

## 5 Fine-Tuning on Expert Aesthetic Judgments

##### Training Setup.

We fine-tune Qwen3.5-35B-A3B using Low-Rank Adaptation (LoRA) (Hu et al., 2022) with rank 64 and $\alpha=128$, freezing the vision tower while updating the multimodal projector. Supervision comes from 2,000 additional expert-annotated examples collected with the same annotation pipeline described in Section 3.3; these examples are fully disjoint from the benchmark evaluation set. We train for three epochs with a learning rate of $1\times 10^{-4}$ and cosine scheduling. Additional hyperparameters and full fine-tuning results are provided in Appendix G. The fine-tuned model is denoted as Kallisti-35B-A3B.

Table 6: Fine-tuning results on VAB. We compare open-weight baselines with Kallisti-35B-A3B, which is obtained by LoRA fine-tuning on 2,000 expert-annotated training examples. All models are evaluated under their default inference configuration. Best result in each column is shown in bold.

| | Top-1 | | TB-1 | |
| --- | --- | --- | --- | --- |
| Model | ap@1 | p^3 | ap@1 | p^3 |
| Open-Weight Models | | | | |
| GLM-4.6V | 43.0 | 17.5 | 34.1 | 11.5 |
| Kimi-K2.5 | 49.4 | 26.8 | 36.8 | 15.0 |
| Qwen3-VL-235B-A22B | 44.9 | 20.5 | 35.2 | 14.0 |
| Qwen3.5-397B-A17B | 50.1 | 29.8 | 38.9 | 17.2 |
| Ours | | | | |
| Qwen3.5-35B-A3B (base) | 47.5 | 25.5 | 36.5 | 15.8 |
| Kallisti-35B-A3B | 51.3 +3.8 | 29.5 +4.0 | 38.8 +2.3 | 17.5 +1.7 |

##### Improvement over the base model.

Table 6 compares Kallisti-35B-A3B against its base model and a set of open-weight baselines. Fine-tuning yields consistent gains across all four reported metrics: Top-1 pass^3 improves from 25.5% to 29.5%, TB-1 pass^3 from 15.8% to 17.5%, Top-1 ap@1 from 47.5% to 51.3%, and TB-1 ap@1 from 36.5% to 38.8%. The topic-level breakdown is reported in Appendix G.2.

##### Scaling implication.

Kallisti-35B-A3B approaches the substantially larger Qwen3.5-397B-A17B on Top-1 pass^3, 29.5% versus 29.8%, and lies within roughly one point on the other metrics. This is preliminary evidence that the comparative supervision in VAB carries enough aesthetic signal to compensate for an order-of-magnitude reduction in parameter count under lightweight adaptation.

## 6 Conclusion

We introduced VAB, a benchmark that recasts aesthetic evaluation as comparative selection over candidate sets with matched subject matter, with labels grounded in expert ranking rather than scalar scoring. VAB contains 400 tasks and 1,195 images spanning fine art, photography, and illustration. A controlled human study motivates the protocol: direct ranking yields 42 percentage points higher inter-annotator agreement than score-derived rankings. Across 20 frontier MLLMs and six reward models, the strongest system reaches 26.5% on TB-1 pass^3 against 68.9% for human experts, and accuracy drops sharply as the candidate set grows; models also exhibit pronounced positional instability across permutations of the candidate order. Fine-tuning a 35B-parameter model on 2,000 expert examples brings its accuracy close to that of a 397B-parameter open-weight model, suggesting that expert comparative supervision transfers efficiently with lightweight adaptation. We see several directions for future work: broadening domain and annotator diversity beyond the present three domains, improving robustness to candidate-order permutations, and scaling expert comparative supervision to larger training corpora. By making expert aesthetic judgment a measurable, comparative target, VAB establishes the foundation on which expert-aligned multimodal aesthetic judgment can now be systematically pursued.

## Ethics Statement

This study involved human participants providing aesthetic judgments through an online evaluation platform. The University of Washington Human Subjects Division (HSD) reviewed the protocol and determined that the research qualifies as exempt human subjects research (Category 2 and 3; minimal-risk behavioral research) under U.S. federal regulations. Participation was voluntary and participants could stop at any time. No sensitive personal information was collected. Only aggregated benchmark results are publicly released, and no identifiable participant data are included in any publications or datasets. The exempt determination letter is on file with the authors.

All fine art works were created as commissioned works for VAB, with participating artists informed of and consenting to the use of their work for research. Professional photographers whose images served as source material for the photography pipeline contributed their work under appropriate licensing terms. Agent-edited variants derived from these source photographs were produced within the scope of those agreements. Illustration sets generated through text-to-image models used structured prompts without reproducing copyrighted material, and 3D-rendered sets were constructed exclusively from CC0-licensed assets. We are committed to crediting and fairly compensating all human creators whose work contributed to this benchmark.

## References

- Adobe (2026a) Adobe Adobe Lightroom. Note: Adobe Website External Links: Link Cited by: §B.3. 
- Adobe (2026b) Adobe Adobe Photoshop. Note: Adobe Website External Links: Link Cited by: §B.3. 
- Alayrac et al. (2022) J. Alayrac, J. Donahue, P. Luc, A. Miech, I. Barr, Y. Hasson, K. Lenc, A. Mensch, K. Millican, M. Reynolds, et al. Flamingo: a visual language model for few-shot learning. Advances in neural information processing systems 35, pp. 23716–23736. Cited by: Appendix A. 
- Anthropic (2025a) Anthropic Introducing Claude Opus 4.5. Note: Anthropic News External Links: Link Cited by: §4.1. 
- Anthropic (2025b) Anthropic Introducing Claude Sonnet 4.5. Note: Anthropic News External Links: Link Cited by: §4.1. 
- Anthropic (2026a) Anthropic Introducing Claude Haiku 4.5. Note: Anthropic News External Links: Link Cited by: §4.1. 
- Anthropic (2026b) Anthropic Introducing Claude Opus 4.6. Note: Anthropic News External Links: Link Cited by: §4.1. 
- Anthropic (2026c) Anthropic Introducing Claude Sonnet 4.6. Note: Anthropic News External Links: Link Cited by: §4.1. 
- Bai et al. (2023) J. Bai, S. Bai, Y. Chu, Z. Cui, K. Dang, X. Deng, Y. Fan, W. Ge, Y. Han, F. Huang, et al. Qwen technical report. arXiv preprint arXiv:2309.16609. Cited by: §4.1. 
- Bonferroni (1936) C. Bonferroni Teoria statistica delle classi e calcolo delle probabilita. Pubblicazioni del R istituto superiore di scienze economiche e commericiali di firenze 8, pp. 3–62. Cited by: §F.6. 
- ByteDance Seed (2026) ByteDance Seed SEED2. Note: ByteDance Seed Website External Links: Link Cited by: §4.1. 
- Cao et al. (2025) S. Cao, N. Ma, J. Li, X. Li, L. Shao, K. Zhu, Y. Zhou, Y. Pu, J. Wu, J. Wang, et al. Artimuse: Fine-grained image aesthetics assessment with joint scoring and expert-level understanding. arXiv preprint arXiv:2507.14533. Cited by: Appendix A, §B.3, §2, §4.1, Table 5. 
- Creative Commons (2009) Creative Commons CC0 1.0 Universal. Note: Creative Commons Website External Links: Link Cited by: §B.3. 
- Dai et al. (2023) W. Dai, J. Li, D. Li, A. Tiong, J. Zhao, W. Wang, B. Li, P. N. Fung, and S. Hoi Instructblip: Towards general-purpose vision-language models with instruction tuning. Advances in neural information processing systems 36, pp. 49250–49267. Cited by: Appendix A. 
- Fagerland et al. (2013) M. W. Fagerland, S. Lydersen, and P. Laake The McNemar test for binary matched-pairs data: mid-p and asymptotic are better than exact conditional. BMC medical research methodology 13 (1), pp. 91. Cited by: §F.6, Table 2, Table 2. 
- Goldman (1995) A. H. Goldman Aesthetic Value. Westview Press. Cited by: §2. 
- Google DeepMind (2025a) Google DeepMind Gemini 3 Flash. Note: Google DeepMind Model Card External Links: Link Cited by: §4.1. 
- Google DeepMind (2025b) Google DeepMind Gemini 3 Pro Image (Nano Banana Pro). Note: Google DeepMind Model Card External Links: Link Cited by: §B.3. 
- Google DeepMind (2025c) Google DeepMind Gemini 3 Pro. Note: Google DeepMind Model Card External Links: Link Cited by: §4.1. 
- Google DeepMind (2026) Google DeepMind Gemini 3.1 Pro. Note: Google DeepMind Model Card External Links: Link Cited by: §4.1. 
- He et al. (2023) S. He, A. Ming, Y. Li, J. Sun, S. Zheng, and H. Ma Thinking image color aesthetics assessment: Models, datasets and benchmarks. In Proceedings of the IEEE/CVF International Conference on Computer Vision, pp. 21838–21847. Cited by: §1. 
- He et al. (2022) S. He, Y. Zhang, R. Xie, D. Jiang, and A. Ming Rethinking Image Aesthetics Assessment: Models, Datasets and Benchmarks.. In IJCAI, Vol. 6, pp. 22. Cited by: Appendix A, §1, §2, §3. 
- Hosu et al. (2019) V. Hosu, B. Goldlucke, and D. Saupe Effective aesthetics prediction with multi-level spatially pooled features. In proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pp. 9375–9383. Cited by: §1. 
- Hu et al. (2022) E. J. Hu, Y. Shen, P. Wallis, Z. Allen-Zhu, Y. Li, S. Wang, L. Wang, W. Chen, et al. Lora: Low-rank adaptation of large language models.. Iclr 1 (2), pp. 3. Cited by: §5. 
- Huang et al. (2024a) Y. Huang, X. Sheng, Z. Yang, Q. Yuan, Z. Duan, P. Chen, L. Li, W. Lin, and G. Shi Aesexpert: Towards multi-modality foundation model for image aesthetics perception. In Proceedings of the 32nd ACM International Conference on Multimedia, pp. 5911–5920. Cited by: Appendix A. 
- Huang et al. (2024b) Y. Huang, Q. Yuan, X. Sheng, Z. Yang, H. Wu, P. Chen, Y. Yang, L. Li, and W. Lin Aesbench: An expert benchmark for multimodal large language models on image aesthetics perception. arXiv preprint arXiv:2401.08276. Cited by: Appendix A. 
- Kendall and Smith (1939) M. G. Kendall and B. B. Smith The problem of m rankings. The annals of mathematical statistics 10 (3), pp. 275–287. Cited by: §F.7. 
- Kendall (1938) M. G. Kendall A new measure of rank correlation. Biometrika 30 (1-2), pp. 81–93. Cited by: §F.1, 1st item. 
- Kong et al. (2016) S. Kong, X. Shen, Z. Lin, R. Mech, and C. Fowlkes Photo aesthetics ranking network with attributes and content adaptation. In European conference on computer vision, pp. 662–679. Cited by: Appendix A, §1, §2, §3. 
- Lee and Kim (2019) J. Lee and C. Kim Image aesthetic assessment based on pairwise comparison a unified approach to score regression, binary classification, and personalization. In Proceedings of the IEEE/CVF International Conference on Computer Vision, pp. 1191–1200. Cited by: §1. 
- Levinson (2005) J. Levinson The Oxford handbook of aesthetics. Oxford University Press. Cited by: §2. 
- Li et al. (2023) J. Li, D. Li, S. Savarese, and S. Hoi Blip-2: Bootstrapping language-image pre-training with frozen image encoders and large language models. In International conference on machine learning, pp. 19730–19742. Cited by: Appendix A. 
- Li et al. (2025) M. Li, R. Wang, L. Sun, Y. Bai, and X. Chu Next token is enough: Realistic image quality and aesthetic scoring with multimodal large language model. arXiv preprint arXiv:2503.06141. Cited by: §4.1, Table 5. 
- Liu et al. (2023) H. Liu, C. Li, Q. Wu, and Y. J. Lee Visual instruction tuning. Advances in neural information processing systems 36, pp. 34892–34916. Cited by: Appendix A, §1. 
- Ma et al. (2017) S. Ma, J. Liu, and C. Wen Chen A-lamp: Adaptive layout-aware multi-patch deep convolutional neural network for photo aesthetic assessment. In Proceedings of the IEEE conference on computer vision and pattern recognition, pp. 4535–4544. Cited by: Appendix A, §1. 
- McNemar (1947) Q. McNemar Note on the sampling error of the difference between correlated proportions or percentages. Psychometrika 12 (2), pp. 153–157. Cited by: §F.6, §2, Table 2, Table 2. 
- Midjourney (2026) Midjourney Version. Note: Midjourney Documentation External Links: Link Cited by: §B.3. 
- Murray et al. (2012) N. Murray, L. Marchesotti, and F. Perronnin AVA: A large-scale database for aesthetic visual analysis. In 2012 IEEE conference on computer vision and pattern recognition, pp. 2408–2415. Cited by: Appendix A, §1, §2, §3. 
- OpenAI (2025a) OpenAI GPT-4.1. Note: OpenAI API Documentation External Links: Link Cited by: §4.1. 
- OpenAI (2025b) OpenAI GPT-5.1 Codex. Note: OpenAI API Documentation External Links: Link Cited by: §4.1. 
- OpenAI (2025c) OpenAI Introducing GPT-5.1. Note: OpenAI Website External Links: Link Cited by: §4.1. 
- OpenAI (2025d) OpenAI Introducing GPT-5.2. Note: OpenAI Website External Links: Link Cited by: §4.1. 
- OpenAI (2025e) OpenAI Introducing GPT-5. Note: OpenAI Website External Links: Link Cited by: §B.3, §4.1. 
- OpenAI (2025f) OpenAI o4-mini. Note: OpenAI API Documentation External Links: Link Cited by: §4.1. 
- Parducci (1965) A. Parducci Category judgment: a range-frequency model.. Psychological review 72 (6), pp. 407. Cited by: §2. 
- PixelLab (2026) PixelLab PixelLab. Note: PixelLab Website External Links: Link Cited by: §B.3. 
- Qi et al. (2025) D. Qi, H. Zhao, J. Shi, S. Jenni, Y. Fan, F. Dernoncourt, S. Cohen, and S. Li The Photographer’s Eye: Teaching Multimodal Large Language Models to See, and Critique Like Photographers. In Proceedings of the Computer Vision and Pattern Recognition Conference, pp. 24807–24816. Cited by: Appendix A. 
- Qwen Team (2026) Qwen Team Qwen3.5. Note: Qwen Blog External Links: Link Cited by: §4.1. 
- Shannon (1948) C. E. Shannon A mathematical theory of communication. The Bell system technical journal 27 (3), pp. 379–423. Cited by: §F.1, 3rd item, §2, Table 3, Table 3. 
- Sketchfab (2026) Sketchfab Sketchfab. Note: Sketchfab Website External Links: Link Cited by: §B.3. 
- Stewart et al. (2005) N. Stewart, G. D. Brown, and N. Chater Absolute identification by relative judgment.. Psychological review 112 (4), pp. 881. Cited by: §2. 
- Sun et al. (2024) P. Sun, Y. Jiang, S. Chen, S. Zhang, B. Peng, P. Luo, and Z. Yuan Autoregressive model beats diffusion: Llama for scalable image generation. arXiv preprint arXiv:2406.06525. Cited by: §B.3. 
- Talebi and Milanfar (2018) H. Talebi and P. Milanfar NIMA: Neural image assessment. IEEE transactions on image processing 27 (8), pp. 3998–4011. Cited by: Appendix A, §1. 
- Team et al. (2023) G. Team, R. Anil, S. Borgeaud, J. Alayrac, J. Yu, R. Soricut, J. Schalkwyk, A. M. Dai, A. Hauth, K. Millican, et al. Gemini: a family of highly capable multimodal models. arXiv preprint arXiv:2312.11805. Cited by: Appendix A, §1. 
- Team et al. (2026) K. Team, T. Bai, Y. Bai, Y. Bao, S. Cai, Y. Cao, Y. Charles, H. Che, C. Chen, G. Chen, et al. Kimi K2. 5: Visual Agentic Intelligence. arXiv preprint arXiv:2602.02276. Cited by: §4.1. 
- Thurstone (1927) L. L. Thurstone A Law of Comparative Judgment. Psychological Review 34 (4), pp. 273–286. External Links: Document Cited by: §2. 
- Wang et al. (2024) P. Wang, S. Bai, S. Tan, S. Wang, Z. Fan, J. Bai, K. Chen, X. Liu, J. Wang, W. Ge, et al. Qwen2-vl: Enhancing vision-language model’s perception of the world at any resolution. arXiv preprint arXiv:2409.12191. Cited by: Appendix A, §1. 
- Wang et al. (2019) W. Wang, S. Yang, W. Zhang, and J. Zhang Neural aesthetic image reviewer. IET Computer Vision 13 (8), pp. 749–758. Cited by: Appendix A. 
- Wilcoxon (1945) F. Wilcoxon Individual comparisons by ranking methods. Biometrics bulletin 1 (6), pp. 80–83. Cited by: §F.6, §2, Table 3, Table 3. 
- Wilson (1927) E. B. Wilson Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association 22 (158), pp. 209–212. Cited by: Table 3, Table 3. 
- Wu et al. (2024) H. Wu, Z. Zhang, E. Zhang, C. Chen, L. Liao, A. Wang, K. Xu, C. Li, J. Hou, G. Zhai, et al. Q-instruct: Improving low-level visual abilities for multi-modality foundation models. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pp. 25490–25500. Cited by: §4.1, Table 5. 
- Wu et al. (2023) H. Wu, Z. Zhang, W. Zhang, C. Chen, L. Liao, C. Li, Y. Gao, A. Wang, E. Zhang, W. Sun, et al. Q-align: Teaching lmms for visual scoring via discrete text-defined levels. arXiv preprint arXiv:2312.17090. Cited by: Appendix A, §1, §4.1, Table 5. 
- xAI (2025) xAI Grok 4.1 Fast. Note: xAI News External Links: Link Cited by: §4.1. 
- Yang et al. (2022) Y. Yang, L. Xu, L. Li, N. Qie, Y. Li, P. Zhang, and Y. Guo Personalized image aesthetics assessment with rich attributes. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pp. 19861–19869. Cited by: Appendix A. 
- Yi et al. (2023) R. Yi, H. Tian, Z. Gu, Y. Lai, and P. L. Rosin Towards artistic image aesthetics assessment: a large-scale dataset and a new method. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pp. 22388–22397. Cited by: §1. 
- Yu et al. (2023) W. Yu, Z. Yang, L. Li, J. Wang, K. Lin, Z. Liu, X. Wang, and L. Wang Mm-vet: Evaluating large multimodal models for integrated capabilities. arXiv preprint arXiv:2308.02490. Cited by: Appendix A, §1. 
- Yue et al. (2024) X. Yue, Y. Ni, K. Zhang, T. Zheng, R. Liu, G. Zhang, S. Stevens, D. Jiang, W. Ren, Y. Sun, et al. Mmmu: A massive multi-discipline multimodal understanding and reasoning benchmark for expert agi. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pp. 9556–9567. Cited by: Appendix A, §1. 
- Yun and Choo (2024) J. Yun and J. Choo Scaling up personalized image aesthetic assessment via task vector customization. In European Conference on Computer Vision, pp. 323–339. Cited by: §4.1, Table 5, Table 5. 
- Z.ai (2025) Z.ai GLM-4.6V. Note: Z.ai Blog External Links: Link Cited by: §4.1. 
- Zhou et al. (2024a) H. Zhou, L. Tang, R. Yang, G. Qin, Y. Zhang, Y. Li, X. Li, R. Hu, and G. Zhai UniQA: Unified vision-language pre-training for image quality and aesthetic assessment. arXiv preprint arXiv:2406.01069. Cited by: Appendix A, §1. 
- Zhou et al. (2024b) Z. Zhou, Q. Wang, B. Lin, Y. Su, R. Chen, X. Tao, A. Zheng, L. Yuan, P. Wan, and D. Zhang Uniaa: A unified multi-modal image aesthetic assessment baseline and benchmark. arXiv preprint arXiv:2404.09619. Cited by: Appendix A. 

## Appendix A Related Work

##### Multimodal Large Language Models.

Recent MLLMs such as Flamingo, BLIP-2, InstructBLIP, LLaVA, Gemini, and Qwen2-VL have rapidly improved multimodal perception, instruction following, and reasoning (Alayrac et al., 2022, Li et al., 2023, Dai et al., 2023, Liu et al., 2023, Team et al., 2023, Wang et al., 2024). Their capabilities are typically assessed on broad benchmarks such as MM-Vet and MMMU (Yu et al., 2023, Yue et al., 2024), where each example usually admits a single correct answer. Aesthetic judgment is different: it is comparative, convention-sensitive, and not reducible to factual correctness alone. Our focus is therefore whether frontier MLLMs can make stable, expert-aligned selections over candidate sets with matched subject matter rather than pointwise judgments on isolated images.

##### Image Aesthetics Assessment.

Image aesthetics assessment (IAA) has traditionally been posed as single-image score prediction. Canonical datasets such as AVA and AADB provide large-scale photographic images with scalar ratings. Later resources extend this paradigm through comments, theme-aware labels, and personalization, including AVA-Reviews, TAD66K, and PARA (Murray et al., 2012, Kong et al., 2016, Wang et al., 2019, He et al., 2022, Yang et al., 2022). These resources support a broad line of regression and ranking models, including NIMA, A-Lamp, theme-aware predictors, and more recent vision-language scorers such as Q-Align and UniQA (Talebi and Milanfar, 2018, Ma et al., 2017, He et al., 2022, Wu et al., 2023, Zhou et al., 2024a). Still, the dominant setup remains pointwise, mapping from one image to a score, with preference order inferred only indirectly from independent estimates.

More recently, MLLM-based efforts have moved toward richer aesthetic reasoning. AesBench evaluates aesthetic perception in frontier MLLMs; AesExpert and UNIAA build instruction-tuned systems for critique and assessment; and ArtiMuse and the photography-focused The Photographer’s Eye move closer to expert-style analysis (Huang et al., 2024b, Huang et al., 2024a, Zhou et al., 2024b, Cao et al., 2025, Qi et al., 2025). Nevertheless, existing resources remain largely single-image, score-centric, or domain-specific. In contrast, VAB is explicitly set-based: each example is a group with matched subject matter, and the task is to identify the strongest and weakest images under controlled content. This formulation targets relative aesthetic discrimination directly, derives labels from expert consensus rather than crowd averages, and spans fine art, photography, and illustration within a unified benchmark.

## Appendix B Benchmark Details

### B.1 Final Benchmark Statistics

Table 7 reports the final benchmark statistics after expert annotation and consensus filtering.

Table 7: Final benchmark statistics for VAB by domain and topic after expert consensus filtering. T/I denotes the number of tasks and images.

| Fine Art (161/458) | | Photography (139/389) | | Illustration (100/348) | |
| --- | --- | --- | --- | --- | --- |
| Topic | ​​T / I | Topic | ​​T / I | Topic | ​​T / I |
| Landscape Color | 56/243 | Landscape | 45/130 | Digital & AI Art | 23/84 |
| Portrait Sketch | 33/66 | Street & City | 39/106 | Concept Art | 22/88 |
| Still Life Color | 24/53 | Architecture | 32/89 | Pixel Art | 21/84 |
| Still Life Sketch | 14/28 | Wildlife | 9/24 | Anime & Manga | 13/26 |
| Calligraphy | 11/22 | Food & Product | 5/14 | Stylized 3D | 11/44 |
| Chinese Painting | 9/18 | Macro | 4/12 | Comic | 10/22 |
| Quick Sketch | 8/16 | Night & Astro | 2/6 | | |
| Ink & Wash | 4/8 | Portrait | 2/5 | | |
| Portrait Color | 2/4 | Sports | 1/3 | | |

Table 8 shows the candidate set size distribution in the final benchmark by domain, and Table 9 provides the corresponding topic-level breakdown.

Table 8: Candidate set size distribution in the final benchmark by domain.

| Domain | $k=2$ | $k=3$ | $k=4$ | $k=5$ | $k=6$ |
| --- | --- | --- | --- | --- | --- |
| Fine Art | 109 | 4 | 13 | 34 | 1 |
| Photography | 30 | 107 | 2 | 0 | 0 |
| Illustration | 26 | 0 | 74 | 0 | 0 |
| Total | 165 | 111 | 89 | 34 | 1 |

Table 9: Topic-level breakdown of the final benchmark after expert consensus filtering.

| Domain | Topic | $k=2$ | $k=3$ | $k=4$ | $k=5$ | $k=6$ | Tasks | Avg. $k$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fine Art | Calligraphy | 11 | 0 | 0 | 0 | 0 | 11 | 2.00 |
| Fine Art | Chinese Painting | 9 | 0 | 0 | 0 | 0 | 9 | 2.00 |
| Fine Art | Ink and Wash | 4 | 0 | 0 | 0 | 0 | 4 | 2.00 |
| Fine Art | Landscape Color | 6 | 4 | 12 | 33 | 1 | 56 | 4.34 |
| Fine Art | Portrait Color | 2 | 0 | 0 | 0 | 0 | 2 | 2.00 |
| Fine Art | Portrait Sketch | 33 | 0 | 0 | 0 | 0 | 33 | 2.00 |
| Fine Art | Quick Sketch | 8 | 0 | 0 | 0 | 0 | 8 | 2.00 |
| Fine Art | Still Life Color | 22 | 0 | 1 | 1 | 0 | 24 | 2.21 |
| Fine Art | Still Life Sketch | 14 | 0 | 0 | 0 | 0 | 14 | 2.00 |
| Photography | Architecture | 7 | 25 | 0 | 0 | 0 | 32 | 2.78 |
| Photography | Food and Product | 1 | 4 | 0 | 0 | 0 | 5 | 2.80 |
| Photography | Landscape | 6 | 38 | 1 | 0 | 0 | 45 | 2.89 |
| Photography | Macro | 0 | 4 | 0 | 0 | 0 | 4 | 3.00 |
| Photography | Night and Astrophotography | 0 | 2 | 0 | 0 | 0 | 2 | 3.00 |
| Photography | Portrait | 1 | 1 | 0 | 0 | 0 | 2 | 2.50 |
| Photography | Sports | 0 | 1 | 0 | 0 | 0 | 1 | 3.00 |
| Photography | Street and City | 11 | 28 | 0 | 0 | 0 | 39 | 2.72 |
| Photography | Wildlife | 4 | 4 | 1 | 0 | 0 | 9 | 2.67 |
| Illustration | Anime and Manga | 13 | 0 | 0 | 0 | 0 | 13 | 2.00 |
| Illustration | Comic | 9 | 0 | 1 | 0 | 0 | 10 | 2.20 |
| Illustration | Concept Art | 0 | 0 | 22 | 0 | 0 | 22 | 4.00 |
| Illustration | Digital and AI Art | 4 | 0 | 19 | 0 | 0 | 23 | 3.65 |
| Illustration | Pixel Art | 0 | 0 | 21 | 0 | 0 | 21 | 4.00 |
| Illustration | Stylized 3D | 0 | 0 | 11 | 0 | 0 | 11 | 4.00 |

### B.2 Raw Collection Statistics Before Expert Filtering

Before expert filtering, the collected pool contains 1,367 tasks and 3,859 images. Table 10 summarizes the raw collection by domain, Table 11 reports the corresponding topic-level breakdown, and Table 12 further decomposes the photography subset by collection pipeline.

Table 10: Raw collection statistics by domain before expert filtering.

| Domain | Tasks | Images | Avg. $k$ |
| --- | --- | --- | --- |
| Fine Art | 426 | 1,142 | 2.68 |
| Photography | 670 | 1,809 | 2.70 |
| Illustration | 271 | 908 | 3.35 |
| Total | 1,367 | 3,859 | 2.82 |

Table 11: Topic-level raw collection statistics before expert filtering.

| Domain | Topic | Tasks | Images | $k=2$ | $k=3$ | $k=4$ | $k=5$ | $k=6$ | Avg. $k$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fine Art | Landscape Color | 113 | 502 | 12 | 6 | 20 | 70 | 5 | 4.44 |
| Fine Art | Portrait Sketch | 93 | 186 | 93 | 0 | 0 | 0 | 0 | 2.00 |
| Fine Art | Still Life Color | 73 | 160 | 68 | 0 | 1 | 4 | 0 | 2.19 |
| Fine Art | Still Life Sketch | 43 | 86 | 43 | 0 | 0 | 0 | 0 | 2.00 |
| Fine Art | Calligraphy | 44 | 88 | 44 | 0 | 0 | 0 | 0 | 2.00 |
| Fine Art | Quick Sketch | 30 | 60 | 30 | 0 | 0 | 0 | 0 | 2.00 |
| Fine Art | Chinese Painting | 13 | 26 | 13 | 0 | 0 | 0 | 0 | 2.00 |
| Fine Art | Ink and Wash | 10 | 20 | 10 | 0 | 0 | 0 | 0 | 2.00 |
| Fine Art | Portrait Color | 7 | 14 | 7 | 0 | 0 | 0 | 0 | 2.00 |
| Photography | Landscape | 280 | 761 | 81 | 197 | 2 | 0 | 0 | 2.72 |
| Photography | Street and City | 165 | 450 | 45 | 120 | 0 | 0 | 0 | 2.73 |
| Photography | Architecture | 157 | 420 | 51 | 106 | 0 | 0 | 0 | 2.68 |
| Photography | Wildlife | 24 | 62 | 11 | 12 | 1 | 0 | 0 | 2.58 |
| Photography | Portrait | 13 | 31 | 8 | 5 | 0 | 0 | 0 | 2.38 |
| Photography | Macro | 13 | 36 | 3 | 10 | 0 | 0 | 0 | 2.77 |
| Photography | Night and Astrophotography | 7 | 20 | 1 | 6 | 0 | 0 | 0 | 2.86 |
| Photography | Food and Product | 7 | 18 | 3 | 4 | 0 | 0 | 0 | 2.57 |
| Photography | Sports | 4 | 11 | 1 | 3 | 0 | 0 | 0 | 2.75 |
| Illustration | Digital and AI Art | 51 | 184 | 10 | 0 | 41 | 0 | 0 | 3.61 |
| Illustration | Concept Art | 50 | 200 | 0 | 0 | 50 | 0 | 0 | 4.00 |
| Illustration | Stylized 3D | 50 | 200 | 0 | 0 | 50 | 0 | 0 | 4.00 |
| Illustration | Pixel Art | 40 | 160 | 0 | 0 | 40 | 0 | 0 | 4.00 |
| Illustration | Anime and Manga | 40 | 82 | 39 | 0 | 1 | 0 | 0 | 2.05 |
| Illustration | Comic | 40 | 82 | 39 | 0 | 1 | 0 | 0 | 2.05 |

Table 12: Raw photography collection statistics by topic and collection pipeline before expert filtering. Agent-Edit and Expert-Edit denote task counts from the automated editing pipeline and the expert retouching pipeline, respectively.

| Topic | Tasks | Images | $k=2$ | $k=3$ | $k=4$ | Avg. $k$ | Agent-Edit | Expert-Edit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Landscape | 280 | 761 | 81 | 197 | 2 | 2.72 | 188 | 92 |
| Street and City | 165 | 450 | 45 | 120 | 0 | 2.73 | 115 | 50 |
| Architecture | 157 | 420 | 51 | 106 | 0 | 2.68 | 104 | 53 |
| Wildlife | 24 | 62 | 11 | 12 | 1 | 2.58 | 10 | 14 |
| Portrait | 13 | 31 | 8 | 5 | 0 | 2.38 | 5 | 8 |
| Macro | 13 | 36 | 3 | 10 | 0 | 2.77 | 10 | 3 |
| Night and Astrophotography | 7 | 20 | 1 | 6 | 0 | 2.86 | 5 | 2 |
| Food and Product | 7 | 18 | 3 | 4 | 0 | 2.57 | 4 | 3 |
| Sports | 4 | 11 | 1 | 3 | 0 | 2.75 | 3 | 1 |

### B.3 Data Construction Details

##### Fine Art.

We commissioned 426 painting sets comprising 1,142 images across nine fine-art topics: calligraphy, Chinese painting, ink and wash, landscape color, portrait color, portrait sketch, quick sketch, still-life color, and still-life sketch. For each topic, artists received constrained prompts that fixed the subject and high-level compositional requirements while allowing variation in execution. The resulting sets preserve semantic intent while differing in composition, value structure, color harmony, and paint handling. All works were commissioned specifically for VAB rather than drawn from existing collections, which reduces the risk of contamination from publicly indexed art. Before annotation, we remove near-duplicates and discard sets with semantic mismatches or trivial cues.

##### Photography.

We constructed 670 photography sets comprising 1,809 images across nine topics: architecture, food and product, landscape, macro, night and astrophotography, portrait, sports, street and city, and wildlife. Each set originates from a single source photograph, many provided directly by professional photographers. We transform these source images into controlled comparison sets through two pipelines.

In the expert-edit pipeline, photographers and retouchers improve each source image using tools such as Adobe Photoshop and Lightroom (Adobe, 2026b, Adobe, 2026a), applying recomposition, color and tone correction, and content-aware expansion. The original photograph and its improved variant form a pair. For a subset of source images, multiple experts independently edit the same photograph, yielding larger candidate sets with matched subject matter and varying aesthetic quality.

In the agent-edit pipeline, each source image is first sent to a critic model, ArtiMuse (Cao et al., 2025), which produces a detailed aesthetic review. The review and the original image are then passed to a general-purpose MLLM, GPT-5 (OpenAI, 2025e), to generate two editing prompts: one for improvement and one for degradation. These prompts, together with the original image, are fed to an image-to-image model, Gemini-3-Pro-Image (Nano Banana Pro) (Google DeepMind, 2025b), to generate an improved and a degraded variant. The original, improved, and degraded images form a three-image candidate set. The exact prompt sequence is recorded in Appendix H.1.

All photography sets from both pipelines are deduplicated and reviewed for semantic consistency before annotation.

##### Illustration.

We constructed 271 illustration sets comprising 908 images across six topics: anime and manga, comic, concept art, digital and AI art, pixel art, and stylized 3D. The sets are derived from two distinct sources, prompt-based generation and 3D asset rendering.

In the generative pipeline, each set originates from a structured prompt that specifies subject identity, scene context, composition, camera viewpoint, lighting, and stylistic attributes. For each set, the prompt is instantiated using a single text-to-image model, such as Midjourney v7 (Midjourney, 2026), Pixellab.ai (Create M-XL) (PixelLab, 2026), or LlamaGen (Sun et al., 2024), to generate candidate images with matched subject matter and varying aesthetic quality. The prompt templates are provided in Appendix H.2.

In the 3D-rendering pipeline, each set is constructed from CC0-licensed assets sourced from Sketchfab (Creative Commons, 2009, Sketchfab, 2026). For each asset, we render multiple images by varying camera viewpoint while keeping object identity, scene semantics, lighting, and background conditions fixed. The resulting renders form candidate sets with matched subject matter and controlled variation in composition and visual presentation.

All illustration sets from both pipelines are deduplicated and reviewed for semantic consistency before annotation.

## Appendix C Annotation Details

### C.1 Annotation Rubrics

The rubric serves as a structured comparison guide rather than a separate numerical scoring form. Judges assess each image against domain-specific criteria before making their final comparative selection. The rubrics below describe the criteria used for each domain.

### C.2 Annotation Interface

Figure 5 shows an example annotation interface used by expert judges.

Figure 5: The annotation interface presents all $k$ candidate images side by side. Judges first review each image with respect to the rubric criteria, then make a final comparative selection: selecting the best image for $k=2$ and selecting both the best and worst images for $k\geq 3$.

## Appendix D Ground Truth Mathematical Details

This appendix provides additional mathematical details for the consensus filter described in Section 3.3.

### D.1 Selected Thresholds

Table 13 reports the consensus thresholds used in the benchmark together with their corresponding null pass probabilities.

Table 13: Consensus thresholds and corresponding null pass probabilities by candidate set size $k$, with $n=10$ judges per task.

| $k$ | Threshold $m$ | $p_{\mathrm{accept}}(k,m)$ |
| --- | --- | --- |
| 2 | 8 | 10.94% |
| 3 | 7 | 0.88% |
| 4 | 6 | 0.95% |
| 5 | 6 | 0.15% |
| 6 | 6 | 0.03% |

### D.2 Derivation of Null Pass Probabilities

For $k\geq 3$ candidates with $n=10$ judges, each judge’s response is modeled as a directed edge $i\to j$ (selecting image $i$ as best and image $j$ as worst, with $i\neq j$) drawn uniformly from $k(k-1)$ possibilities. Let $c_{ij}$ denote the count of judges choosing the pair $(i,j)$. The probability of any configuration $C$ under the random null is:

$\Pr(C)=\frac{n!}{\prod_{i\neq j}c_{ij}!}\left(\frac{1}{k(k-1)}\right)^{n}.$

The exact by-chance pass probability is computed by summing over all configurations satisfying the consensus threshold:

$p_{\mathrm{accept}}(k,m)=\sum_{\begin{subarray}{c}C:\,c_{ii}=0,\\
\sum_{i\neq j}c_{ij}=n\end{subarray}}\frac{n!}{\prod_{i\neq j}c_{ij}!}\left(\frac{1}{k(k-1)}\right)^{n}\mathbf{1}\!\left(\max_{i}B_{i}\geq m\right)\mathbf{1}\!\left(\max_{j}W_{j}\geq m\right),$

where $B_{i}=\sum_{j\neq i}c_{ij}$ (votes for $i$ as best) and $W_{j}=\sum_{i\neq j}c_{ij}$ (votes for $j$ as worst). The exact probabilities were computed by exhaustive enumeration over all valid count configurations $C=(c_{ij})$ satisfying $c_{ii}=0$ and $\sum_{i\neq j}c_{ij}=n$, summing the multinomial probability mass over the configurations that satisfy the acceptance condition. For $k\geq 3$, this acceptance condition is conjunctive: a task passes only if the best-vote threshold and the worst-vote threshold are both met, so satisfying only one of the two is insufficient.

### D.3 Monte Carlo Verification

We verify the exact probabilities via Monte Carlo simulation with $10^{7}$ samples per $(k,m)$ configuration. Table 14 compares the exact values from Table 13 against Monte Carlo estimates and reports 95% Wald confidence intervals.

Table 14: Monte Carlo verification of null pass probabilities ($10^{7}$ samples).

| $k$ | $m$ | Exact | MC Estimate | 95% CI |
| --- | --- | --- | --- | --- |
| 2 | 8 | 10.94% | 10.9496% | [10.9303%, 10.9690%] |
| 3 | 7 | 0.88% | 0.8818% | [0.8760%, 0.8876%] |
| 4 | 6 | 0.95% | 0.9507% | [0.9447%, 0.9567%] |
| 5 | 6 | 0.15% | 0.1489% | [0.1465%, 0.1513%] |
| 6 | 6 | 0.03% | 0.0307% | [0.0296%, 0.0318%] |

### D.4 Special Case for Binary Tasks

For binary tasks ($k=2$), the worst image is implied once the best is selected. The consensus filter reduces to requiring $\max_{i}B_{i}\geq m$ where $B\sim\mathrm{Binomial}(n,1/2)$:

$p_{\mathrm{accept}}(2,m)=\Pr\!\left(B\geq m\right)+\Pr\!\left(B\leq n-m\right)=2\sum_{b=m}^{n}\binom{n}{b}\left(\frac{1}{2}\right)^{n}.$

For $n=10$ and $m=8$, this gives $p_{\mathrm{accept}}(2,8)=2\times(45+10+1)/1024=112/1024\approx 10.94\%$. We use this lower binary threshold because $k=2$ tasks provide only a single comparative decision per annotator; compared with $k\geq 3$, demanding the same level of concentration would remove a disproportionate number of otherwise informative binary comparisons.

## Appendix E Detailed Experimental Results

This appendix supplements Section 4 with full result tables that are too large for the main text. We retain the same evaluation focus as in the main paper: overall performance relative to expert baselines, cross-domain variation, sensitivity to candidate order, and auxiliary analyses on decoding and task size.

### E.1 Comprehensive MLLM Results

Table 15 reports comprehensive MLLM results, including Bot-1, across overall and domain-level evaluations. These results complement Table 4 in the main text by making the asymmetry between identifying the strongest and weakest images explicit. They also make clear that the gap between ap@1 and pass^3 is pervasive rather than concentrated in a small subset of models, consistent with the interpretation in Section 4.2.1 that many MLLM predictions remain sensitive to candidate order and response instability.

The full table also makes several model-level patterns easier to inspect. Within the Claude family, Claude Sonnet 4.6 improves substantially over Claude Sonnet 4.5 on the stricter TB-1 pass^3 metric, whereas the GPT-5 series declines monotonically from GPT-5 to GPT-5.2. The same table also makes the closed/open gap clearer under stability-sensitive metrics: Qwen3.5-397B-A17B is much closer to the strongest closed models under ap@1 than under pass^3, suggesting weaker consistency across repeated evaluations. Finally, the domain columns reinforce the main-text headline that illustration is the most difficult domain, photography is generally more tractable, and fine art lies between them.

Table 15: Comprehensive VAB results for evaluated MLLMs and reference baselines. We report Top-1, Bot-1, and TB-1 accuracy under both ap@1 and pass^3 (%). Best result in each non-baseline column is shown in bold.

| | Overall | | | | | | Fine Art | | | | | | Illustration | | | | | | Photography | | | | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | Top-1 | | Bot-1 | | TB-1 | | Top-1 | | Bot-1 | | TB-1 | | Top-1 | | Bot-1 | | TB-1 | | Top-1 | | Bot-1 | | TB-1 | |
| Model | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 | ap@1 | p^3 |
| Random Guess | 37.2 | 6.6 | 37.2 | 6.6 | 27.5 | 5.3 | 41.0 | 8.9 | 41.0 | 8.9 | 36.0 | 8.5 | 31.5 | 4.4 | 31.5 | 4.4 | 19.2 | 3.3 | 36.8 | 5.6 | 36.8 | 5.6 | 23.7 | 3.1 |
| Human Expert | 77.7 | | 80.1 | | 68.9 | | 80.4 | | 82.7 | | 74.7 | | 70.3 | | 70.4 | | 54.4 | | 79.9 | | 84.0 | | 72.4 | |
| Closed-Source Models | | | | | | | | | | | | | | | | | | | | | | | | |
| Claude-Haiku-4.5 | 43.3 | 18.8 | 50.4 | 26.5 | 32.8 | 12.5 | 44.7 | 19.9 | 49.1 | 27.3 | 40.4 | 19.3 | 32.7 | 13.0 | 41.7 | 12.0 | 18.7 | 5.0 | 49.4 | 21.6 | 58.3 | 36.0 | 34.3 | 10.1 |
| Claude-Sonnet-4.5 | 47.2 | 24.2 | 53.3 | 28.5 | 35.7 | 14.5 | 44.5 | 20.5 | 51.6 | 26.7 | 40.2 | 19.3 | 37.3 | 17.0 | 40.3 | 17.0 | 20.7 | 8.0 | 57.6 | 33.8 | 64.7 | 38.8 | 41.2 | 13.7 |
| Claude-Sonnet-4.6 | 54.8 | 40.2 | 54.4 | 36.8 | 40.6 | 26.5 | 48.4 | 37.3 | 53.2 | 34.2 | 44.7 | 34.2 | 45.3 | 30.0 | 40.3 | 23.0 | 29.3 | 19.0 | 68.8 | 51.1 | 65.9 | 49.6 | 43.9 | 23.0 |
| Claude-Opus-4.5 | 51.2 | 34.2 | 55.5 | 32.8 | 39.3 | 20.2 | 45.3 | 28.0 | 51.3 | 28.0 | 40.4 | 24.2 | 40.0 | 27.0 | 44.7 | 29.0 | 25.3 | 14.0 | 65.9 | 46.8 | 68.1 | 41.0 | 48.2 | 20.1 |
| Claude-Opus-4.6 | 53.0 | 35.5 | 53.9 | 31.2 | 38.8 | 20.0 | 48.7 | 27.3 | 50.7 | 27.3 | 43.3 | 23.6 | 42.3 | 31.0 | 42.7 | 26.0 | 25.0 | 17.0 | 65.7 | 48.2 | 65.7 | 39.6 | 43.6 | 18.0 |
| Doubao-Seed-2.0-Pro | 51.3 | 33.2 | 60.8 | 44.8 | 42.8 | 23.5 | 55.9 | 39.8 | 60.0 | 46.0 | 49.9 | 32.9 | 39.3 | 18.0 | 43.3 | 17.0 | 25.0 | 6.0 | 54.7 | 36.7 | 74.1 | 63.3 | 47.5 | 25.2 |
| Gemini-3-Flash | 52.8 | 28.0 | 60.5 | 38.2 | 40.7 | 15.8 | 51.8 | 23.0 | 60.7 | 40.4 | 46.8 | 20.5 | 46.0 | 22.0 | 47.3 | 15.0 | 26.0 | 8.0 | 58.8 | 38.1 | 69.8 | 52.5 | 44.1 | 15.8 |
| Gemini-3-Pro | 55.4 | 35.0 | 55.2 | 33.8 | 40.0 | 22.0 | 52.0 | 32.9 | 55.1 | 32.9 | 46.6 | 29.8 | 47.3 | 28.0 | 44.3 | 19.0 | 28.7 | 14.0 | 65.2 | 42.4 | 63.3 | 45.3 | 40.5 | 18.7 |
| Gemini-3.1-Pro | 54.8 | 35.0 | 61.1 | 41.5 | 41.8 | 22.2 | 51.8 | 31.1 | 59.4 | 41.6 | 45.1 | 26.1 | 49.7 | 32.0 | 49.0 | 23.0 | 28.3 | 13.0 | 62.1 | 41.7 | 71.7 | 54.7 | 47.5 | 24.5 |
| GPT-4.1 | 49.3 | 29.5 | 59.3 | 43.2 | 39.8 | 21.2 | 47.2 | 28.0 | 53.0 | 37.9 | 43.1 | 25.5 | 43.0 | 24.0 | 44.7 | 21.0 | 27.7 | 15.0 | 56.4 | 35.3 | 77.2 | 65.5 | 44.8 | 20.9 |
| GPT-5 | 51.0 | 32.2 | 58.1 | 43.0 | 40.0 | 21.8 | 49.9 | 30.4 | 50.5 | 36.6 | 42.7 | 25.5 | 36.7 | 19.0 | 41.7 | 23.0 | 20.3 | 9.0 | 62.6 | 43.9 | 78.7 | 64.7 | 51.1 | 26.6 |
| GPT-5.1 | 52.3 | 29.5 | 59.1 | 43.8 | 40.2 | 20.0 | 49.9 | 30.4 | 53.8 | 41.6 | 44.5 | 29.8 | 45.7 | 25.0 | 44.3 | 26.0 | 26.7 | 11.0 | 60.0 | 31.7 | 75.8 | 59.0 | 44.8 | 15.1 |
| GPT-5.1-Codex | 50.2 | 31.8 | 58.8 | 42.5 | 39.2 | 22.0 | 47.4 | 29.8 | 53.4 | 39.1 | 42.0 | 27.3 | 41.3 | 22.0 | 45.3 | 19.0 | 24.3 | 15.0 | 60.0 | 41.0 | 74.8 | 63.3 | 46.8 | 20.9 |
| GPT-5.2 | 46.3 | 24.0 | 53.8 | 34.5 | 37.4 | 15.5 | 40.8 | 18.0 | 44.9 | 26.7 | 35.4 | 14.9 | 33.7 | 13.0 | 39.7 | 15.0 | 21.3 | 8.0 | 61.9 | 38.8 | 74.3 | 57.6 | 51.3 | 21.6 |
| Grok-4.1-Fast | 44.6 | 15.5 | 47.8 | 24.2 | 35.2 | 12.5 | 44.5 | 18.0 | 49.5 | 27.3 | 39.5 | 17.4 | 36.3 | 15.0 | 34.3 | 13.0 | 25.0 | 11.0 | 50.6 | 12.9 | 55.6 | 28.8 | 37.4 | 7.9 |
| o4-mini | 48.2 | 25.0 | 53.7 | 32.2 | 39.8 | 21.5 | 44.7 | 23.6 | 46.4 | 26.7 | 41.0 | 23.0 | 38.0 | 16.0 | 41.7 | 15.0 | 20.7 | 7.0 | 59.5 | 33.1 | 70.7 | 51.1 | 52.3 | 30.2 |
| Open-Weight Models | | | | | | | | | | | | | | | | | | | | | | | | |
| GLM-4.6V | 43.0 | 17.5 | 51.4 | 25.8 | 34.1 | 11.5 | 42.7 | 18.0 | 47.4 | 24.2 | 39.3 | 18.6 | 43.3 | 19.0 | 41.7 | 14.0 | 27.0 | 8.0 | 43.2 | 15.8 | 63.1 | 36.0 | 33.1 | 5.8 |
| Kimi-K2.5 | 49.4 | 26.8 | 52.5 | 28.2 | 36.8 | 15.0 | 43.5 | 19.9 | 52.2 | 31.7 | 38.5 | 18.0 | 43.0 | 21.0 | 41.0 | 15.0 | 29.0 | 14.0 | 60.9 | 38.8 | 61.2 | 33.8 | 40.5 | 12.2 |
| Qwen3-VL-235B-A22B | 44.9 | 20.5 | 50.2 | 22.8 | 35.2 | 14.0 | 42.4 | 22.4 | 46.8 | 23.0 | 36.9 | 19.3 | 38.3 | 12.0 | 42.7 | 9.0 | 25.7 | 8.0 | 52.5 | 24.5 | 59.5 | 32.4 | 40.0 | 12.2 |
| Qwen3.5-397B-A17B | 50.1 | 29.8 | 54.8 | 36.2 | 38.9 | 17.2 | 42.7 | 21.1 | 46.2 | 28.6 | 37.3 | 17.4 | 44.3 | 24.0 | 41.3 | 18.0 | 26.0 | 8.0 | 62.8 | 43.9 | 74.3 | 58.3 | 50.1 | 23.7 |

### E.2 Comprehensive Reward-Model Results

Table 16 reports comprehensive reward-model results, including Bot-1, across overall and domain-level evaluations. In contrast to the condensed main-text presentation in Table 5, this table shows that some reward models are materially stronger at rejecting poor images than at identifying the best one. In particular, the detailed Bot-1 columns make the failure mode discussed in Section 4.2.2 directly visible, especially for Q-Instruct in photography.

Table 16: Comprehensive reward-model results on VAB. Each image is scored independently three times and the scores are averaged before within-task ranking. We report Top-1, Bot-1, and TB-1 accuracy across overall and domain-level evaluations (%). Best result in each non-baseline column is shown in bold.

| | Overall | | | Fine Art | | | Illustration | | | Photography | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Model | Top-1 | Bot-1 | TB-1 | Top-1 | Bot-1 | TB-1 | Top-1 | Bot-1 | TB-1 | Top-1 | Bot-1 | TB-1 |
| Random Guess | 37.2 | 37.2 | 27.5 | 41.0 | 41.0 | 36.0 | 31.5 | 31.5 | 19.2 | 36.8 | 36.8 | 23.7 |
| Human Expert | 77.7 | 80.1 | 68.9 | 80.4 | 82.7 | 74.7 | 70.3 | 70.4 | 54.4 | 79.9 | 84.0 | 72.4 |
| ArtiMuse | 44.2 | 51.2 | 34.8 | 50.9 | 54.7 | 46.0 | 37.0 | 33.0 | 20.0 | 41.7 | 60.4 | 32.4 |
| PEAS-aes | 48.5 | 49.5 | 37.8 | 49.7 | 51.6 | 44.1 | 34.0 | 36.0 | 22.0 | 57.6 | 56.8 | 41.7 |
| PEAS-ava | 49.0 | 48.2 | 37.0 | 50.9 | 49.1 | 44.1 | 25.0 | 31.0 | 13.0 | 64.0 | 59.7 | 46.0 |
| Q-Align | 52.2 | 47.8 | 38.2 | 52.2 | 49.7 | 44.7 | 31.0 | 28.0 | 16.0 | 67.6 | 59.7 | 46.8 |
| Q-Instruct | 38.5 | 51.5 | 31.2 | 37.9 | 39.1 | 34.2 | 32.0 | 36.0 | 21.0 | 43.9 | 77.0 | 35.2 |
| RealQA-ava | 44.2 | 42.2 | 30.2 | 40.4 | 43.5 | 36.6 | 33.0 | 27.0 | 15.0 | 56.8 | 51.8 | 33.8 |

### E.3 Topic-Level MLLM Results

To match the main-text MLLM table, we report topic-level results under all four metrics: Top-1 ap@1, Top-1 pass^3, TB-1 ap@1, and TB-1 pass^3. Together, these tables show that the domain-level trends in Section 4.2.1 are not driven by a single topic or a single evaluation metric. Illustration remains the hardest domain across all four views, while photography is generally more tractable but still highly uneven across topics.

Several topic effects recur across metrics. In fine art, Chinese painting and portrait-color tasks are often relatively tractable, whereas landscape-color and some sketch-based tasks become much less stable under the stricter criteria. In illustration, the remaining signal is concentrated mostly in anime-and-manga and comic tasks, while concept art, digital-and-AI art, and stylized 3D frequently collapse under pass^3. In photography, macro and sports tasks are often close to saturation for strong models, but night-and-astrophotography, architecture, and some street-and-city tasks remain much less stable, especially when consistency across repeated evaluations is required.

Top-1 ap@1.

Tables 17, 18, and 19 report topic-level Top-1 ap@1 results for fine art, illustration, and photography, respectively.

Table 17: Topic-level MLLM Top-1 ap@1 results on fine-art tasks. The final column reports the corresponding domain-level average (%).

| Model | Calligraphy | Chinese Painting | Ink & Wash | Landscape Color | Portrait Color | Portrait Sketch | Quick Sketch | Still Life Color | Still Life Sketch | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 50.0 | 50.0 | 50.0 | 25.2 | 50.0 | 50.0 | 50.0 | 47.7 | 50.0 | 41.0 |
| Human Expert | 89.1 | 94.4 | 90.0 | 66.6 | 85.0 | 90.3 | 88.8 | 81.7 | 86.5 | 80.4 |
| Closed-Source Models | | | | | | | | | | |
| Claude-Haiku-4.5 | 33.3 | 81.5 | 66.7 | 29.8 | 50.0 | 53.5 | 54.2 | 52.8 | 42.9 | 44.7 |
| Claude-Sonnet-4.5 | 42.4 | 85.2 | 66.7 | 27.4 | 50.0 | 54.5 | 62.5 | 48.6 | 40.5 | 44.5 |
| Claude-Sonnet-4.6 | 54.5 | 74.1 | 50.0 | 39.9 | 83.3 | 48.5 | 62.5 | 48.6 | 47.6 | 48.4 |
| Claude-Opus-4.5 | 42.4 | 81.5 | 50.0 | 32.7 | 83.3 | 46.5 | 58.3 | 51.4 | 47.6 | 45.3 |
| Claude-Opus-4.6 | 48.5 | 81.5 | 50.0 | 37.5 | 66.7 | 50.5 | 62.5 | 47.2 | 59.5 | 48.7 |
| Doubao-Seed-2.0-Pro | 42.4 | 96.3 | 58.3 | 44.6 | 66.7 | 64.6 | 70.8 | 61.1 | 45.2 | 55.9 |
| Gemini-3-Flash | 36.4 | 85.2 | 66.7 | 42.9 | 66.7 | 59.6 | 66.7 | 48.6 | 50.0 | 51.8 |
| Gemini-3-Pro | 27.3 | 88.9 | 58.3 | 41.7 | 100.0 | 58.6 | 66.7 | 58.3 | 45.2 | 52.0 |
| Gemini-3.1-Pro | 24.2 | 81.5 | 41.7 | 44.0 | 100.0 | 60.6 | 58.3 | 50.0 | 59.5 | 51.8 |
| GPT-4.1 | 33.3 | 88.9 | 41.7 | 32.7 | 100.0 | 44.4 | 66.7 | 52.8 | 69.0 | 47.2 |
| GPT-5 | 27.3 | 96.3 | 58.3 | 37.5 | 100.0 | 44.4 | 70.8 | 59.7 | 61.9 | 49.9 |
| GPT-5.1 | 33.3 | 92.6 | 50.0 | 35.7 | 83.3 | 49.5 | 70.8 | 54.2 | 69.0 | 49.9 |
| GPT-5.1-Codex | 30.3 | 92.6 | 50.0 | 35.1 | 100.0 | 39.4 | 62.5 | 56.9 | 66.7 | 47.4 |
| GPT-5.2 | 21.2 | 70.4 | 50.0 | 31.5 | 50.0 | 40.4 | 54.2 | 47.2 | 52.4 | 40.8 |
| Grok-4.1-Fast | 36.4 | 55.6 | 58.3 | 28.0 | 33.3 | 57.6 | 54.2 | 59.7 | 45.2 | 44.5 |
| o4-mini | 18.2 | 81.5 | 58.3 | 26.2 | 83.3 | 43.4 | 62.5 | 72.2 | 52.4 | 44.7 |
| Open-Weight Models | | | | | | | | | | |
| GLM-4.6V | 21.2 | 63.0 | 33.3 | 26.8 | 66.7 | 52.5 | 54.2 | 58.3 | 52.4 | 42.7 |
| Kimi-K2.5 | 30.3 | 85.2 | 50.0 | 27.4 | 100.0 | 46.5 | 62.5 | 50.0 | 52.4 | 43.5 |
| Qwen3-VL-235B-A22B | 15.2 | 85.2 | 50.0 | 26.8 | 66.7 | 48.5 | 66.7 | 47.2 | 57.1 | 42.4 |
| Qwen3.5-397B-A17B | 24.2 | 96.3 | 66.7 | 33.9 | 100.0 | 37.4 | 58.3 | 43.1 | 45.2 | 42.7 |

Table 18: Topic-level MLLM Top-1 ap@1 results on illustration tasks. The final column reports the corresponding domain-level average (%).

| Model | Anime & Manga | Comic | Concept Art | Digital & AI Art | Pixel Art | Stylized 3D | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 50.0 | 47.5 | 25.0 | 29.3 | 25.0 | 25.0 | 31.5 |
| Human Expert | 87.7 | 82.0 | 66.8 | 65.2 | 62.4 | 71.8 | 70.3 |
| Closed-Source Models | | | | | | | |
| Claude-Haiku-4.5 | 56.4 | 26.7 | 40.9 | 20.3 | 25.4 | 33.3 | 32.7 |
| Claude-Sonnet-4.5 | 61.5 | 26.7 | 33.3 | 33.3 | 41.3 | 27.3 | 37.3 |
| Claude-Sonnet-4.6 | 71.8 | 63.3 | 28.8 | 37.7 | 46.0 | 45.5 | 45.3 |
| Claude-Opus-4.5 | 64.1 | 46.7 | 27.3 | 31.9 | 42.9 | 42.4 | 40.0 |
| Claude-Opus-4.6 | 61.5 | 50.0 | 31.8 | 36.2 | 46.0 | 39.4 | 42.3 |
| Doubao-Seed-2.0-Pro | 53.8 | 50.0 | 24.2 | 34.8 | 47.6 | 36.4 | 39.3 |
| Gemini-3-Flash | 59.0 | 56.7 | 34.8 | 44.9 | 52.4 | 33.3 | 46.0 |
| Gemini-3-Pro | 69.2 | 60.0 | 36.4 | 43.5 | 41.3 | 51.5 | 47.3 |
| Gemini-3.1-Pro | 71.8 | 60.0 | 37.9 | 42.0 | 55.6 | 42.4 | 49.7 |
| GPT-4.1 | 79.5 | 36.7 | 28.8 | 42.0 | 41.3 | 39.4 | 43.0 |
| GPT-5 | 61.5 | 30.0 | 37.9 | 26.1 | 33.3 | 39.4 | 36.7 |
| GPT-5.1 | 69.2 | 40.0 | 43.9 | 39.1 | 46.0 | 39.4 | 45.7 |
| GPT-5.1-Codex | 59.0 | 26.7 | 37.9 | 42.0 | 39.7 | 42.4 | 41.3 |
| GPT-5.2 | 48.7 | 30.0 | 30.3 | 24.6 | 38.1 | 36.4 | 33.7 |
| Grok-4.1-Fast | 61.5 | 36.7 | 34.8 | 39.1 | 28.6 | 18.2 | 36.3 |
| o4-mini | 56.4 | 33.3 | 36.4 | 30.4 | 42.9 | 30.3 | 38.0 |
| Open-Weight Models | | | | | | | |
| GLM-4.6V | 51.3 | 53.3 | 31.8 | 37.7 | 60.3 | 27.3 | 43.3 |
| Kimi-K2.5 | 71.8 | 56.7 | 36.4 | 36.2 | 39.7 | 30.3 | 43.0 |
| Qwen3-VL-235B-A22B | 69.2 | 33.3 | 30.3 | 30.4 | 39.7 | 36.4 | 38.3 |
| Qwen3.5-397B-A17B | 71.8 | 53.3 | 33.3 | 27.5 | 50.8 | 48.5 | 44.3 |

Table 19: Topic-level MLLM Top-1 ap@1 results on photography tasks. The final column reports the corresponding domain-level average (%).

| Model | Architecture | Food & Product | Landscape | Macro | Night & Astro | Portrait | Sports | Street & City | Wildlife | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 37.0 | 36.7 | 35.4 | 33.3 | 33.3 | 41.7 | 33.3 | 38.0 | 39.8 | 36.8 |
| Human Expert | 81.6 | 78.0 | 78.9 | 75.0 | 80.0 | 85.0 | 90.0 | 80.3 | 78.9 | 79.9 |
| Closed-Source Models | | | | | | | | | | |
| Claude-Haiku-4.5 | 40.6 | 60.0 | 49.6 | 83.3 | 0.0 | 66.7 | 100.0 | 47.9 | 66.7 | 49.4 |
| Claude-Sonnet-4.5 | 43.8 | 40.0 | 61.5 | 83.3 | 66.7 | 33.3 | 100.0 | 58.1 | 81.5 | 57.6 |
| Claude-Sonnet-4.6 | 58.3 | 46.7 | 75.6 | 91.7 | 50.0 | 100.0 | 100.0 | 70.1 | 63.0 | 68.8 |
| Claude-Opus-4.5 | 58.3 | 46.7 | 69.6 | 83.3 | 50.0 | 83.3 | 100.0 | 66.7 | 70.4 | 65.9 |
| Claude-Opus-4.6 | 59.4 | 66.7 | 65.9 | 83.3 | 50.0 | 100.0 | 100.0 | 65.0 | 74.1 | 65.7 |
| Doubao-Seed-2.0-Pro | 39.6 | 73.3 | 59.3 | 83.3 | 50.0 | 33.3 | 100.0 | 49.6 | 85.2 | 54.7 |
| Gemini-3-Flash | 52.1 | 86.7 | 60.0 | 83.3 | 33.3 | 0.0 | 100.0 | 58.1 | 66.7 | 58.8 |
| Gemini-3-Pro | 58.3 | 73.3 | 65.9 | 83.3 | 66.7 | 66.7 | 100.0 | 66.7 | 63.0 | 65.2 |
| Gemini-3.1-Pro | 47.9 | 80.0 | 68.1 | 100.0 | 66.7 | 0.0 | 100.0 | 62.4 | 63.0 | 62.1 |
| GPT-4.1 | 36.5 | 46.7 | 60.7 | 100.0 | 33.3 | 50.0 | 100.0 | 64.1 | 59.3 | 56.4 |
| GPT-5 | 49.0 | 66.7 | 65.2 | 100.0 | 50.0 | 33.3 | 100.0 | 67.5 | 63.0 | 62.6 |
| GPT-5.1 | 47.9 | 60.0 | 62.2 | 75.0 | 50.0 | 33.3 | 100.0 | 62.4 | 77.8 | 60.0 |
| GPT-5.1-Codex | 44.8 | 66.7 | 64.4 | 100.0 | 50.0 | 66.7 | 100.0 | 62.4 | 55.6 | 60.0 |
| GPT-5.2 | 49.0 | 53.3 | 68.9 | 83.3 | 50.0 | 50.0 | 100.0 | 62.4 | 66.7 | 61.9 |
| Grok-4.1-Fast | 45.8 | 60.0 | 50.4 | 58.3 | 50.0 | 50.0 | 100.0 | 47.9 | 66.7 | 50.6 |
| o4-mini | 52.1 | 60.0 | 63.7 | 91.7 | 50.0 | 0.0 | 100.0 | 57.3 | 70.4 | 59.5 |
| Open-Weight Models | | | | | | | | | | |
| GLM-4.6V | 35.4 | 53.3 | 39.3 | 58.3 | 16.7 | 0.0 | 100.0 | 48.7 | 63.0 | 43.2 |
| Kimi-K2.5 | 49.0 | 80.0 | 63.7 | 75.0 | 50.0 | 50.0 | 100.0 | 61.5 | 70.4 | 60.9 |
| Qwen3-VL-235B-A22B | 37.5 | 66.7 | 54.1 | 58.3 | 50.0 | 50.0 | 66.7 | 57.3 | 66.7 | 52.5 |
| Qwen3.5-397B-A17B | 44.8 | 66.7 | 64.4 | 83.3 | 50.0 | 50.0 | 100.0 | 72.6 | 66.7 | 62.8 |

Top-1 pass^3.

Tables 20, 21, and 22 report topic-level Top-1 pass^3 results for fine art, illustration, and photography, respectively.

Table 20: Topic-level MLLM Top-1 pass^3 results on fine-art tasks. The final column reports the corresponding domain-level average (%).

| Model | Calligraphy | Chinese Painting | Ink & Wash | Landscape Color | Portrait Color | Portrait Sketch | Quick Sketch | Still Life Color | Still Life Sketch | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 12.5 | 12.5 | 12.5 | 2.4 | 12.5 | 12.5 | 12.5 | 11.6 | 12.5 | 8.9 |
| Human Expert | 89.1 | 94.4 | 90.0 | 66.6 | 85.0 | 90.3 | 88.8 | 81.7 | 86.5 | 80.4 |
| Closed-Source Models | | | | | | | | | | |
| Claude-Haiku-4.5 | 9.1 | 66.7 | 50.0 | 5.4 | 50.0 | 24.2 | 50.0 | 16.7 | 21.4 | 19.9 |
| Claude-Sonnet-4.5 | 9.1 | 77.8 | 25.0 | 7.1 | 0.0 | 33.3 | 37.5 | 20.8 | 7.1 | 20.5 |
| Claude-Sonnet-4.6 | 36.4 | 66.7 | 50.0 | 28.6 | 50.0 | 36.4 | 62.5 | 37.5 | 35.7 | 37.3 |
| Claude-Opus-4.5 | 36.4 | 77.8 | 50.0 | 16.1 | 50.0 | 21.2 | 37.5 | 37.5 | 21.4 | 28.0 |
| Claude-Opus-4.6 | 36.4 | 66.7 | 50.0 | 19.6 | 50.0 | 21.2 | 37.5 | 25.0 | 28.6 | 27.3 |
| Doubao-Seed-2.0-Pro | 18.2 | 88.9 | 50.0 | 30.4 | 50.0 | 42.4 | 50.0 | 45.8 | 35.7 | 39.8 |
| Gemini-3-Flash | 0.0 | 66.7 | 50.0 | 17.9 | 50.0 | 24.2 | 37.5 | 20.8 | 14.3 | 23.0 |
| Gemini-3-Pro | 9.1 | 77.8 | 50.0 | 17.9 | 100.0 | 36.4 | 50.0 | 45.8 | 28.6 | 32.9 |
| Gemini-3.1-Pro | 0.0 | 77.8 | 25.0 | 23.2 | 100.0 | 36.4 | 37.5 | 33.3 | 28.6 | 31.1 |
| GPT-4.1 | 9.1 | 77.8 | 25.0 | 12.5 | 100.0 | 30.3 | 50.0 | 25.0 | 50.0 | 28.0 |
| GPT-5 | 0.0 | 88.9 | 50.0 | 19.6 | 100.0 | 21.2 | 50.0 | 37.5 | 42.9 | 30.4 |
| GPT-5.1 | 9.1 | 88.9 | 50.0 | 12.5 | 50.0 | 30.3 | 62.5 | 33.3 | 50.0 | 30.4 |
| GPT-5.1-Codex | 0.0 | 88.9 | 25.0 | 12.5 | 100.0 | 27.3 | 62.5 | 37.5 | 50.0 | 29.8 |
| GPT-5.2 | 0.0 | 55.6 | 25.0 | 12.5 | 50.0 | 15.2 | 37.5 | 12.5 | 28.6 | 18.0 |
| Grok-4.1-Fast | 9.1 | 22.2 | 50.0 | 5.4 | 0.0 | 30.3 | 25.0 | 33.3 | 7.1 | 18.0 |
| o4-mini | 0.0 | 66.7 | 50.0 | 3.6 | 50.0 | 21.2 | 50.0 | 41.7 | 42.9 | 23.6 |
| Open-Weight Models | | | | | | | | | | |
| GLM-4.6V | 9.1 | 55.6 | 0.0 | 5.4 | 50.0 | 21.2 | 25.0 | 33.3 | 14.3 | 18.0 |
| Kimi-K2.5 | 9.1 | 77.8 | 25.0 | 5.4 | 100.0 | 18.2 | 50.0 | 16.7 | 28.6 | 19.9 |
| Qwen3-VL-235B-A22B | 9.1 | 77.8 | 50.0 | 8.9 | 50.0 | 24.2 | 50.0 | 20.8 | 21.4 | 22.4 |
| Qwen3.5-397B-A17B | 18.2 | 88.9 | 50.0 | 16.1 | 100.0 | 6.1 | 37.5 | 16.7 | 14.3 | 21.1 |

Table 21: Topic-level MLLM Top-1 pass^3 results on illustration tasks. The final column reports the corresponding domain-level average (%).

| Model | Anime & Manga | Comic | Concept Art | Digital & AI Art | Pixel Art | Stylized 3D | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 12.5 | 11.4 | 1.6 | 3.5 | 1.6 | 1.6 | 4.4 |
| Human Expert | 87.7 | 82.0 | 66.8 | 65.2 | 62.4 | 71.8 | 70.3 |
| Closed-Source Models | | | | | | | |
| Claude-Haiku-4.5 | 30.8 | 0.0 | 18.2 | 4.3 | 9.5 | 18.2 | 13.0 |
| Claude-Sonnet-4.5 | 30.8 | 0.0 | 9.1 | 17.4 | 23.8 | 18.2 | 17.0 |
| Claude-Sonnet-4.6 | 61.5 | 60.0 | 4.5 | 26.1 | 28.6 | 27.3 | 30.0 |
| Claude-Opus-4.5 | 53.8 | 30.0 | 4.5 | 21.7 | 33.3 | 36.4 | 27.0 |
| Claude-Opus-4.6 | 53.8 | 30.0 | 9.1 | 34.8 | 38.1 | 27.3 | 31.0 |
| Doubao-Seed-2.0-Pro | 7.7 | 10.0 | 4.5 | 26.1 | 28.6 | 27.3 | 18.0 |
| Gemini-3-Flash | 23.1 | 20.0 | 9.1 | 21.7 | 38.1 | 18.2 | 22.0 |
| Gemini-3-Pro | 46.2 | 40.0 | 13.6 | 26.1 | 28.6 | 27.3 | 28.0 |
| Gemini-3.1-Pro | 53.8 | 30.0 | 22.7 | 21.7 | 38.1 | 36.4 | 32.0 |
| GPT-4.1 | 61.5 | 20.0 | 13.6 | 21.7 | 19.0 | 18.2 | 24.0 |
| GPT-5 | 46.2 | 10.0 | 13.6 | 17.4 | 14.3 | 18.2 | 19.0 |
| GPT-5.1 | 46.2 | 20.0 | 18.2 | 21.7 | 23.8 | 27.3 | 25.0 |
| GPT-5.1-Codex | 38.5 | 10.0 | 9.1 | 30.4 | 19.0 | 27.3 | 22.0 |
| GPT-5.2 | 30.8 | 10.0 | 4.5 | 8.7 | 14.3 | 18.2 | 13.0 |
| Grok-4.1-Fast | 38.5 | 20.0 | 9.1 | 17.4 | 9.5 | 0.0 | 15.0 |
| o4-mini | 23.1 | 10.0 | 13.6 | 13.0 | 23.8 | 9.1 | 16.0 |
| Open-Weight Models | | | | | | | |
| GLM-4.6V | 23.1 | 20.0 | 9.1 | 17.4 | 38.1 | 0.0 | 19.0 |
| Kimi-K2.5 | 53.8 | 30.0 | 13.6 | 21.7 | 9.5 | 9.1 | 21.0 |
| Qwen3-VL-235B-A22B | 46.2 | 0.0 | 4.5 | 4.3 | 9.5 | 18.2 | 12.0 |
| Qwen3.5-397B-A17B | 53.8 | 10.0 | 13.6 | 4.3 | 33.3 | 45.5 | 24.0 |

Table 22: Topic-level MLLM Top-1 pass^3 results on photography tasks. The final column reports the corresponding domain-level average (%).

| Model | Architecture | Food & Product | Landscape | Macro | Night & Astro | Portrait | Sports | Street & City | Wildlife | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 5.6 | 5.5 | 4.8 | 3.7 | 3.7 | 8.1 | 3.7 | 6.2 | 7.4 | 5.6 |
| Human Expert | 81.6 | 78.0 | 78.9 | 75.0 | 80.0 | 85.0 | 90.0 | 80.3 | 78.9 | 79.9 |
| Closed-Source Models | | | | | | | | | | |
| Claude-Haiku-4.5 | 15.6 | 20.0 | 24.4 | 75.0 | 0.0 | 0.0 | 100.0 | 15.4 | 33.3 | 21.6 |
| Claude-Sonnet-4.5 | 15.6 | 0.0 | 37.8 | 75.0 | 50.0 | 0.0 | 100.0 | 35.9 | 66.7 | 33.8 |
| Claude-Sonnet-4.6 | 28.1 | 20.0 | 60.0 | 75.0 | 50.0 | 100.0 | 100.0 | 56.4 | 55.6 | 51.1 |
| Claude-Opus-4.5 | 31.2 | 0.0 | 53.3 | 75.0 | 50.0 | 50.0 | 100.0 | 48.7 | 66.7 | 46.8 |
| Claude-Opus-4.6 | 25.0 | 60.0 | 51.1 | 75.0 | 50.0 | 100.0 | 100.0 | 53.8 | 55.6 | 48.2 |
| Doubao-Seed-2.0-Pro | 18.8 | 40.0 | 44.4 | 75.0 | 50.0 | 0.0 | 100.0 | 30.8 | 66.7 | 36.7 |
| Gemini-3-Flash | 28.1 | 60.0 | 42.2 | 75.0 | 0.0 | 0.0 | 100.0 | 33.3 | 55.6 | 38.1 |
| Gemini-3-Pro | 31.2 | 40.0 | 44.4 | 75.0 | 50.0 | 50.0 | 100.0 | 43.6 | 44.4 | 42.4 |
| Gemini-3.1-Pro | 25.0 | 60.0 | 46.7 | 100.0 | 50.0 | 0.0 | 100.0 | 41.0 | 44.4 | 41.7 |
| GPT-4.1 | 15.6 | 20.0 | 40.0 | 100.0 | 0.0 | 50.0 | 100.0 | 41.0 | 33.3 | 35.3 |
| GPT-5 | 28.1 | 40.0 | 48.9 | 100.0 | 50.0 | 0.0 | 100.0 | 46.2 | 44.4 | 43.9 |
| GPT-5.1 | 15.6 | 20.0 | 35.6 | 50.0 | 50.0 | 0.0 | 100.0 | 35.9 | 44.4 | 31.7 |
| GPT-5.1-Codex | 25.0 | 40.0 | 48.9 | 100.0 | 50.0 | 50.0 | 100.0 | 35.9 | 44.4 | 41.0 |
| GPT-5.2 | 25.0 | 20.0 | 48.9 | 75.0 | 50.0 | 0.0 | 100.0 | 35.9 | 44.4 | 38.8 |
| Grok-4.1-Fast | 6.2 | 20.0 | 8.9 | 25.0 | 50.0 | 0.0 | 100.0 | 12.8 | 33.3 | 12.9 |
| o4-mini | 21.9 | 40.0 | 33.3 | 75.0 | 50.0 | 0.0 | 100.0 | 33.3 | 44.4 | 33.1 |
| Open-Weight Models | | | | | | | | | | |
| GLM-4.6V | 6.2 | 20.0 | 15.6 | 50.0 | 0.0 | 0.0 | 100.0 | 15.4 | 33.3 | 15.8 |
| Kimi-K2.5 | 18.8 | 60.0 | 44.4 | 75.0 | 50.0 | 50.0 | 100.0 | 35.9 | 55.6 | 38.8 |
| Qwen3-VL-235B-A22B | 6.2 | 60.0 | 26.7 | 50.0 | 50.0 | 0.0 | 0.0 | 28.2 | 33.3 | 24.5 |
| Qwen3.5-397B-A17B | 31.2 | 40.0 | 42.2 | 75.0 | 50.0 | 0.0 | 100.0 | 51.3 | 55.6 | 43.9 |

TB-1 ap@1.

Tables 23, 24, and 25 report topic-level TB-1 ap@1 results for fine art, illustration, and photography, respectively.

Table 23: Topic-level MLLM TB-1 ap@1 results on fine-art tasks. The final column reports the corresponding domain-level average (%).

| Model | Calligraphy | Chinese Painting | Ink & Wash | Landscape Color | Portrait Color | Portrait Sketch | Quick Sketch | Still Life Color | Still Life Sketch | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 50.0 | 50.0 | 50.0 | 11.3 | 50.0 | 50.0 | 50.0 | 46.4 | 50.0 | 36.0 |
| Human Expert | 89.1 | 94.4 | 90.0 | 50.5 | 85.0 | 90.3 | 88.8 | 80.8 | 86.5 | 74.7 |
| Closed-Source Models | | | | | | | | | | |
| Claude-Haiku-4.5 | 33.3 | 81.5 | 66.7 | 17.9 | 50.0 | 53.5 | 54.2 | 51.4 | 42.9 | 40.4 |
| Claude-Sonnet-4.5 | 42.4 | 85.2 | 66.7 | 15.5 | 50.0 | 54.5 | 62.5 | 47.2 | 40.5 | 40.2 |
| Claude-Sonnet-4.6 | 54.5 | 74.1 | 50.0 | 28.6 | 83.3 | 48.5 | 62.5 | 50.0 | 47.6 | 44.7 |
| Claude-Opus-4.5 | 42.4 | 81.5 | 50.0 | 19.0 | 83.3 | 46.5 | 58.3 | 50.0 | 47.6 | 40.4 |
| Claude-Opus-4.6 | 48.5 | 81.5 | 50.0 | 22.0 | 66.7 | 50.5 | 62.5 | 47.2 | 59.5 | 43.3 |
| Doubao-Seed-2.0-Pro | 42.4 | 96.3 | 58.3 | 27.4 | 66.7 | 64.6 | 70.8 | 61.1 | 45.2 | 49.9 |
| Gemini-3-Flash | 36.4 | 85.2 | 66.7 | 28.6 | 66.7 | 59.6 | 66.7 | 48.6 | 50.0 | 46.8 |
| Gemini-3-Pro | 27.3 | 88.9 | 58.3 | 26.2 | 100.0 | 58.6 | 66.7 | 58.3 | 45.2 | 46.6 |
| Gemini-3.1-Pro | 24.2 | 81.5 | 41.7 | 25.0 | 100.0 | 60.6 | 58.3 | 50.0 | 59.5 | 45.1 |
| GPT-4.1 | 33.3 | 88.9 | 41.7 | 22.0 | 100.0 | 44.4 | 66.7 | 50.0 | 69.0 | 43.1 |
| GPT-5 | 27.3 | 96.3 | 58.3 | 17.9 | 100.0 | 44.4 | 70.8 | 56.9 | 61.9 | 42.7 |
| GPT-5.1 | 33.3 | 92.6 | 50.0 | 21.4 | 83.3 | 49.5 | 70.8 | 51.4 | 69.0 | 44.5 |
| GPT-5.1-Codex | 30.3 | 92.6 | 50.0 | 19.6 | 100.0 | 39.4 | 62.5 | 56.9 | 66.7 | 42.0 |
| GPT-5.2 | 21.2 | 70.4 | 50.0 | 17.3 | 50.0 | 40.4 | 54.2 | 44.4 | 52.4 | 35.4 |
| Grok-4.1-Fast | 36.4 | 55.6 | 58.3 | 13.1 | 33.3 | 57.6 | 54.2 | 61.1 | 45.2 | 39.5 |
| o4-mini | 18.2 | 81.5 | 58.3 | 16.7 | 83.3 | 43.4 | 62.5 | 69.4 | 52.4 | 41.0 |
| Open-Weight Models | | | | | | | | | | |
| GLM-4.6V | 21.2 | 63.0 | 33.3 | 17.3 | 66.7 | 52.5 | 54.2 | 58.3 | 52.4 | 39.3 |
| Kimi-K2.5 | 30.3 | 85.2 | 50.0 | 13.1 | 100.0 | 46.5 | 62.5 | 50.0 | 52.4 | 38.5 |
| Qwen3-VL-235B-A22B | 15.2 | 85.2 | 50.0 | 10.7 | 66.7 | 48.5 | 66.7 | 47.2 | 57.1 | 36.9 |
| Qwen3.5-397B-A17B | 24.2 | 96.3 | 66.7 | 18.5 | 100.0 | 37.4 | 58.3 | 43.1 | 45.2 | 37.3 |

Table 24: Topic-level MLLM TB-1 ap@1 results on illustration tasks. The final column reports the corresponding domain-level average (%).

| Model | Anime & Manga | Comic | Concept Art | Digital & AI Art | Pixel Art | Stylized 3D | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 50.0 | 45.8 | 8.3 | 15.6 | 8.3 | 8.3 | 19.2 |
| Human Expert | 87.7 | 79.0 | 42.3 | 49.1 | 43.3 | 49.1 | 54.4 |
| Closed-Source Models | | | | | | | |
| Claude-Haiku-4.5 | 56.4 | 26.7 | 13.6 | 15.9 | 9.5 | 0.0 | 18.7 |
| Claude-Sonnet-4.5 | 61.5 | 23.3 | 10.6 | 17.4 | 12.7 | 12.1 | 20.7 |
| Claude-Sonnet-4.6 | 71.8 | 66.7 | 16.7 | 26.1 | 15.9 | 3.0 | 29.3 |
| Claude-Opus-4.5 | 64.1 | 43.3 | 13.6 | 20.3 | 17.5 | 12.1 | 25.3 |
| Claude-Opus-4.6 | 61.5 | 43.3 | 12.1 | 24.6 | 19.0 | 3.0 | 25.0 |
| Doubao-Seed-2.0-Pro | 53.8 | 50.0 | 16.7 | 21.7 | 17.5 | 6.1 | 25.0 |
| Gemini-3-Flash | 59.0 | 53.3 | 21.2 | 18.8 | 17.5 | 3.0 | 26.0 |
| Gemini-3-Pro | 69.2 | 60.0 | 12.1 | 21.7 | 20.6 | 15.2 | 28.7 |
| Gemini-3.1-Pro | 71.8 | 60.0 | 7.6 | 21.7 | 25.4 | 9.1 | 28.3 |
| GPT-4.1 | 79.5 | 33.3 | 9.1 | 30.4 | 12.7 | 21.2 | 27.7 |
| GPT-5 | 61.5 | 30.0 | 12.1 | 20.3 | 7.9 | 3.0 | 20.3 |
| GPT-5.1 | 69.2 | 36.7 | 18.2 | 26.1 | 14.3 | 9.1 | 26.7 |
| GPT-5.1-Codex | 59.0 | 33.3 | 9.1 | 36.2 | 12.7 | 3.0 | 24.3 |
| GPT-5.2 | 48.7 | 30.0 | 15.2 | 14.5 | 17.5 | 15.2 | 21.3 |
| Grok-4.1-Fast | 61.5 | 40.0 | 19.7 | 18.8 | 17.5 | 6.1 | 25.0 |
| o4-mini | 56.4 | 33.3 | 13.6 | 21.7 | 7.9 | 3.0 | 20.7 |
| Open-Weight Models | | | | | | | |
| GLM-4.6V | 51.3 | 50.0 | 13.6 | 20.3 | 28.6 | 15.2 | 27.0 |
| Kimi-K2.5 | 71.8 | 53.3 | 18.2 | 20.3 | 17.5 | 18.2 | 29.0 |
| Qwen3-VL-235B-A22B | 69.2 | 33.3 | 22.7 | 14.5 | 22.2 | 3.0 | 25.7 |
| Qwen3.5-397B-A17B | 71.8 | 46.7 | 18.2 | 15.9 | 20.6 | 0.0 | 26.0 |

Table 25: Topic-level MLLM TB-1 ap@1 results on photography tasks. The final column reports the corresponding domain-level average (%).

| Model | Architecture | Food & Product | Landscape | Macro | Night & Astro | Portrait | Sports | Street & City | Wildlife | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 24.0 | 23.3 | 20.9 | 16.7 | 16.7 | 33.3 | 16.7 | 26.1 | 30.6 | 23.7 |
| Human Expert | 73.8 | 72.0 | 71.3 | 60.0 | 60.0 | 80.0 | 70.0 | 74.4 | 72.2 | 72.4 |
| Closed-Source Models | | | | | | | | | | |
| Claude-Haiku-4.5 | 21.9 | 60.0 | 32.6 | 41.7 | 0.0 | 66.7 | 33.3 | 35.0 | 66.7 | 34.3 |
| Claude-Sonnet-4.5 | 33.3 | 33.3 | 40.7 | 41.7 | 33.3 | 16.7 | 33.3 | 47.9 | 55.6 | 41.2 |
| Claude-Sonnet-4.6 | 34.4 | 26.7 | 41.5 | 58.3 | 50.0 | 100.0 | 0.0 | 50.4 | 55.6 | 43.9 |
| Claude-Opus-4.5 | 42.7 | 46.7 | 44.4 | 66.7 | 50.0 | 83.3 | 66.7 | 50.4 | 59.3 | 48.2 |
| Claude-Opus-4.6 | 37.5 | 40.0 | 40.0 | 58.3 | 50.0 | 66.7 | 66.7 | 47.9 | 51.9 | 43.6 |
| Doubao-Seed-2.0-Pro | 36.5 | 53.3 | 43.7 | 66.7 | 50.0 | 33.3 | 66.7 | 49.6 | 85.2 | 47.5 |
| Gemini-3-Flash | 36.5 | 80.0 | 36.3 | 66.7 | 50.0 | 33.3 | 66.7 | 47.9 | 63.0 | 44.1 |
| Gemini-3-Pro | 36.5 | 73.3 | 27.4 | 58.3 | 66.7 | 66.7 | 33.3 | 44.4 | 66.7 | 40.5 |
| Gemini-3.1-Pro | 32.3 | 66.7 | 45.2 | 91.7 | 50.0 | 33.3 | 100.0 | 50.4 | 66.7 | 47.5 |
| GPT-4.1 | 30.2 | 20.0 | 40.7 | 100.0 | 50.0 | 50.0 | 33.3 | 57.3 | 51.9 | 44.8 |
| GPT-5 | 40.6 | 73.3 | 45.2 | 91.7 | 50.0 | 66.7 | 66.7 | 57.3 | 55.6 | 51.1 |
| GPT-5.1 | 33.3 | 73.3 | 37.8 | 75.0 | 66.7 | 33.3 | 100.0 | 50.4 | 59.3 | 44.8 |
| GPT-5.1-Codex | 30.2 | 66.7 | 43.7 | 100.0 | 33.3 | 66.7 | 33.3 | 53.0 | 59.3 | 46.8 |
| GPT-5.2 | 39.6 | 26.7 | 51.1 | 83.3 | 33.3 | 50.0 | 66.7 | 56.4 | 74.1 | 51.3 |
| Grok-4.1-Fast | 27.1 | 46.7 | 38.5 | 41.7 | 33.3 | 16.7 | 0.0 | 39.3 | 63.0 | 37.4 |
| o4-mini | 43.8 | 53.3 | 52.6 | 91.7 | 50.0 | 16.7 | 100.0 | 52.1 | 66.7 | 52.3 |
| Open-Weight Models | | | | | | | | | | |
| GLM-4.6V | 28.1 | 40.0 | 28.1 | 33.3 | 33.3 | 0.0 | 66.7 | 39.3 | 48.1 | 33.1 |
| Kimi-K2.5 | 29.2 | 80.0 | 39.3 | 33.3 | 16.7 | 0.0 | 66.7 | 45.3 | 59.3 | 40.5 |
| Qwen3-VL-235B-A22B | 28.1 | 53.3 | 36.3 | 91.7 | 33.3 | 66.7 | 66.7 | 42.7 | 51.9 | 40.0 |
| Qwen3.5-397B-A17B | 31.2 | 66.7 | 49.6 | 83.3 | 50.0 | 66.7 | 0.0 | 57.3 | 66.7 | 50.1 |

TB-1 pass^3.

Tables 26, 27, and 28 report topic-level TB-1 pass^3 results for fine art, illustration, and photography, respectively.

Table 26: Topic-level TB-1 pass^3 results on fine-art tasks. The final column reports the corresponding domain-level average (%).

| Model | Calligraphy | Chinese Painting | Ink & Wash | Landscape Color | Portrait Color | Portrait Sketch | Quick Sketch | Still Life Color | Still Life Sketch | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 12.5 | 12.5 | 12.5 | 1.4 | 12.5 | 12.5 | 12.5 | 11.5 | 12.5 | 8.5 |
| Human Expert | 89.1 | 94.4 | 90.0 | 50.5 | 85.0 | 90.3 | 88.8 | 80.8 | 86.5 | 74.7 |
| Closed-Source Models | | | | | | | | | | |
| Claude-Haiku-4.5 | 9.1 | 66.7 | 50.0 | 3.6 | 50.0 | 24.2 | 50.0 | 16.7 | 21.4 | 19.3 |
| Claude-Sonnet-4.5 | 9.1 | 77.8 | 25.0 | 3.6 | 0.0 | 33.3 | 37.5 | 20.8 | 7.1 | 19.3 |
| Claude-Sonnet-4.6 | 36.4 | 66.7 | 50.0 | 19.6 | 50.0 | 36.4 | 62.5 | 37.5 | 35.7 | 34.2 |
| Claude-Opus-4.5 | 36.4 | 77.8 | 50.0 | 5.4 | 50.0 | 21.2 | 37.5 | 37.5 | 21.4 | 24.2 |
| Claude-Opus-4.6 | 36.4 | 66.7 | 50.0 | 8.9 | 50.0 | 21.2 | 37.5 | 25.0 | 28.6 | 23.6 |
| Doubao-Seed-2.0-Pro | 18.2 | 88.9 | 50.0 | 10.7 | 50.0 | 42.4 | 50.0 | 45.8 | 35.7 | 32.9 |
| Gemini-3-Flash | 0.0 | 66.7 | 50.0 | 10.7 | 50.0 | 24.2 | 37.5 | 20.8 | 14.3 | 20.5 |
| Gemini-3-Pro | 9.1 | 77.8 | 50.0 | 8.9 | 100.0 | 36.4 | 50.0 | 45.8 | 28.6 | 29.8 |
| Gemini-3.1-Pro | 0.0 | 77.8 | 25.0 | 8.9 | 100.0 | 36.4 | 37.5 | 33.3 | 28.6 | 26.1 |
| GPT-4.1 | 9.1 | 77.8 | 25.0 | 5.4 | 100.0 | 30.3 | 50.0 | 25.0 | 50.0 | 25.5 |
| GPT-5 | 0.0 | 88.9 | 50.0 | 5.4 | 100.0 | 21.2 | 50.0 | 37.5 | 42.9 | 25.5 |
| GPT-5.1 | 9.1 | 88.9 | 50.0 | 10.7 | 50.0 | 30.3 | 62.5 | 33.3 | 50.0 | 29.8 |
| GPT-5.1-Codex | 0.0 | 88.9 | 25.0 | 5.4 | 100.0 | 27.3 | 62.5 | 37.5 | 50.0 | 27.3 |
| GPT-5.2 | 0.0 | 55.6 | 25.0 | 3.6 | 50.0 | 15.2 | 37.5 | 12.5 | 28.6 | 14.9 |
| Grok-4.1-Fast | 9.1 | 22.2 | 50.0 | 3.6 | 0.0 | 30.3 | 25.0 | 33.3 | 7.1 | 17.4 |
| o4-mini | 0.0 | 66.7 | 50.0 | 1.8 | 50.0 | 21.2 | 50.0 | 41.7 | 42.9 | 23.0 |
| Open-Weight Models | | | | | | | | | | |
| GLM-4.6V | 9.1 | 55.6 | 0.0 | 7.1 | 50.0 | 21.2 | 25.0 | 33.3 | 14.3 | 18.6 |
| Kimi-K2.5 | 9.1 | 77.8 | 25.0 | 0.0 | 100.0 | 18.2 | 50.0 | 16.7 | 28.6 | 18.0 |
| Qwen3-VL-235B-A22B | 9.1 | 77.8 | 50.0 | 0.0 | 50.0 | 24.2 | 50.0 | 20.8 | 21.4 | 19.3 |
| Qwen3.5-397B-A17B | 18.2 | 88.9 | 50.0 | 5.4 | 100.0 | 6.1 | 37.5 | 16.7 | 14.3 | 17.4 |

Table 27: Topic-level TB-1 pass^3 results on illustration tasks. The final column reports the corresponding domain-level average (%).

| Model | Anime & Manga | Comic | Concept Art | Digital & AI Art | Pixel Art | Stylized 3D | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 12.5 | 11.3 | 0.1 | 2.2 | 0.1 | 0.1 | 3.3 |
| Human Expert | 87.7 | 79.0 | 42.3 | 49.1 | 43.3 | 49.1 | 54.4 |
| Closed-Source Models | | | | | | | |
| Claude-Haiku-4.5 | 30.8 | 0.0 | 0.0 | 4.3 | 0.0 | 0.0 | 5.0 |
| Claude-Sonnet-4.5 | 30.8 | 0.0 | 4.5 | 8.7 | 4.8 | 0.0 | 8.0 |
| Claude-Sonnet-4.6 | 61.5 | 60.0 | 9.1 | 13.0 | 0.0 | 0.0 | 19.0 |
| Claude-Opus-4.5 | 53.8 | 30.0 | 4.5 | 13.0 | 0.0 | 0.0 | 14.0 |
| Claude-Opus-4.6 | 53.8 | 30.0 | 0.0 | 21.7 | 9.5 | 0.0 | 17.0 |
| Doubao-Seed-2.0-Pro | 7.7 | 10.0 | 0.0 | 13.0 | 4.8 | 0.0 | 6.0 |
| Gemini-3-Flash | 23.1 | 20.0 | 0.0 | 8.7 | 4.8 | 0.0 | 8.0 |
| Gemini-3-Pro | 46.2 | 40.0 | 0.0 | 13.0 | 4.8 | 0.0 | 14.0 |
| Gemini-3.1-Pro | 53.8 | 30.0 | 0.0 | 13.0 | 0.0 | 0.0 | 13.0 |
| GPT-4.1 | 61.5 | 20.0 | 0.0 | 21.7 | 0.0 | 0.0 | 15.0 |
| GPT-5 | 46.2 | 10.0 | 0.0 | 8.7 | 0.0 | 0.0 | 9.0 |
| GPT-5.1 | 46.2 | 20.0 | 0.0 | 8.7 | 4.8 | 0.0 | 11.0 |
| GPT-5.1-Codex | 38.5 | 20.0 | 0.0 | 26.1 | 9.5 | 0.0 | 15.0 |
| GPT-5.2 | 30.8 | 10.0 | 4.5 | 4.3 | 4.8 | 0.0 | 8.0 |
| Grok-4.1-Fast | 38.5 | 20.0 | 9.1 | 8.7 | 0.0 | 0.0 | 11.0 |
| o4-mini | 23.1 | 10.0 | 4.5 | 8.7 | 0.0 | 0.0 | 7.0 |
| Open-Weight Models | | | | | | | |
| GLM-4.6V | 23.1 | 20.0 | 4.5 | 8.7 | 0.0 | 0.0 | 8.0 |
| Kimi-K2.5 | 53.8 | 30.0 | 4.5 | 8.7 | 4.8 | 0.0 | 14.0 |
| Qwen3-VL-235B-A22B | 46.2 | 0.0 | 4.5 | 0.0 | 4.8 | 0.0 | 8.0 |
| Qwen3.5-397B-A17B | 53.8 | 10.0 | 0.0 | 0.0 | 0.0 | 0.0 | 8.0 |

Table 28: Topic-level TB-1 pass^3 results on photography tasks. The final column reports the corresponding domain-level average (%).

| Model | Architecture | Food & Product | Landscape | Macro | Night & Astro | Portrait | Sports | Street & City | Wildlife | Avg. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Guess | 3.1 | 2.9 | 2.1 | 0.5 | 0.5 | 6.5 | 0.5 | 3.9 | 5.8 | 3.1 |
| Human Expert | 73.8 | 72.0 | 71.3 | 60.0 | 60.0 | 80.0 | 70.0 | 74.4 | 72.2 | 72.4 |
| Closed-Source Models | | | | | | | | | | |
| Claude-Haiku-4.5 | 3.1 | 40.0 | 4.4 | 25.0 | 0.0 | 0.0 | 0.0 | 12.8 | 33.3 | 10.1 |
| Claude-Sonnet-4.5 | 9.4 | 0.0 | 13.3 | 25.0 | 0.0 | 0.0 | 0.0 | 15.4 | 33.3 | 13.7 |
| Claude-Sonnet-4.6 | 12.5 | 0.0 | 17.8 | 50.0 | 50.0 | 100.0 | 0.0 | 28.2 | 44.4 | 23.0 |
| Claude

...[1568 lines truncated]