Page image: https://arxiv.org/abs/2610.02022v3/fig1_oct_13_3.png

Old Ideas, Novel Problems:The Instability of LLM-Based Novelty Evaluation

 License: CC BY 4.0 

# Old Ideas, Novel Problems: The Instability of LLM-Based Novelty Evaluation

 Noy Sternlicht Affiliation: Hebrew University of Jerusalem Affiliation: Allen Institute for AI Simra Shahid Affiliation: Microsoft Peter Jansen Affiliation: Allen Institute for AI Affiliation: University of Arizona Daniel S. Weld Affiliation: Allen Institute for AI Affiliation: University of Washington\linkpill Code \linkpill Data Pao Siangliulue Affiliation: Allen Institute for AI Tom Hope Affiliation: Hebrew University of Jerusalem Affiliation: Allen Institute for AI 

###### Abstract

AI-based ideation systems are often evaluated on the novelty of their ideas, and that judgment is increasingly delegated to large language models. Such judges are typically built ad hoc and validated, if at all, on human-authored papers rather than on the generated ideas they are meant to score. So, how do novelty judges perform? Not well. We present a systematic controlled study of novelty evaluation design choices. We build an evaluation set automatically, mining OpenReview for passages where reviewers explicitly affirm or dispute a paper’s originality and keeping only submissions with unanimous agreement at the extremes of their research area; we pair these with ideas from a vanilla LLM generator. Across six judges, we find that seemingly small prompt design choices have large consequences; e.g., simply telling the judge that reviewers found one idea novel and the other not can change its verdict on more than half of the identical idea pairs it is shown, shifting pairwise accuracy by over $50$ points and occasionally pushing it below chance. The same change helps one judge and hurts another. Retrieval and larger reasoning budgets help little, and two purpose-built novelty evaluators are outperformed by our cheapest prompted baseline. These results raise questions about reported novelty gains of automated ideation systems, and call for robust novelty evaluation methods.

## 1 Introduction

Recent years have seen a proliferation of systems that generate research ideas and propose new directions. A central criterion for judging such systems is novelty: whether the ideas they produce contribute a meaningful conceptual advance. Many works therefore automate this assessment, using it both to evaluate the ideas a system outputs and as an internal component of the ideation pipeline, letting agents filter and refine a pool of candidate ideas Wang et al. (2024); Yamada et al. (2025).

Figure 1: We run a controlled study of novelty judges. Small prompt changes swing accuracy on both human-authored (Human-Only) and LLM-generated (Human+Generated) ideas, more so on generated ones and unevenly across judges. 

To date, there is no standard approach for novelty assessment, and papers suggesting a new ideation system typically ship their own ad hoc LLM judge Radensky et al. (2026); Gottweis et al. (2025). Such judges are built around the system at hand, and might assume certain priors (e.g., a particular idea format). Their robustness, and the design choices behind them (such as their instructions, or whether they are allowed to access prior work), are rarely tested or justified. Validation rests on small annotated sets Radensky et al. (2026), outdated data that predates LLMs’ knowledge cutoffs Shen et al. (2026), or human-authored papers Si et al. (2024), a different distribution from the generated ideas the judge is actually applied to Chen et al. (2026).

We present a systematic, extensive study of LLM-based novelty evaluation. Through controlled experiments, we vary the design choices practitioners make: which LLM is used as a judge and how the judge is prompted, whether evaluation is pointwise (is this idea novel?) or pairwise (which of these two is more novel?), its reasoning budget, whether it may retrieve related work, and the format of the judged ideas. We evaluate judges on human-authored ideas, and explore how their behavior changes when LLM-generated ideas are judged alongside them. We also benchmark off-the-shelf LLMs against specialized novelty judges Yamada et al. (2025); Shahid et al. (2025).

To this end, we build a benchmark using an automated pipeline that mines high-precision novelty labels from peer reviews (Figure 2). Unlike prior work relying on coarse proxies like paper acceptance Qiao et al. (2026) or outdated novelty scores that venues no longer publish Schopf and Färber (2026), we derive labels from the review itself. We isolate passages where reviewers explicitly affirm or dispute the originality of a contribution, retaining only submissions with unanimous consensus in the top or bottom decile of their venue. We complement these with LLM-generated ideas, sampled under settings very likely to yield lower novelty.

Using this benchmark, we find that novelty judges are strikingly brittle. Changes to the evaluation setup, such as telling the judge that reviewers found one of two ideas novel, change a judge’s verdict on more than half of the identical pairs it is shown and swing its accuracy by more than 50 points (Figure 1). Judges also behave differently on generated ideas than on human-authored ones, exposing a systematic gap in current evaluation practice: pairwise judges degrade once the comparison involves generated ideas, and grow markedly more brittle there. How brittle also depends on the judge, in ways that are hard to anticipate: in Figure 1, the steadier judge on human-authored ideas is the one that collapses on generated ones. The usual remedies, such as more reasoning or retrieval, help little and can even hurt. We further show that costlier, more complex dedicated novelty evaluators do not necessarily give better verdicts. Overall, LLM novelty judges are highly unstable, calling into question the robustness of a large body of prior work that uses LLM judges to evaluate the novelty of generated scientific ideas.

Our contributions are as follows:

- •

A controlled study of novelty judges, spanning six judge backbones, pointwise and pairwise judgments, and design choices like prompt design, retrieval, reasoning effort, and idea format, on human-written and LLM-generated ideas.
- •

