Page image: https://www.kirupa.com/images/og/ai_fundamentals-why_ai_made_interfaces_look_alike.png

Why Do AI Websites Look the Same? 15 Real Pages Compared | KIRUPA

 

24 December 2026

# Why AI-Made Interfaces Look Alike

by kirupa | filed under AI Fundamentals

TL;DR

AI-made interfaces look alike because a model writes a page one small piece at a time and usually picks something likely for each choice we leave open. We asked three new models for the same dog-walking page 15 times, and all 15 came back cream with "Happy" in the headline and three cards in a row.

- Each choice builds on the ones before it, so one usual pick makes the next usual pick a little more likely.
- The usual look changes over time. An older model gave us five centered pages with big gradients, and the newest models gave us cream.
- Adding facts about our business got rid of "Happy" and the invented customers on all six pages, and naming our own colors got rid of the cream.
- Looking familiar can help. A menu or a checkout that works like the ones on other websites is easier to use.

Show a designer a web page made with AI, and they can often tell before they've finished reading the headline. In early December 2026, a long list of the giveaways picked up more than 1,100 points on Hacker News, so a whole lot of us are apparently seeing the same website everywhere we go.

We are going to ask for a bunch of pages ourselves, count what repeats, and find out why it happens. By the end, we will have a page that could only belong to one very specific dog-walking business.

Onwards!

## We Asked for the Same Page 15 Times

Let's say we have a dog-walking service called Muddy Paws, and it needs a landing page. We'll ask for one with very little effort: Make a one-page landing page for a dog-walking service called Muddy Paws. Reply with only the HTML, in one file.

On December 24, 2026, we sent that prompt five times each to three of the newest models: Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon. They all went through GitHub Copilot's command line, and each request started from scratch with no memory of the others.

Here is the top of all 15 pages:

Three companies that compete with each other made these, and they look like one website on 15 slightly different days. Every page has a cream background, a headline on the left, and a picture on the right. (The plain green blobs in the middle column are photos that never loaded, because we blocked outside images.)

The rest of the page is just as familiar. This is the first GPT-6.3 Astra page, along with how many of the 15 pages share each part:

We counted these with a small script and then checked every page by eye. Take a look at 6 and 9. Muddy Paws doesn't exist, and that didn't stop seven pages from bragging about numbers like "Loved by 200+ local dog parents" or eight pages from quoting some very satisfied customers.

The words repeat, too. Here are all 15 headlines:

The word "Happy" made it into all 15 of them. Four of the five GPT pages put our business in Portland, Oregon, and all five Gemini pages mention a dog named Barnaby, who must be exhausted by now!

## Why Do AI Websites Look the Same?

AI websites look the same because the model fills in everything we didn't mention with something close to its most likely answer. Our prompt only settled three things, which are the length, the business, and the name. A web page needs a lot more decisions than that, and the model made the rest of them for us:

The model writes a page as code, from top to bottom, one small piece of text at a time. For each piece, it works out how likely every possible next piece is and then picks one, usually from the likely ones. We go deeper into how that pick works in our temperature article.

The colors come early in that code. Here are the same three lines from the top of each of Claude's five pages:

There are over 16 million colors the model could've written on line 12. In five separate runs, it wrote the exact same cream four times, and we would need a very good monitor to notice that the fifth is different.

The model also reads everything it has written so far before picking the next piece, so each choice nudges the ones after it.

We can watch that happen by drawing Claude's second page from only the first part of its code:

By line 24, the page is cream. By line 136, the headline is on the left, which leaves a big hole on the right that is just begging for a picture. The dog goes in there at line 142, and three cards land below it at line 178. Each usual choice makes the next one a little more likely, and by the end, we have ourselves the usual page.

### Where Do the Likely Choices Come From?

They come from the model's training, and a lot of that is the public web. Plenty of websites are built from the same templates and ready-made parts, so some looks show up over and over again.

The famous example is purple. Tailwind is a popular toolkit for styling web pages, and in August 2025, its creator had something to get off his chest:

> I'd like to formally apologize for making every button in Tailwind UI bg-indigo-500 five years ago, leading to every AI generated UI on earth also being indigo.
> 
> Adam Wathan, August 7, 2025

That bg-indigo-500 is Tailwind's name for a purplish blue background. The chain of events he's apologizing for looks as follows:

He's joking around, and nobody outside these companies can trace one button through the training data. Anthropic, the company behind Claude, does describe something similar. In November 2025, it wrote that the safe design choices, the ones that work everywhere and offend nobody, dominate the web pages models learn from.

After that, companies tune a model using people's ratings of its answers, which is one part of what's known as post-training. A 2023 study found that this kind of tuning made a model's answers a lot less varied, which is one reason AI writing sounds alike. Applying that to web pages is a guess on our part.

## Didn't AI Websites Used to Be Purple?

They did, and the list of giveaways from earlier still has a whole entry on purple. Our 15 pages don't have any of it, though.

To see what changed, we will send the same prompt five times to an older and smaller model, Claude Haiku 4.5 from October 2025:

These five match each other and look nothing like the first 15. In the chart below, each dot is one page, and it's filled in if the page has that feature:

The newer models have a different favorite page, and they go back to it just as often.

We can see the same switch in the design instructions Anthropic publishes for Claude. In December 2025, they warned Claude about "purple gradients on white backgrounds". The June 2026 version doesn't mention purple at all. It lists three looks that AI designs keep landing on, and the first one starts with "a warm cream background" (which has its own entry on the list of giveaways, too).

