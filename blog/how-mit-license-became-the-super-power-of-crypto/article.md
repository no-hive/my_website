# How MIT License became the super power of Crypto

**Status:** Draft; the author's text and notes are preserved for further work.

![Article image](https://cdn-images-1.medium.com/max/1040/1*5T-uAGXfWdnI5n9nP2FSyQ.png)

#### This article will explain what the MIT License is and what role it plays in the cryptocurrency, blockchain, Web3, and DeFi ecosystem. For beginners.

This article is also available in other languages: Read this article in Russian, Read this article in Spanish.

## Planned research: Solidity and the MIT License on GitHub

**Research plan — no data collected yet.** Add a substantial section investigating how widely the MIT License is used in public GitHub repositories that contain Solidity, and how licensing differs between well-known projects and smaller ones.

Questions to investigate:

- What share of sampled repositories uses MIT, another license, or has no identifiable license?
- What share of Solidity code in the sample falls into each category, measured separately from the number of repositories?
- How does the license distribution vary across groups of repositories with different GitHub star counts? Report group sizes and compare the share of MIT repositories in each group.
- Which licenses do leading industry projects use, and how does that compare with smaller projects? Inspect major projects individually, including contracts in separate repositories.

Method to define before collecting data: record the snapshot date, selection criteria and coverage; distinguish repositories containing Solidity from those whose main language is Solidity; decide how to handle forks, duplicates, archived repositories and generated or vendored code. Treat GitHub's detected repository license and individual file SPDX identifiers as separate signals. Categorize mixed, missing and unclear licenses explicitly rather than assuming they are not MIT. Use code-size measures only where they can be attributed reliably, and explain sampling limitations. Stars are an imperfect proxy for prominence, and correlation does not establish causation.

**Visual direction:** an interactive GitHub landscape where each dot is a repository, colored by license and sized by stars. Add filters for star ranges, forks and license status. Pair it with two clearly labeled comparisons: repository count versus Solidity code volume, and license shares across star groups. Show unknown/mixed categories and sample sizes; clicking a dot could reveal the repository and source link. Use placeholders until real data has been collected and checked.

The MIT logo on the preview image could be confusing because it is the university's logo.

#### What is the MIT License?

111

#### Its place in the world

Open source =/= MIT License.

#### Bitcoin is distributed under the MIT License.

Bitcoin was published under the MIT License. Why?

Here is what Satoshi himself said about it:

> Using a more restrictive license would have slowed adoption. The biggest obstacle to Bitcoin is lack of adoption. Anything that would restrict the set of things people can do with Bitcoins or make it more expensive or more difficult to use them in particular ways increases the chances that Bitcoins never get significant penetration.

> [bitcoin.stackexchange](https://bitcoin.stackexchange.com/questions/1893/why-was-the-mit-license-chosen-for-bitcoin), 2011

Today, Bitcoin Core is free, open-source software under the MIT License. More than 15,000 developers have worked on it.

None of us knows what would have happened if Satoshi had chosen a less permissive license.

If someone wants to copy Bitcoin today, or even make a closed-source version and make money from it, they can do so legally and publicly. No restrictions, no control.

#### The story of Uniswap

As we said above, MIT lets you take someone else's code and build your own commercial project with it.

In 2020, an anonymous developer known as Chef Nomi forked Uniswap and created SushiSwap — an almost complete copy of the protocol, with a governance token and staking added.

That is how one of Uniswap's main competitors appeared:

1

This ended with Uniswap v3 moving to the Business Source License (BSL) 1.1, which prohibits commercial use of the code for two years.

This shows the real power of MIT: copy whatever you want, even if the person you are copying from is unhappy about it.

#### Code is law.

What is it?

#### Who am I, and why do I personally use the MIT License?

My name is no-hive. Above, we talked about the world of big technology. If you look at the cryptocurrency ecosystem as a whole, I am nobody. I am an indie developer whose projects are known to dozens of people at best.

But I put the MIT License in every repository by default.

Not because I have an inflated opinion of the quality of my projects.

I do it so that even my small and unnoticed efforts can potentially contribute to the common good. If my repositories are under a license that does not allow people to use my code, my contribution to the common good = 0. If someone can potentially use my code, then my contribution is already 0.00001, and 0.00001 > 0.

That way, I make a real contribution, even if it goes unnoticed. You never know how valuable what you do might be to others.

So why not share?
