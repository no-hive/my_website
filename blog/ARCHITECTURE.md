# Architecture
## Goal
After a one-time website integration and deployment, publishing or editing articles must not change the website CID or require ENS transactions. IPFS content is immutable: article and registry CIDs change; a stable IPNS name points to the latest registry directory.
## Flow
GitHub source -> CI build -> pinned article directories -> pinned registry directory (index.json) -> IPNS update -> browser blog loader. Each article version has its own directory CID and relative assets. The existing index.html remains the shell; add a blog tab and hash routes later (#/blog and #/blog/<slug>). Keep existing light/dark styles. Fetch registry via a configurable HTTPS IPNS gateway; use validated CID-based subdomain gateway URLs for article rendering.
## Content
Markdown for prose; MDX compiled at build time with local React components; HTML/CSS/JS for arbitrary standalone demos. All compile to self-contained static directories with index.html. No runtime compilation or dependency on GitHub for reading. Support charts, sliders, simulations, diagrams and optional read-only RPC. No wallet signing in MVP.
## Runtime
Validate registry schema and slugs, resolve article CID, embed in sandboxed iframe with allow-scripts only by default (no allow-same-origin, popups, top navigation or forms). Provide standalone link, loading/error states and responsive height using validated postMessage source and bounded numeric height; do not trust opaque origin alone. No arbitrary HTML injection into shell. Theme messages optional. Review CSP, gateway framing, CORS, mobile and RPC compatibility before launch. Use isolated origins and restrictive CSP where supported. Gateway trust remains a limitation; native IPFS clients or verified retrieval are future options.
## Storage
Filebase is preferred MVP provider, not a protocol dependency. Keep provider adapter replaceable and control/export IPNS signing key securely where supported. Alternative: Kubo node plus independent pinning. Keep old registry and article versions pinned for rollback. GitHub is source of truth, not a runtime dependency. No backend required for local demos; external APIs may introduce dependencies.
## Non-goals
No production changes in this foundation; no CMS UI, wallet transactions, comments, analytics or server-side rendering. Exact gateway, provider API and key custody remain to be verified.

## SEO architecture decision required
See ../seo/README.md. The fixed shell CID and hash/iframe-only approach cannot provide new crawlable same-origin paths or a mutable root sitemap. Prefer stable domain pointing to IPNS with full static release updates, or separate IPNS article hostname if shell CID must remain fixed. Resolve before implementation; article HTML must contain readable prose and metadata without JavaScript.
