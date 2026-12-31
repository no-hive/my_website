# I Roasted My Own Uniswap Anti-MEV Hook

*And it held up better than I expected in the stress test.*

The Uniswap community is hooked on hooks. I get it. With hooks, you can give a pool its own rules and build all kinds of DeFi apps on top of the same exchange.

I joined **Uniswap Hook Academy** with no idea what to build. I had exactly one rule. Whatever I made had to run **100% on-chain**.

Then they announced the theme for our cohort. **Anti-MEV systems.**

Oh.

The approaches I knew about often leaned on outside price feeds or code running on a separate server. Could I do it with just the **World Computer**? Ethereum would have to do all the work.

That’s how **Pulse Hook** was born. I had small token markets in mind, where even a regular swap can move the price. I wanted to make it more expensive for someone to trade just before and just after you and leave you with a worse price.

Pulse looks at the tip you offer to get your swap through sooner. A big tip can be a sign that getting into the right spot is worth money to someone. It could also be me trying to get a trade through quickly. I wanted Pulse to leave room for that and charge extra when a tip was way out of the ordinary. The people who put their tokens in the pool get the extra fee.

A couple of months later, with a bit more experience under my belt, I came back to roast my own hook. The small tests had looked fine. I wanted to see how Pulse would hold up with a much bigger, more realistic mix of trades.

The first swaps to pay a **10.1% pool fee** in the new run were ordinary trades. I hadn’t even started sending the high-tip test swaps. To see how that happened, it helps to know what goes into the fee.