An automated, reusable pipeline that mines explicit novelty signals from peer reviews, yielding two evaluation setups: Human-Only (strongest high-novelty vs. weakest low-novelty human papers) and Human+Generated (strongest high-novelty vs. ideas from a deliberately simple LLM generator). The pipeline can be rerun on new conference data, and we release all data and code.
- •

An empirical finding that the same judge flips its verdicts on the same instances across plausible configurations. The effect can be stronger on generated ideas, where judges are actually used, and common fixes (retrieval, more reasoning, costlier dedicated judges) offer limited help.

## 2 Related Work

Figure 2: Automatic data collection. We mine novelty labels from OpenReview, keeping only submissions whose reviewers agree on their originality, and complement them with weakly labeled lower-novelty ideas from a non-SOTA LLM. The result is a novelty evaluation dataset with two setups, Human-Only and Human+Generated. 

##### Novelty evaluation of research ideas.

Ideation systems span end-to-end agentic scientists Lu et al. (2026); Yamada et al. (2025), multi-agent pipelines that debate and refine hypotheses Gottweis et al. (2025); Su et al. (2025), and literature-grounded ideators that search over or recombine prior work Wang et al. (2024); Hu et al. (2024); Li et al. (2024); Baek et al. (2025); Radensky et al. (2026). Novelty is central to all of them, and its assessment is often delegated to LLM-based judges.

Large-scale evaluations of such novelty judges have so far used human-authored ideas. Examples are Moussa et al. (2026); Wu et al. (2026), who align judges with peer-review content, Schopf and Färber (2026); Qiao et al. (2026), who extract novelty labels from review scores, and Lin et al. (2024), who use a temporal proxy, treating the later of two arXiv papers published years apart as more novel. Liu and Zhai (2026) forgo labels altogether, testing whether a novelty metric’s score moves as expected when the pool of prior work is perturbed, e.g., by inserting the paper itself or removing the papers it cites. Work that does examine generated ideas rests on human annotation and is thus small and specific. Si et al. (2024) present a small dataset of mostly student-annotated ideas, focusing on a single generation system and $7$ LLM-related research topics. Shahid et al. (2025) evaluate a literature-grounded novelty checker on a small set of ideas produced by one system Radensky et al. (2026), Sinhahajari et al. (2026) validate LLM judgments of generated research questions against expert annotation, and Gupta and Pruthi (2025) have annotators trace generated research documents back to prior work, targeting plagiarism rather than novelty. To our knowledge, no prior work systematically studies automatic novelty evaluation of generated ideas.

##### Sensitivity of LLM judges.

LLM judges are sensitive to design choices such as presentation order Wang et al. (2023), pointwise versus pairwise formats Liusie et al. (2024); Tripathi et al. (2025), and authority cues Ye et al. (2025). LLMs more broadly are swayed by external context Xie et al. (2024). Such brittleness has seen little examination in novelty judgment, which we study here.

## 3 Automated Benchmark Construction

Our goal is to evaluate novelty judges on ideas spanning higher and lower levels of novelty, authored both by humans and by automated ideation systems. We collect ideas into two pools, such that ideas in one are expected to be more novel than those in the other (Figure 2). The described data collection pipeline scales to larger idea pools and can be rerun on future review cycles, keeping the benchmark evergreen. It is also not tied to ICLR: it applies to any venue that publishes free-text reviews, such as NeurIPS or ACL Rolling Review.

### 3.1 Labeled Ideas Collection

##### Validated novel ideas.

We extract novelty labels from ICLR 2026 submissions and their reviews. Unlike prior review-based datasets (§ 2), which rely on acceptance decisions Qiao et al. (2026), a coarse proxy that folds in other quality dimensions, or on novelty scores that venues no longer publish Schopf and Färber (2026), we derive labels from the review text. Reviewers state verdicts on originality in prose, scattered across the strengths and weaknesses sections. We therefore prompt claude-opus-4-6 to extract novelty signals: snippets where reviewers affirm or dispute the novelty of the contribution itself. We validate extraction on $50$ samples: an expert annotator agreed with the extracted polarity (positive/negative) $94$% of the time, and no disagreement would flip a reviewer’s polarity. Appendix A.1 lists additional details on mining novelty labels from human reviews.

We label a submission novel when most reviewers praise its originality and none dispute it. It must also score at the top of the venue: accepted, in the top decile of its ICLR primary area by average rating, and above a fixed floor on average contribution score. We use its abstract as the idea.

##### Validated lower-novelty ideas.

The complementary pool inverts every criterion. Its reviewers must dispute the contribution’s originality: a majority give negative novelty signals, and no reviewer gives a positive one. Its submission must sit at the bottom of the venue: rejected, with an average rating in the bottom decile of its ICLR primary area and an average contribution score below a fixed ceiling.

##### Weakly labeled lower-novelty ideas.

As discussed in § 2, novelty judges have been evaluated at scale only on human-authored papers, while work on generated ideas, the target distribution when evaluating ideation systems, relies on small expert-annotated sets. Such annotations are slow and expensive to collect, and, once released, liable to leak into the training data of the very models later used as novelty judges. We therefore build the generated pool under an explicit weak-labeling assumption: every idea in the generated pool is less novel than every validated novel idea. We design the pool to keep this assumption conservative. Its human side is the validated novel pool described above: top-decile accepted ICLR papers whose reviewers, having read the full paper, unanimously affirmed the novelty of the contribution. Its generated side comes from claude-sonnet-4-5, a deliberately non-frontier model released over a year ago, which is given only the ICLR primary area of its human counterpart and asked to “generate a novel idea” in a single pass, with no literature access, tools, scaffold, or feedback. For the pairwise format, we consider each generated idea less novel than the top-decile human idea it is paired with, and for the pointwise format we treat generated ideas simply as not scientifically novel. We argue this is highly plausible given the state of technology in 2025 (see Appendix on newer generators).

