# How and Why I Completely Moved to a Personal Blog on IPFS

Independent publishing in the age of AI-generated content, and the architecture of a personal blog on IPFS.

You are reading this article on my blog. Today, I want to tell you how and why we got here.

If I have to explain it in 30 seconds: we are here so that I can make things like this.

[GIF placeholder: a superhero animation — exact idea to be decided.]

For those of you willing to stay a little longer, let's start at the beginning.

## Before the move

I've always written down my ideas, but for a long time I never published them. About two years ago, when I started working on my own projects, I realized that I needed to write about them. There were articles, Twitter posts, and copy for landing pages. The more projects I worked on, the more text I wrote, and little by little I was learning how to write.

Around that time, I discovered Medium. I liked its minimalism and the fact that it was built around articles. I thought that if I wrote there, I would be more professional. In a way, that worked: at the very least, I started treating my work professionally.

I can't say I published a lot. Over two years, I ended up with around ten pieces, from small and medium-sized ones to longer texts. But I hadn't yet made those complete, beautiful works I had imagined when I started.

As 2026 came to an end, I started writing the bigger pieces I had always wanted to make. The first was the Liquid DAO whitepaper, a technical document about an idea for how we might think about DAOs. I realized that Medium wasn't the right format for it, so I published it on a separate single-page website.

I kept publishing on Medium, but I was beginning to understand that the platform I had chosen for my writing might not be the place where I wanted all of it to live.

## Reason one: I don't want to compete with content machines

When people started talking about AI slop, I hoped that a place like Medium could help me find readers who cared about original work. I wanted my articles to be understood as things I had made, with my own ideas behind them.

But AI has become so good that simply choosing a platform doesn't solve that problem. For the past few years, we have been learning how to recognize AI-generated content. What we were actually learning was how to recognize bad AI-generated content. As models improve, the distinction becomes increasingly difficult to make.

The internet is not necessarily becoming more human. We are simply becoming less capable of telling the difference. And I don't think social media platforms have much incentive to solve this problem. As long as content keeps people engaged, does it really matter to an algorithm who or what produced it?

The cost of producing content is approaching zero. The amount of human attention available, however, remains pretty much the same. I think the very best work — perhaps the top 1% — will still find its audience. Everything else will be trying to compete with an endless stream of content produced by machines.

I don't want to play that game.

I am not against AI-generated content. I use AI myself, and I don't think the absence of AI automatically makes someone's work valuable. But I don't want to build my work around a race to publish more, please an algorithm, or compete with content engines that can produce more in a day than I ever could.

I want to spend more time on each thing I make. I want to aim for that top 1% in quality, even if I never get there. And I want to make things for myself first, while giving people who are interested in my ideas a place where they can come and explore them.

There is another part of this. I want to decide for myself how AI can access and use my content, rather than relying entirely on the rules of a platform. Having my own site lets me set and publish my own terms and technical preferences, although it doesn't guarantee that every crawler or model provider will respect them.

## Reason two: I want my work to look and work the way I imagine it

After the Liquid DAO whitepaper, I came back to another project: Pulse Hook. Earlier in the year I had joined Uniswap Academy and built my own anti-MEV hook. I wanted to test it properly and create a beautiful demonstration of what it actually does, including the things that don't work the way I expected.

The tests produced large charts with a lot happening over time. I wanted readers to be able to interact with them, explore the results, and see how the behavior changes instead of just looking at static pictures.

And there I was, running into Medium's limitations again. Should I publish the demonstration as another separate page? Try to turn everything into GIFs? Record a video? None of those options felt quite like the article I wanted to make.

On my own blog, I can use the technical possibilities I need. I can put interactive charts directly into an article, build a small experiment around a smart contract, or give a piece of writing its own design. Each article can be more than text in someone else's template.

What makes this especially exciting is how quickly I can now build these things with AI tools. Work that might once have meant weeks of building separate pages can become a new theme or feature in my blog much faster. It doesn't mean every idea takes seconds, but it makes experimentation much more accessible.

