# How and Why I Completely Moved to a Personal Blog on IPFS

Independent publishing in the age of AI-generated content, and the architecture of a personal blog on IPFS.

## Introduction

You are reading this article on my blog. Today, I want to tell you how and why we got here. If I have to explain it in 30 seconds: we are here so that I can make things like this:

[Interactive tic-tac-toe: play against the computer in the web version of this article.]

For those of you willing to stay a little longer, let's start at the beginning. I've always written down my ideas, but for a long time I never published them. About two years ago, when I started working on my own projects, I realized that I needed to write about them. There were articles, Twitter posts, and copy for landing pages. The more projects I worked on, the more text I wrote, and little by little I was learning how to write.

Around that time, I discovered Medium. I liked its minimalism and the fact that it was built around articles. I thought that if I wrote there, I would be more professional. In a way, that worked: at the very least, I started treating my work professionally. I can't say I published a lot. Over two years, I ended up with around ten pieces, from small and medium-sized ones to longer texts. But I hadn't yet made those complete, beautiful works I had imagined when I started.

As 2026 came to an end, I started writing the bigger pieces I had always wanted to make. The first was the Liquid DAO whitepaper, a technical document about an idea for how we might think about DAOs. I realized that Medium wasn't the right format for it, so I published it on a separate single-page website. I kept publishing on Medium, but I was beginning to understand that the platform I had chosen for my writing might not be the place where I wanted all of it to live.

## Reason one: I don't want to compete with content machines

When people started talking about AI slop, I hoped that a place like Medium could help me find readers who cared about original work. I wanted my articles to be understood as things I had made, with my own ideas behind them. But AI has become so good that simply choosing a platform doesn't solve that problem. For the past few years, we have been learning how to recognize AI-generated content. What we were actually learning was how to recognize bad AI-generated content. As models improve, the distinction becomes increasingly difficult to make.

[GIF idea: EXPECTATION vs REALITY. Two retro screens show an illustrative split, not measured statistics: first, 20% distinctive human work and 80% obvious AI slop; then, 1% exceptional work and 99% increasingly polished content that is hard to identify as AI-generated. The labels and bars animate into place.]

The internet is not necessarily becoming more human. We are simply becoming less capable of telling the difference. And I don't think social media platforms have much incentive to solve this problem. As long as content keeps people engaged, does it really matter to an algorithm who or what produced it? The cost of producing content is approaching zero. The amount of human attention available, however, remains pretty much the same. I think the very best work — perhaps the top 1% — will still find its audience. Everything else will be trying to compete with an endless stream of content produced by machines.

I don't want to play that game. I am not against AI-generated content. I use AI myself, and I don't think the absence of AI automatically makes someone's work valuable. But I don't want to build my work around a race to publish more, please an algorithm, or compete with content engines that can produce more in a day than I ever could.

[GIF idea: A small writer tries to keep up with an endlessly accelerating conveyor belt of articles. The writer steps off, and the conveyor keeps running without them.]

I want to spend more time on each thing I make. I want to aim for that top 1% in quality, even if I never get there. And I want to make things for myself first, while giving people who are interested in my ideas a place where they can come and explore them.

## Reason two: who can access and use my work

More and more, AI systems sit between people and the information they are looking for. I think we are moving toward a world where, especially when someone actively searches for an answer, an AI assistant may read and summarize the sources before the person ever sees them. As I said above, I don't want to compete with recommendation feeds and content factories. But search raises a different question: even if I have written the best answer to someone's question, how will that person find me if an AI gives them the answer?

That made me think about who has access to my work and what they can do with it. Can an AI system read it? Can it use the content in an answer? Can a model be trained on it? When my work is on a platform, I can choose one whose rules I prefer, but I don't control those rules myself. I also don't necessarily know which outside services crawl the platform or whether every party follows its terms.

With my own site, I can make those choices and take responsibility for them. I can publish my own terms, decide what access to permit where the infrastructure allows it, and test how different services treat my pages. The tradeoff is that I am also responsible for maintaining those settings and protecting my work. And a public site — especially content distributed through IPFS — cannot guarantee that everyone will obey a policy or prevent someone from making copies.

For now, my position is simple: AI can use my work, but I want to be credited and linked to when it does. I've put that request in the site's reuse policy and discovery files. I don't expect it to work perfectly, and I don't know whether every system will follow it, but now I have a starting point that I can test and improve. If I find that something isn't working, I can experiment with my own response instead of waiting for a platform to make that decision for me.

## Reason three: I want my work to look and work the way I imagine it