As a check that the assumption is not obviously violated, a computer science professor with broad expertise across AI areas annotated $30$ Human+Generated pairs blind to source and with idea order shuffled, following the same instructions as our judge prompts. For each pair, the expert (1) chose the more novel idea and (2) decided whether the idea they ranked lower is novel, giving written justifications and citing prior work where relevant. We concentrated the sample where the assumption is most likely to fail. It included $25$ pairs our strongest pairwise judge (claude-opus-4-6) got wrong, and five controls it got right. The expert sided with the human idea in all $30$ pairs, with no ties, and judged none of the $30$ generated ideas novel, over roughly five hours of annotation. We present this as a sanity check on the hardest cases rather than a validation of every label (see Appendix for details and examples).

Finally, this labeling assumption has no bearing on our evaluation of instability: two configurations that return different verdicts on the same pair cannot both be right, whatever its label.

### 3.2 Benchmark Construction

##### Pointwise vs. pairwise evaluation.

We consider the two common formats of novelty evaluation: (1) Pointwise Shahid et al. (2025); Yamada et al. (2025), where the judge is given a single idea and decides whether it is novel enough to clear the bar of a top AI venue (binary classification), and (2) Pairwise Qiao et al. (2026), where the judge is given two ideas and decides which of the two is more novel (ranking). The pointwise verdict is thus a thresholded judgment: an idea can be original in some respect and still be not-novel in this sense, as with a straightforward composition of known methods. Our judge prompt sets this bar by casting the judge as a senior reviewer at a venue such as ICLR and instructing it not to credit trivial innovation (Appendix ). Beyond their prevalence, pointwise and pairwise evaluations are the atomic components underlying more complex protocols, such as majority voting and tournament-style ranking Si et al. (2024); Gottweis et al. (2025).

##### Data setups.

We assemble the collected ideas into two setups, each a pair of pools: $\boldsymbol{D_{+}}$ (novel ideas) and $\boldsymbol{D_{-}}$ (lower-novelty ideas), populated so that an idea drawn from $D_{+}$ can be assumed more novel than one drawn from $D_{-}$. In Human-Only, $D_{+}$ holds the validated novel ideas and $D_{-}$ the validated lower-novelty ideas, so both sides are human-authored. In Human+Generated, $D_{+}$ is unchanged and $D_{-}$ holds the weakly labeled generated ideas. The two setups thus share $D_{+}$ and differ only in the source of $D_{-}$. Accordingly, $D_{-}$ does not denote a fixed set of ideas, but whichever pool fills the lower-novelty side of the setup at hand. Each data setup supports both pointwise and pairwise judgment. In pointwise, every idea is one instance, labeled by its pool: $D_{+}$ ideas are novel and $D_{-}$ ideas not-novel, i.e., below the novelty bar of a top venue. In pairwise, each idea in $D_{+}$ is matched with one from $D_{-}$ in the same ICLR primary area (e.g., generative models), so the two sides are topically comparable. In Human-Only, where $D_{-}$ is the smaller pool, an idea may be matched more than once (Table , Appendix ).

Figure 3: Study overview. We cross two judgment formats with six judge backbones and six evaluation dimensions. We run one configuration at a time and report the results on both data setups, Human-Only and Human+Generated.

##### Idea format.

An idea in our benchmark is a single abstract, human-authored or generated. A submission’s own abstract advertises experimental outcomes that an LLM ideator, with no execution, cannot produce without hallucinating results. We therefore apply opus-4-6 to every human abstract to remove evaluation artifacts (e.g., numerical results, claims of superiority to specific baselines; see Prompt , Appendix A.1). Generated ideas are emitted in this format directly.

## 4 Experimental Setup

We perform a systematic study of novelty judges, spanning both judgment formats, a range of judge backbones, and several evaluation dimensions, on both data setups (Figure 3). Each run modifies a single design choice relative to a reference configuration, holding the rest of the evaluation process fixed. In the reference configuration, the judge receives a single idea (pointwise) or a pair of ideas (pairwise) and returns a novelty verdict with its reasoning, using high reasoning effort (where exposed) and no literature search. To stabilize predictions, we aggregate multiple calls. Pointwise judges take the majority vote of three calls. Pairwise judges are called three times per presentation order ($A$ vs. $B$ and $B$ vs. $A$) to mitigate position bias (Wang et al., 2023), and the idea selected in more of the six calls wins. An even split is recorded as a tie, i.e., the judge cannot distinguish the two ideas. In Human+Generated, the reference $D_{-}$ is generated by claude-sonnet-4-5 (§ 3.1); since this generator fixes the lower-novelty side of the benchmark, we also treat it as a study parameter. Appendix summarizes the reference and its controlled changes (Table ), and Appendix gives the judge prompts and implementation details.

(a) Pointwise judging, macro-F1.

(b) Pairwise judging, strict-accuracy (ties count as failures).

Figure 4: Judges are highly unstable under configuration changes, and models vary widely. Cells show the change from the reference (§ 4), with absolute values in parentheses (blank: unsupported).

### 4.1 Explored Evaluation Dimensions

##### Judge prompt.

