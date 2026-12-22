# How and Why I Completely Moved to a Personal Blog on IPFS

Independent publishing in the age of AI-generated content, and the architecture of a personal blog on IPFS.

## Introduction

**If you want to understand why I'm here in 15 seconds, here you go:**

[Interactive tic-tac-toe: play against the computer in the web version of this article.]

This is an interactive board where an algorithm plays tic-tac-toe with you. It's only a small example of what I can make inside my own articles. Medium wouldn't have let me do this. But let me tell you more about why I decided to move to my own blog. And if you'd rather go straight to how I'm building it, [click here](#architecture).

For those of you willing to stay a little longer, let's start at the beginning. I've always written down my ideas, but for a long time I never published them. About two years ago, when I started working on my own projects, I realized that I needed to write about them. There were articles, X posts, and copy for landing pages. The more projects I worked on, the more text I wrote, and little by little I was learning how to write.

Around that time, I discovered Medium. I really loved its minimalism. I had a strange feeling that if I wrote there, it would look much more professional, as my text would be plain but powerful. In a way, that worked: at the very least, I started treating my work professionally after seeing what other people do on Medium. I can't say I published a lot. Over two years, I ended up with around ten pieces, from small to medium-sized ones.

As 2026 came to an end, I started writing the bigger pieces I had always wanted to make. The first was the [Liquid DAO whitepaper](../liquid-dao-whitepaper-v1/), a proposal for a technical redesign of DAOs. I realized that Medium wasn't the right format for it, so I published it on a separate single-page website. Then I kept publishing on Medium, but it was the beginning of the end: I admitted that the platform I had chosen for my writing might not fit the variety of what I wanted to create.

So here are the four reasons I finally decided to move away from Medium:

## Reason #1: Content Factories

I hoped Medium would help my original work find its readers. When AI slop first appeared, I imagined the future split in two: 80% cheap AI content and 20% distinctive, human-made premium work. I thought I could stay in that 20% by simply continuing to make good work and avoiding slop.

But AI became good enough to enter our daily routines, and the boundary started to blur. Human-made, AI-assisted, and AI-generated content increasingly compete side by side. What I expected to be obvious slop can become polished enough to blend into that shared market.

So now I picture a different split: 1% content explicitly valued for being human-made, 98% human and AI content side by side, and 1% obvious AI slop. These aren't measured statistics; they're a way to show how I see the shift.

<!-- EDITORIAL TODO: Insert a selected paragraph from the Disruptor post “Is AI Slop Dying Out? Mostly Yes, But There Is a Very Big Caveat” about expectations versus reality for human and AI content. Credit the author and link directly to the original post. Channel: https://t.me/+l7boXXsrK8diZDIy (invite link only; find and verify the exact post URL before publication). Select the paragraph with the author; do not treat illustrative chart percentages as the source's data. -->
[Interactive chart in the web version: Expectation shows 20% human-made premium and 80% obvious AI slop. Reality shows 1% human-made premium, 98% human and AI content side by side, and 1% obvious AI slop. These figures are illustrative.]

I use AI myself, and I don't think human-made work is automatically better. But the ideas, their order, and the story are mine. AI is a tool I use to express them, not a source of disconnected artifacts. I don't want to compete with content factories or shape everything I make around an algorithm.

I want to spend more time on each piece, aim for the best quality I can, and make things for myself first. This blog gives people interested in my ideas a place to find them.

## Reason #2: AI & Attribution

More and more, AI systems sit between people and the information they are looking for. I think we are moving toward a world where, especially when someone actively searches for an answer, an AI assistant may read and summarize the sources before the person ever sees them. As I said above, I don't want to compete with recommendation feeds and content factories. But search raises a different question: even if I have written the best answer to someone's question, how will that person find me if an AI gives them the answer?

That made me think about who has access to my work and what they can do with it. Can an AI system read it? Can it use the content in an answer? Can a model be trained on it? When my work is on a platform, I can choose one whose rules I prefer, but I don't control those rules myself. I also don't necessarily know which outside services crawl the platform or whether every party follows its terms.

With my own site, I can make those choices and take responsibility for them. I can publish my own terms, decide what access to permit where the infrastructure allows it, and test how different services treat my pages. The tradeoff is that I am also responsible for maintaining those settings and protecting my work. And a public site — especially content distributed through IPFS — cannot guarantee that everyone will obey a policy or prevent someone from making copies.

For now, my position is simple: AI can use my work, but I want to be credited and linked to when it does. I've put that request in the site's reuse policy and discovery files. I don't expect it to work perfectly, and I don't know whether every system will follow it, but now I have a starting point that I can test and improve. If I find that something isn't working, I can experiment with my own response instead of waiting for a platform to make that decision for me.

## Reason #3: Creative Freedom

While testing [Pulse Hook](https://pulse-hook.mintlify.site/introduction) (my Uniswap Hook Incubator capstone project), I wanted readers to explore the results through interactive charts. I started writing the article on Medium, but I would have had to rely on GIFs or video. That felt like a workaround. A GIF plays on its own, so readers can't control it or pause when they need to. With infographics, being able to see the changes and stop at any moment matters; otherwise it can all become visual noise.

[Interactive illustration in the web version: an illustrative pool-fee chart with ordinary and high-tip swaps. Press Play or use the slider to explore the blocks. The dots are examples, not test results.]

*My next article will include interactive charts like this.*

On my own blog, I can combine text, interactive elements, and a design that fits each piece. AI tools make it faster for me to build them. The work of [Bartosz Ciechanowski](https://ciechanow.ski/cameras-and-lenses/) and [Red Blob Games](https://www.redblobgames.com/pathfinding/a-star/introduction.html) shows the kind of articles I would like to create.

## Reason #4: Keep It Tidy

When my work is scattered across platforms, even a changed project link can mean hunting down several pages to update it. Even with my ten measly articles and a couple of separate web pages, I was already getting hopelessly lost. Keeping the source of my website, articles, and projects in GitHub makes it easier to find and maintain everything.

[Interactive illustration in the web version: “Treat all your career as a monorepo.” Drag the labels connected to GitHub.]

I can update references or create another version of an article from the same source. Alongside GitHub, I use X for short ideas and conversations. Together, they cover most of my online presence.

## Finally leaving Medium

Just as I was about to leave Medium, I started getting invited to write for several publications at once. Those invitations could have improved my reach, but by then I was already clear on these four reasons. They didn't change my mind, so I left.

<a id="architecture"></a>

## Blog Architecture

By then, I already had a small website on Gwei Domains, hosted on IPFS (pinned with Pinata). It had already been mentioned in a lot of places, so I wanted to keep it there. I also enjoyed publishing through Gwei Domains: it was fast and convenient, and the address was short and beautiful without feeling overused.

> *[Gwei Domains](https://gwei.domains/) provides names on Ethereum that can point to website content. A gateway makes a .gwei name accessible in an ordinary browser — in my case, at [no-hive.gwei.limo](https://no-hive.gwei.limo/).*

Before publishing my blog, I needed to decide how to structure the site. GitHub is where I maintain the source: articles, code, images, and interactive elements. The website itself is a collection of static files. Each article has its own directory, URL, HTML, Markdown, and any assets or scripts it needs.

The articles share a common structure, navigation, and recommendations, while each can have its own design. Open the [Liquid DAO whitepaper](../liquid-dao-whitepaper-v1/), for example, and you'll see a different design. The text remains readable without JavaScript. Drafts stay in the GitHub repository while I work on them, but the production build excludes their pages, cards, and related references.

I also added page metadata, a sitemap, social previews, Markdown copies, and discovery files for AI tools. The reuse policy asks for attribution and a link to the original. These help people and services find my work, though they don't guarantee indexing or that an AI will credit me.

The biggest challenge was deployment. I had been publishing by setting an IPFS CID in my Gwei domain's website record. A changed site gets a new CID, so I needed a way to update it without manually changing that record and paying for a transaction every time.

## Publishing with IPFS

I chose to publish the whole static site as a single IPFS directory. GitHub holds the source and its history; a published GitHub release starts an Actions workflow that builds the website and runs its checks. The build includes published articles and leaves drafts in the repository. That lets me work in public without putting unfinished articles on the website.

The workflow packs the build into a CAR archive, uploads it to an IPFS bucket on Filebase, and checks that Filebase returned the expected root CID. It then retrieves pages through a gateway and compares them with the build. Only after those checks does the publishing step request an IPNS update. The IPNS name stays the same; its signed record points to the new CID.

[Diagram in the web version: a GitHub release starts checks and a build; Filebase pins the IPFS directory; the workflow verifies it before updating IPNS. Earlier pinned releases can be used for rollback.]

Each CID identifies a particular version of the content. Change a file and the site gets a new CID; the old CID still identifies the old version, as long as the content remains available. Pinning keeps a copy available through the provider. The workflow records the old and new CIDs so an earlier pinned release can be restored if necessary.

Before changing IPNS, the workflow checks that the configured key matches the expected public name and that the release still corresponds to the current `main` commit. The IPNS signing key is managed by Filebase; GitHub Actions uses credentials stored as secrets to communicate with the service. This setup is convenient, but it also means I depend on Filebase for pinning and key management, and on GitHub for this automation. IPFS alone does not guarantee permanent availability.

Gwei Domains accepts both IPFS CIDs and IPNS names as website records:

> WEBSITE CONTENT
>
> Host a website at no-hive.gwei — paste an IPFS CID, an IPNS name, a Swarm bzz:// reference, or a web3:// contract URL.
>
> bafy… (IPFS), ipns://k51… (IPNS), bzz://…, or web3://0x…:1/

*Available website content formats on Gwei Domains.*

The intended domain setup points the .gwei website record at the IPNS name. A gateway can then resolve that name to the current website CID, so subsequent IPNS updates do not require another Ethereum transaction to change the domain record. Setting or changing the on-chain record can require a transaction. The [Gwei documentation](https://github.com/lucadonnoh/gwei-names#ipfs-and-ipns-contenthash) describes the supported content records.

I tested the IPFS upload and retrieval with a production-style build. The IPNS update and .gwei resolution still need an end-to-end check before I can call the entire publishing path verified. IPNS records can also be cached, so a new release may not appear everywhere immediately.

The result is a tradeoff I understand: ordinary article URLs and a complete sitemap, a new immutable CID for each release, and a stable name that can point readers to the latest version. I can change providers or revisit parts of this setup later; for now, it gives me a publishing flow I can inspect and maintain.

## Conclusion

Beyond the reasons for moving and the technical details of how I'm building this blog, there is something else. Making a place for my work has given me a feeling that's become rare on the internet: having a small, warm corner of my own. I really value that, and that's why I want to stay here for a really long time.

![An animated monkey.](https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExanZxaTIxZHNha3F2NXc3OTNod3lkYzRncDBwOGN6cGZ2bDUwZnBmZyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/OiC5BKaPVLl60/giphy.gif)

This is the end of the essay.
