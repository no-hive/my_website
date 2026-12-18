# How and Why I Completely Moved to a Personal Blog on IPFS

Independent publishing in the age of AI-generated content, and the architecture of a personal blog on IPFS.

## AI Slop Is Not Disappearing

AI slop is getting harder to notice. And that is a much more interesting problem than AI slop itself.

For the past few years, we have been learning how to recognize AI-generated content. But what we were actually learning was how to recognize bad AI-generated content. As models improve, the distinction becomes increasingly difficult to make.

The internet is not necessarily becoming more human. We are simply becoming less capable of telling the difference.

And I don't think social media platforms have much incentive to solve this problem. As long as content keeps people engaged, does it really matter to an algorithm who or what produced it?

The cost of producing content is approaching zero. The amount of human attention available, however, remains pretty much the same.

## I Don't Want to Play This Game

I am not against AI-generated content. I use AI myself, and I don't think the absence of AI automatically makes someone's work valuable.

But I don't want the way I create things to be determined by the environment in which I publish them.

I don't want to think about how often I should publish, how to structure my writing to maximize engagement, or how to make an algorithm believe that my work deserves attention.

I want to play a different game.

Instead of trying to produce more content, I want to spend more time on every piece of work I publish. I want to experiment with how ideas can be communicated, build interactive experiences around my research, and revisit things I wrote months or even years ago.

**I don't want to compete in the production of content. I want to aim for the top 1% in terms of its quality.**

Whether I ever get there is another question. But I would rather optimize for that.

## Owning the Entire Experience

At some point, I realized that I wanted more than just a place to publish my writing.

I wanted to control how my work is presented, how it can be accessed, what can be integrated into it, and how it evolves over time.

If I write about a smart contract, I want to let the reader interact with its logic. If I publish research, I want to build tools around it. If I discover something new a year later, I want to be able to return to the original article and make it better.

I want every article to be a small independent project rather than another piece of content in someone's feed.

Social media can still be a great distribution channel. But I no longer want it to be the home of my work.

And that is what brought me to IPFS.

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