And this isn't only about making my work unique. It's about making it the way I actually see it. Even if nobody else reads an article, if I want it to contain interactive elements, then those elements should be there.

[Author's note: add the Go game experiment here as another example of an article with interactive illustrations.]

## Reason three: everything in one place

This reason is less important than the first two, and I only fully appreciated it once I started making the move. Having everything in one place is simply convenient.

When your work is scattered across different platforms, you have to keep connecting everything with links and remembering where they all are. Move a project to a new address, for example, and you may have to go back to a Medium article to change the link. Then you need to remember the other places where you shared it. Keeping track of all of that gets messy.

Now my website and my projects live in GitHub repositories. The source for my articles, images, code, small games, experiments, and other work is there too. There is still hosting involved, of course, but GitHub is where I keep and maintain the source. Alongside that, I have my X account, where I share short ideas and connect with people. Those are the two main parts of my online presence.

I like knowing that my work is within reach. If a project changes, I know where to go to update it and the links around it. With everything in repositories, I can ask an AI agent to help find and update those references instead of trying to remember every page myself.

That's also why I'm less interested in those pages that collect links to all your other pages. I would rather keep my work as files and code I control, then present it wherever I need it. If I want to publish an article on another domain, or make a different version of it, I can start from the same source instead of rebuilding it on another platform. It still takes whatever setup and checks that destination requires, but the material itself is already mine to reuse.

It may sound like a small thing. In practice, having a clear place for all of this saves me time and makes the whole collection easier to understand and maintain.

## The architecture

I wanted my writing to live in a place that I could actually control. Not just a collection of links to platforms, but a personal library where the text, diagrams, tables, and interactive experiments belong to the same publication.

The first step was to separate the publishing system from the storage layer. GitHub is where I work on the source. The website is a collection of static HTML pages, CSS, JavaScript, and assets. IPFS is the intended distribution layer. Reading an article should not require a connection to GitHub, a database, or a proprietary publishing API.

## A blog, not a collection of embeds

Every article has its own directory and URL under /blog/. The HTML contains the actual text, rather than loading it from an external platform or hiding it inside an iframe. Each article can also have its own Markdown version and local assets.

Liquid DAO was the first real test. I moved the complete whitepaper, including its seven diagrams and table, into the website repository. The old decorative interface was replaced with a shared article layout: a white reading column, black margins, and a table of contents generated from the main headings. The original research remains intact.

I separated reusable interface components from the content. Article headers, cards, typography, and spacing are shared. An article can contain ordinary prose or custom HTML and JavaScript without requiring a completely new website.

## Making decentralized content discoverable

Owning the files is not enough if nobody can find them. I added canonical URLs, Open Graph metadata, structured BlogPosting data, a sitemap, and crawler instructions. The HTML is readable without JavaScript; JavaScript enhances the experience rather than providing the text itself.

For AI-assisted discovery, the site also includes llms.txt, llms-full.txt, and Markdown copies of original articles, with an explicit attribution policy. These files make the material easier to consume, although they do not guarantee indexing, citations, or compliance with attribution requests.

## The IPFS publishing problem

A CID identifies immutable content. Changing even one article changes the CID of the directory that contains it. So a fixed website CID cannot magically acquire new pages.

My initial plan was to keep a fixed shell and resolve a mutable article registry through IPNS. That would allow new articles without replacing the shell, but ordinary crawlable URLs and a root sitemap cannot be updated inside an immutable directory.

The alternative I am working toward is a stable domain resolving to an updated static release through IPNS or another compatible naming mechanism. Each release can have a new CID while the public article URLs remain stable. Old releases can be retained by pinning them. The exact gateway integration and naming setup still need to be verified.

## What is working, and what comes next

The static article structure, shared design, first migrated whitepaper, and discovery metadata are already in the repository. The publishing pipeline is still a scaffold, not a production system. The next step is to automate building, pinning, verifying, and updating the stable name through GitHub Actions, with rollback to a previously verified release.

This is the technical foundation of the migration. The goal is to make my own blog the canonical home for all of my writing, rather than to claim that every old publication has already been migrated.
