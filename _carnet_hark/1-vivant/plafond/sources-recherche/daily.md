Page image: https://media.daily.dev/image/upload/s--QEz-7Bos--/f_auto,q_auto/v1/recruiter-landing/best_anti_slop_skill_opus_5_6_cover_957919ca7c?_a=BAMAROl40

Best anti-slop skill for Opus 5.6: Google DESIGN.md wins, while Taste and Impeccable make it worse | daily.dev

# Best anti-slop skill for Opus 5.6: Google DESIGN.md wins, while Taste and Impeccable make it worse 

 Ido Shamun 

 Dec 28, 2026 10 min read 

 Table of Contents 

- What is the best anti-slop skill for Opus 5.6?
- Why is my Opus 5.5 anti-slop setup worse on Opus 5.6?
- Is Opus 5.6 better than Opus 5.5 at design?
- Is the unslop skill still good on Opus 5.6?
- Is the Emil Kowalski design skill good on Opus 5.6?
- Is the Impeccable skill good on Opus 5.6?
- Is the taste skill good on Opus 5.6?
- What is Google DESIGN.md, and how is it different from awesome-design-md?
- Do I still need a design skill with Opus 5.6?
- Is Opus 5.6 cheaper than Opus 5.5?
- Does Opus 5.6 make up fewer claims?
- How do I make sure my designs don't look AI-made on Opus 5.6?
- How did we test the skills on Opus 5.6?
- FAQs

We rebuilt 500 Slop Bench pages on Opus 5.6. Google DESIGN.md scored best (4.8), the one-line CLAUDE.md rule came third, and 11 of 18 design skills, including Taste, Impeccable and anti-ui-slop, did worse than installing nothing.

The best anti-slop setup for Opus 5.6 is Google's DESIGN.md, with a score of 4.8, the best in all of Slop Bench, while 11 of the 18 design skills we tested made Opus 5.6 worse than installing nothing. We built the same 500 pages we built on Opus 5.5 last week, with the same 20 setups in Claude Code, and changed only the model. The Opus 5.5 results are in how to make your website not look AI-generated.

The short version:

1. Re-test your setup. The top skills on Opus 5.5 fell: unslop went from first place to seventh, and anti-ui-slop from second place to 12th.
2. If you want a skill on Opus 5.6, use Google DESIGN.md. It cut signs of AI by 48% against nothing installed, at $1.25 a page.
3. If you want zero setup, add one line to your global CLAUDE.md: "Avoid unnecessary secondary labels and descriptions. Let the layout do the explaining." It came third of 20 setups.

These results are for Claude Code at medium effort, on our five page briefs (a landing page, pricing, a dashboard, a sign-up page and a docs home), five runs each. Lower scores are better. You can see every page on the Slop Bench page, and the full write-up is on daily.dev.

## What is the best anti-slop skill for Opus 5.6?

Google DESIGN.md. The agent writes a DESIGN.md file for the product, lints it, then builds the page from it. On Opus 5.6 it scored 4.8, against 9.3 with nothing installed. The new winner was in 13th place just last week on Opus 5.5.

| Rank on Opus 5.6 | Setup | Score | Fewer signs of AI than nothing installed | Cost per page |
| --- | --- | --- | --- | --- |
| 1 | Google DESIGN.md | 4.8 | 48% | $1.25 |
| 2 | Unslop UI playbook | 7.0 | 25% | $0.96 |
| 3 | The one-line rule | 7.6 | 18% | $0.81 |
| 4 | Hallmark | 8.1 | 13% | $2.56 |
| 5 | Refero skill | 8.4 | 10% | $1.30 |
| 9 | Nothing installed | 9.3 | | $0.95 |

Score = the share of Design Slop Cop's 14 signs of AI design found on a page, out of 100, averaged over 25 pages. Cost is what Claude Code reports at API prices.

## Why is my Opus 5.5 anti-slop setup worse on Opus 5.6?

Opus 5.6 completely changes what skills work and what doesn't to unslop your design. Some of the top skills fell all the way from first place to seventh place (unslop), or from second place to 12th place (anti-ui-slop), and it's sometimes even worse than installing nothing. So your Opus 5.5 setup can perform even worse than having nothing. Only one of the top five setups on Opus 5.5, Refero, is still in the top five.

