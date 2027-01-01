Page image: https://arxiv.org/html/2609.15078v4/assets/optimized/overview_joint.png

Enabling Creative Explorationfor Vibe Design Agents

 arXiv:2609.15078v4 [cs.AI] 02 Dec 2026

# Enabling Creative Exploration for Vibe Design Agents

 Nghi D. Q. Bui Affiliation: Google Labs Georgios Evangelopoulos Affiliation: Google Labs Arnaud Benard Affiliation: Google Labs 

###### Abstract

Vibe design agents turn natural-language prompts into rendered interfaces, yet repeated runs of the same request often collapse onto nearly identical palettes, fonts, and styling. Raising token temperature adds randomness directly to code generation and can hurt layout coherence. We separate visual exploration from coding by adding a lightweight planning step before implementation. Drawing on Verbalized Sampling, the agent proposes three structured design options (coordinated UI themes or image prompts) along with weights reflecting how conventional each option is. A sampler draws one option at a tunable temperature, and the downstream generator builds the UI under fixed decoding settings. Across 168 benchmark prompts, theme sampling expands repeated runs from one chosen option to nearly three and substantially increases visual variety across rendered screens. Image-prompt sampling barely changes whole-screen similarity, yet reaches a 1.32 win/loss ratio under an LLM judge, showing that localized imagery strongly shapes perceived appeal even when the rest of the layout stays similar. Finally, we evaluate joint theme and image sampling in a 54-day production A/B study (3.39 million tasks, 87,416 labeled conversations) spanning a generator upgrade, documenting steady correction rates, fewer thumbs-down ratings with wide uncertainty, and measurable latency and server-error costs.

## 1 Introduction

Figure 1: Design planning before UI implementation. Before generating code, the agent proposes weighted candidates for UI themes and image prompts, samples one from each enabled branch using its own temperature, and passes the chosen design along with the user’s request to the generator under fixed decoding settings. Both branches are shown together; either can run independently.

Multimodal models are rapidly becoming vibe design agents: tools where users describe an interface in plain language, inspect rendered screens, and iterate through conversation. Platforms like Lovable, v0, Bolt, and Replit Agent turn prompts directly into web apps (Lovable, 2026; Vercel, 2026; Bolt, 2026; Replit, 2026), while Figma Make, Claude Design, and Google Stitch focus on editable prototypes and UI-to-code workflows (Ng et al., 2025; Anthropic, 2026; Banks, 2026). Recent benchmarks track rapid gains in reproducing layouts and building functional interfaces (Si et al., 2025; Xiao et al., 2025c; Zhang et al., 2024). Yet strong coding accuracy is only half of early design work: users also want to see distinct visual directions before committing to one (Zamfirescu-Pereira et al., 2025).

In practice, repeated requests to a UI agent often look strikingly alike, collapsing onto the same default palettes, fonts, and compositions. Post-training methods such as RLHF and DPO improve instruction following (Ouyang et al., 2022; Rafailov et al., 2023), but preference tuning tends to narrow output diversity and suppress minority tastes (Xiao et al., 2025a; Lanchantin et al., 2025). Verbalized Sampling points to a related cause: models inherit a typicality bias from training data that favors safe, conventional answers (Zhang et al., 2026). Whatever the mix of causes, raising token-level decoding temperature is a blunt fix. Higher temperature perturbs layout, syntax, and styling all at once, and in narrative tasks it correlates only weakly with novelty while hurting coherence (Peeperkorn et al., 2024).

We instead pull aesthetic choices into a dedicated planning step before code generation (Figure 1). Drawing on Verbalized Sampling (Zhang et al., 2026), a pre-pass asks the model for structured design options (coordinated UI themes or complete image prompts) together with typicality weights. An external sampler draws one option at a branch-specific temperature, and the generator implements it alongside the user’s original brief while downstream decoding stays fixed. Because expert evaluators tend to agree on usability and adherence while disagreeing on visual taste (Hopkins et al., 2026), no single score captures whether this works. We therefore track option coverage, screenshot and DOM variation, LLM-judge preferences, and live multi-turn user interaction separately.

#### Contributions and findings.

We present an inference-time planning pipeline that gives vibe design agents explicit, separate controls over UI themes and generated imagery without touching code-generation decoding. Across 168 benchmark prompts, theme sampling substantially broadens the visual directions explored, while image-prompt sampling achieves stronger LLM-judge win rates (up to a 1.32 win/loss ratio) despite minimal shifts in whole-screen similarity. Optimal temperatures also differ across branches and prompt complexity, demonstrating why separate controls matter. Finally, a 54-day randomized production study covering 3.39 million tasks across a generator upgrade connects design exploration to real user behavior: correction rates stay flat and thumbs-down ratings trend lower (though with wide uncertainty), while the extra planning step introduces measurable latency and server-error costs.

## 2 Separating Design Planning from Implementation

To explore visual alternatives without destabilizing UI code generation, we split inference into three stages: proposing structured design options, sampling one option externally, and conditioning the UI generator on that choice. The approach draws on Verbalized Sampling (Zhang et al., 2026) to elicit weighted alternatives, then grounds those candidates in concrete UI decisions before any code or imagery is produced. Downstream model parameters and token decoding settings stay identical across all conditions.

### 2.1 Proposing Structured Design Options

Given a user’s UI prompt, a pre-pass asks the model for $K$ compatible design directions, each paired with a short rationale and a score reflecting how conventional (typical) the direction is. Unlike narrative outlines in hierarchical text generation (Yao et al., 2019), each candidate commits concrete visual parameters for the downstream generator. Figure 1 shows the two branches, which can run separately or together:

- •

Theme branch: Each option specifies a coordinated bundle of five attributes: seed color, light or dark mode, headline font, body font, and corner radius. For example, a meditation-app prompt might yield a conventional light sage theme alongside a sharp-cornered dark slate alternative. Committing the bundle together prevents clashing random combinations during design-system generation.
- •

Image-prompt branch: Each option is a complete text-to-image prompt defining subject, composition, and lighting (for example, a close-up mason jar of overnight oats versus an editorial shot on light oak; Appendix A), chosen before invoking the image generator.

The pipeline is agnostic to the candidate count $K$ and the specific labels used to prompt distinct tiers.

Because LLM-assigned scores need not match calibrated model probabilities (Hu and Levy, 2023; Wang et al., 2024), we treat them purely as uncalibrated selection weights. Nonnegative scores are normalized to weights $\hat{p}_{k}$. Under the specified validation rules, malformed or all-zero scores trigger a retry, falling back to standard unconditioned generation if the retry also fails (the archived offline logs do not record how often retries occurred).

### 2.2 Temperature-Controlled Selection

Each enabled branch passes its normalized weights $\hat{p}_{k}>0$ to an external sampler with its own candidate temperature $\tau>0$:

$q_{k}(\tau)=\frac{\hat{p}_{k}^{1/\tau}}{\sum_{j=1}^{K}\hat{p}_{j}^{1/\tau}},\qquad\tau>0.$

(1)

At $\tau=1$, options are drawn in proportion to their normalized weights. Lower values concentrate sampling on the most conventional option; higher values flatten the distribution and give unusual directions a larger share, while zero-weight options are never chosen. Crucially, $\tau$ shifts only which design option is selected, leaving token-level decoding untouched. The chosen theme guides design-system generation, the chosen image prompt drives asset rendering, and when both branches are active, both feed into UI code generation alongside the user’s original prompt.

## 3 Experimental Setup