After the Liquid DAO whitepaper, I came back to another project: Pulse Hook. Earlier in the year I had joined Uniswap Academy and built my own anti-MEV hook. I wanted to test it properly and create a beautiful demonstration of what it actually does, including the things that don't work the way I expected. The tests produced large charts with a lot happening over time. I wanted readers to be able to interact with them, explore the results, and see how the behavior changes instead of just looking at static pictures.

And there I was, running into Medium's limitations again. Should I publish the demonstration as another separate page? Try to turn everything into GIFs? Record a video? None of those options felt quite like the article I wanted to make. On my own blog, I can use the technical possibilities I need. I can put interactive charts directly into an article, build a small experiment around a smart contract, or give a piece of writing its own design. Each article can be more than text in someone else's template.

What makes this especially exciting is how quickly I can now build these things with AI tools. Work that might once have meant weeks of building separate pages can become a new theme or feature in my blog much faster. It doesn't mean every idea takes seconds, but it makes experimentation much more accessible. And this isn't only about making my work unique. It's about making it the way I actually see it. Even if nobody else reads an article, if I want it to contain interactive elements, then those elements should be there.

[GIF idea: A flat article page unfolds into a tiny interactive world: a chart animates, a Go stone appears, and a small diagram lights up. Then everything folds back into the page.]