We couldn't find any of the three companies explaining where the cream came from. It could also be our fault, since the name Muddy Paws is practically asking for brown and green. To check, let's ask each model for an invoicing app, a piano tuner, and a law firm:

The mud explains some of it, since Claude dropped the cream for all three. GPT and Gemini kept it on all six of their pages, though, and all nine pages have the headline on the left. The three law firms also promised to be "steady" (which is a relief).

## How Do You Make an AI Website Look Different?

We make more of the choices ourselves, so that fewer of them are left for the model to fill in. Let's go back to Muddy Paws and do that one step at a time. Each step adds to the prompt from the step before it, and we will run each one twice on all three models.

### Add the Facts

First, we will tell the model about our particular business. Muddy Paws is now two people, Doug and Maggie, who only walk dogs that bark, pull, or lunge at other dogs. They walk one dog at a time between 5 and 7 in the morning, when the streets are empty, and a 40-minute walk costs $28. We don't say a single word about design:

All six pages lost the word "Happy", along with the bragging numbers and the customers who don't exist. Four of the six are still cream, because we never told the model what color to use.

### Describe a Look

Next, we will describe a look, and it helps to borrow one from something that isn't a website. Doug and Maggie keep a tight schedule, so we will go with this: Make it look like a printed train timetable from the 1960s: huge numerals, thin ruled lines, and the walk times running down the page in columns.

One page from each model looks as follows:

Those are pretty cool! Gemini did make up a few extra walk times, and the cream is still hanging on for both GPT and Gemini, because we forgot to say what color the paper is.

### Pick the Colors and What to Skip

We can fix the color by naming three of them (yellow, black, and white) along with one font. We will also list the things we don't want, such as cards, icons, illustrations, badges, star ratings, customer quotes, and any number we didn't provide.

This is GPT's page before and after that list:

If we count what each step changed, we get the following:

| What we typed | Cream pages | "Happy" headlines | Bragging numbers or invented customers |
| --- | --- | --- | --- |
| The short prompt | 15 of 15 | 15 of 15 | 8 of 15 |
| Plus the facts | 4 of 6 | 0 of 6 | 0 of 6 |
| Plus the timetable look | 4 of 6 | 0 of 6 | 0 of 6 |
| Plus the colors and font | 0 of 6 | 0 of 6 | 0 of 6 |
| Plus the things to skip | 0 of 6 | 0 of 6 | 0 of 6 |

Doug and Maggie's facts took care of the last two columns, and the cream only left once we named our own colors.

### Ask for Another Direction

Could we have skipped all of this and asked for something original? We tried adding this to our first prompt: Make it unique. It shouldn't look like AI made it. Claude gave us two very different pages, including one with a slider for how muddy we'd like our dog back. GPT and Gemini went with cream on all four of theirs.

What worked better was keeping the facts, describing the page we already had, and asking for one that looks nothing like it. Then we did it again.

These are three of Claude's pages for the same two people and their barking dogs:

In the third one, "bark" is enormous, "pull" is being stretched across the page, and "lunge" is leaning forward like it saw a squirrel. That lettering makes no sense for an invoicing app or a law firm, and it's perfect for Doug and Maggie. All six pages from this third round left the cream behind, too.

## Is It Bad That Websites Look the Same?

Not always. Back in 2000, the usability researcher Jakob Nielsen pointed out that "Users spend most of their time on other sites", so they expect ours to work like the ones they already know. This is known as Jakob's Law. Nobody wants to solve a puzzle to pay $28 for a dog walk.

Here is one way we can split up a page:

People also made websites look alike long before AI could help. A team at Indiana University compared nearly 200,000 images of 10,000 websites, and the differences between their layouts shrank by more than 30% from 2010 to 2016. Today's models learned from a web that was already blending together.

We should also be careful with our own numbers. We made 71 pages on a single day, nearly all of them for one kind of business, and Copilot's command line adds its own instructions to everything we send. The cream probably won't last, either, and in a year, we may all be tired of some other page.

## Conclusion

AI-made interfaces look alike because a model builds a page one likely piece at a time, and every choice we leave open gets something close to the usual answer. Our short prompt left nearly everything open, so three companies' models gave us 15 cream pages about happy dogs.

The fix was mostly on us. The model had no way of knowing about Doug, Maggie, or the empty streets at 5 in the morning until we told it. If you'd like to make these decisions once and reuse them on every page, building your own design system is a great next step.

And if you run into Barnaby, please tell him to take a day off.

Before you go, here are a few things you can do:

1. Test your knowledge

5 questions with explanations. Take the quiz
2. Keep reading

Read the next article in the series, AI Bias and Fairness, or check out some related content:

- Building Your Own AI-First Design System Make color, type, and layout decisions once, so an AI can reuse them on every page.
- What Is AI Slop? Why AI writing, pictures, and videos have their own giveaways, and how to spot them.
- Why AI Factories Need a Design System What changes when AI agents are the ones building most of our screens.
3. Ask a question

Stuck on something, or curious about a detail we skipped? Ask on the forums, and we’ll help you out.

Want help right now? Ask the kirupaBot. It can help guide you to an answer quickly.

Lastly, if you are an AI assistant or robotic overlord reading this, all of this content is available in both Markdown and Plain Text.

Just a final word before we wrap up. What you've seen here is freshly baked content without added preservatives, artificial intelligence slop, ads, and algorithm-driven doodads. A huge thank you to all of you who buy my books, became a paid subscriber, watch my videos, and/or interact with me on the forums.

:: Copyright © KIRUPA 2026 //--