| Setup | Opus 5.5 rank | Opus 5.5 score | Opus 5.6 rank | Opus 5.6 score |
| --- | --- | --- | --- | --- |
| unslop (heydamir) | 1 | 5.4 | 7 | 9.0 |
| anti-ui-slop | 2 | 5.9 | 12 | 9.8 |
| Emil Kowalski's skills | 3 | 7.0 | 6 | 9.0 |
| Refero skill | 4 | 7.0 | 5 | 8.4 |
| frontend-design-deslop (samber) | 5 | 7.3 | 15 | 10.6 |
| Unslop UI playbook | 7 | 8.4 | 2 | 7.0 |
| The one-line rule | 8 | 8.5 | 3 | 7.6 |
| Hallmark | 10 | 10.1 | 4 | 8.1 |
| Anthropic frontend-design | 12 | 10.7 | 10 | 9.6 |
| Google DESIGN.md | 13 | 11.6 | 1 | 4.8 |
| Nothing installed | 14 | 12.5 | 9 | 9.3 |
| Impeccable | 16 | 14.1 | 11 | 9.6 |
| Linear DESIGN.md (awesome-design-md) | 17 | 15.5 | 19 | 12.4 |
| Taste Skill | 20 | 19.0 | 16 | 11.0 |

The full table for all 20 setups on Opus 5.5, Opus 5.6 and GPT-6.2 Sol is in the Slop Bench repo on GitHub.

If you have a setup that works for you, whenever you get a new model, you want to revalidate it, otherwise you may perform worse than having nothing.

## Is Opus 5.6 better than Opus 5.5 at design?

Yes. With nothing installed, Opus 5.6 scored 9.3 against 12.5 on Opus 5.5, and its pages look less alike (house style 51 against 61 out of 100). It all goes back to the insight we shared when we checked Fable: new models are just better. It's like the bell curve meme, but it just proves it time after time.

## Is the unslop skill still good on Opus 5.6?

Not anymore. The unslop skill by heydamir was the best setup on Opus 5.5 (5.4). On Opus 5.6 it scored 9.0 and came seventh, barely better than installing nothing (9.3), at $1.68 a page. A few different skills share the unslop name. We tested heydamir's. A different one, the Unslop UI playbook, came second on Opus 5.6 (7.0).

## Is the Emil Kowalski design skill good on Opus 5.6?

It's fine, not great. Emil Kowalski's skills came sixth on Opus 5.6 with 9.0, a little better than nothing installed (9.3), at $1.24 a page. On Opus 5.5 they came third (7.0).

## Is the Impeccable skill good on Opus 5.6?

Not on Claude. Impeccable scored 9.6 and came 11th, which is worse than installing nothing (9.3). It was also the most expensive setup on Opus 5.6, at $3.36 a page. It did better than on Opus 5.5, where it came 16th (14.1). On Codex it's a different story: on GPT-6.2 Sol, Impeccable was the second-best setup (8.1).

## Is the taste skill good on Opus 5.6?

It's still worse than nothing installed: Taste Skill scored 11.0 and came 16th. But it got much cheaper. It went from $7.04 a page on Opus 5.5 to $1.45 on Opus 5.6, and it stopped making things up: 5 of its 25 pages on Opus 5.5 showed figures that weren't in the brief, and none did on Opus 5.6.

## What is Google DESIGN.md, and how is it different from awesome-design-md?

Google DESIGN.md is a spec from Google Labs for describing a product's design in one file. In our setup, the agent writes that file for the product, lints it, and then builds. It came first on Opus 5.6 (4.8) and first on GPT-6.2 Sol (7.3), but 13th on Opus 5.5 (11.6).

A borrowed brand file is not the same thing. The Linear DESIGN.md from awesome-design-md came 19th of 20 on Opus 5.6 (12.4), and 23 of its 25 pages came out with the same look: Inter, dark mode, the same purple-blue accent.

## Do I still need a design skill with Opus 5.6?

Most people don't. Seeing these results, the trend is clear. The more the models progress, the fewer words we need to give them in order to get good results, and sometimes giving them more words confuses them and limits them in what they achieve. Some of these skills are very bloated with words. They were designed for older models, and now they just cause new models to generate slop.

The safest setup on Claude for now is just to add this one line to CLAUDE.md and be done with it:

```text
Avoid unnecessary secondary labels and descriptions. Let the layout do the explaining.

```

It took the score from 9.3 to 7.6 and came third of 20 setups. It's free to set up, and at $0.81 a page it was cheaper than installing nothing ($0.95). For the rest of your setup, see the best Claude Code setup for everyday work.

## Is Opus 5.6 cheaper than Opus 5.5?

It depends on the setup. With nothing installed, the cost per page went up by more than 50%, from about 61 cents to 95 cents. But the total run cost of Opus 5.6 was lower than 5.5 ($747 against $893 for 500 pages), because some skills got much cheaper: Taste Skill went from $7.04 a page to $1.45, and Impeccable from $5.64 to $3.36. These are the costs Claude Code reports at API prices.

## Does Opus 5.6 make up fewer claims?

Yes. Opus 5.6 is less likely to invent claims than Opus 5.5: 1 page out of 500 made up a number, against 8 on Opus 5.5. The one page was from Hallmark, an example "21h 50m" on a docs page. No page had fake testimonials, customer logos or user counts. The more we progress, the fewer made-up claims the models come up with, and the more we can trust what they say.