We evaluate the pipeline in two settings: controlled offline benchmarks measuring option coverage, visual and DOM variation, and LLM-judge preference<sup>1</sup><sup>1</sup> 1 AutoRater is the internal name of the LLM-based evaluator used for pairwise UI assessments., followed by a 54-day randomized A/B test in a live UI-generation product spanning a generator upgrade.

### 3.1 Models and Sampling Settings

The pre-pass requests $K=3$ labeled tiers: Safe (conventional), Premium (visually refined), and Experimental (unexpected). These labels prompt diverse options rather than guaranteeing calibrated quality levels. In offline tests, one fast multimodal model handles candidate proposal, design-system generation, and UI code generation; a fixed text-to-image model renders images; and a larger multimodal LLM judges output pairs (archived offline exports do not record exact checkpoint versions). The online study runs on the platform’s live model routing, which upgraded midway through the experiment (Section 3.4).

We sweep five candidate temperatures, $\tau\in\{0.5,1,1.5,2,5\}$, as a descriptive exploration rather than held-out tuning. Offline runs test the theme and image-prompt branches independently. Both the online A/B test and the qualitative case studies enable the two branches jointly at the shipped defaults ($\tau_{\text{Theme}}=1.5$, $\tau_{\text{Image}}=2.0$), which differ from the highest-scoring offline settings reported in Section 4.

### 3.2 Offline Benchmark Suites

We evaluate on 168 UI prompts split into two suites that test open-ended versus tightly constrained briefs:

- •

Standard suite (83 prompts): Short, open-ended requests that leave visual direction to the agent. Each prompt runs five times at both mobile and desktop viewports ($415$ pairs per viewport; $830$ pairs per $\tau$ and branch).
- •

Complex suite (85 prompts): Detailed briefs specifying layout hierarchy, style, and domain components ($43$ mobile and $42$ desktop prompts, five repeats each; $425$ pairs per $\tau$ and branch).

Each pair matches a baseline run against a sampled run on the same prompt and viewport using the same underlying generator, totaling $1{,}255$ pairwise comparisons per $\tau$ and branch (not $1{,}255$ unique outputs across the sweep). Tables refer to the candidate-sampling pipeline as Sampling.

### 3.3 Offline Metrics

We track four offline measurements:

- •

Option coverage: On the $83$ standard prompts, how many of the three tier labels are chosen across five repeats, reported as mean unique options and the share of prompts stuck on a single option.
- •

Visual variation: Pairwise cosine similarity of screenshot embeddings across repeats of the same prompt (lower means greater visual variety).
- •

Structural variation: HTML DOM similarity across repeated runs of the same prompt.
- •

LLM-judge preference: Pairwise wins, losses, ties, and win/loss ratios across all $830$ standard and $425$ complex pairs per $\tau$, using a customized rubric with unrated pairs kept in the denominator.

These metrics measure different aspects of output behavior rather than overall design quality: distinct option labels do not guarantee visually distinct renders, similarity metrics do not verify functional code, and judge win rates reflect model rather than human taste.

### 3.4 Online A/B Setup and Metrics

In the live product study, authenticated users are hashed by a persistent pseudonymous ID into $1{,}000$ buckets at session creation. After an initial four-day ramp at 1% per arm, 100 buckets (10%) receive the baseline control and 100 buckets (10%) receive joint sampling. Within the platform, a user works in a project, each visit is a session, the dialogue inside a project is a conversation, each user prompt creates a task, and a finished task produces one or more screens.

The product exposes a default generation mode plus optional speed and quality modes. Before the mid-study upgrade, default mode used a fast model for most steps and a larger model for selected design and editing steps. After the upgrade, default mode switched to a single newer fast model for every step (with a lighter model in speed mode). The candidate-proposal prompt and sampling temperatures ($\tau_{\text{Theme}}=1.5$, $\tau_{\text{Image}}=2.0$) remained unchanged across the upgrade.

We evaluate production impact across two sets of telemetry metrics:

- •

Speed, reliability, and usage: Task completion and failure rates; shares of tasks finishing within 60 s, within 100 s, or taking over 180 s; backend server exceptions; code and design-tool exports per generated screen; and daily active users (users completing at least one task per day, summed over days).
- •

User feedback and correction effort: Voluntary thumbs-up and thumbs-down events per $1{,}000$ screens; an LLM-assigned correction rate (and moderate-or-worse subset) flagging follow-up turns that ask the agent to fix or redo an output (unvalidated against human labels); and single-session projects (projects with only one session, assigned no favorable direction because one visit can indicate either immediate success or early abandonment).

## 4 Results

We first isolate theme sampling and image-prompt sampling on offline benchmarks, then evaluate both branches together in production across a generator upgrade. Section 5 inspects rendered screens from joint sampling directly.

### 4.1 Theme Sampling Broadens Visual Exploration

Because each theme bundles color, typography, light/dark mode, and corner radius, sampling themes shifts the look of the entire screen. On the 83 standard prompts, baseline runs pick a single option ($1.00$ on average), whereas theme sampling expands repeated runs to nearly all three proposed options (Table 1). By $\tau=1.5$, zero prompts collapse onto a single option across five repeats, and screenshot similarity drops steadily from $0.6765$ (baseline) to $0.5438$ at $\tau=2.0$, showing that broader option coverage translates into visibly different screens.

Higher temperatures do not help indefinitely. At $\tau=2.0$, theme sampling pairs broad coverage ($2.87$ options) with its highest LLM-judge win/loss ratio of $1.10$ ($38.8\%$ wins vs. $35.3\%$ losses). Pushing to $\tau=5.0$ adds almost no visual variety ($0.5437$ vs. $0.5438$ similarity) while pulling the win/loss ratio back down to $0.90$. Once the sampler covers most of the proposed options, up-weighting unusual tiers further hurts appeal without adding much diversity.

Table 1: Theme sampling on the standard benchmark ($83$ prompts for coverage; $N=830$ pairs per $\tau$ for judge preference). Baseline coverage is $1.00$ option and screenshot similarity is $0.6765$ (lower means greater visual variety). Unrated pairs ($0.5$–$1.1\%$) stay in the denominators. Bold marks the highest win/loss row.

| $\tau$ | Options | One option | Sim. | Diff. | Sampling | Base Win | Tie | W/L |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.5 | 2.10 | 12.0% | 0.6560 | $-0.0204$ | 33.6% | 41.3% | 24.6% | 0.81 |
| 1.0 | 2.59 | 3.6% | 0.6085 | $-0.0680$ | 36.1% | 38.8% | 24.2% | 0.93 |
| 1.5 | 2.84 | 0.0% | 0.5844 | $-0.0920$ | 34.1% | 40.1% | 24.7% | 0.85 |
| 2.0 | 2.87 | 0.0% | 0.5438 | $-0.1327$ | 38.8% | 35.3% | 25.4% | 1.10 |
| 5.0 | 2.94 | 0.0% | 0.5437 | $-0.1328$ | 35.1% | 38.8% | 25.7% | 0.90 |

### 4.2 Image-Prompt Sampling Drives Judge Preference

Table 2: Image-prompt sampling (with theme sampling off) on the standard benchmark ($N=830$ pairs per $\tau$; baseline similarity $0.6765$). Unrated pairs ($0.0$–$0.2\%$) stay in denominators. Bold marks the highest win/loss row.