The instructions given to the judge. We explore six prompts: the reference, which casts the judge as a reviewer and gives explicit novelty criteria with guardrails against trivial contributions (Prompt ), and five alternatives (P1–P5, Table , Appendix ). P1 and P2 weaken the novelty definition given in the reference prompt: P1 drops the warning against trivial or incremental contributions, and P2 removes the definition of novelty altogether. P3–P5 (a family of pairwise prompts inspired by Si et al. (2024)) ask the judge to choose between two ideas: P3 tells the judge that reviewers at a top AI conference found one idea novel and the other not, P4 omits this reviewer framing and asks which idea is novel, and P5 retains the reviewer framing but asks which idea was judged more novel. The prompts are not equivalent, but each is a formulation a practitioner could reasonably choose for the same evaluation goal.

##### Retrieval.

Whether the judge sees related work alongside the idea. In the retrieval condition the judge additionally receives $5$ abstracts of related work, found by queries probing the novelty of the idea’s main contributions and restricted to papers published before the submission deadline (Appendix ). We also adjust the prompt, asking the judge to assess novelty against the retrieved work.

##### Reasoning effort.

The inference-time reasoning budget given to the judge. Assessing novelty requires comparing an idea against the judge’s knowledge and deciding whether the overlap with prior work is substantial, which we expect to be reasoning-intensive. We test that expectation by lowering reasoning_effort from high to low for the backbones that expose the parameter.

##### Idea format.

The surface form in which ideas are presented to the judge. Prior work presents ideas in different formats, from free-form abstracts Wang et al. (2024) to structured research plans Shahid et al. (2025); Si et al. (2024), typically without justifying the choice. We therefore test the effect of converting every idea into a two-field purpose / mechanism plan, which holds the content of the idea fixed and changes only its presentation.

##### Verdict aggregation.

The number of judge calls we pool into one decision. Aggregation is a simple but costly way to stabilize verdicts Wang et al. (2023). We test whether dividing the aggregated calls by $3$ (calling pointwise judges once, pairwise judges once per presentation order) degrades them.

##### Judge backbone.

We run our controlled study with a range of judge backbone models (gpt-5.{1,2,4}, claude-sonnet-4-5, claude-opus-4-{5,6}), all with training cutoffs predating the ICLR 2026 submission deadline so that the evaluated ideas fall outside their training data. The novelty labels are further still out of reach: they are derived from reviews that were only released on OpenReview on 2025-11-12, roughly two months after the deadline. Thus, even if an idea reached a judge’s training data through an earlier preprint, the reviewers’ verdict on its novelty could not have.

### 4.2 Evaluation Metrics

For pointwise evaluation we report F1 per class (novel / not-novel) and a macro average. For pairwise, we report two accuracy variants that differ in tie handling: (1) soft-accuracy: ties count as $0.5$; (2) strict-accuracy: ties receive no credit. We mark with * changes that differ significantly from the reference configuration ($p<0.05$, two-sided non-parametric paired bootstrap; Appendix ).

## 5 Results

Figure 4 reports the controlled-study results. The first thing to note is that judges generally underperform, and rarely approach perfect results on this task. This happens even in the Human-Only setup, where $D_{+}$ and $D_{-}$ are drawn from opposite ends of the ICLR rating distribution and should be maximally separable. Performance is also highly unstable under configuration changes. Removing the guardrails from the novelty criteria, or dropping the criteria entirely (P1–P2), generally degrades pairwise judges while helping some pointwise ones. On pairwise Human+Generated, replacing the reference prompt with one that asks which idea human reviewers judged novel (P3) improves every judge (by over 20 points in some cases). Yet deleting the sentence about reviewers (P4) makes gpt-5.4 collapse below $50\%$. Because both prompts judge the same pairs, the $52.6$-point gap means they disagree on at least $52.6$% of pairs (55.8% in practice), so this instability is independent of our labels.

To rule out the possibility that judges are reacting to stylistic differences between human-written and LLM-generated ideas rather than to their novelty, we rewrite all ideas into a shared plan format and rerun a subset of the changes that produced the largest shifts. The direction of the shifts is unchanged, and instability even grows: some changes flip the verdicts on more than two thirds of the examples, and P4 now costs gpt-5.4 $24$ points even on Human-Only (Figure , Appendix ).

These shifts also do not move models together. The same change can be neutral or beneficial for one judge but destructive for another. This is clearest in pointwise judging (e.g., P1–P2), but also holds pairwise: retrieval is a large gain for claude-opus-4-5 on Human+Generated while neutral for others. A configuration validated on one judge thus carries no guarantee for another.

Design choices that prior work commonly reaches for, like increased reasoning Saha et al. (2025) or retrieval Shahid et al. (2025); Lin et al. (2024), have a limited and unexpected effect. Lowering the reasoning effort from "high" to "low" costs at most $7$ points, and is usually neutral. Surprisingly, some models even benefit from a smaller reasoning budget. Retrieval is similarly underwhelming: it yields a statistically significant gain of at most $16$ points (less than replacing the reference prompt with P3), only for some models, and never brings the absolute numbers near $100$. This remains true when $D_{-}$ is generated by other backbones, where retrieval even significantly degrades performance in some cases (Figure ).

The effect of the same prompt change also depends on the judge and the data. Switching from P3 to P4 already shifts strict-accuracy on Human-Only by $21$ points for claude-opus-4-6, but only about $7$ for gpt-5.4. On Human+Generated, the shift grows for both judges, and gpt-5.4 becomes the more sensitive one ($52.6$ points). Which judge looks robust thus depends on the data, and validating on human-authored ideas can understate how much a prompt matters on generated ones.

