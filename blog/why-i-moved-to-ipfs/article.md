# Why I Moved 100% of My Writing to a Personal Blog on IPFS

Building a publishing system around content-addressed storage, static pages, and interactive research.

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