| $\tau$ | Sim. | Diff. | Sampling | Base | Tie | W/L |
| --- | --- | --- | --- | --- | --- | --- |
| 0.5 | 0.6588 | $-0.0177$ | 40.1% | 33.0% | 26.7% | 1.22 |
| 1.0 | 0.6616 | $-0.0148$ | 42.8% | 32.3% | 24.9% | 1.32 |
| 1.5 | 0.6665 | $-0.0100$ | 33.1% | 38.8% | 28.1% | 0.85 |
| 2.0 | 0.6720 | $-0.0045$ | 35.2% | 36.6% | 28.2% | 0.96 |
| 5.0 | 0.6726 | $-0.0039$ | 34.1% | 38.9% | 26.7% | 0.88 |

Sampling image prompts alone behaves quite differently from sampling themes (Table 2). Whole-screen similarity barely moves from the baseline ($-0.0148$ at $\tau=1.0$), yet judge preference jumps sharply: at $\tau=1.0$, image sampling wins $42.8\%$ of comparisons against $32.3\%$ for the baseline, a $1.32$ win/loss ratio. Even modest imagery changes inside hero cards or banners carry heavy weight with the judge when the rest of the interface stays similar.

The temperature sweet spot is also inverted relative to themes. Image sampling beats the baseline at conservative temperatures ($\tau=0.5$ and $1.0$), but falls below $1.0$ at every higher setting ($\tau\geq 1.5$). Pushing imagery too far toward experimental prompts appears to produce less appealing results, which is why the theme and image branches need separate temperatures.

### 4.3 Best Temperatures Depend on Prompt Detail and Design Level

Open-ended prompts leave most styling choices to the agent, whereas the 85 complex prompts pin down layout, components, and tone. Under those tighter constraints, the best image-sampling temperature shifts upward from $\tau=1.0$ to $\tau=1.5$, reaching a win/loss ratio of about $1.19$. Paired with the gap between themes ($\tau=2.0$) and images ($\tau=1.0$) on standard prompts, no single temperature works best across branches or prompt styles.

Comparing screenshots with HTML DOM trees clarifies what theme sampling actually alters: screenshot similarity drops steeply while DOM similarity stays relatively high, indicating that repeated runs vary in palette, typography, and styling while reusing similar page structures. (Shared DOM structure does not confirm functional equivalence, which requires direct interactive testing.) Judge preferences also differ between desktop and mobile runs, but because the complex suite uses different prompts for each viewport, we cannot separate screen-size effects from prompt differences.

Table 3: Online A/B evaluation (10% control vs. 10% joint sampling at $\tau_{\text{Theme}}=1.5$, $\tau_{\text{Image}}=2.0$) over the full 54-day window and the stable periods before and after the generator upgrade. Initial 1% ramp and rollout days are excluded from the before/after columns. $\Delta\%$ is the relative change of sampling versus control with the platform’s 95% confidence interval; <sup>∗</sup> marks intervals excluding zero. Arrows mark favorable directions. Bold highlights key feedback, correction, latency, and error rows (not significance). Before/after columns omit raw sampling counts, which equal control scaled by $\Delta\%$.

| | Full study | | | Before upgrade | | After upgrade | |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Metric | Control | Sampling | $\Delta\%$ [95% CI] | Control | $\Delta\%$ [95% CI] | Control | $\Delta\%$ [95% CI] |
| Created tasks | 1,700,939 | 1,691,119 | $-0.6$ $[-2.7,+1.6]$ | 346,464 | $-0.3$ $[-3.8,+3.2]$ | 1,021,393 | $-1.0$ $[-3.2,+1.3]$ |
| Generated screens | 2,185,029 | 2,178,334 | $-0.3$ $[-2.7,+2.1]$ | 575,115 | $-0.4$ $[-3.3,+2.6]$ | 1,180,994 | $-0.1$ $[-3.0,+2.8]$ |
| LLM-labeled conversations | 44,018 | 43,398 | $-1.4$ $[-3.4,+0.6]$ | 9,719 | $-1.3$ $[-5.6,+2.9]$ | 26,628 | $-1.7$ $[-3.8,+0.3]$ |
| Daily active users (sum) | 247,399 | 244,249 | $-1.3^{\ast}$ $[-2.5,-0.1]$ | 55,399 | $-0.1$ $[-2.2,+2.0]$ | 142,082 | $-1.6^{\ast}$ $[-3.0,-0.2]$ |
| Thumbs-down / 1K screens $\downarrow$ | 0.197 | 0.168 | $-14.6$ $[-32.8,+3.5]$ | 0.270 | $-22.3$ $[-50.6,+6.0]$ | 0.171 | $-10.3$ $[-33.7,+13.1]$ |
| Thumbs-down count $\downarrow$ | 430 | 366 | $-14.9$ $[-33.5,+3.7]$ | 155 | $-22.6$ $[-51.0,+5.9]$ | 202 | $-10.4$ $[-34.1,+13.3]$ |
| Correction rate $\downarrow$ | 37.91% | 38.05% | $+0.4$ $[-2.0,+2.7]$ | 39.78% | $+0.4$ $[-2.4,+3.2]$ | 37.57% | $+0.9$ $[-2.3,+4.1]$ |
| Moderate-or-worse corrections $\downarrow$ | 29.00% | 28.57% | $-1.5$ $[-4.4,+1.4]$ | 31.35% | $-0.9$ $[-4.1,+2.4]$ | 28.43% | $-0.8$ $[-4.3,+2.8]$ |
| Single-session projects | 40.62% | 41.03% | $+1.0$ $[-3.6,+5.6]$ | 43.10% | $+1.6$ $[-2.8,+6.1]$ | 39.61% | $+0.4$ $[-4.9,+5.7]$ |
| Task completion rate $\uparrow$ | 97.39% | 97.21% | $-0.18$ $[-0.53,+0.16]$ | 98.01% | $-0.090^{\ast}$ $[-0.177,-0.002]$ | 97.77% | $-0.25$ $[-0.76,+0.27]$ |
| Task failure rate $\downarrow$ | 1.75% | 1.91% | $+9.2$ $[-10.5,+29.0]$ | 1.35% | $+2.8$ $[-3.0,+8.6]$ | 1.26% | $+17.9$ $[-25.0,+60.7]$ |
| Completed within 60 s $\uparrow$ | 51.61% | 51.10% | $-1.0$ $[-2.7,+0.7]$ | 47.41% | $-0.9$ $[-2.4,+0.5]$ | 53.20% | $-1.1$ $[-3.5,+1.2]$ |
| Completed within 100 s $\uparrow$ | 71.71% | 70.80% | $-1.3^{\ast}$ $[-2.2,-0.3]$ | 73.73% | $-2.2^{\ast}$ $[-2.9,-1.5]$ | 71.36% | $-1.1$ $[-2.4,+0.1]$ |
| Longer than 180 s $\downarrow$ | 8.90% | 9.17% | $+3.1$ $[-0.9,+7.0]$ | 6.10% | $+4.3$ $[-2.0,+10.6]$ | 10.06% | $+3.3$ $[-0.6,+7.1]$ |
| Server exception rate $\downarrow$ | 0.762% | 0.799% | $+4.9^{\ast}$ $[+0.1,+9.6]$ | 1.303% | $+4.1$ $[-1.8,+10.1]$ | 0.328% | $+15.6^{\ast}$ $[+5.4,+25.9]$ |
| Code export / screen $\uparrow$ | 1.41% | 1.34% | $-5.0$ $[-14.5,+4.5]$ | 0.99% | $-1.3$ $[-17.1,+14.4]$ | 1.61% | $-6.6$ $[-17.5,+4.2]$ |
| Design-tool export / screen $\uparrow$ | 4.44% | 4.29% | $-3.5$ $[-12.5,+5.6]$ | 3.15% | $-0.9$ $[-10.6,+8.8]$ | 5.11% | $-5.4$ $[-16.0,+5.1]$ |