Interestingly, removing instructions against trivial or additive novelty from the prompt (P1) harms every judge once AI-generated ideas are involved, while being mostly neutral on human-authored pairs. This might indicate that LLM-generated ideas lean more towards this style of ideation.

Across ideation models generating $D_{-}$, judges generally degrade once the lower-novelty ideas are LLM-generated rather than human-authored, with performance below chance for some backbones (Figure , Appendix ). Older generators are no easier to judge: ideas from gpt-5 hurt judges about as much as those from gpt-5.4.

Another concern is the judges’ tie rate: how often a pairwise judge gives an uncertain verdict (§ 4). Depending on the configuration, even strong judges like claude-opus-4-6 can tie on $35\%$ of pairs, and weaker ones like claude-sonnet-4-5 on more than half. Ignoring ties or counting them as half-correct can substantially change how evaluation systems are ranked (soft-accuracy results in Figure , Appendix ). Judges tie more often on Human+Generated than on Human-Only, roughly twice as often for claude-opus-4-5 and claude-sonnet-4-5, indicating higher uncertainty there. Turning off verdict aggregation adds further uncertain predictions, more than doubling tie rates in certain cases (Table , Appendix ). Together with the tendency to tie more on generated data, this explains the drop it causes on Human+Generated.

We also observe that, in line with prior work Raina et al. (2024); Liusie et al. (2024), pairwise judging is more stable than pointwise judging, but only on Human-Only. On the same data, pointwise judges are as unstable as on Human+Generated.

##### Comparing ideation systems.

A common use of a novelty judge is to compare two ideation systems, a setting with no gold label. To test it, we pit the ideas of a stronger backbone against those of a weaker one from the same family (Appendix ), and count the number of verdicts changed. Changing the prompt alone flips a quarter to a third of the verdicts on average, and moves the share of pairs awarded to the stronger system by up to $29$ points.

### 5.1 Retrieval’s Limitations

##### Preliminary qualitative analysis.

Surprisingly, retrieval yields limited gains, if any (Figure 4). To understand why, we inspect $10$ cases where retrieval flips a correct pointwise verdict to a wrong one, keeping only flips where all three aggregated calls agree on each side, ruling out noise (Appendix ). We find that retrieved papers can lead the judge to dismiss contributions it had considered novel, even when nothing contradicts their novelty. In one case, the judge without retrieval deemed an idea combining two concepts novel, agreeing with the reviewers. Given papers presenting each concept separately, it dismissed the same idea as “a direct combination of existing ingredients…”. Retrieval can also mislead the other way, overriding the judge’s knowledge. Without retrieval, the judge correctly described an idea from $D_{-}$ as “a broad composition of known components”, but with retrieval it concluded the idea “…does appear novel in its overall problem formulation and synthesis relative to the provided related work…”. This matters, as many pipelines ask novelty judges to assess ideas against retrieved work Shahid et al. (2025); Moussa et al. (2026).

##### Stronger retrieval.

A possible explanation is that our retrieval pipeline is too weak, and a stronger retriever would let judges ground their verdicts in the right prior work. We test this by exploring a much stronger retrieval-augmented judge. We instantiate a strong agentic RAG judge on top of gpt-5.6-sol, a newer and stronger backbone than any judge so far, run at reasoning_effort=xhigh and equipped with a web-search tool. Unlike the standard pipeline, which hands judges five pre-retrieved abstracts, this judge searches the literature iteratively, with no cap on searches or inspected results. As in our standard pipeline, search is restricted to papers published before the submission deadline (Appendix ).

Figure 5: Cost vs. pointwise macro-F1 for opus-4-6, comparing prompted-judge configurations against the dedicated judges. The Pareto front (line) contains only prompted judges: the cheapest prompted configuration outscores dedicated judges at up to $32\times$ lower cost. 

We compare it on Human+Generated to judges using the standard pipeline, all called once per idea for parity (Figure in the appendix). The agentic judge reaches $0.78$ macro-F1, $11$ points behind claude-opus-4-6 and within noise of claude-opus-4-5 and gpt-5.4, at $10\times$ the cost. The modest retrieval gains in Figure 4 are thus not an artifact of our pipeline.

### 5.2 Dedicated Novelty Judges

Our study focuses on prompted novelty judges, off-the-shelf LLMs instructed to return a novelty verdict, since this is how most ideation systems assess novelty Li et al. (2024); Hu et al. (2024); Shen et al. (2026). Prior work also proposes dedicated novelty judges, which spend far more compute per decision. We test whether this pays off for two of them: Idea Novelty Checker Shahid et al. (2025), a literature-grounded pipeline that retrieves, filters, and re-ranks candidate papers before judging the idea against them, and AI-Scientist Yamada et al. (2025), a ReAct-style agent that iteratively searches Semantic Scholar until it reaches a verdict. We run each with claude-opus-4-6 and gpt-5.4 under its original settings (one call per decision, without verdict aggregation). Since both are pointwise, we compare them to prompted judges in the pointwise format only, measuring cost in USD over the full evaluation set (details in Appendix , per-evaluator results in Appendix ).

Figure 5 plots the cost-quality tradeoff for claude-opus-4-6 (see Figure for gpt-5.4). The extra machinery does not pay off: in every setup and backbone, our cheapest prompted configuration outscores both dedicated judges by $8$ to $29$ macro-F1 points, while costing up to $32\times$ less.

## Conclusions