For more on what Pulse builds on, see [Ethereum.org’s explanation of MEV](https://ethereum.org/developers/docs/mev/) and [Uniswap’s guide to v4 hooks](https://developers.uniswap.org/docs/get-started/concepts/hooks).

## What Pulse looks at

**Base fee, tip, and pool fee.** Pulse looks at the **tip** (the priority fee you pay on top of Ethereum’s base fee) and uses it to set the **pool fee**. That’s why your gas bill can go up while the pool still charges the usual **0.1%**. [Ethereum.org’s guide to gas](https://ethereum.org/developers/docs/gas/)

**What does Pulse consider a typical tip?** Pulse estimates the median of the tips it accepts across its pools and saves that estimate at most once per block. It averages up to 15 of those saved readings. That average is the **reference** on my original curve. I’ll call it the *typical tip* here.

**Which tips count?** A pool must contain a token Pulse accepts, and its price must have moved far enough since the last accepted reading. Pulse measures that movement in **ticks**, steps on Uniswap’s price scale. A **dust swap** is a tiny trade that may not move the price far enough for its tip to count. I’ll come back to this filter in the dust test.

## When does the pool fee rise?

Start with the pool fee. Say you press **Fast** in your wallet. You’re happy to tip more because you want the swap to go through sooner. I wanted to give you some room to do that.

So the first part of the curve is flat. Up to **2.7 times** Pulse’s typical tip, you pay the usual **0.1%** pool fee. Then the extra fee starts small and climbs faster. At **10 times** the typical tip, the extra fee reaches its **10%** limit. That’s **10.1%** in total.

![Pulse Hook’s extra pool fee, zero through 2.7× the typical tip and capped at 10% from 10×](penalty-curve.png)

*The curve I started with. Across the bottom, you can see how many times the typical tip you’re offering. Up the side, you can see the extra pool fee. Add the usual 0.1% to get the total.*

Coming up with a typical tip is the awkward part. All the pools using Pulse share the same number. I want it to hold steady when a few people tip much more than usual and to move when everyone starts tipping more. Pulse has to figure that out from the trades it sees. [Pulse Hook docs](https://pulse-hook.mintlify.site/introduction) · [Penalty curve](https://pulse-hook.mintlify.site/math/penalty-curve)

## What I wanted to see on a fork

My earlier tests told me the fee math worked and that swaps went through. The bigger question was what happened to the typical tip, and to ordinary traders, when the mix of trades changed. I used AI to help set up a local Ethereum fork in Anvil, starting from a real block. I used a shallow pool and a deep pool for each pair, **USDC/WETH** and **DAI/USDC**. Across all five tests I sent **49,240 swaps**, including the time before and after each burst. Ordinary swaps kept coming the whole time.

## What we’ll do

These charts replay recorded test runs: you can move through the blocks, but you can’t change the experiment’s inputs here. Read each run from left to right. The height of a dot is the total pool fee, including the usual 0.1%. A bigger dot groups more swaps that paid the same fee in that block. The cursor marks the current block, and the counters show how many swaps have appeared so far.

![Chart legend. Blue dots show ordinary swaps, red dots show high-tip test swaps, and yellow dots show the lower-tip test group. A larger dot groups swaps. An outlined diamond marks the final large swap in the dust test. Shading highlights a cold start or burst. Purple and blue lines in the gas panel show the network base fee and median ordinary tip. Pink, yellow, and blue marks on the timeline flag a burst, a change, and ordinary traffic.](chart-legend.png)

This practice replay uses made-up swaps. Watch two ordinary swaps per block turn into one large blue dot for a busy block with 16 swaps. Then a single high-tip swap appears before the flow becomes mixed.

**Try it.** Press Play, pause at the busy block, then drag the slider back. Select the pink marker to jump straight to the single high-tip swap, or the last marker to see ordinary and high-tip swaps together. The recorded runs begin just below.

[Open the practice replay](./#timeline-tutorial)

![Illustrative timeline with two ordinary swaps per block, one busy block, one high-tip swap, and mixed traffic](timeline-example.png)

*Illustrative timeline with made-up swaps.*

I started with three short bursts in one pool, then increased the share of high-tip swaps. After that I looked at what happened when those trades were tiny, and finally when the network’s base fee went up. I left the cold start on the first chart. The other charts start after Pulse has had time to learn.

## 1. Three bursts in one pool

[Explore the interactive chart](./#timeline-targeted)

**Question and setup.** What happens when three short bursts of high-tip swaps hit a pool? I also kept the cold start in this replay. The first thing I saw was the blue dots on the left. Pulse starts with no tip history. To run on its own, it has to learn what a typical tip looks like from the trades coming in.

**Result.** Before Pulse has a typical tip, the pool charges **0.1%**. Then Pulse gets its first reading, and that number is tiny. Even a perfectly ordinary tip looks huge next to it. In this run, **436 ordinary swaps** paid an extra fee while the hook was learning. Some paid **10.1%** in total. That’s why the blue dots jump before any of the high-tip swaps show up.

I’m fine with Pulse having to learn from scratch. I’d give it more time to learn before letting those early readings set the fee.

Once Pulse had a history to work with, I added three short bursts in the shallow USDC/WETH pool. All **24** high-tip swaps paid an extra fee. Pulse skipped all 24 tips when it worked out its typical tip, and ordinary swaps stayed at **0.1%**.

**Takeaway.** The warmed-up hook charged the test bursts, but the cold start exposed ordinary traders to high fees. These results describe the swaps I sent, not a measured reduction in real-world attacks.

## 2. What if high-tip swaps are about a quarter of the traffic?

[Explore the interactive chart](./#timeline-mass_fixed)

**Question and setup.** What happens when high-tip swaps make up a sizeable share of the traffic? This burst uses two high-tip groups, with the yellow group tipping less than the red group. At the top of this chart, yellow and red sit along the same line. The yellow group tipped less, and both groups still paid the maximum pool fee.

**Result.** High-tip swaps made up **27.3%** of the trades during the burst. All **576** paid **10.1%**. The **1,536** ordinary trades all went through at **0.1%**. Once the pool fee hits its limit, a bigger tip only adds to your gas bill.

**Takeaway.** In this run, both high-tip groups reached the fee cap while ordinary swaps kept the usual fee. That does not establish how the same traffic would affect traders in other market conditions.

## 3. What if they just keep coming?

[Explore the interactive chart](./#timeline-mass)

**Question and setup.** What if high-tip swaps keep coming? In this heavier run, they made up **75%** of trades during the burst. **Result.** Look at the red dots down near the blue line. Pulse’s typical tip rose, so some big tips started to look ordinary. **101 out of 4,608** high-tip swaps paid the usual **0.1%**. Ordinary trades kept going through at that fee.

**Takeaway.** The reference rose enough for some high-tip test swaps to avoid the extra fee. The two runs started at different blocks and used different tips, so I can’t attribute the difference to the share of high-tip trades alone. I set up the next comparison to change just one thing.

## 4. What if the swaps are dust?

[Explore the interactive chart](./#timeline-mass_dust)

**Question and setup.** Can tiny, high-tip swaps change the reference? I compared them with regular-sized swaps, keeping the starting block, tips and order the same. A tiny swap can come with a huge tip. I wanted Pulse to leave that tip out when it learns what’s normal. The hard part was telling how much a trade mattered using the price the pool already had. This was where my on-chain rule made the design interesting.

So Pulse looks at where the price is now and where it was the last time a tip counted. The number of ticks between them tells it how far the price moved.

Small price changes can add up over several trades. For example, if the price stays on the same tick after a tiny swap, that swap alone has not added a tick of movement. If later swaps move the price far enough from the last accepted reading, a tip can count then. The required movement depends on how much liquidity is available at the current price; once the threshold is reached, the tip counts once, however big that trade was.

**Result.** High-tip test swaps made up **75%** of the burst again. **4,607** were tiny. The price stayed on the same tick through each of those swaps, and Pulse skipped all their tips. The diamond marks the one large swap. It moved the price far enough for its tip to count once. All **1,536** ordinary swaps went through at **0.1%**.

I ran it again with regular-sized test swaps. I kept the starting block, tips, and order the same, and all four pools could feed tips into Pulse in both runs. At the end, Pulse’s typical tip was **21.37 gwei** with regular-sized swaps and **1.01 gwei** with tiny ones. **Takeaway.** In this comparison, the price check made a large difference to which tips Pulse learned from. The tiny trades still paid a pool fee. This does not mean every small trade will always be excluded: accumulated price movement matters too.

## 5. Keep the pressure on while base fee jumps

[Explore the interactive chart](./#timeline-congestion)

**Question and setup.** What happens to the pool fee when the network’s base fee rises? I kept the high-tip swaps coming and changed the base fee directly, then ran the same swaps again with a fixed base fee. The top chart still shows the pool fee. Below it, the purple line is the base fee. It rises quickly, stays high for a while, then comes back down. The blue line shows the median tip on ordinary swaps. At each of the three changes, the moving line pauses for 1.5 seconds and a label points to the base fee for that block.

**Result.** If you were one of the blue dots, your gas bill went up even though you were still tipping about the same. All **5,376** ordinary swaps shown on the chart went through at **0.1%**, and the high-tip swaps shown still paid an extra pool fee.

I matched each of the **10,752 swaps** with its counterpart in the other run, including the blocks before the chart starts. Every pool fee matched, the same trades went through, and Pulse’s typical tip followed the same path. Pulse uses the tips to set the pool fee, and those stayed the same in both runs. **Takeaway.** Changing the base fee alone did not change the pool fees in these matched runs. A network-wide rise in tips is still an open test.

## How much does a sandwich usually make?

The charts show what Pulse charged. To ask whether that fee would eat into a sandwich’s profit, I needed an idea of what a sandwich usually makes. Heimbach and co-authors found a **median profit of about $10** in their 2026 study of sandwiches around Ethereum swaps that were visible before they went through. Mancino and Rezzoli found a **median profit of $16.35** in their study of swaps sent through private channels in November and December 2024. Some sandwiches made much more. The numbers could look different in another pool or at another time. [Heimbach et al., Appendix E](https://arxiv.org/html/2609.28115v1#A5) · [Mancino and Rezzoli, §5.4](https://arxiv.org/html/2512.17602v1#S5.SS4)

## How much of an extra fee wipes out the profit?

Here’s a made-up example using those two figures. Say the person doing the sandwich makes a **$1,000 swap** as part of it. The usual **0.1%** pool fee is **$1**. An extra **2–3%** adds **$20–$30** to that bill. If the sandwich would have made **$10** after the usual costs, it now loses **$10–$20**. Start with **$16.35** in profit and it loses **$3.65–$13.65**.

The extra fee tops out at **10%**, or **$100** on that swap. Here, even **2%** wipes out either profit. A bigger opportunity can still cover the fee.

For a longer series of trades, the bill is the sum of all the extra fees. And as the tiny-swap test showed, the dollar volume tells me little about how far Pulse’s typical tip would move. I’d need to know which trades moved the price far enough for their tips to count.

## What does Pulse cost an ordinary trader?

That’s what a higher pool fee could cost someone doing a sandwich. I also wanted to know what running Pulse costs someone making a regular trade. Even at the usual **0.1%** pool fee, the hook uses gas. I traded **0.45 ETH for WETH** through the same router in two similar pools. Once Pulse had warmed up, I made **24 swaps per pool** and took the middle result. What you’d pay for that gas in ETH depends on the gas price at the time.

| Contract settings | Uniswap v4 without Pulse | Uniswap v4 with Pulse |
| --- | ---: | ---: |
| Optimizer off | 114,743 gas | 211,175 gas |
| Optimizer on, 200 runs | 102,061 gas | 188,538 gas |

With the optimizer off, Pulse used **84% more gas**. Turning it on saved about **22,600 gas** on the Pulse swap. The trace showed where some of the gas went. With the optimizer off, just reading the 15 saved tips used **29,500 gas**. One option is to keep a running total and update it when a new reading comes in, so Pulse can work out the average in one go. I’d measure what it costs to save that total before calling it a win.

## Draft work plan before publication

**Working notes:** The following checks and improvements are planned; they have not all been completed.

- **Verify the results against the original runs.** Find and link the test scripts, the exact Pulse contract revision, fork block numbers, pool settings and recorded outputs. Reproduce the five scenarios and check every chart and counter against the source data, including 49,240 swaps, 436 ordinary swaps charged during the cold start, 101 of 4,608 high-tip swaps paying the ordinary fee, and the 21.37 versus 1.01 gwei comparison. Confirm the gas measurements, optimizer settings, trace and how the median of 24 swaps was calculated.
- **Check sources and terminology.** Verify the approximately $10 median sandwich profit directly against Heimbach et al. and preserve the study’s scope. Keep the $16.35 figure tied to the private-path sample and period in Mancino and Rezzoli. Confirm the correct name of the Uniswap program and check the external links.
- **Make the setup easier to follow.** Add a short step-by-step sandwich example before the charts. Explain that a high tip is an imperfect signal, not proof of an attack, and that an attack need not use a high tip. Give readers a concrete example of ticks, liquidity and why tiny swaps may not contribute tips. Make clear that the charts replay recorded runs rather than let readers change the experiment.
- **Test every interactive on desktop and mobile.** Open the full draft with all frame assets on desktop and narrow mobile screens. Test Play/Pause, scrubbing, event markers, replay from the end, loading errors and slow connections. Check chart labels at phone size and enlarge marker touch targets if needed. Decide whether replay should stop at the last frame rather than loop, and provide a concise text summary of each result for screen-reader users.
- **Tighten the conclusion.** Separate what these scenarios show about pool fees and the reference tip from what they do not establish about real-world attack prevention. Plan a matched comparison with and without Pulse that measures execution price, pool fees and gas, so the result answers whether an ordinary trader actually gets a better deal. Review the final on-chain statement as a personal design principle and complete a final editorial pass before publication.

## The question I still have

The cold start and the gas bill give me two things to work on. I’d give Pulse more time to learn before it raises fees, and make it cheaper to keep track of the typical tip. I’d keep both changes on-chain. Then I’d like to answer the question I’d ask as a trader. After gas and pool fees, did I get a better deal?

One last thing, if you’ve read this far. Whether you work at a top Web3 company or you’re a Cyfrin Updraft student, please build systems that run fully on-chain.

The moment your system needs an off-chain service to work, it starts to feel like… Web2. I came here to build things that can run on their own.
