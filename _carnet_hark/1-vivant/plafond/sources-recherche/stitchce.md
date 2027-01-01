Page image: https://labs.google/code/assets/og/stitch-creative-exploration.png

Creative Exploration with Stitch – /code

 

### Creative Exploration with Stitch 

 What if AI design agents could explore bold creative directions without breaking code? 

 Research December 2026 

 Project leads 

Yifan Zhang in/evannazhang

Nghi D. Q. Bui@QuocNghi91

Georgios Evangelopoulos in/gevangel

Arnaud Benard@arnaudai

# How Stitch enables more creative design

AI design agents are rapidly shifting how we build software interfaces—moving from static screenshot-to-code translators to interactive design partners like Stitch that turn natural-language intent into high-fidelity UI and working frontend code. At the center of this workflow is the ability to diverge and converge: a great design agent shouldn’t just produce a single screen, but help builders explore meaningfully different, coherent creative directions before committing to one.

> A great design agent shouldn’t just produce a single screen, but help builders explore meaningfully different, coherent creative directions before committing to one.

Getting an LLM to explore visual alternatives without breaking code is a delicate balance. At low decoding temperatures, aligned models tend to collapse into safe, repetitive UI patterns—like defaulting to the exact same dark-green palette and sans-serif font pairing every time you ask for a meal-planning app. Yet cranking up token-level temperature is a blunt instrument because it varies aesthetic choices and syntax-sensitive code at the same time. In our latest paper, Enabling Creative Exploration for Vibe Design Agents, we share how we tackle this challenge by decoupling creative exploration from code implementation—cutting negative feedback by 31.5% and encouraging more active user steering on the canvas in live Stitch usage, with zero code syntax errors.

## Decoupling creative exploration from precision code generation

Based on our work on Stitch at Google Labs, we’ve found that helping builders explore ideas on an AI-native design canvas requires separating two opposing demands. Aesthetic exploration benefits from bold variation across color palettes, typography, imagery, and visual hierarchy, whereas syntax-sensitive code generation requires strict predictability to produce valid HTML, executable stylesheets, and clean components.

 Figure 1. Decoupled creative exploration—sampling a structured design direction before fixed-setting downstream code generation. 

Our inference architecture makes design direction an explicit intermediate decision before a single line of UI code is written. Inspired by Verbalized Sampling, it separates creative ideation from implementation through three core mechanisms:

- Brainstorm structured design tiers with typicality weights: A lightweight pre-pass proposes three distinct, prompt-compatible directions— Safe (conventional, high typicality), Premium (visually refined), and Experimental (unexpected, lower typicality)—each paired with a self-assessed weight.
- Control diversity at the candidate level, not the token level: An external selector applies candidate-level temperature scaling (τ) over those weights to sample one direction, letting Stitch dial up bolder concepts without injecting randomness into syntax-sensitive code.
- Bind cohesive design tokens into a clean implementation contract: We apply this control point to both UI themes (committing seed color, light or dark mode, headline and body fonts, and corner roundness together) and visual-asset prompts (specifying subject, composition, and lighting), passing the chosen specification to a fixed, low-temperature code generator.

## Building and testing our evaluation pipeline

To understand how controllable exploration shapes visual diversity, design quality, and real-world workflows in Stitch, we evaluated our architecture across both offline benchmarks and live production traffic to:

- Isolate theme and visual-asset exploration across 168 prompts—spanning 83 open-ended standard UI briefs and 85 detailed, constraint-heavy complex UI briefs across mobile and desktop viewports (1,255 paired comparisons per temperature for each intervention).
- Propose and sample structured candidates across three tiers (Safe, Premium, and Experimental) using Gemini 3 Flash for design specifications and code synthesis, Nano Banana 2 for in-page imagery, and candidate temperatures ranging from τ = 0.5 to τ = 5.0.
- Quantify exploration breadth by tracking how many distinct theme options appeared across five repeated runs per prompt and measuring cosine similarity across rendered screenshot embeddings and compiled HTML DOMs.
- Grade visual quality at scale using a customized multi-rubric Gemini 3.1 Pro evaluator to compare baseline and sampled interfaces head-to-head.
- Measure real-world behavior during use in an online A/B experiment spanning 309,870 tasks and 505,940 generated screens in Stitch.