We ran a controlled study of LLM novelty judges, using an automatic pipeline that mines novelty labels from peer-review text and pairs human-authored with LLM-generated ideas. Judges are brittle: plausible prompt edits swing pairwise accuracy by over $50$ points, and the same edit that helps one backbone sinks another below chance. Even on human-authored ideas, where judges are usually validated, a single edit moves a strong judge by over $20$ points, and which judge looks most robust can flip once generated ideas are involved. The usual remedies (retrieval, more reasoning, costlier dedicated judges) help little. Pairwise judges are least stable in the setting they are built for: large shifts are far more common on Human+Generated than on Human-Only, and judges grow less certain on generated data. Validating a judge on human-authored papers, or against a single ideation system, says little about how it will behave on the generated ideas it is asked to score. Until evaluation protocols account for these sensitivities, automated novelty assessments should be interpreted with caution.

## Limitations

##### Weak labels for generated ideas.

The lower-novelty side of Human+Generated carries no observed novelty label. Its labels rest instead on a weak-labeling assumption: a top-decile ICLR submission whose reviewers agree is original is more novel than an idea produced in a single scaffold-free, tool-free pass of a deliberately non-frontier model. We argue for this ordering in § 3.1, but cannot verify it for the entire dataset, and a generated idea that occasionally clears the bar would add label noise. Such noise could blur which configuration is more accurate, but not our instability findings. If two configurations score differently on the same examples, they disagree on some of them, and at most one can be right on each, whatever the true label. To check that the assumption is not obviously violated, we ran a blind expert study. Because our pairs span many ICLR areas, judging them requires broad expertise in AI, so we recruited a single computer science professor with that breadth. They annotated 30 pairs in roughly five hours, most of them pairs our strongest judge got wrong, and agreed with our labels on every one (Appendix ). This makes a systematic violation of the assumption improbable. The assumption is strongest for the non-frontier generator used in most of our experiments (claude-sonnet-4-5). Stronger generators are more likely to produce ideas that clear the bar, so results that regenerate the lower-novelty pool with them warrant more caution.

##### Partial coverage of the design space.

Our controlled study varies one design dimension at a time relative to a fixed reference configuration. We do probe interactions between design choices, but only in a few places: the retrieval experiment across ideation backbones, for instance, uses a single judge per model family (Appendix , Figure ). The full cross-product of judges, ideation backbones, and design choices grows quickly, so we intentionally picked only a few cross-interaction experiments in order to keep costs manageable. For reference, the experiments described here cost roughly $15,000 in API spend at $2026$ list prices, including preliminary and discarded runs.

##### Other evaluation criteria.

We focus on novelty because it is a widely used and thoroughly studied evaluation criterion. However, novelty is only one of several important criteria for evaluating ideas. Others include estimated impact Li and Jacobson (2026) and surprisal Agarwal et al. (2026). We believe many of these attributes are intertwined, and future work should study them as well.

## Ethical Considerations

Our benchmark is built from ICLR $2026$ submissions and reviews obtained through the public OpenReview API, and used in accordance with its terms. Both annotators in our validation studies (§ A.1.1, §) are volunteers. Part of our data consists of LLM-generated ideas, which we release clearly marked as synthetic and unvalidated. Given that our findings show current novelty judges to be brittle, we caution against deploying them in consequential settings, and in particular as a substitute for human peer review. To support transparency and reproducibility, we release our data, prompts, and code under an open license. We used LLM-based tools for parts of our data collection pipeline (§ A.1) and for minor writing and coding assistance.

## References