[Author's note: add the Go game experiment here as another example of an article with interactive illustrations.]

## Reason four: everything in one place

This reason is less important than the first two, and I only fully appreciated it once I started making the move. Having everything in one place is simply convenient. When your work is scattered across different platforms, you have to keep connecting everything with links and remembering where they all are. Move a project to a new address, for example, and you may have to go back to a Medium article to change the link. Then you need to remember the other places where you shared it. Keeping track of all of that gets messy.

[GIF idea: Several scattered windows and broken links tangle together. The windows slide into a single repository, and the links become a neat, connected structure.]

Now my website and my projects live in GitHub repositories. The source for my articles, images, code, small games, experiments, and other work is there too. There is still hosting involved, of course, but GitHub is where I keep and maintain the source. Alongside that, I have my X account, where I share short ideas and connect with people. Those are the two main parts of my online presence. I like knowing that my work is within reach. If a project changes, I know where to go to update it and the links around it. With everything in repositories, I can ask an AI agent to help find and update those references instead of trying to remember every page myself.

That's also why I'm less interested in those pages that collect links to all your other pages. I would rather keep my work as files and code I control, then present it wherever I need it. If I want to publish an article on another domain, or make a different version of it, I can start from the same source instead of rebuilding it on another platform. It still takes whatever setup and checks that destination requires, but the material itself is already mine to reuse. It may sound like a small thing. In practice, having a clear place for all of this saves me time and makes the whole collection easier to understand and maintain.

## Architecture

### How I decided to build it

Once I knew why I wanted my own blog, I had to figure out how to actually run it. I wanted the writing, images, diagrams, and interactive experiments to live together as files I could work on, while giving readers a normal website with a stable address. My starting point is simple: GitHub is the source of my work. The website is a collection of static HTML, CSS, JavaScript, and assets. IPFS is the distribution layer I want to use. These are different jobs: GitHub is where I maintain the files, the website is what a reader sees, and IPFS is how I want to make a release available.

[GIF idea: A retro file travels from a GitHub repository through a build box and into an IPFS network, then reaches a reader's screen. Mark the publishing path as planned, not an already completed deployment.]

The important distinction is that the site structure exists, while the automated IPFS publishing pipeline is still a plan. I don't want to describe the whole system as finished when the repository still contains scaffolding and decisions that need to be tested.

### One directory per article

Each article has its own directory under /blog/ and its own regular URL. The directory can contain the HTML page, a Markdown copy, images, styles, scripts, and any interactive components that belong to that piece. The HTML contains the actual article text. It doesn't have to ask GitHub for the prose or load a Medium page inside an iframe. JavaScript can add things like interactive charts and Go boards, but the writing itself should remain readable without it.

At the same time, the articles aren't forced into one visual template. They share parts of the site — navigation, article structure, and recommendations — while each piece can have its own colors, layout, and interactive behavior. The Pulse Hook tests and the Go article are examples of why that distinction matters to me. Each current article also has a metadata file with a draft flag and a date. A small script can update the visible status on the blog card and article page. Drafts are marked as drafts and given a noindex instruction, but a draft flag isn't a password: if its files are deployed, the page can still be accessed by someone with the link.

### What happens when I change an article?

Suppose I add a new illustration to an article. First, I change the article and its assets in the repository. The source remains in Git, so I can see the history, review changes, and go back to an earlier version if I need to. The repository already has a GitHub Actions workflow for a different part of the site: it regenerates social previews and synchronizes related-article cards. That is useful, but it is not an IPFS publishing workflow.

The publishing pipeline I want to build would validate the release, assemble the site and its assets, upload and pin the result, and verify that the content can actually be retrieved before updating the public name. If a step fails, the previous verified release should remain available. I'd also keep records of the release CID and the Git commit behind it, as well as previous pinned versions for rollback. Those are requirements for the future pipeline, not features I can already claim are running. The build, pinning, registry, and IPNS publishing scripts in the repository are currently placeholders, and the example publishing workflow is inactive.

[GIF idea: A release moves through four small stations: build, pin, verify, update the name. If verification fails, a gate stops the new release and the previous one stays available.]

### IPFS, CIDs, and a stable address

IPFS content is identified by a CID. In practical terms, a CID points to a particular version of the content. Change a file in a website directory and the resulting directory gets a different CID. That immutability is useful: a previous CID can continue to identify the earlier version. But it also means that I cannot add a new article inside an already-published, unchanged website CID. Readers shouldn't have to learn a new CID every time I fix a sentence. I want them to keep using ordinary, stable URLs, while the name behind the site can point to a new version. IPNS is one possible way to do that: a stable name can be updated to resolve to a new CID.

[GIF idea: A tiny webpage is edited and receives a new CID label, while an old copy keeps its original label. A stable name points first to the old version and then to the new one.]

A name alone doesn't guarantee that the files stay available. The releases need to be pinned by a node or storage provider. The repository discusses Filebase as a possible starting point, with Kubo and additional pinning as alternatives. The actual provider API, IPNS key custody, gateway behavior, and refresh requirements still need to be verified before I choose the final setup.

### Two possible publishing architectures

My first design was to keep the website shell at a fixed CID and publish articles separately. Each article would have its own directory and CID. A registry would list the articles and point to their CIDs, while a stable IPNS name would point to the latest version of that registry. Updating an article would change its CID and the registry, but the original shell could stay unchanged. There is a catch. An immutable shell cannot add new physical paths or update a root sitemap inside itself. Hash routes and a dynamically loaded registry may work for a reader, but they don't give me the same straightforward, crawlable article URLs as a complete static site.

[GIF idea: Two schematic approaches appear one after the other: a fixed shell reading an updatable article registry, then a complete website release whose CID changes behind a stable name. Show both as options under consideration.]

The later, SEO-first direction in the repository is to publish the complete static website as a new release whenever its contents change. The release CID changes, while a stable domain would resolve to the latest release through IPNS or another compatible naming setup. That way, the release can contain the actual article paths, HTML, and sitemap together. I haven't finished validating that integration. In particular, I still need to confirm how the domain and gateway resolve the chosen mutable name. If the fixed shell CID remains a hard requirement, a separate stable article hostname or an HTTP routing layer are alternatives to explore. The point is that I have to choose a workable tradeoff rather than pretend that immutable files can update themselves.

### Making the work discoverable

A blog I control is only useful to other people if they can find and read it. The site already includes page titles, descriptions, canonical links, social previews, a sitemap, and structured data for articles. Those details help describe the pages to search engines and services that display links, but they don't guarantee indexing or how a preview will look. I also want people and AI tools to be able to find the original work. The site includes Markdown versions, llms.txt, llms-full.txt, and a reuse policy asking for attribution and a link to the original article. The current robots.txt allows several named search and AI crawlers as well as other crawlers.

These files express how I want my work to be discovered and reused; they are not a technical guarantee that a crawler will follow my preferences, that an AI system will cite me, or that I can control every copy. Draft pages need separate attention before release: their display status, indexing instructions, and inclusion in discovery files are different concerns.

### What is working, and what comes next

The blog pages, article-specific designs, readable HTML, Markdown copies, related-article cards, and some interactive elements are already in the repository. The site also has scripts for managing article status and generating recommendations, plus an active workflow for social previews. The IPFS publication system is the next part to build and verify. I still need to settle the release architecture, test the gateway and naming setup, implement the upload and verification steps, protect any publishing credentials, and make sure an earlier release can be restored. Only after that can I automate the full path from a change in GitHub to an updated public site.

## Conclusion

I didn't move here because I wanted to build a website for the sake of having a website. I wanted a place where my ideas could live the way I imagine them: with room for experiments, with my work together in one place, and without having to compete in a race to produce more content. The technical setup is still evolving, but this blog is where I want to bring those pieces together. And if you're interested in what I make, now you know where to find me.