## Preliminary results and what we learned

The results of our offline and online testing highlight six key takeaways for building creative UI agents:

- Structured specifications break repetitive mode collapse: Under the baseline pipeline, repeated runs on the same prompt locked onto a single theme option across all five tries (1.00 out of 3 options). With candidate sampling at τ ≥ 1.5, coverage expanded to 2.84–2.94 options (100% of prompts explored multiple directions), and screenshot similarity dropped from 0.6765 to 0.5438 at τ = 2.0.
- Exploration happens without sacrificing code syntax reliability: Because creative sampling occurs before compilation under fixed downstream decoding settings, Stitch maintained 0.00% invalid HTML and JSON decoding error rates across more than 500,000 generated screens.

Run 1 Run 2 Run 3

Baseline

Joint candidate sampling

 Figure 2. Meal-planning dashboard generations—baseline runs repeat the same dark-green palette and closely matched typography and food imagery, while the sampled runs use distinct warm and cool palettes, type pairings, and culinary compositions. 

Run 1 Run 2 Run 3

Baseline

Joint candidate sampling

 Figure 3. Meditation website home screen generations—all three baseline runs repeat the same sage-green palette and Newsreader headline serif, while the sampled runs move across sage, slate-blue, and dark charcoal palettes with distinct type pairings. 

> More variation isn’t always better—each creative lever has a quality sweet spot.

- More variation isn’t always better—each creative lever has a quality sweet spot: Visual spread and judged quality do not move in lockstep. On standard UI prompts, LLM-judge preference for theme sampling peaked at τ = 2.0 (1.10 win/loss ratio, or 38.8% wins vs. 35.3% baseline wins) before reversing at τ = 5.0 despite identical visual spread.
- Targeted visual-asset sampling delivers outsized aesthetic gains: Sampling richer image prompts achieved a 1.32 win/loss ratio (42.8% vs. 32.3%) on standard prompts at τ = 1.0 and surged to a 2.43 win/loss ratio (56.7% vs. 23.3%) on complex desktop prompts—showing that localized asset ideation elevates perceived quality even when whole-screen layout similarity barely shifts.
- In live Stitch usage, bolder directions cut negative feedback by 31.5%: Across 309,870 real-world tasks, explicit design exploration improved the voluntary positive-to-negative feedback ratio from 3.8:1 to 5.7:1, confirming that moving past repetitive defaults reduces immediate user dissatisfaction.
- Richer alternatives invite more active user steering on the canvas: Follow-up correction turns in evaluated Stitch conversations increased by +7.1% alongside modest latency costs (while an observed +8.2% lift in code exports remained statistically inconclusive), suggesting that surfacing distinctive concepts encourages builders to actively refine and steer designs.

| Evaluation Dimension | Baseline | Structured Exploration (VS) | Key Takeaway |
| --- | --- | --- | --- |
| Theme Option Coverage (5 runs) | 1.00 / 3.00 options | 2.84 – 2.94 / 3.00 options (τ ≥ 1.5) | 100% of prompts explore >1 theme direction |
| Rendered Screenshot Similarity | 0.6765 cosine sim | 0.5438 cosine sim (τ = 2.0) | Substantially broader visual spread across runs |
| Theme Judge Preference (Standard) | 35.3% win rate | 38.8% win rate (1.10 W/L at τ = 2.0) | Peak quality at τ = 2.0; reverses at τ = 5.0 |
| Visual-Asset Preference (Standard / Complex) | 32.3% / 23.3% win rate | 42.8% (1.32 W/L) / 56.7% (2.43 W/L, desktop) | Strong aesthetic gains with localized changes |
| Online Stitch Study (309,870 tasks) | 3.8:1 pos/neg feedback | 5.7:1 pos/neg (−31.5% neg feedback) | +7.1% steering corrections; 0.00% HTML/JSON errors |

These findings show that structured design specifications are a practical control point for helping builders explore alternative UI concepts without destabilizing code generation—and we are actively exploring how to make that control even smarter. Next, we are investigating adaptive exploration policies that adjust sampling diversity based on how constrained a user’s prompt already is and where they are in their design flow, alongside expanding our evaluations with blinded professional designer panels and automated browser accessibility checks.