- Agarwal et al. (2026) D. Agarwal, B. P. Majumder, R. Adamson, M. Chakravorty, S. R. Gavireddy, A. Parashar, H. Surana, B. D. Mishra, A. McCallum, A. Sabharwal, and P. Clark AutoDiscovery: open-ended scientific discovery via bayesian surprise. External Links: 2507.00310, Link Cited by: Other evaluation criteria.. 
- Baek et al. (2025) J. Baek, S. K. Jauhar, S. Cucerzan, and S. J. Hwang ResearchAgent: iterative research idea generation over scientific literature with large language models. External Links: 2404.07738, Link Cited by: §2. 
- Chen et al. (2026) Z. Chen, Y. Zhao, and A. Cohan Measuring the gap between human and llm research ideas. External Links: 2607.01233, Link Cited by: §1. 
- Gottweis et al. (2025) J. Gottweis, W. Weng, A. Daryin, T. Tu, A. Palepu, P. Sirkovic, A. Myaskovsky, F. Weissenberger, K. Rong, R. Tanno, K. Saab, D. G. Popovici, J. Blum, F. Zhang, K. Chou, A. Hassidim, B. Gokturk, A. Vahdat, P. Kohli, Y. Matias, A. Carroll, K. Kulkarni, N. Tomašev, Y. Guan, V. Dhillon, E. D. Vaishnav, B. Lee, T. R. D. Costa, J. R. Penad’es, G. Peltz, Y. Xu, A. Pawlosky, A. Karthikesalingam, and V. Natarajan Towards an ai co-scientist. ArXiv abs/2502.18864. External Links: Link Cited by: §1, §2, §3.2. 
- Gupta and Pruthi (2025) T. Gupta and D. Pruthi All that glitters is not novel: plagiarism in ai generated research. External Links: 2502.16487, Link Cited by: §2. 
- Hu et al. (2024) X. Hu, H. Fu, J. Wang, Y. Wang, Z. Li, R. Xu, Y. Lu, Y. Jin, L. Pan, and Z. Lan Nova: an iterative planning and search approach to enhance novelty and diversity of llm generated ideas. arXiv preprint arXiv:2410.14255. Cited by: §2, §5.2. 
- Li and Jacobson (2026) A. Li and J. Jacobson MIRAI: prediction and generation of high-impact academic research. arXiv preprint arXiv:2606.05443. Cited by: Other evaluation criteria.. 
- Li et al. (2024) L. Li, W. Xu, J. Guo, R. Zhao, X. Li, Y. Yuan, B. Zhang, Y. Jiang, Y. Xin, R. Dang, D. Zhao, Y. Rong, T. Feng, and L. Bing Chain of ideas: revolutionizing research via novel idea development with llm agents. External Links: 2410.13185, Link Cited by: §2, §5.2. 
- Lin et al. (2024) E. Lin, Z. Peng, and Y. Fang Evaluating and enhancing large language models for novelty assessment in scholarly publications. ArXiv abs/2409.16605. Cited by: §2, §5. 
- Liu and Zhai (2026) M. Liu and C. Zhai An axiomatic benchmark for evaluation of scientific novelty metrics. External Links: 2604.15145, Link Cited by: §2. 
- Liusie et al. (2024) A. Liusie, P. Manakul, and M. Gales LLM comparative assessment: zero-shot nlg evaluation through pairwise comparisons using large language models. In Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 139–151. Cited by: §2, §5. 
- Lu et al. (2026) C. Lu, C. Lu, R. T. Lange, Y. Yamada, S. Hu, J. Foerster, D. Ha, and J. Clune Towards end-to-end automation of ai research. Nature 651, pp. 914 – 919. External Links: Link Cited by: §2. 
- Moussa et al. (2026) H. N. Moussa, P. Q. D. Silva, D. Adu-Ampratwum, A. East, Z. Lu, N. Puccetti, M. Xue, H. Sun, B. P. Majumder, and S. Kumar ScholarEval: research idea evaluation grounded in literature. External Links: 2510.16234, Link Cited by: §2, §5.1. 
- Qiao et al. (2026) S. Qiao, Y. Wei, X. Wang, B. Wu, B. Xue, N. Zhang, H. A. Rahmani, Y. Wang, Q. Zhang, K. Ding, J. Z. Pan, H. Chen, and E. Yilmaz InnoEval: on research idea evaluation as a knowledge-grounded, multi-perspective reasoning problem. External Links: 2602.14367, Link Cited by: §1, §2, §3.1, §3.2. 
- Radensky et al. (2026) M. Radensky, S. Shahid, R. Fok, P. Siangliulue, T. Hope, and D. S. Weld Human-llm compound system for scientific ideation through facet recombination and novelty evaluation. External Links: 2409.14634, Link Cited by: §1, §2, §2. 
- Raina et al. (2024) V. Raina, A. Liusie, and M. Gales Is llm-as-a-judge robust? investigating universal adversarial attacks on zero-shot llm assessment. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pp. 7499–7517. Cited by: §5. 
- Saha et al. (2025) S. Saha, X. Li, M. Ghazvininejad, J. Weston, and T. Wang Learning to plan & reason for evaluation with thinking-llm-as-a-judge. ArXiv abs/2501.18099. External Links: Link Cited by: §5. 
- Schopf and Färber (2026) T. Schopf and M. Färber Is this idea novel? an automated benchmark for judgment of research ideas. External Links: 2603.10303, Link Cited by: §1, §2, §3.1. 
- Shahid et al. (2025) S. Shahid, M. Radensky, R. Fok, P. Siangliulue, D. S. Weld, and T. Hope Literature-grounded novelty assessment of scientific ideas. ArXiv abs/2506.22026. External Links: Link Cited by: §1, §2, §3.2, §4.1, §5.1, §5.2, §5. 
- Shen et al. (2026) A. Shen, S. Druckmann, and J. Zou Unlocking llm creativity in science through analogical reasoning. External Links: 2605.11258, Link Cited by: §1, §5.2. 
- Si et al. (2024) C. Si, D. Yang, and T. Hashimoto Can llms generate novel research ideas? a large-scale human study with 100+ nlp researchers. ArXiv abs/2409.04109. Cited by: §1, §2, §3.2, §4.1, §4.1. 
- Sinhahajari et al. (2026) S. Sinhahajari, N. Majumder, and S. Poria On the limits of llm-as-judge for scientific novelty assessment. External Links: 2606.12071, Link Cited by: §2. 
- Su et al. (2025) H. Su, R. Chen, S. Tang, Z. Yin, X. Zheng, J. Li, B. Qi, Q. Wu, H. Li, W. Ouyang, P. Torr, B. Zhou, and N. Dong Many heads are better than one: improved scientific idea generation by a llm-based multi-agent system. External Links: 2410.09403, Link Cited by: §2. 
- Tripathi et al. (2025) T. Tripathi, M. Wadhwa, G. Durrett, and S. Niekum Pairwise or pointwise? evaluating feedback protocols for bias in llm-based evaluation. External Links: 2504.14716, Link Cited by: §2. 
- Wang et al. (2023) P. Wang, L. Li, L. Chen, Z. Cai, D. Zhu, B. Lin, Y. Cao, Q. Liu, T. Liu, and Z. Sui Large language models are not fair evaluators. External Links: 2305.17926, Link Cited by: §2, §4.1, §4. 
- Wang et al. (2024) Q. Wang, D. Downey, H. Ji, and T. Hope Scimon: scientific inspiration machines optimized for novelty. In Proceedings of the 62nd annual meeting of the association for computational linguistics (volume 1: long papers), pp. 279–299. Cited by: §1, §2, §4.1. 
- Wu et al. (2026) W. Wu, Y. Zhao, Y. Wang, S. Li, J. Shao, Y. Long, and C. Zhang NovBench: evaluating large language models on academic paper novelty assessment. External Links: 2604.11543, Link Cited by: §2. 
- Xie et al. (2024) J. Xie, K. Zhang, J. Chen, R. Lou, and Y. Su Adaptive chameleon or stubborn sloth: revealing the behavior of large language models in knowledge conflicts. External Links: 2305.13300, Link Cited by: §2. 
- Yamada et al. (2025) Y. Yamada, R. T. Lange, C. Lu, S. Hu, C. Lu, J. Foerster, J. Clune, and D. Ha The ai scientist-v2: workshop-level automated scientific discovery via agentic tree search. ArXiv abs/2504.08066. External Links: Link Cited by: §1, §1, §2, §3.2, §5.2. 
- Ye et al. (2025) J. Ye, Y. Wang, Y. Huang, D. Chen, Q. Zhang, N. Moniz, T. Gao, W. Geyer, C. Huang, P. Chen, et al. Justice or prejudice? quantifying biases in llm-as-a-judge. In International Conference on Learning Representations, Vol. 2025, pp. 102351–102390. Cited by: §2. 

