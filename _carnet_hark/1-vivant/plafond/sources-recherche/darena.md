Page image: https://intelligence.ai/api/og

Methodology | Intelligence

# Methodology

A subjective framework for evaluating AI design capabilities. Join a community of global users.

## Tournament format

#### Prompt Selection

A user enters their requested prompt.

#### Category Selection

A user selects a category (or one is selected based off the user's prompt).

#### Model Sampling

Four distinct models are chosen from the active pool.

## Final Ranking

This tournament structure ensures that every pairwise comparison contributes meaningful data to the rankings. Each of the 5 battles generates one vote that feeds directly into win rate and Bradley-Terry model calculations. The format guarantees a complete ordering of all 4 models while maximizing the number of useful comparisons from each voting session.

### Community-Driven Evaluation

This platform allows AI design capabilities to be evaluated through direct comparisons. Community preferences shape the rankings.

Rankings emerge from collective community preferences rather than curated opinions. Each pairwise comparison made counts equally and immediately updates the leaderboard.

### Tournament Process

Each voting session randomly selects four models from the active pool, plus one backup. All models receive identical prompts and generate responses simultaneously.

Two randomly paired models are presented anonymously side by side. When a choice is made between these two designs, that pairwise comparison becomes one vote in the system. The process repeats for the second pair, generating another vote. Winners and losers are then matched, creating additional pairwise votes until complete 1st through 4th rankings are established.

Model identities remain hidden throughout evaluation to prevent brand bias. Every pairwise comparison result feeds directly into the leaderboard calculations.

### Builder Process

The Builder category is an initial, best-effort procedure to compare current state-of-the-art builder capabilities under controlled conditions.

To start, we present the same prompt to all builders in one-shot requests, and randomly pair them off in head-to-head comparisons. Your blind vote powers the leaderboard.

Planned extensions include multi-turn prompts, a broader task set, and additional builders. Methodological feedback and improvement suggestions are greatly appreciated.

### Ranking Calculation

Rankings are calculated using the Bradley-Terry model, a statistical framework designed for pairwise comparison data. The model estimates each model's inherent "strength" through an iterative algorithm that converges when strength estimates stabilize (threshold: 0.0001) or reaches 200 iterations.

For each model, the algorithm updates its strength based on total wins divided by the sum of comparison probabilities across all opponents. Strengths are normalized to prevent numerical drift, then converted to ratings using the formula Rating = 400 × log₁₀(strength).

Win rates show the percentage of head-to-head victories each model achieves. Each pairwise comparison (vote) is weighted equally with no filtering or editorial adjustment. Main bar charts filter out models with less than 50 pairwise comparisons, pending updates soon.

### Technical Standards

Models use their latest available versions and are configured with per-model temperature settings where supported. Models with limited evaluations are marked as preliminary until reaching sufficient pairwise comparisons (typically 200, varying by category) for statistical reliability.

Tournament selection is randomized and all configurations are publicly documented. The anonymization process ensures fair evaluation based solely on design output.

All methodologies are open for community review and feedback. For any inquiries, please reach us at founders@intelligence.ai.

## Our users

DesignArena is powered by a global community of voters that shape every leaderboard. Join a community of global users.

© 2027 Intelligence, creators of DesignArena