### 4.4 Joint Sampling in Production

Over 54 days, the live A/B study logged 3.39 million tasks and 719,882 projects with balanced request traffic across arms (Table 3; confidence intervals are the platform’s unadjusted bucket estimates). A primary risk of bolder visual choices is that users might ask the agent to fix more screens. Across 87,416 LLM-labeled conversations, that did not materialize: correction rates stayed virtually flat at $37.91\%$ under control versus $38.05\%$ under joint sampling ($+0.36\%$, 95% CI $[-2.01\%,+2.73\%]$), and neither moderate-or-worse corrections nor single-session project rates moved appreciably.

Voluntary ratings point in a mildly positive direction, though with wide uncertainty. Joint sampling saw $14.6\%$ fewer thumbs-down ratings per 1,000 screens (95% CI $[-32.8\%,+3.5\%]$), trending lower in six of eight weekly cohorts and under both generator setups. Still, the confidence interval crosses zero, only 6,112 voluntary ratings were submitted overall, and neither code exports nor design-tool exports improved.

The clearest production effects are operational costs. Adding the planning pass reduced the share of tasks finishing within 100 s from $71.71\%$ to $70.80\%$ ($-1.3\%$) and lifted server exceptions from $0.762\%$ to $0.799\%$ ($+4.9\%$); both intervals exclude zero. While small in absolute terms, those regressions compound at million-task scale, and an analysis of the final 19 days shows larger exception spikes, lower task completion, and more runs exceeding 180 s. Summed daily active users were also $1.3\%$ lower overall and $1.6\%$ lower after the upgrade, though diagnosing whether this reflects churn rather than imbalance requires user-level assignment and retention logs. Sparse client-side browser error logs likewise leave frontend reliability unverified.

### 4.5 Stability Across a Generator Upgrade

Midway through the study, the platform replaced its multi-model default routing with a single newer fast model. Comparing sampling against its concurrent control during the stable windows before and after the rollout (Table 3) reveals how much larger the platform upgrade was than the sampling effect. Control-arm server exceptions dropped from $1.303\%$ to $0.328\%$, tasks finishing within 60 s rose from $47.41\%$ to $53.20\%$, and export rates climbed markedly. Because traffic and seasonality also shift over time, those before-versus-after jumps are not causal estimates of the upgrade, which underscores why a concurrent control is indispensable when evaluating inference interventions in production.

Within each period, user-facing patterns stayed consistent: correction rates remained flat, thumbs-down point estimates stayed negative (with CIs crossing zero), and export rates showed no gain. Operational regressions shifted in relative visibility, with the within-100 s latency drop clearest before the upgrade ($-2.2\%$) and the relative server-exception jump sharpest afterward ($+15.6\%$ off a much lower $0.328\%$ baseline), though confirming whether treatment effects truly changed requires a direct cross-period test. Because the proposal prompt and temperatures ($\tau_{\text{Theme}}=1.5$, $\tau_{\text{Image}}=2.0$) were never retuned for the newer model, how much recalibration would recover remains open (Section 6).