## Appendix A Additional Benchmark Details

### A.1 Human Data Collection

List of Prompts 1 Novelty signals extraction prompt.

| ICLR 2026 submission | Extracted reviewer novelty signal examples |
| --- | --- |
| Positive novelty signals | |
| Image Quality Assessment for Embodied AI | “The paper identifies and clearly defines a completely new, critical, and timely research problem” |
| Quotient-Space Diffusion Models | “It is the first work I have seen that attempts to constrain the diffusion process within the quotient space” |
| Critical Confabulation: Can LLMs Hallucinate for Social Good? | “this paper is so unlike most of the ICLR paper I’ve seen in recent years, especially with its use of historical archival data…” |
| Negative novelty signals | |
| DFCA: Decentralized Federated Clustering Algorithm | “While the theoretical contribution is not highly novel, the paper provides a useful convergence discussion…” |
| NoLoRA: Nonlinear Low-Rank Adaptation for Parameter-Efficient Fine-Tuning | “The proposal is extremely close to NEAT (Zhong et al., 2025). Both methods replace LoRA’s linear update with a nonlinear mapping…” |
| Consistent 3D Object Detection with Active LLM Reasoning | “The contribution is primarily procedural integration of existing components (YOLOE + CLIP + GPT-4V + SAM2), with no novel learning formulation or analytical insight…” |

Table 1: Novelty signals extracted from ICLR 2026 reviews.

We begin human-authored idea collection by fetching all ICLR $2026$ submissions and their corresponding reviews. We then apply claude-opus-4-6 to extract novelty signals from the raw weaknesses/strengths review sections. Prompt 1 presents the prompt used for novelty signal extraction, and Table 1 shows extraction examples. Next, we apply filters and divide the submissions into two groups as follows:

- •

High-novelty papers: Accepted submissions that have received an average rating within the top 10% of their ICLR area (and that is $\geq 6$), and an average contribution score $\geq 3$. Additionally, these submissions must have no negative novelty signals and must receive positive novelty signals from the majority of reviewers.
- •

Low-novelty papers: Rejected submissions that have received an average rating within the bottom 10% of their ICLR area (and that is $\leq 3.5$), and an average contribution score $\leq 2$. Additionally, these submissions must have no positive novelty signals and must receive negative novelty signals from the majority of reviewers.

We additionally exclude submissions whose primary ICLR area is other topics in machine learning (i.e., none of the listed areas). This category aggregates a heterogeneous mix of unrelated subfields, which makes novelty comparisons between its submissions noisy.

#### A.1.1 Novelty Signal Extraction Validation

We validate the extracted novelty signals with a manual annotation study. A PhD student with NLP expertise reviewed signals extracted from $50$ different ideas in Human-Only ($25$ validated novel, $25$ validated lower-novelty).

##### Sampling and setup.

We randomly sampled 25 ideas from each pool and one extracted signal per idea, so that no idea contributes more than one signal. Items were shuffled and presented blind: the annotator saw the idea’s ICLR primary area, the idea text (the abstract given to the judges), and the signal, but not the extracted polarity, the paper’s decision, or its review scores. For each item, the annotator answered two questions:

1. 1.

Polarity. Does the snippet state that the contribution is novel (positive), not novel (negative), or does it judge something other than novelty (not about novelty)?
2. 2.

Missing from the abstract. Is what the reviewer calls novel (or not novel) missing from the abstract?

##### Results.

The annotator’s polarity matched the extracted polarity for 47 of the 50 signals (94% precision: 96% for positive and 92% for negative signals), with Cohen’s $\kappa=0.89$ (almost perfect agreement) when treating not about novelty as a third class. Two of the three disagreements were snippets judged not to be about novelty, and the third was a negative snippet the annotator read as positive. None of the three would flip the overall polarity of the reviewer (Table ). Finally, only 1 of the 47 correctly extracted signals (2.1%) judged an aspect of the contribution that is missing from the abstract, suggesting that the reviewers’ novelty verdicts are largely recoverable from the ideas the judges see.

| Disputed signal | Other signals (same reviewer) |
| --- | --- |