## How do I make sure my designs don't look AI-made on Opus 5.6?

Each model needs a slightly different setup if you use skills, so run this prompt in your agent. It sets up what tested best for the model it runs on, adds two rules, checks each page with Design Slop Cop, and checks daily.dev every week so you're never left behind with legacy skills. Opus 5.7 or 6 is just around the corner, so you may as well be ready for that.

```text
Make sure nothing you build for me looks AI-made.

1. Read daily.dev/slop-bench.md and set up what tested best for the model you run on. Ask me before you install anything.
2. Add these rules to your global CLAUDE.md or AGENTS.md: "Avoid unnecessary secondary labels and descriptions. Let the layout do the explaining." and "Never invent testimonials, logos, user counts or stats."
3. Before you call a page done, check it with Design Slop Cop and fix what it finds.
4. Connect daily.dev, and every week check it for new anti-slop skills and AI design tells. Tell me if my setup should change.

```

## How did we test the skills on Opus 5.6?

We didn't change anything but the model: the same 20 setups, the same 5 pages, 5 runs each, for 500 pages.

- Every setup was installed the way its README says, in a fresh container, with the same task and medium effort.
- The page briefs never say anything about design.
- Every page was scored with Design Slop Cop, which checks for 14 signs of AI design, like a pill badge above the headline or a row of giant stats. We also checked for made-up claims.
- Opus 5.6 ran on December 22, 2026, on Claude Code 2.1.354. The version we used for Opus 5.5 (2.1.337) doesn't know Opus 5.6.

Design Slop Cop is one checker, and its author measured 5 to 10% false positives. A low score doesn't mean a page is good. All 1,600 Slop Bench pages are on the Slop Bench page, the code is on GitHub, and the raw data is on Hugging Face.

## FAQs

### What is the best frontend design skill for Claude Code on Opus 5.6?

Google DESIGN.md, with a score of 4.8 against 9.3 with nothing installed. If you don't want a skill, the one-line CLAUDE.md rule came third (7.6).

### What is the best anti-slop skill for Claude Code?

It depends on the model. On Opus 5.6 it's Google DESIGN.md. On Opus 5.5 it was the unslop skill by heydamir. On Fable 5.2 we only tested nothing installed and the one-line rule, and the one-line rule won (5.3).

### Which skills make Opus 5.6 worse than installing nothing?

11 of the 18: anti-ui-slop, frontend-design-deslop, ui-skills, Google Modern Web Guidance, huashu-design, Anthropic frontend-design, tastemaker, Impeccable, the Linear DESIGN.md, UI UX Pro Max and Taste Skill.

### Is anti-ui-slop good on Opus 5.6?

No. It was second on Opus 5.5 (5.9) and fell to 12th on Opus 5.6 (9.8), worse than installing nothing (9.3).

### Is Hallmark good on Opus 5.6?

It scores well: fourth, with 8.1. But it costs $2.56 a page, and it was the only setup that made up a number on Opus 5.6 (1 of its 25 pages).

### Does the one-line CLAUDE.md rule work on Codex?

Not really. On GPT-6.2 Sol it made no difference (18.8 against 19.0 with nothing installed), and on GPT-6.3 Astra it was slightly worse (9.8 against 9.3).

### Is Opus 5.6 better than Fable 5.2 for web design?

In our runs, Fable 5.2 did better with nothing installed (7.8 against 9.3) and with the one-line rule (5.3 against 7.6). Fable ran in an earlier batch, and we didn't test skills on it. Google DESIGN.md on Opus 5.6 (4.8) is still the best score in the whole bench.

### Does Opus 5.6 use more usage than Opus 5.5?

With nothing installed, yes: a page cost $0.95 at API prices, against $0.61 on Opus 5.5. With some skills it's the other way around, and the full 500-page run cost less on Opus 5.6 ($747 against $893).

### Where can I see the Opus 5.6 pages?

Every page, score and agent conversation is on the Slop Bench page and in the Hugging Face dataset. The harness is on GitHub if you want to run it yourself.

### Table of Contents 

- What is the best anti-slop skill for Opus 5.6?
- Why is my Opus 5.5 anti-slop setup worse on Opus 5.6?
- Is Opus 5.6 better than Opus 5.5 at design?
- Is the unslop skill still good on Opus 5.6?
- Is the Emil Kowalski design skill good on Opus 5.6?
- Is the Impeccable skill good on Opus 5.6?
- Is the taste skill good on Opus 5.6?
- What is Google DESIGN.md, and how is it different from awesome-design-md?
- Do I still need a design skill with Opus 5.6?
- Is Opus 5.6 cheaper than Opus 5.5?
- Does Opus 5.6 make up fewer claims?
- How do I make sure my designs don't look AI-made on Opus 5.6?
- How did we test the skills on Opus 5.6?
- FAQs

 Moderation © 2027 Daily Dev Ltd.