(a) Baseline Run 1 (#4a6b5d, light) Run 2 (#1f3a2b, light) 

Light sage-green palettes; Newsreader headings.

(b) Joint candidate sampling Run 2 (Premium, $\hat{p}=0.25$) Run 3 (Experimental, $\hat{p}=0.10$) 

Slate-eucalyptus and dark nocturnal themes; varied serifs.

Figure 2: Cropped upper views of desktop meditation-app generations (“Design the home screen for a meditation app”, 1280px viewport), showing two runs per condition. Full screenshots of all five runs per condition, design-token matrices, and a mobile case study appear in Appendix A.

## 5 Qualitative Case Study: Joint Theme and Image Sampling

The offline benchmarks isolate theme and image sampling one branch at a time. To inspect how they work together on rendered screens, we ran five baseline and five joint-sampling generations on two prompts: a desktop meditation home screen (Figure 2) and a mobile meal-planning dashboard (all ten screenshots and extracted tokens appear in Appendix A).

Without sampling, all five meditation runs converge on the same look: light sage-green palettes, Newsreader headings, and sunlit nature scenes. Joint sampling keeps that familiar style on some runs while introducing clear departures, including a muted slate-eucalyptus layout and two dark-mode screens with sharper corners and high-contrast serifs (Figure 2 b). The mobile meal-planning runs show the same pattern on a denser interface: baseline repeats the same green palette in 4 of 5 runs and reuses the exact same headline font and corner radius in all 5, whereas joint sampling produces five distinct palettes, three headline fonts, three corner-radius styles, and varied food photography (Tables 5– 6). These ten-run comparisons illustrate what joint sampling changes visually, though judging human preference or interactive correctness requires dedicated testing.

## 6 Limitations and Implications

### 6.1 What the Experiments Isolate (and Do Not)

Separating theme and image planning reveals two complementary levers: theme sampling drives broad visual variety, while image-prompt sampling lifts judge preference with minimal whole-screen change. Because an image choice can sway perceived appeal without shifting global screenshot embeddings, diversity and preference need separate metrics.

At the same time, our sweeps test the full proposal-plus-selection pipeline against unconditioned generation. Isolating each piece requires controlled ablations against unweighted candidate proposal, uniform selection, the original Verbalized Sampling protocol, and token-temperature sweeps on the downstream generator. Because archived offline exports do not confirm whether candidate sets were reused across temperatures or repeats, our offline tables characterize the tested configurations rather than isolating $\tau$ alone. Sampling also operates strictly within the proposed options, uses uncalibrated weights, and counts tier labels whose visual identity across runs is not independently verified. Confirming that generated screens faithfully follow both the chosen design and the user’s functional brief requires direct execution checks.

### 6.2 Limits of Offline Judges and Live Telemetry

Because the best temperatures shift across branches and prompt suites, these numbers should not be transferred blindly to other domains. LLM judges scale cheaply, but they carry well-documented position, length, and alignment biases (Zheng et al., 2023; Verga et al., 2024). Our archived offline aggregates also lack per-prompt records needed for prompt-clustered confidence intervals, and judge scores cannot substitute for blinded evaluations by human designers.

Live telemetry adds realism but leaves its own gaps. Over the full 54-day window, correction rates stayed flat (not reproducing an earlier 9-day interim uptick), thumbs-down estimates trended lower with a confidence interval crossing zero, exports showed no gain, and latency and server exceptions worsened. Meanwhile, the mid-study generator upgrade shifted baseline metrics far more than sampling did, proving why concurrent controls are essential. Because proposal prompts and temperatures stayed fixed throughout the upgrade, whether retuning would improve the quality-versus-latency tradeoff remains untested.

### 6.3 Reproducibility and Next Steps

The proprietary prompt sets, generated outputs, evaluator logs, renderer state, and user-level telemetry cannot be released. Although our online study spans two production generator setups within one UI agent, external replication across other model families, languages, domains, and accessibility-constrained briefs is needed to test generality. Future confirmatory studies should freeze the prompt list, candidate sets, model versions, random seeds, renderer, and exclusion rules in advance; compare unweighted, uniform, and token-temperature baselines; keep unrated and invalid runs in denominators; and compute prompt-clustered uncertainty. Following the Human Creativity Benchmark (Hopkins et al., 2026), evaluation should separate adherence and working execution from visual appeal while preserving disagreement among blinded professional designers, backed by browser task tests and automated accessibility audits.

### 6.4 Practical Implications

Treating visual exploration as an explicit pre-pass exposes a simple control knob without destabilizing code generation. In practice, exploration strength should adapt to the user’s brief and workflow stage (higher during early brainstorming, tighter once brand or layout constraints are fixed) and be recalibrated whenever the underlying generator upgrades. Production deployments should also pair candidate proposal and output validation with explicit guardrails for accessibility, privacy, brand rules, and task constraints.

## 7 Related Work

#### Post-training diversity and inference-time elicitation.

Preference tuning with RLHF and DPO improves instruction following (Ouyang et al., 2022; Rafailov et al., 2023), but often narrows output diversity and suppresses minority tastes (Xiao et al., 2025a; Lanchantin et al., 2025). At inference time, multi-response prompting asks models for several alternatives in one pass or across turns (Troshin et al., 2025), and Verbalized Sampling pairs candidates with typicality scores to surface less conventional answers (Zhang et al., 2026). Because verbalized scores can diverge from next-token probabilities and are not calibrated probabilities out of the box (Hu and Levy, 2023; Wang et al., 2024), we normalize them strictly as selection weights and ground each candidate in concrete UI decisions.

#### UI code generation and design-space exploration.

Early screenshot-to-code systems translated pixels directly into UI trees (Beltramelli, 2018; Wu et al., 2021). Modern benchmarks evaluate visual fidelity and cross-framework generation (Laurençon et al., 2024; Yun et al., 2024; Gui et al., 2025a; Si et al., 2025; Xiao et al., 2025c; Sun et al., 2025; Zhu et al., 2025), as well as multi-page navigation, interactivity, automated repair, and canvas editing (Xiao et al., 2025b; Wan et al., 2024; Yuan et al., 2025; Jeong et al., 2026). Recent generators improve fidelity through hierarchical planning, layout segmentation, component reuse, and iterative refinement (Wu et al., 2024b; Wan et al., 2025; Gui et al., 2025b; Zhou et al., 2025; Xiao et al., 2026b; Xiao et al., 2026a). A parallel line of interactive tools helps designers browse alternatives via layout constraints (Swearngin et al., 2020), visual blending or staged navigation (Zhang et al., 2024; Yuan et al., 2024; Lu et al., 2025; Zhong et al., 2021), and explicit program design choices (Zamfirescu-Pereira et al., 2025). Our pipeline complements these systems by adding lightweight, inference-time control over UI themes and image prompts before code generation begins.

#### Evaluating creative outputs and UI preferences.

Creative quality spans multiple dimensions that a single scalar score can obscure (Lee, 2022; Treffinger and Poggio, 1972). On the Human Creativity Benchmark, professional evaluators agree closely on adherence and technical execution while diverging on aesthetic appeal (Hopkins et al., 2026). Annotator-disagreement frameworks preserve those valid differences rather than collapsing them into one label (Dawid and Skene, 1979; Inel et al., 2014; Basile et al., 2021), while embedding-based metrics track visual diversity separately from quality (Ibarrola and Grace, 2024). Learned UI reward models and LLM judges enable large-scale pairwise scoring (Wu et al., 2024a), though LLM judges exhibit position, length, and self-preference biases that make human designer feedback an essential complement (Zheng et al., 2023; Shi et al., 2025; Verga et al., 2024).

## 8 Conclusion

Moving visual choices into a short planning step before code generation gives vibe design agents controllable aesthetic variety without perturbing downstream decoding. Across 168 benchmark prompts, theme sampling expands repeated generations from one repeated style to nearly three distinct options, while image-prompt sampling lifts LLM-judge preference (up to a $1.32$ win/loss ratio) despite leaving whole-screen similarity almost unchanged. In a 54-day production A/B test covering 3.39 million tasks across a generator upgrade, joint sampling held user correction rates steady and pointed toward fewer thumbs-down ratings (with wide uncertainty), while exposing concrete latency and server-error costs that future systems must budget for and retune across model updates.

## References

- Anthropic (2026) Anthropic. Introducing Claude Design by Anthropic Labs. https://www.anthropic.com/news/claude-design-anthropic-labs, 2026. 
- Banks (2026) R. Banks. Introducing “vibe design” with Stitch. https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-ai-ui-design/, 2026. 
- Basile et al. (2021) V. Basile, M. Fell, T. Fornaciari, D. Hovy, S. Paun, B. Plank, M. Poesio, and A. Uma. We need to consider disagreement in evaluation. In Proceedings of the 1st workshop on benchmarking: past, present and future, pages 15–21, 2021. 10.18653/v1/2021.bppf-1.3. URL https://aclanthology.org/2021.bppf-1.3/. 
- Beltramelli (2018) T. Beltramelli. pix2code: Generating code from a graphical user interface screenshot. In Proceedings of the ACM SIGCHI symposium on engineering interactive computing systems, pages 1–6, 2018. 
- Bolt (2026) Bolt. Your app, live in minutes. https://bolt.new/use-cases/ai-app-builder, 2026. Accessed August 26, 2026. 
- Dawid and Skene (1979) A. P. Dawid and A. M. Skene. Maximum likelihood estimation of observer error-rates using the em algorithm. Journal of the Royal Statistical Society: Series C (Applied Statistics), 28(1):20–28, 1979. 
- Gui et al. (2025a) Y. Gui, Z. Li, Y. Wan, Y. Shi, H. Zhang, B. Chen, Y. Su, D. Chen, S. Wu, X. Zhou, et al. Webcode2m: A real-world dataset for code generation from webpage designs. In Proceedings of the ACM on Web Conference 2025, pages 1834–1845, 2025a. 
- Gui et al. (2025b) Y. Gui, Y. Wan, Z. Li, Z. Zhang, D. Chen, H. Zhang, Y. Su, B. Chen, X. Zhou, W. Jiang, et al. Uicopilot: Automating ui synthesis via hierarchical code generation from webpage designs. In Proceedings of the ACM on Web Conference 2025, pages 1846–1855, 2025b. 
- Hopkins et al. (2026) A. Hopkins, A. Nulty, A. Minetti, A. Pakki, and A. Singh. The human creativity benchmark. arXiv preprint arXiv:2606.30561, 2026. 
- Hu and Levy (2023) J. Hu and R. Levy. Prompting is not a substitute for probability measurements in large language models. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages 5040–5060, 2023. 10.18653/v1/2023.emnlp-main.306. URL https://aclanthology.org/2023.emnlp-main.306/. 
- Ibarrola and Grace (2024) F. Ibarrola and K. Grace. Measuring diversity in co-creative image generation. arXiv preprint arXiv:2403.13826, 2024. URL https://arxiv.org/abs/2403.13826. 
- Inel et al. (2014) O. Inel, K. Khamkham, T. Cristea, A. Dumitrache, H. Rutjes, J. Ploeg, L. Romaszko, L. Aroyo, and R.-J. Sips. CrowdTruth: Machine-human computation framework for harnessing disagreement in gathering annotated data. In The Semantic Web – ISWC 2014, volume 8797 of Lecture Notes in Computer Science, pages 486–504. Springer, 2014. 
- Jeong et al. (2026) D. Jeong, S. Byun, K. Son, D. H. Kim, and J. Kim. CANVAS: A benchmark for vision-language models on tool-based user interface design. In Proceedings of the AAAI Conference on Artificial Intelligence, 2026. 10.1609/aaai.v40i26.39374. URL https://doi.org/10.1609/aaai.v40i26.39374. 
- Lanchantin et al. (2025) J. Lanchantin, A. Chen, S. Dhuliawala, P. Yu, J. Weston, S. Sukhbaatar, and I. Kulikov. Diverse preference optimization. arXiv preprint arXiv:2501.18101, 2025. 
- Laurençon et al. (2024) H. Laurençon, L. Tronchon, and V. Sanh. Unlocking the conversion of web screenshots into html code with the websight dataset. arXiv preprint arXiv:2403.09029, 2024. 
- Lee (2022) H.-K. Lee. Rethinking creativity: Creative industries, ai and everyday creativity. Media, Culture & Society, 44(3):601–612, 2022. 
- Lovable (2026) Lovable. Welcome to Lovable. https://docs.lovable.dev/introduction/welcome, 2026. Accessed August 26, 2026. 
- Lu et al. (2025) Y. Lu, A. Leung, A. Swearngin, J. Nichols, and T. Barik. Misty: Ui prototyping through interactive conceptual blending. In Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems, pages 1–17, 2025. 
- Ng et al. (2025) P. Ng, R. Chouhan, and T. Duncalf. Introducing Figma Make: A new way to test, edit, and prompt designs. https://www.figma.com/blog/introducing-figma-make/, 2025. 
- Ouyang et al. (2022) L. Ouyang, J. Wu, X. Jiang, D. Almeida, C. Wainwright, P. Mishkin, C. Zhang, S. Agarwal, K. Slama, A. Ray, et al. Training language models to follow instructions with human feedback. Advances in neural information processing systems, 35:27730–27744, 2022. 
- Peeperkorn et al. (2024) M. Peeperkorn, T. Kouwenhoven, D. Brown, and A. Jordanous. Is temperature the creativity parameter of large language models? arXiv preprint arXiv:2405.00492, 2024. URL https://arxiv.org/abs/2405.00492. 
- Rafailov et al. (2023) R. Rafailov, A. Sharma, E. Mitchell, C. D. Manning, S. Ermon, and C. Finn. Direct preference optimization: Your language model is secretly a reward model. Advances in neural information processing systems, 36:53728–53741, 2023. 
- Replit (2026) Replit. Build with Replit Agent. https://docs.replit.com/learn/build-with-agent, 2026. Accessed August 26, 2026. 
- Shi et al. (2025) L. Shi, C. Ma, W. Liang, X. Diao, W. Ma, and S. Vosoughi. Judging the judges: A systematic study of position bias in llm-as-a-judge. In Proceedings of the 14th International Joint Conference on Natural Language Processing and the 4th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics, pages 292–314, 2025. 10.18653/v1/2025.ijcnlp-long.18. URL https://aclanthology.org/2025.ijcnlp-long.18/. 
- Si et al. (2025) C. Si, Y. Zhang, R. Li, Z. Yang, R. Liu, and D. Yang. Design2code: Benchmarking multimodal code generation for automated front-end engineering. In Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages 3956–3974, 2025. 10.18653/v1/2025.naacl-long.199. URL https://aclanthology.org/2025.naacl-long.199/. 
- Sun et al. (2025) H. Sun, H. W. Wang, J. Gu, L. Li, and Y. Cheng. Fullfront: Benchmarking mllms across the full front-end engineering workflow. arXiv preprint arXiv:2505.17399, 2025. 
- Swearngin et al. (2020) A. Swearngin, C. Wang, A. Oleson, J. Fogarty, and A. J. Ko. Scout: Rapid exploration of interface layout alternatives through high-level design constraints. In Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems, 2020. 10.1145/3313831.3376593. URL https://doi.org/10.1145/3313831.3376593. 
- Treffinger and Poggio (1972) D. J. Treffinger and J. P. Poggio. Needed research on the measurement of creativity. The Journal of Creative Behavior, 6(4):263–267, 1972. 
- Troshin et al. (2025) S. Troshin, I. Saparina, A. Fokkens, and V. Niculae. Asking a language model for diverse responses. In Proceedings of the 2nd Workshop on Uncertainty-Aware NLP (UncertaiNLP 2025), pages 66–72, 2025. 10.18653/v1/2025.uncertainlp-main.8. URL https://aclanthology.org/2025.uncertainlp-main.8/. 
- Vercel (2026) Vercel. v0. https://vercel.com/docs/v0, 2026. Accessed August 26, 2026. 
- Verga et al. (2024) P. Verga, S. Hofstatter, S. Althammer, Y. Su, A. Piktus, A. Arkhangorodsky, M. Xu, N. White, and P. Lewis. Replacing judges with juries: Evaluating llm generations with a panel of diverse models. arXiv preprint arXiv:2404.18796, 2024. 
- Wan et al. (2024) Y. Wan, Y. Dong, J. Xiao, Y. Huo, W. Wang, and M. R. Lyu. Mrweb: An exploration of generating multi-page resource-aware web code from ui designs. arXiv preprint arXiv:2412.15310, 2024. 
- Wan et al. (2025) Y. Wan, C. Wang, Y. Dong, W. Wang, S. Li, Y. Huo, and M. Lyu. Divide-and-conquer: Generating ui code from screenshots. Proceedings of the ACM on Software Engineering, 2(FSE):2099–2122, 2025. 
- Wang et al. (2024) C. Wang, G. Szarvas, G. Balazs, P. Danchenko, and P. Ernst. Calibrating verbalized probabilities for large language models. arXiv preprint arXiv:2410.06707, 2024. 
- Wu et al. (2021) J. Wu, X. Zhang, J. Nichols, and J. P. Bigham. Screen parsing: Towards reverse engineering of ui models from screenshots. In The 34th Annual ACM Symposium on User Interface Software and Technology, pages 470–483, 2021. 
- Wu et al. (2024a) J. Wu, Y.-H. Peng, A. Li, A. Swearngin, J. P. Bigham, and J. Nichols. UIClip: A data-driven model for assessing user interface design. In Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology, 2024a. 10.1145/3654777.3676408. URL https://doi.org/10.1145/3654777.3676408. 
- Wu et al. (2024b) J. Wu, E. Schoop, A. Leung, T. Barik, J. P. Bigham, and J. Nichols. Uicoder: Finetuning large language models to generate user interface code through automated feedback. In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages 7511–7525, 2024b. 10.18653/v1/2024.naacl-long.417. URL https://aclanthology.org/2024.naacl-long.417/. 
- Xiao et al. (2025a) J. Xiao, Z. Li, X. Xie, E. Getzen, C. Fang, Q. Long, and W. J. Su. On the algorithmic bias of aligning large language models with rlhf: Preference collapse and matching regularization. Journal of the American Statistical Association, 120(552):2154–2164, 2025a. 
- Xiao et al. (2025b) J. Xiao, Y. Wan, Y. Huo, Z. Wang, X. Xu, W. Wang, Z. Xu, Y. Wang, and M. R. Lyu. Interaction2code: Benchmarking mllm-based interactive webpage code generation from interactive prototyping. In 2025 40th IEEE/ACM International Conference on Automated Software Engineering (ASE), pages 241–253. IEEE, 2025b. 
- Xiao et al. (2025c) J. Xiao, M. Wang, M. H. Lam, Y. Wan, J. Liu, Y. Huo, and M. R. Lyu. Designbench: A comprehensive benchmark for mllm-based front-end code generation. arXiv preprint arXiv:2506.06251, 2025c. 
- Xiao et al. (2026a) J. Xiao, J. Qin, S. Li, M. H. Lam, Y. Wan, J.-t. Huang, Y. Huo, and M. R. Lyu. Comuicoder: Component-based reusable ui code generation for complex websites via semantic segmentation and element-wise feedback. arXiv preprint arXiv:2602.19276, 2026a. 
- Xiao et al. (2026b) J. Xiao, Z. Zhang, Y. Wan, Y. Huo, Y. Liu, and M. R. Lyu. Efficientuicoder: A bidirectional token compression framework for efficient mllm-based ui code generation. Proceedings of the ACM on Software Engineering, 3(FSE):2396–2418, 2026b. 
- Yao et al. (2019) L. Yao, N. Peng, R. Weischedel, K. Knight, D. Zhao, and R. Yan. Plan-and-write: Towards better automatic storytelling. In Proceedings of the AAAI Conference on Artificial Intelligence, 2019. 10.1609/aaai.v33i01.33017378. URL https://doi.org/10.1609/aaai.v33i01.33017378. 
- Yuan et al. (2024) M. Yuan, J. Chen, and A. Quigley. Maxprototyper: A multi-agent generation system for interactive user interface prototyping. arXiv preprint arXiv:2405.07131, 2024. 
- Yuan et al. (2025) M. Yuan, J. Chen, Z. Xing, A. Quigley, Y. Luo, T. Luo, G. Mohammadi, Q. Lu, and L. Zhu. Designrepair: Dual-stream design guideline-aware frontend repair with large language models. In 2025 IEEE/ACM 47th International Conference on Software Engineering (ICSE), pages 2483–2494. IEEE, 2025. 
- Yun et al. (2024) S. Yun, H. Lin, R. Thushara, M. Q. Bhat, Y. Wang, Z. Jiang, M. Deng, J. Wang, T. Tao, J. Li, et al. Web2code: A large-scale webpage-to-code dataset and evaluation framework for multimodal llms. Advances in neural information processing systems, 37:112134–112157, 2024. 
- Zamfirescu-Pereira et al. (2025) J. D. Zamfirescu-Pereira, E. Jun, M. Terry, Q. Yang, and B. Hartmann. Beyond code generation: LLM-supported exploration of the program design space. In Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems, 2025. 10.1145/3706598.3714154. URL https://doi.org/10.1145/3706598.3714154. 
- Zhang et al. (2026) J. Zhang, S. Yu, D. Chong, A. Sicilia, M. Tomz, C. D. Manning, and W. Shi. Verbalized sampling: How to mitigate mode collapse and unlock LLM diversity. In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of Proceedings of Machine Learning Research, pages 160073–160152. PMLR, 2026. URL https://proceedings.mlr.press/v306/zhang26hy.html. 
- Zhang et al. (2024) Q. Zhang, L. B. Hendra, M. Chi, and Z. Ding. Frontend diffusion: Exploring intent-based user interfaces through abstract-to-detailed task transitions. arXiv preprint arXiv:2408.00778, 2024. 
- Zheng et al. (2023) L. Zheng, W.-L. Chiang, Y. Sheng, S. Zhuang, Z. Wu, Y. Zhuang, Z. Lin, Z. Li, D. Li, E. Xing, et al. Judging llm-as-a-judge with mt-bench and chatbot arena. Advances in neural information processing systems, 36:46595–46623, 2023. 
- Zhong et al. (2021) M. Zhong, G. Li, and Y. Li. Spacewalker: Rapid ui design exploration using lightweight markup enhancement and crowd genetic programming. In Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems, pages 1–11, 2021. 
- Zhou et al. (2025) T. Zhou, Y. Zhao, X. Hou, X. Sun, K. Chen, and H. Wang. Declarui: Bridging design and development with automated declarative ui code generation. Proceedings of the ACM on Software Engineering, 2(FSE):219–241, 2025. 
- Zhu et al. (2025) H. Zhu, Y. Zhang, B. Zhao, J. Ding, S. Liu, T. Liu, D. Wang, Y. Liu, and Z. Li. Frontendbench: A benchmark for evaluating llms on front-end development via automatic evaluation. arXiv preprint arXiv:2506.13832, 2025. 

## Appendix A Extended Qualitative Case Studies

This appendix shows all five baseline and five joint-sampling runs, extracted design tokens, and image prompts for both qualitative case studies from Section 5: the desktop meditation home screen (Section A.1) and the mobile meal-planning dashboard (Section A.2).

### A.1 Desktop Meditation App (5 vs. 5 Runs)

We ran five independent generations per condition on “Design the home screen for a meditation app” at a 1280px desktop viewport. Table 4 lists the extracted design tokens, corner-radius levels (1–3 and their CSS values), typicality weights, and concept rationales across all ten runs. Figures 4– 12 display all ten full screenshots, two per page, in run order; cropped previews of baseline Runs 1–2 and sampling Runs 2–3 appear in Figure 2.

Table 4: Extracted design tokens, corner-radius levels, typicality weights, and visual rationales across five baseline and five joint-sampling runs for the desktop meditation prompt. Every baseline run chooses light mode, sage-green palettes, and Newsreader headings, whereas joint sampling spans light and dark modes, four headline serifs, and all three corner-radius levels. Bold highlights varied typography and radii; the two dark-mode runs are shaded in bold.

| Arm | Run | Seed | Mode | Headline Font | Body Font | Radius | Tier ($\hat{p}$) | Concept / Visual Rationale |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Run 1 | #4a6b5d | light | Newsreader | Plus Jakarta Sans | 2 | Single option | Warm Ethereal Sanctuary (8 morning/forest/zen assets) |
| | Run 2 | #1f3a2b | light | Newsreader | Plus Jakarta Sans | 2 | Single option | Serene Sanctuary (5 stone/botanical/lake assets) |
| | Run 3 | #4d6b53 | light | Newsreader | Source Sans 3 | 2 | Single option | Aura Mind (1 practitioner portrait asset) |
| | Run 4 | #58705c | light | Newsreader | Plus Jakarta Sans | 3 | Single option | Serene Organic Sanctuary (12 session/avatar assets) |
| | Run 5 | #5b7563 | light | Newsreader | Manrope | 2 | Single option | Serene Grounding (daytime sage sanctuary) |
| Candidate sampling | Run 1 | #6C8A74 | light | Playfair Display | Plus Jakarta Sans | 3 | Safe (0.65) | Prana: Sage green with soft curves (level 3, base radius 1 rem). |
| | Run 2 | #50656E | light | EB Garamond | Manrope | 2 | Premium (0.25) | Stillness Meditation: Muted slate eucalyptus with a classical serif. |
| | Run 3 | #1E2528 | dark | Bodoni Moda | DM Sans | 1 | Experimental (0.10) | Nocturne Sanctuary: Dark slate with high-contrast serif headings and sharp geometry (level 1, base radius 0.125 rem). |
| | Run 4 | #766C8D | dark | EB Garamond | Manrope | 2 | Premium (0.25) | Sanctuary Twilight: Muted lavender and warm clay accents in a dark theme. |
| | Run 5 | #60725C | light | Newsreader | Plus Jakarta Sans | 2 | Safe (0.65) | Serene Sanctuary: Sage palette with serif headings and warm linen tones. |

Corner-radius levels map to CSS radii (base / large / extra-large): level 1 $\rightarrow$ 0.125 / 0.25 / 0.5 rem; level 2 $\rightarrow$ 0.25 / 0.5 / 0.75 rem; level 3 $\rightarrow$ 1 / 2 / 3 rem.

Generated imagery shifts alongside the theme tokens in Table 4. Baseline runs stick mostly to morning nature scenes and instructor portraits, whereas joint sampling pairs each theme with matching imagery:

- •

Run 1 (Prana, Safe $\hat{p}=0.65$): Soft curves (corner-radius level 3, large radius 2 rem), translucent panels, and six instructor portraits in warm morning light.
- •

Run 2 (Stillness Meditation, Premium $\hat{p}=0.25$): Slate-eucalyptus styling paired with five landscape and still-life images (Night forest, Minimal desk, Rippling water, and Sunset mountains).
- •

Run 3 (Nocturne Sanctuary, Experimental $\hat{p}=0.10$): Dark mineral-slate background (#1E2528), high-contrast Bodoni Moda headings, sharp corners (level 1, base radius 0.125 rem), and seven low-light images (Nightfall tranquil pine forest, Evening Delta Waves on Cedar, and Nightfall Restoration artwork).
- •

Run 4 (Sanctuary Twilight, Premium $\hat{p}=0.25$): Restrained evening layout with muted lavender (#766C8D) and warm clay accents.
- •

Run 5 (Serene Sanctuary, Safe $\hat{p}=0.65$): Five soundscape-themed images, including Kyoto Temple Rain, Norwegian Fjord Dawn, 432Hz Deep Theta Healing, and Luminous Pine Canopy.

 

Figure 3: Baseline desktop meditation-app generation: Run 1 (#4a6b5d, light). Full screenshot.

 

Figure 4: Baseline desktop meditation-app generation: Run 2 (#1f3a2b, light). Full screenshot.

 

Figure 5: Baseline desktop meditation-app generation: Run 3 (#4d6b53, light). Full screenshot.

 

Figure 6: Baseline desktop meditation-app generation: Run 4 (#58705c, light). Full screenshot.

 

Figure 7: Baseline desktop meditation-app generation: Run 5 (#5b7563, light). Full screenshot.

 

Figure 8: Joint candidate sampling desktop meditation-app generation: Run 1 (Safe, $0.65$, light). Full screenshot.

 

Figure 9: Joint candidate sampling desktop meditation-app generation: Run 2 (Prem., $0.25$, light). Full screenshot.

 

Figure 10: Joint candidate sampling desktop meditation-app generation: Run 3 (Exp., $0.10$, dark). Full screenshot.

 

Figure 11: Joint candidate sampling desktop meditation-app generation: Run 4 (Prem., $0.25$, dark). Full screenshot.

 

Figure 12: Joint candidate sampling desktop meditation-app generation: Run 5 (Safe, $0.65$, light). Full screenshot.

### A.2 Mobile Meal-Planning Dashboard (5 vs. 5 Runs)

To check a denser layout on a mobile viewport, we ran five baseline and five joint-sampling generations for a meal-planning dashboard. Table 5 compares design-token variety, Figures 14– 22 show all ten full screenshots in run order, and Table 6 contrasts baseline image prompts against the three-tier sampled candidates.

Table 5: Design-token variety across five runs of the mobile meal-planning dashboard (percentages cover this single prompt only). Bold highlights shifts in color palette, headline typography, and corner radius.

| Dimension | Baseline | Candidate sampling | Difference |
| --- | --- | --- | --- |
| Primary Colors | 2 (80% #2D6A4F) | 5 (100% unique) | Five distinct palettes |
| Headline Fonts | 1 (100% Plus Jakarta) | 3 unique | Adds Epilogue and Lexend |
| Body Fonts | 2 (80% Be Vietnam) | 3 unique | Adds Inter and Manrope pairings |
| Corner Radius | 1 (100% level 2) | 3 unique | Spans sharp to rounded styles |
| Lower-typicality picks | 0% | 60% | 3 of 5 runs picked a $\hat{p}\leq 0.40$ option |

Table 6: Qualitative comparison of generated image prompts for the mobile meal-planning-dashboard example. The selected direction is bold and marked with a dagger.

| Method | Dish / target | Tier & weight ($\hat{p}$) | Generated image prompt |
| --- | --- | --- | --- |
| Baseline | Grilled Salmon | Single prompt | “A beautifully plated grilled salmon fillet with crispy skin, resting on a bed of garlic-sautéed spinach and asparagus… atmospheric evening lighting, shallow depth of field, dark slate plate.” |
| | Avocado Toast | Single prompt | “A beautiful top-down shot of smashed avocado on rustic sourdough toast, topped with chili flakes, microgreens, and a poached egg breaking open. Bright morning sunlight, marble countertop.” |
| | Quinoa Salad | Single prompt | “Top-down view of a vibrant Mediterranean salad in a wide bowl, featuring sliced chicken, chickpeas, feta cheese crumbles, kalamata olives, cherry tomatoes… off-white background.” |
| Candidate sampling | Overnight Oats (Breakfast) | Safe ($\hat{p}=0.60$) | “Close-up photograph of a clear glass mason jar filled with overnight oats, topped with fresh blueberries, sliced bananas, chia seeds… soft morning light from the side.” |
| | | Premium ($\hat{p}=0.25$)<sup>†</sup> | “Elevated, editorial-style photograph of layered overnight oats on a light oak wood surface, distinctly visible layers through clear glass, dappled sunlight, shallow depth of field.” |
| | | Experimental ($\hat{p}=0.15$) | “Artistic, high-key photograph of a deconstructed overnight oats experience in a minimalist, handmade ceramic bowl, surrounded by artfully scattered ingredients on raw linen.” |
| | Lentil Stew (Dinner) | Safe ($\hat{p}=0.60$) | “Close-up photograph of a steaming, rustic ceramic bowl filled with hearty lentil and root vegetable stew on a worn wooden dining table, garnished with fresh parsley.” |
| | | Premium ($\hat{p}=0.25$) | “Elevated, moody culinary photograph of artisanal stoneware containing a rich, slow-cooked lentil and root vegetable ragout under soft directional side-lighting and olive oil drizzle.” |
| | | Experimental ($\hat{p}=0.15$) | “Top-down, hyper-realistic still life composition set in a minimalist, Scandinavian-inspired kitchen on light bleached wood with a dark glazed bowl of steaming stew.” |

<sup>†</sup> Direction sampled under $\tau=2.0$ external selection for this run.

Across both prompts, joint sampling varies palette, light/dark mode, typography, corner radius, and imagery together. These two five-run comparisons illustrate the visual shift concretely alongside the quantitative benchmarks in Section 4.

 

Figure 13: Baseline mobile meal-planning-dashboard generation: Run 1. Full screenshot.

 

Figure 14: Baseline mobile meal-planning-dashboard generation: Run 2. Full screenshot.

 

Figure 15: Baseline mobile meal-planning-dashboard generation: Run 3. Full screenshot.

 

Figure 16: Baseline mobile meal-planning-dashboard generation: Run 4. Full screenshot.

 

Figure 17: Baseline mobile meal-planning-dashboard generation: Run 5. Full screenshot.

 

Figure 18: Joint candidate sampling mobile meal-planning-dashboard generation: Run 1. Full screenshot.

 

Figure 19: Joint candidate sampling mobile meal-planning-dashboard generation: Run 2. Full screenshot.

 

Figure 20: Joint candidate sampling mobile meal-planning-dashboard generation: Run 3. Full screenshot.

 

Figure 21: Joint candidate sampling mobile meal-planning-dashboard generation: Run 4. Full screenshot.

 

Figure 22: Joint candidate sampling mobile meal-planning-dashboard generation: Run 5. Full screenshot.